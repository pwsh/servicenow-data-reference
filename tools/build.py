"""Build the generated reference from curated table definitions.

Input : sources/tables/<table>.json   (format: tools/COLUMN_FORMAT.md; own columns only)
Output: schema/<table>.json           full column list incl. inherited + system fields
        tables/<table>.md             one self-contained RAG chunk per table
        graph/references.json         every reference/glide_list edge (join planning)
        graph/references-by-target.md "who points at sys_user / cmn_cost_center / ..."
        graph/class-hierarchy.md      in-scope class tree
        plugins/<slug>.md             one page per sources/plugins/<slug>.json (format: tools/PLUGIN_FORMAT.md)
        plugins/<slug>-tables[-N].md  column detail of a plugin's new tables, when too long for the main page
        plugins/README.md             plugin index, inventory caveats, recommended plugins
        llms.txt                      index for models
        build_report.md               validation findings

Usage: python -I tools/build.py [--check]   (--check: validate only, exit 1 on errors)
Standard library only.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources" / "tables"
PLUG_SRC = ROOT / "sources" / "plugins"
PLUG_OUT = ROOT / "plugins"
PLUG_NOT_PLUGINS = {"inventory.json", "recommendations.json"}
PLUG_DOC_TYPES = {"plugin", "plugin-tables", "plugin-catalog", "plugin-index"}  # front matter of pages this build owns
PLUG_MAX_INLINE_TABLES = 40   # more new tables than this: column detail goes to <slug>-tables.md
PLUG_MAX_CHOICES = 30         # choice values listed per column before truncating
PLUG_PAGE_LIMIT = 150_000     # bytes; split -tables pages above this
RELEASE = "brazil"

GROUP_ORDER = ["platform", "people", "org", "asset", "cmdb-core", "cmdb-hardware", "cmdb-network",
               "cmdb-lb", "cmdb-virtual", "cmdb-app", "cmdb-service", "cmdb-rel",
               "task", "task-link", "oncall", "portfolio", "devops", "survey", "hr", "security", "grc", "analytics", "journal", "catalog"]
CONFIDENCE = {"instance", "documented", "crosscheck", "inferred"}
KNOWN_TYPES = {
    "string", "integer", "decimal", "float", "currency", "currency2", "price", "boolean", "glide_date",
    "glide_date_time", "due_date", "glide_time", "glide_duration", "timer", "reference", "glide_list",
    "journal", "journal_input", "journal_list", "html", "url", "email", "ip_addr", "sys_class_name",
    "GUID", "document_id", "table_name", "field_name", "domain_id", "domain_path", "translated_text",
    "translated_field", "translated_html", "user_image", "image", "conditions", "script", "script_plain",
    "phone_number_e164", "ph_number", "longint", "counter", "password2", "password", "glide_encrypted", "multi_two_lines",
    "variables", "name_values", "json", "geo_point", "percent_complete", "sys_class_path", "char",
    "workflow", "user_roles", "wiki_text", "short_table_name", "compressed", "unknown",
    # further internal types seen in a Brazil instance's sys_dictionary
    "wide_text", "short_field_name", "documentation_field", "user_input", "record_hierarchy_path",
    "glide_action_list", "catalog_preview", "color", "composite_field", "decoration", "dynamic_attribute_store", "expression", "hash",
    "markdown", "sys_class_code", "table_type", "template_value", "glide_var", "simple_name_values",
    "collection", "ip_address", "slushbucket", "integer_date", "formula", "breakdown_element", "auto_increment",
    "html_script", "le_progress", "Choice", "field_list",
    "days_of_week", "related_tags", "schedule_date_time", "repeat_type", "repeat_count", "month_of_year", "integer_time", "file_attachment", "calendar_date_time", "choice",
}

# Platform system fields present on every table (general platform knowledge; see concepts/).
SYSTEM_FIELDS = [
    ("sys_id", "Sys ID", "GUID", None, "32-character primary key of the record. Use it as the stable join key."),
    ("sys_class_name", "Class", "sys_class_name", None,
     "Actual table/class of the row; present on extended tables. Filter on it to restrict to a subclass."),
    ("sys_created_on", "Created", "glide_date_time", None, "Creation timestamp, stored in UTC."),
    ("sys_created_by", "Created by", "string", None, "user_name of the creator (a string, not a reference)."),
    ("sys_updated_on", "Updated", "glide_date_time", None, "Last update timestamp, stored in UTC."),
    ("sys_updated_by", "Updated by", "string", None, "user_name of the last updater (a string, not a reference)."),
    ("sys_mod_count", "Updates", "integer", None, "Number of times the record has been updated."),
    ("sys_tags", "Tags", "glide_list", "label", "System tags (stored outside the row)."),
    ("sys_domain", "Domain", "domain_id", "domain", "Domain separation owner (only meaningful with domain separation)."),
]


def load() -> tuple[dict[str, dict], list[str]]:
    errs: list[str] = []
    tables: dict[str, dict] = {}
    for p in sorted(SRC.glob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except ValueError as e:
            errs.append(f"{p.name}: invalid JSON ({e})")
            continue
        t = d.get("table")
        if t != p.stem:
            errs.append(f"{p.name}: 'table' is {t!r}, expected {p.stem!r}")
            t = p.stem
        d.setdefault("columns", [])
        d.setdefault("notes", [])
        d.setdefault("related_tables", [])
        d.setdefault("doc_sources", [])
        seen = set()
        for c in d["columns"]:
            n = c.get("name")
            if not n:
                errs.append(f"{t}: column without name")
                continue
            if n in seen:
                errs.append(f"{t}.{n}: duplicate column")
            seen.add(n)
            if c.get("confidence") not in CONFIDENCE:
                errs.append(f"{t}.{n}: bad confidence {c.get('confidence')!r}")
            if c.get("type") not in KNOWN_TYPES:
                errs.append(f"{t}.{n}: unknown type {c.get('type')!r}")
            if c.get("type") == "reference" and not c.get("reference"):
                errs.append(f"{t}.{n}: {c.get('type')} without reference target")
            if n.startswith("sys_") and n in {f[0] for f in SYSTEM_FIELDS}:
                errs.append(f"{t}.{n}: system field should not be curated")
        tables[t] = d
    return tables, errs


def chain(t: str, tables: dict) -> list[str]:
    """[t, parent, grandparent, ...] following extends (stops at unknown/cycle)."""
    out, cur = [], t
    while cur and cur not in out:
        out.append(cur)
        cur = tables.get(cur, {}).get("extends")
    return out


def full_columns(t: str, tables: dict) -> list[dict]:
    cols: list[dict] = []
    names: set[str] = set()
    ch = chain(t, tables)
    for tbl in ch:
        if tbl not in tables:
            continue
        for c in tables[tbl]["columns"]:
            if c["name"] in names:
                continue  # child redefinition wins (rare)
            names.add(c["name"])
            cols.append({**c, "defined_on": tbl})
    root = ch[-1] if ch[-1] in tables else ch[-2]
    for n, label, typ, ref, desc in SYSTEM_FIELDS:
        if n not in names:
            cols.append({"name": n, "label": label, "type": typ, "reference": ref, "description": desc,
                         "confidence": "inferred", "defined_on": "(system)", "sources": []})
    return cols


def esc(s) -> str:
    return str(s if s is not None else "").replace("|", "\\|").replace("\n", " ")


def build(check_only: bool = False) -> int:
    tables, errs = load()
    warns: list[str] = []
    plug = load_plugins(tables)
    errs += plug["errs"]
    warns += plug["warns"]
    children: dict[str, list[str]] = defaultdict(list)
    for t, d in tables.items():
        if d.get("extends"):
            children[d["extends"]].append(t)
            if d["extends"] not in tables:
                warns.append(f"{t}: parent {d['extends']} is not curated (inherited columns from it are missing)")
        if not d.get("display_field"):
            warns.append(f"{t}: no display_field")
        if not d.get("doc_sources") and d.get("source") != "instance":
            warns.append(f"{t}: no doc_sources")

    # reference edges (from defining table; inherited by all descendants)
    edges = []
    for t, d in tables.items():
        for c in d["columns"]:
            if c.get("type") in ("reference", "glide_list") and c.get("reference"):
                edges.append({"from_table": t, "column": c["name"], "to_table": c["reference"],
                              "type": c["type"], "confidence": c.get("confidence")})
                if c["reference"] not in tables:
                    warns.append(f"{t}.{c['name']}: reference target {c['reference']} not curated")
    edges.sort(key=lambda e: (e["to_table"], e["from_table"], e["column"]))

    def descendants(t):
        out = []
        for k in sorted(children.get(t, [])):
            out.append(k)
            out.extend(descendants(k))
        return out

    report = ["# Build report", "", f"Tables: {len(tables)}  Edges: {len(edges)}  Plugin files: {len(plug['plugins'])}",
              "", "## Errors", ""]
    report += [f"- {e}" for e in errs] or ["- none"]
    report += ["", "## Warnings", ""] + ([f"- {w}" for w in sorted(set(warns))] or ["- none"])
    conf = defaultdict(int)
    for d in tables.values():
        for c in d["columns"]:
            conf[c.get("confidence")] += 1
    report += ["", "## Column confidence", ""] + [f"- {k}: {v}" for k, v in sorted(conf.items(), key=str)]
    (ROOT / "build_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"{len(tables)} tables, {len(edges)} edges, {len(plug['plugins'])} plugin files, {len(errs)} errors, "
          f"{len(set(warns))} warnings -> build_report.md")
    if check_only:
        return 1 if errs else 0

    for sub in ("schema", "tables", "graph"):
        (ROOT / sub).mkdir(exist_ok=True)
    # clear stale generated files
    for sub, pat in (("schema", "*.json"), ("tables", "*.md")):
        for f in (ROOT / sub).glob(pat):
            if f.stem not in tables:
                f.unlink()

    incoming = defaultdict(list)
    for e in edges:
        incoming[e["to_table"]].append(e)

    for t, d in sorted(tables.items()):
        ch = chain(t, tables)
        cols = full_columns(t, tables)
        schema = {
            "table": t, "label": d.get("label"), "release": RELEASE, "extends": d.get("extends"),
            "ancestors": ch[1:], "children": sorted(children.get(t, [])), "descendants": descendants(t),
            "display_field": d.get("display_field"), "group": d.get("group"),
            "instance_status": d.get("instance_status"), "label_de": d.get("label_de"),
            "columns": [{k: c.get(k) for k in ("name", "label", "label_de", "type", "reference", "max_length",
                                                "choice", "choices", "choices_note", "defined_on", "confidence",
                                                "doc_confidence", "instance_status", "plugin", "inactive", "former_name",
                                                "name_basis", "description", "sources")
                         if c.get(k) not in (None, [], "")} for c in cols],
            "doc_sources": d["doc_sources"],
        }
        if d.get("plugin"):
            schema["plugin"] = d["plugin"]
        (ROOT / "schema" / f"{t}.json").write_text(json.dumps(schema, indent=1, ensure_ascii=False), encoding="utf-8")
        (ROOT / "tables" / f"{t}.md").write_text(render_md(t, d, ch, cols, children, incoming, tables, descendants(t),
                                                           plug["label_slug"]),
                                                 encoding="utf-8")

    (ROOT / "graph" / "references.json").write_text(json.dumps(edges, indent=1), encoding="utf-8")
    write_by_target(incoming, tables, descendants)
    write_hierarchy(tables, children)
    plugin_pages = write_plugins(plug, tables)
    write_llms(tables, plugin_pages)
    return 1 if errs else 0


# ---------------------------------------------------------------- plugins

def _plug_match(pkg, labels) -> bool:
    """Does an inventory package belong to a plugin file with these labels? Global/empty only if listed."""
    if pkg in (None, "", "Global"):
        return "Global" in labels or "" in labels
    return pkg in labels


def _covered(pkg, mine, plugins) -> bool:
    """A named package is covered by any plugin file's labels (one install can bring a package another
    install's file documents, e.g. an updated CMDB CI Class Models); Global/empty only by this step's files."""
    if pkg in (None, "", "Global"):
        return any(_plug_match(pkg, p["labels"]) for p in mine)
    return any(pkg in p["labels"] for p in plugins)


def load_plugins(tables: dict) -> dict:
    """Read sources/plugins/*.json + inventory.json (+ recommendations.json) and attribute inventory items."""
    errs: list[str] = []
    warns: list[str] = []
    inventory, recs = {"steps": []}, None
    inv_path = PLUG_SRC / "inventory.json"
    if inv_path.exists():
        try:
            inventory = json.loads(inv_path.read_text(encoding="utf-8"))
            if not isinstance(inventory.get("steps"), list):
                errs.append("sources/plugins/inventory.json: no 'steps' list")
                inventory = {"steps": []}
        except ValueError as e:
            errs.append(f"sources/plugins/inventory.json: invalid JSON ({e})")
    else:
        warns.append("plugins: sources/plugins/inventory.json missing; plugin pages show curated tags only")
    rec_path = PLUG_SRC / "recommendations.json"
    if rec_path.exists():
        try:
            recs = json.loads(rec_path.read_text(encoding="utf-8"))
            if not isinstance(recs.get("items"), list):
                errs.append("sources/plugins/recommendations.json: no 'items' list")
                recs = None
        except ValueError as e:
            errs.append(f"sources/plugins/recommendations.json: invalid JSON ({e})")
    steps = inventory["steps"]
    step_by_export = {s.get("export"): s for s in steps}
    order = {s.get("export"): i for i, s in enumerate(steps)}

    plugins: list[dict] = []
    slugs: dict[str, str] = {}
    for path in sorted(PLUG_SRC.glob("*.json")) if PLUG_SRC.exists() else []:
        if path.name in PLUG_NOT_PLUGINS:
            continue
        name = f"sources/plugins/{path.name}"
        try:
            p = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError) as e:
            errs.append(f"{name}: unreadable or invalid JSON ({e})")
            continue
        if not isinstance(p, dict):
            errs.append(f"{name}: top level is not an object")
            continue
        bad = []
        for k in ("slug", "title", "summary"):
            if not isinstance(p.get(k), str) or not p[k].strip():
                bad.append(k)
        if not isinstance(p.get("install"), dict) or not isinstance(p["install"].get("export"), str) \
                or not p["install"]["export"]:
            bad.append("install.export")
        # labels may be empty: an install can add nothing within the exports' scope (e.g. a Dependencies plugin)
        if not isinstance(p.get("labels"), list) or not all(isinstance(x, str) for x in p["labels"]):
            bad.append("labels (list of strings)")
        if bad:
            errs.append(f"{name}: missing or invalid required key(s): {', '.join(bad)}")
            continue
        if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", p["slug"]) or p["slug"].lower() == "readme" \
                or "-tables" in p["slug"] or "-catalog" in p["slug"]:
            errs.append(f"{name}: slug {p['slug']!r} is not usable as a file name")
            continue
        if p["slug"] in slugs:
            errs.append(f"{name}: slug {p['slug']!r} already used by {slugs[p['slug']]}")
            continue
        if p["slug"] != path.stem:
            warns.append(f"{name}: slug {p['slug']!r} differs from the file name")
        slugs[p["slug"]] = name
        if p["install"]["export"] not in step_by_export and steps:
            warns.append(f"{name}: install.export {p['install']['export']!r} is not a step in inventory.json")
        p["_file"] = name
        plugins.append(p)
    plugins.sort(key=lambda p: (order.get(p["install"]["export"], len(order)), p["title"].lower()))

    label_slug: dict[str, str] = {}
    for p in plugins:
        for lab in p["labels"]:
            if lab in label_slug and lab not in ("Global", ""):
                warns.append(f"plugins: label {lab!r} is in {label_slug[lab]}.json and {p['slug']}.json")
            label_slug.setdefault(lab, p["slug"])

    # curated plugin tags (tables, columns, choice items)
    tag_count: Counter = Counter()
    for t, d in tables.items():
        if d.get("plugin"):
            tag_count[d["plugin"]] += 1
        for c in d["columns"]:
            if c.get("plugin"):
                tag_count[c["plugin"]] += 1
            for x in c.get("choices") or []:
                if x.get("plugin"):
                    tag_count[x["plugin"]] += 1
    for tag, n in sorted(tag_count.items()):
        if tag not in label_slug:
            warns.append(f"plugins: tag {tag!r} in sources/tables ({n} items) is not in any plugin file's labels")

    for p in plugins:
        p["_data"] = _plug_gather(p, step_by_export.get(p["install"]["export"]), tables)
        # whole table families from --prefix exports (inventory "app_tables"), by owning package
        app: dict[str, list[dict]] = {}
        for a in inventory.get("app_tables") or []:
            for pkg_name, rows in (a.get("packages") or {}).items():
                if pkg_name in p["labels"]:
                    app.setdefault(pkg_name, [])
                    have = {r["name"] for r in app[pkg_name]}
                    app[pkg_name] += [dict(r, export=a.get("export")) for r in rows if r["name"] not in have]
        p["_app"] = app

    # coverage of inventory packages, and choices no plugin claimed
    by_export: dict[str, list[dict]] = defaultdict(list)
    for p in plugins:
        by_export[p["install"]["export"]].append(p)
    for s in steps:
        ex = s.get("export")
        mine = by_export.get(ex, [])
        new_tabs = set().union(*[p["_data"]["new_table_names"] for p in mine]) if mine else set()
        miss: Counter = Counter()
        for x in s.get("new_tables", []):
            if not _covered(x.get("package"), mine, plugins):
                miss[x.get("package") or "(none)"] += 1
        for x in s.get("new_columns", []):
            if x.get("table") in new_tabs:
                continue
            if not _covered(x.get("package"), mine, plugins):
                miss[x.get("package") or "(none)"] += 1
        for pkg, n in sorted(miss.items()):
            warns.append(f"plugins: {ex}: package {pkg!r} is not covered by any plugin file ({n} tables/columns)")
        claimed = set()
        for p in mine:
            claimed |= p["_data"]["choice_keys"]
        left = [x for x in s.get("new_choices", [])
                if (x.get("table"), x.get("column"), x.get("value")) not in claimed]
        if left and len(mine) == 1:
            mine[0]["_data"]["other_choices"] = left
            mine[0]["_data"]["n_choices"] += len(left)
        elif left and mine:
            warns.append(f"plugins: {ex}: {len(left)} choice values are on columns no plugin file claims "
                         f"(the inventory has no package for choices)")
    return {"plugins": plugins, "inventory": inventory, "recs": recs, "label_slug": label_slug,
            "errs": errs, "warns": warns, "step_by_export": step_by_export}


def _plug_gather(p: dict, step: dict | None, tables: dict) -> dict:
    """Items of one inventory step (matched by package) plus curated items tagged with one of p's labels."""
    labels = set(p["labels"])
    step = step or {}
    cnotes = p.get("column_notes") or {}

    def cur_col(t, n):
        for c in tables.get(t, {}).get("columns", []):
            if c.get("name") == n:
                return c
        return None

    def descr(t, n, label):
        c = cur_col(t, n)
        return (c or {}).get("description") or cnotes.get(f"{t}.{n}") or label or ""

    new_tables = [dict(x) for x in step.get("new_tables", []) if _plug_match(x.get("package"), labels)]
    names = {x["name"] for x in new_tables}
    for t, d in sorted(tables.items()):
        if d.get("plugin") in labels and t not in names:
            new_tables.append({"name": t, "label": d.get("label"), "extends": d.get("extends"),
                               "package": d["plugin"], "curated": True})
            names.add(t)
    for x in new_tables:
        x["curated"] = x["name"] in tables

    def col_row(x):
        t, n = x["table"], x["column"]
        return {"table": t, "column": n, "label": x.get("label"), "type": x.get("type"),
                "reference": x.get("reference"), "active": x.get("active", True), "package": x.get("package"),
                "description": descr(t, n, x.get("label"))}

    def cur_row(t, c):
        return {"table": t, "column": c["name"], "label": c.get("label"), "type": c.get("type"),
                "reference": c.get("reference"), "active": not c.get("inactive"), "package": c.get("plugin"),
                "description": descr(t, c["name"], c.get("label"))}

    table_cols: dict[str, list[dict]] = defaultdict(list)  # columns of new tables (any package)
    existing: list[dict] = []                               # columns added to tables that existed before
    seen = set()
    for x in step.get("new_columns", []):
        key = (x.get("table"), x.get("column"))
        if key in seen:
            continue
        if x.get("table") in names:
            table_cols[x["table"]].append(col_row(x))
            seen.add(key)
        elif _plug_match(x.get("package"), labels):
            existing.append(col_row(x))
            seen.add(key)
    for t, d in sorted(tables.items()):
        whole = t in names and not any(x["name"] == t for x in step.get("new_tables", []))
        for c in d["columns"]:
            key = (t, c.get("name"))
            if key in seen or not c.get("name"):
                continue
            if whole or c.get("plugin") in labels:
                (table_cols[t] if t in names else existing).append(cur_row(t, c))
                seen.add(key)
    existing.sort(key=lambda r: (r["table"], r["column"]))

    choices: dict[tuple, list[dict]] = defaultdict(list)
    ckeys = set()
    for x in step.get("new_choices", []):
        key = (x.get("table"), x.get("column"), x.get("value"))
        if key in ckeys:
            continue
        if (x.get("table"), x.get("column")) in seen or x.get("table") in names:
            choices[(x["table"], x["column"])].append({"value": x.get("value"), "label": x.get("label"),
                                                       "inactive": x.get("inactive")})
            ckeys.add(key)
    for t, d in sorted(tables.items()):
        for c in d["columns"]:
            for x in c.get("choices") or []:
                key = (t, c.get("name"), x.get("value"))
                if x.get("plugin") in labels and key not in ckeys:
                    choices[(t, c["name"])].append({"value": x.get("value"), "label": x.get("label")})
                    ckeys.add(key)
    n_cols = len(existing) + sum(len(v) for v in table_cols.values())
    return {"new_tables": new_tables, "new_table_names": names, "table_cols": table_cols, "existing": existing,
            "choices": choices, "choice_keys": ckeys, "other_choices": [], "step": step,
            "n_tables": len(new_tables), "n_cols": n_cols, "n_choices": sum(len(v) for v in choices.values())}


def _tlink(t, tables, up="../tables/") -> str:
    return f"[`{t}`]({up}{t}.md)" if t in tables else f"`{t}`"


def _plug_fm(p, doc_type, extra=()) -> list[str]:
    ins = p["install"]
    return (["---", f"plugin: {p['slug']}", f"title: {json.dumps(p['title'], ensure_ascii=False)}",
             f"plugin_id: {json.dumps(ins.get('id') or '', ensure_ascii=False)}",
             f"kind: {ins.get('kind') or 'plugin'}",
             f"labels: {json.dumps(p['labels'], ensure_ascii=False)}", f"export: {ins['export']}",
             f"release: {RELEASE}", f"doc_type: {doc_type}"] + list(extra) + ["---", ""])


PLUG_QUERY_LINE = ("**How to use this in queries:** the tables and columns above exist only on instances where this "
                   "plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before "
                   "you query them; `sys_dictionary` is the final word.")


def _col_table(rows, tables, with_table=False) -> list[str]:
    head = "| Table | Column | Label | Type | References | Note |" if with_table else \
        "| Column | Label | Type | References | Note |"
    out = [head, "|" + "---|" * (head.count("|") - 1)]
    for r in rows:
        typ = r.get("type") or ""
        note = r.get("description") or ""
        if r.get("active") is False:
            note = (note + " " if note else "") + "(inactive)"
        ref = _tlink(r["reference"], tables) if r.get("reference") else ""
        cells = [_tlink(r["table"], tables)] if with_table else []
        cells += [f"`{r['column']}`", esc(r.get("label")), esc(typ), ref, esc(note)]
        out.append("| " + " | ".join(cells) + " |")
    return out


def _new_table_sections(data, tables) -> list[list[str]]:
    secs = []
    for x in sorted(data["new_tables"], key=lambda x: x["name"]):
        rows = data["table_cols"].get(x["name"], [])
        L = [f"### {_tlink(x['name'], tables)} {esc(x.get('label') or '')}".rstrip(), ""]
        if x.get("extends"):
            L += [f"Extends {_tlink(x['extends'], tables)}. Inherited columns are not repeated here.", ""]
        L += _col_table(rows, tables) if rows else ["_No own columns were in the export's scope._"]
        secs.append(L + [""])
    return secs


def render_plugin(p, data, tables, step) -> tuple[str, list[tuple[str, str]]]:
    """Main page text plus [(file name, text)] of -tables pages."""
    ins = p["install"]
    L = _plug_fm(p, "plugin")
    L += [f"# {p['title']}", "", p["summary"].strip(), ""]
    if p.get("what_it_adds"):
        L += ["## What it adds", ""] + [f"- {x}" for x in p["what_it_adds"]] + [""]
    L += ["## Install and dependencies", ""]
    L.append(f"- Name: {ins.get('name') or p['title']}" + (f" (`{ins['id']}`)" if ins.get("id") else ""))
    L.append(f"- Kind: {ins.get('kind') or 'plugin'}" + (f", version {ins['version']}" if ins.get("version") else ""))
    L.append(f"- Checked in export `{ins['export']}`"
             + (f". The installer recorded: {step['installed']}" if step.get("installed") else "") + ".")
    if ins.get("installed_with"):
        L.append(f"- Installed with it: {'; '.join(ins['installed_with'])}")
    L.append(f"- Packages (`sys_package` names used in `plugin` tags): {', '.join(p['labels'])}")
    if p.get("dependencies"):
        L.append("- Requires:")
        L += [f"  - {x}" for x in p["dependencies"]]
    L.append("")
    if p.get("license"):
        L += ["## License", "", p["license"].strip(), ""]
    if p.get("pdi_notes"):
        L += ["## On the developer instance (PDI)", ""] + [f"- {x}" for x in p["pdi_notes"]] + [""]
    if step.get("note"):
        L += [f"> **Inventory caveat for `{ins['export']}`:** {step['note']}", ""]
    if p.get("data"):
        L += ["## Data it stores", "", "| Table | What a row is | Written by |", "|---|---|---|"]
        for x in p["data"]:
            L.append(f"| {_tlink(x.get('table', ''), tables)} | {esc(x.get('holds'))} | {esc(x.get('written_by'))} |")
        L.append("")

    tnotes = p.get("table_notes") or {}

    def tnote(x):
        n = tnotes.get(x["name"])
        if not n and x["name"] in tables:
            n = (tables[x["name"]].get("description") or "").strip()
            n = n.split(". ")[0].rstrip(".") + "." if n else ""
        return n or ""

    nt = sorted(data["new_tables"], key=lambda x: x["name"])
    many = len(nt) > PLUG_MAX_INLINE_TABLES
    L += ["## Tables added", ""]
    if not nt:
        L += ["_The inventory shows no new tables for these packages._", ""]
    elif not many:
        L += ["| Table | Label | Extends | Curated | Note |", "|---|---|---|---|---|"]
        for x in nt:
            L.append(f"| {_tlink(x['name'], tables)} | {esc(x.get('label'))} | "
                     f"{_tlink(x['extends'], tables) if x.get('extends') else ''} | "
                     f"{'yes' if x['curated'] else 'no'} | {esc(tnote(x))} |")
        L.append("")
    else:
        L += [f"{len(nt)} tables, grouped by the class they extend.", ""]
        groups = defaultdict(list)
        for x in nt:
            groups[x.get("extends") or ""].append(x)
        for ext in sorted(groups):
            L += [f"### Extends {_tlink(ext, tables) if ext else '(nothing: a root table)'}", "",
                  "| Table | Label | Curated | Note |", "|---|---|---|---|"]
            for x in groups[ext]:
                L.append(f"| {_tlink(x['name'], tables)} | {esc(x.get('label'))} | "
                         f"{'yes' if x['curated'] else 'no'} | {esc(tnote(x))} |")
            L.append("")

    app = p.get("_app") or {}
    catalog_pages = _plug_catalog_pages(p, app, tables, tnote) if app else []
    if app:
        L += ["## All tables of the application", "",
              "A `--prefix` export listed every table of these packages, whenever it was installed. "
              "Full list with each table's reference columns: "
              + ", ".join(f"[{fn}]({fn})" for fn, _ in catalog_pages) + ".", "",
              "| Package | Tables | Own columns | Curated here |", "|---|---|---|---|"]
        for pkg_name in sorted(app):
            rows = app[pkg_name]
            cur = [r["name"] for r in rows if r["name"] in tables]
            L.append(f"| {esc(pkg_name)} | {len(rows)} | {sum(r.get('own_columns') or 0 for r in rows)} | "
                     f"{', '.join(_tlink(t, tables) for t in sorted(cur)) or ''} |")
        L.append("")

    L += ["## Columns added to existing tables", ""]
    if data["existing"]:
        L += _col_table(data["existing"], tables, with_table=True) + [""]
    else:
        L += ["_None found._", ""]

    L += ["## Choices added", ""]
    if not data["choices"] and not data["other_choices"]:
        L += ["_None found._", ""]

    def choice_block(groups):
        out = []
        for (t, c) in sorted(groups):
            vals = groups[(t, c)]
            out += [f"### `{t}.{c}`", "", "| Value | Label |", "|---|---|"]
            for v in vals[:PLUG_MAX_CHOICES]:
                out.append(f"| `{esc(v.get('value'))}` | {esc(v.get('label'))}"
                           f"{' (inactive)' if v.get('inactive') else ''} |")
            if len(vals) > PLUG_MAX_CHOICES:
                out.append(f"| … | {len(vals) - PLUG_MAX_CHOICES} more; query `sys_choice` |")
            out.append("")
        return out

    L += choice_block(data["choices"])
    if data["other_choices"]:
        other = defaultdict(list)
        for x in data["other_choices"]:
            other[(x.get("table"), x.get("column"))].append(x)
        L += ["### Other choice values from this install", "",
              "These values appeared in the same install, on columns that existed before. The inventory does not "
              "record their package, so they may come from another plugin.", ""]
        L += [ln.replace("### ", "#### ", 1) if ln.startswith("### ") else ln for ln in choice_block(other)]

    extra_pages: list[tuple[str, str]] = []
    secs = _new_table_sections(data, tables) if nt else []
    if secs:
        inline = ["## Columns of the new tables", ""] + [ln for sec in secs for ln in sec]
        tail = _plug_tail(p)
        if not many and len("\n".join(L + inline + tail).encode("utf-8")) <= PLUG_PAGE_LIMIT:
            L += inline
        else:
            extra_pages = _plug_table_pages(p, secs)
            L += ["## Columns of the new tables", "",
                  "The column lists are on separate pages:", ""]
            L += [f"- [{fn}]({fn})" for fn, _ in extra_pages] + [""]
    L += _plug_tail(p)
    return "\n".join(L), extra_pages + catalog_pages


def _plug_catalog_pages(p, app, tables, tnote) -> list[tuple[str, str]]:
    """<slug>-catalog.md: every table of the plugin's packages from --prefix exports."""
    secs = []
    for pkg_name in sorted(app):
        rows = sorted(app[pkg_name], key=lambda r: r["name"])
        sec = [f"## {pkg_name}", "", f"{len(rows)} tables.", "",
               "| Table | Label | Extends | Own columns | References | Note |", "|---|---|---|---|---|---|"]
        for r in rows:
            refs = ", ".join(f"`{x.split('->')[0]}`→{_tlink(x.split('->')[1], tables)}" for x in r.get("references") or [])
            sec.append(f"| {_tlink(r['name'], tables)} | {esc(r.get('label'))} | "
                       f"{_tlink(r['extends'], tables) if r.get('extends') else ''} | {r.get('own_columns') or 0} | "
                       f"{refs} | {esc(tnote(r))} |")
        secs.append(sec + [""])
    pages: list[list[list[str]]] = [[]]
    size, budget = 0, PLUG_PAGE_LIMIT - 3000
    for sec in secs:
        n = len("\n".join(sec).encode("utf-8")) + 1
        if pages[-1] and size + n > budget:
            pages.append([])
            size = 0
        pages[-1].append(sec)
        size += n
    out = []
    for i, chunk in enumerate(pages, 1):
        fn = f"{p['slug']}-catalog.md" if i == 1 else f"{p['slug']}-catalog-{i}.md"
        L = _plug_fm(p, "plugin-catalog", [f"part: {i}", f"parts: {len(pages)}"])
        L += [f"# {p['title']}: all tables" + (f" (part {i} of {len(pages)})" if len(pages) > 1 else ""), "",
              f"Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance "
              f"(`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. "
              f"Overview: [{p['slug']}.md]({p['slug']}.md).", ""]
        L += [ln for sec in chunk for ln in sec]
        L += [PLUG_QUERY_LINE, ""]
        out.append((fn, "\n".join(L)))
    return out


def _plug_tail(p) -> list[str]:
    L = []
    if p.get("notes"):
        L += ["## Notes for models", ""] + [f"- {x}" for x in p["notes"]] + [""]
    L += ["## Sources", ""]
    L += [f"- {u}" for u in p.get("doc_sources") or []] or ["- none listed"]
    if p.get("confidence"):
        L.append(f"- Confidence of the descriptions: {p['confidence']}")
    L += ["- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer "
          "instance) and the `plugin` tags in `sources/tables/`.", "", PLUG_QUERY_LINE, ""]
    return L


def _plug_table_pages(p, secs) -> list[tuple[str, str]]:
    pages: list[list[list[str]]] = [[]]
    size = 0
    budget = PLUG_PAGE_LIMIT - 3000  # room for front matter, heading and tail
    for sec in secs:
        n = len("\n".join(sec).encode("utf-8")) + 1
        if pages[-1] and size + n > budget:
            pages.append([])
            size = 0
        pages[-1].append(sec)
        size += n
    out = []
    for i, chunk in enumerate(pages, 1):
        fn = f"{p['slug']}-tables.md" if i == 1 else f"{p['slug']}-tables-{i}.md"
        L = _plug_fm(p, "plugin-tables", [f"part: {i}", f"parts: {len(pages)}"])
        L += [f"# {p['title']}: columns of the new tables" + (f" (part {i} of {len(pages)})" if len(pages) > 1 else ""),
              "", f"Own columns of each table this plugin adds. Overview: [{p['slug']}.md]({p['slug']}.md).", ""]
        L += [ln for sec in chunk for ln in sec]
        L += [PLUG_QUERY_LINE, ""]
        out.append((fn, "\n".join(L)))
    return out


def render_plugin_index(plug) -> str:
    inv = plug["inventory"]
    L = ["---", "title: Plugins in this reference", "kind: index", f"release: {RELEASE}", "doc_type: plugin-index",
         "---", "", "# Plugins", "",
         "Some tables and columns exist only after a plugin or Store app is installed. Each page here covers one "
         "install: what it is for, which tables, columns and choice values it added, and how to query them. "
         "Pages are listed in the order the plugins were installed on the checked instance.", ""]
    if plug["plugins"]:
        L += ["| Plugin | Plugin ID | Export | Tables | Columns | Choices |", "|---|---|---|---|---|---|"]
        for p in plug["plugins"]:
            d = p["_data"]
            L.append(f"| [{esc(p['title'])}]({p['slug']}.md) | {esc(p['install'].get('id') or '')} | "
                     f"`{p['install']['export']}` | {d['n_tables']} | {d['n_cols']} | {d['n_choices']} |")
        L.append("")
    else:
        L += ["_No plugin pages yet._", ""]
    L += ["## How the inventory was made", ""]
    if inv.get("about"):
        L += [inv["about"], ""]
    L += ["The plugins were installed one after another on the same developer instance, with an export after "
          "each install. Each export was compared with the one before it. Anything new was counted as added by "
          "that install. Caveats:", "",
          "- An export only sees tables in its scope. A plugin's other tables do not show up.",
          "- Choice values carry no package, so they are tied to a plugin through their column.",
          "- An install can pull in other plugins. Their items count toward the same step.",
          "- Another instance may have other versions or customizations. `sys_dictionary` is the final word.", ""]
    steps = inv.get("steps") or []
    if steps:
        L += ["| Step | Installed | Compared with | Tables | Columns | Choices | Note |",
              "|---|---|---|---|---|---|---|"]
        for s in steps:
            c = s.get("counts") or {}
            L.append(f"| `{s.get('export')}` | {esc(s.get('installed'))} | `{s.get('compared_with') or ''}` | "
                     f"{c.get('tables', len(s.get('new_tables', [])))} | "
                     f"{c.get('columns', len(s.get('new_columns', [])))} | "
                     f"{c.get('choices', len(s.get('new_choices', [])))} | {esc(s.get('note') or '')} |")
        L.append("")
    recs = plug["recs"]
    if recs:
        prio = {"high": 0, "medium": 1, "low": 2}
        items = sorted((x for x in recs["items"] if isinstance(x, dict)),
                       key=lambda x: (prio.get(str(x.get("priority")).lower(), 3), str(x.get("name")).lower()))
        L += ["## Recommended plugins to add", ""]
        if recs.get("about"):
            L += [recs["about"], ""]
        L += ["| Priority | Plugin | ID | Kind | Area | Key tables |", "|---|---|---|---|---|---|"]
        for x in items:
            L.append(f"| {esc(x.get('priority'))} | {esc(x.get('name'))} | {esc(x.get('id'))} | {esc(x.get('kind'))} | "
                     f"{esc(x.get('area'))} | {esc(', '.join(f'`{t}`' for t in x.get('key_tables') or []))} |")
        L.append("")
        for x in items:
            L += [f"### {x.get('name')}", ""]
            if x.get("why"):
                L.append(f"- Why: {x['why']}")
            if x.get("links_to"):
                L.append(f"- Links to: {', '.join(f'`{t}`' for t in x['links_to'])}")
            if x.get("pdi"):
                L.append(f"- On a PDI: {x['pdi']}")
            if x.get("export_hint"):
                L.append(f"- Export with: `{x['export_hint']}`")
            for u in x.get("doc_sources") or []:
                L.append(f"- Source: {u}")
            L.append("")
    L += ["Plugin columns exist only where the plugin is installed. `sys_dictionary` on the target instance is the "
          "final word.", ""]
    return "\n".join(L)


def write_plugins(plug, tables) -> list[tuple[str, str]]:
    """Write plugins/*.md, remove stale generated pages. Returns [(path, title)] for llms.txt."""
    PLUG_OUT.mkdir(exist_ok=True)
    files: dict[str, str] = {"README.md": render_plugin_index(plug)}
    listing = [("plugins/README.md", "Plugin index, inventory caveats, recommended plugins")]
    for p in plug["plugins"]:
        main, extra = render_plugin(p, p["_data"], tables, p["_data"]["step"])
        files[f"{p['slug']}.md"] = main
        listing.append((f"plugins/{p['slug']}.md", p["title"]))
        for fn, txt in extra:
            files[fn] = txt
            listing.append((f"plugins/{fn}", f"{p['title']}: columns of the new tables"))
    for fn, txt in files.items():
        if len(txt.encode("utf-8")) > PLUG_PAGE_LIMIT:
            print(f"WARNING: plugins/{fn} is over {PLUG_PAGE_LIMIT} bytes")
        (PLUG_OUT / fn).write_text(txt, encoding="utf-8")
    for f in PLUG_OUT.glob("*.md"):
        if f.name in files:
            continue
        try:
            head = f.read_text(encoding="utf-8").split("\n---", 1)[0]
        except (OSError, UnicodeDecodeError):
            continue
        m = re.search(r"^doc_type: *(\S+)", head, re.M)
        if head.startswith("---") and m and m.group(1) in PLUG_DOC_TYPES:
            f.unlink()
    return listing


def render_md(t, d, ch, cols, children, incoming, tables, desc, label_slug=None) -> str:
    label_slug = label_slug or {}

    def plink(name):
        return f"[{name}](../plugins/{label_slug[name]}.md)" if name in label_slug else name

    own = [c for c in cols if c["defined_on"] == t]
    inh = [c for c in cols if c["defined_on"] != t]
    fm = ["---", f"table: {t}", f"label: {json.dumps(d.get('label') or t)}", f"extends: {d.get('extends') or 'null'}",
          f"ancestors: [{', '.join(ch[1:])}]", f"group: {d.get('group')}", f"display_field: {d.get('display_field') or 'null'}",
          f"release: {RELEASE}", "kind: table"]
    if d.get("instance_status") == "absent":
        fm.append("availability: plugin_or_store_app (not on a base instance)")
    elif d.get("plugin"):
        fm.append(f"availability: plugin ({d['plugin']})")
    fm += ["sources:"] + [f"  - {u}" for u in d["doc_sources"]] + ["---", ""]
    L = fm + [f"# {d.get('label') or t} [`{t}`]", ""]
    if d.get("instance_status") == "absent":
        L += ["> **Not on a base Brazil instance.** This class exists only after the plugin or Store app that "
              "provides it is installed. Check `sys_db_object` before querying it.", ""]
    elif d.get("plugin"):
        L += [f"> **Plugin table:** created by the **{plink(d['plugin'])}** plugin; "
              + ("already active in the first full table list of the checked instance, so it is probably there by default."
                 if d.get("preinstalled") == "first-list"
                 else "already active before any plugin was added on the checked instance." if d.get("preinstalled")
                 else "not on a base instance."), ""]
    L += [f"**TL;DR:** {d.get('description', '').strip()}", ""]
    L += [f"- Table name: `{t}`  |  Label: {d.get('label')}  |  Release: Brazil",
          f"- Class chain: {' → '.join(f'`{x}`' for x in ch)}" + ("" if ch[-1] in tables else " (root not curated)"),
          f"- Display field: `{d.get('display_field')}` (reference fields pointing here show this value)"
          + (f" — {d.get('display_field_confidence')}" if d.get("display_field_confidence") else ""),
          f"- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; "
          f"filter with `sys_class_name` to restrict." if desc else "- Primary key: `sys_id` (32-char GUID).", ""]
    if desc:
        L += [f"- Subclasses (in this reference): {', '.join(f'`{x}`' for x in desc)}", ""]

    def conf(c):
        s = c.get("confidence") or ""
        if c.get("instance_status") == "absent":
            s += ", not on checked instance" if c.get("plugin") else ", NOT on base instance"
        elif c.get("inactive"):
            s += ", inactive"
        if c.get("plugin"):
            s += f", plugin: {plink(c['plugin'])}"
        if c.get("name_basis") == "inferred" and s.split(",")[0] != "instance":
            s += " (name inferred)"
        return s

    def descr(c):
        out = c.get("description") or ""
        if c.get("former_name"):
            out = (out + " " if out else "") + f"(Docs/older name: `{c['former_name']}`.)"
        return out

    def table(rows):
        out = ["| Column | Label | Type | References | Confidence | Description |", "|---|---|---|---|---|---|"]
        for c in rows:
            typ = c.get("type", "")
            if c.get("choice"):
                typ += " (choice)"
            out.append(f"| `{c['name']}` | {esc(c.get('label'))} | {esc(typ)} | "
                       f"{('`' + c['reference'] + '`') if c.get('reference') else ''} | {esc(conf(c))} | "
                       f"{esc(descr(c))} |")
        return out

    L += [f"## Columns defined on `{t}`", ""]
    L += table(own) if own else ["_No table-specific columns documented; see inherited columns._"]
    L += [""]
    if inh:
        L += [f"## Inherited columns available on `{t}`", "",
              "These come from parent classes (or are platform system fields) and can be queried directly on "
              f"`{t}`.", "", "| Column | Type | References | Defined on |", "|---|---|---|---|"]
        for c in inh:
            L.append(f"| `{c['name']}` | {esc(c.get('type'))} | {('`' + c['reference'] + '`') if c.get('reference') else ''} "
                     f"| `{c['defined_on']}` |")
        L += [""]
    for c in own:
        if c.get("choices"):
            de = any(x.get("label_de") for x in c["choices"])
            dsc = any(x.get("description") for x in c["choices"])
            plg = any(x.get("plugin") for x in c["choices"])
            L += [f"### Choice values for `{t}.{c['name']}`", "",
                  "Filter on the value; the label is translated (see concepts/localization-notes.md).", "",
                  "| Value | Label |" + (" Label (de) |" if de else "") + (" Meaning |" if dsc else "")
                  + (" Added by |" if plg else ""),
                  "|---|---|" + ("---|" if de else "") + ("---|" if dsc else "") + ("---|" if plg else "")]
            for x in c["choices"]:
                L.append(f"| `{esc(x.get('value'))}` | {esc(x.get('label'))} |"
                         + (f" {esc(x.get('label_de'))} |" if de else "")
                         + (f" {esc(x.get('description'))} |" if dsc else "")
                         + (f" {esc(plink(x['plugin']) if x.get('plugin') else 'base')} |" if plg else ""))
            L += [""]
        elif c.get("choices_note"):
            L += [f"- `{c['name']}` choice list: {c['choices_note']}; query `sys_choice` for the values.", ""]
    out_refs = [c for c in cols if c.get("type") in ("reference", "glide_list") and c.get("reference")]
    if out_refs:
        L += [f"## Outgoing references from `{t}` (resolve these to display values)", "",
              "| Column | → Table | Display with |", "|---|---|---|"]
        for c in out_refs:
            tgt = c["reference"]
            disp = tables.get(tgt, {}).get("display_field") or "?"
            how = f"`{c['name']}.{disp}`" if c["type"] == "reference" else "comma-separated sys_ids; split then join"
            L.append(f"| `{c['name']}` | `{tgt}` | {how} |")
        L += [""]
    anc_in = [e for a in ch for e in incoming.get(a, [])]
    if anc_in:
        L += [f"## Incoming references (tables that point at `{t}` or its parents)", "",
              "| From table | Column | Points at |", "|---|---|---|"]
        for e in anc_in[:60]:
            L.append(f"| `{e['from_table']}` | `{e['column']}` | `{e['to_table']}` |")
        if len(anc_in) > 60:
            L.append(f"| … | {len(anc_in) - 60} more in graph/references.json | |")
        L += [""]
    if d.get("related_tables"):
        L += ["## Related tables and join paths", ""]
        for r in d["related_tables"]:
            L.append(f"- `{r.get('table')}` — via {r.get('via', '')}. {r.get('why', '')}")
        L += [""]
    if d.get("identification"):
        L += ["## Identification rule", "", d["identification"], ""]
    if d.get("notes"):
        L += ["## Notes for models", ""] + [f"- {n}" for n in d["notes"]] + [""]
    L += ["## Confidence legend", "",
          "instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); "
          "documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general "
          "platform knowledge. \"NOT on base instance\" = docs/third-party name that a base instance lacks "
          "(plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.", ""]
    L += ["## Sources", ""] + [f"- {u}" for u in d["doc_sources"]] + [""]
    return "\n".join(L)


def write_by_target(incoming, tables, descendants):
    L = ["---", "title: References by target table", "kind: graph", f"release: {RELEASE}", "---", "",
         "# Which columns point at which table", "",
         "Use this to find join paths: e.g. every column that holds a `sys_user` sys_id. "
         "Columns are inherited by all subclasses of the defining table.", ""]
    for tgt in sorted(incoming):
        disp = tables.get(tgt, {}).get("display_field") or "?"
        L += [f"## → `{tgt}` (display field `{disp}`)", "", "| From table | Column | Type | Also on subclasses |",
              "|---|---|---|---|"]
        for e in incoming[tgt]:
            subs = descendants(e["from_table"])
            L.append(f"| `{e['from_table']}` | `{e['column']}` | {e['type']} | {len(subs)} |")
        L += [""]
    (ROOT / "graph" / "references-by-target.md").write_text("\n".join(L), encoding="utf-8")


def write_hierarchy(tables, children):
    roots = sorted(t for t, d in tables.items() if not d.get("extends") or d["extends"] not in tables)
    L = ["---", "title: Class hierarchy of tables in this reference", "kind: graph", f"release: {RELEASE}", "---", "",
         "# Class hierarchy", "", "Indented = extends the table above. Querying a parent returns rows of all children.", "",
         "```text"]
    mer = ["```mermaid", "graph TD"]

    def walk(t, depth):
        lab = tables[t].get("label") or t
        L.append(f"{'  ' * depth}{t}  ({lab})")
        for k in sorted(children.get(t, [])):
            mer.append(f"  {t} --> {k}")
            walk(k, depth + 1)

    for r in roots:
        ext = tables[r].get("extends")
        if ext:
            L.append(f"{ext}  (not curated)")
            mer.append(f"  {ext} --> {r}")
            walk(r, 1)
        else:
            walk(r, 0)
    L += ["```", ""] + mer + ["```", ""]
    (ROOT / "graph" / "class-hierarchy.md").write_text("\n".join(L), encoding="utf-8")


def write_llms(tables, plugin_pages=()):
    L = ["# ServiceNow data reference — Brazil release", "",
         "> LLM-oriented reference for ServiceNow CMDB CIs, users, groups, cost centers and org tables. "
         "Start with README.md: its 'Question → where to look' table routes common questions to the right query/table. "
         "Each table has tables/<name>.md (prose) and schema/<name>.json (machine-readable).", "",
         "## Concepts", ""]
    for p in sorted((ROOT / "concepts").glob("*.md")):
        L.append(f"- [concepts/{p.name}](concepts/{p.name})")
    L += ["", "## Graph", "", "- [graph/class-hierarchy.md](graph/class-hierarchy.md)",
          "- [graph/references-by-target.md](graph/references-by-target.md)",
          "- [graph/references.json](graph/references.json)", "", "## Tables", ""]
    by_group = defaultdict(list)
    for t, d in tables.items():
        by_group[d.get("group") or "other"].append(t)
    for g in GROUP_ORDER + sorted(set(by_group) - set(GROUP_ORDER)):
        if g in by_group:
            L += [f"### {g}", ""]
            for t in sorted(by_group[g]):
                L.append(f"- [{t}](tables/{t}.md) — {tables[t].get('label', '')}: {(tables[t].get('description') or '')[:120]}")
            L.append("")
    if plugin_pages:
        L += ["## Plugins", "",
              "Tables and columns that exist only where a plugin is installed. Start with plugins/README.md.", ""]
        L += [f"- [{path}]({path}) — {title}" for path, title in plugin_pages] + [""]
    qdir = ROOT / "queries"
    qs = sorted(p for p in qdir.rglob("*.md"))
    if qs:
        L += ["## Queries", ""] + [f"- [{p.relative_to(ROOT).as_posix()}]({p.relative_to(ROOT).as_posix()})" for p in qs]
    (ROOT / "llms.txt").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(build("--check" in sys.argv))
