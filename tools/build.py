"""Build the generated reference from curated table definitions.

Input : sources/tables/<table>.json   (format: tools/COLUMN_FORMAT.md; own columns only)
Output: schema/<table>.json           full column list incl. inherited + system fields
        tables/<table>.md             one self-contained RAG chunk per table
        graph/references.json         every reference/glide_list edge (join planning)
        graph/references-by-target.md "who points at sys_user / cmn_cost_center / ..."
        graph/class-hierarchy.md      in-scope class tree
        llms.txt                      index for models
        build_report.md               validation findings

Usage: python -I tools/build.py [--check]   (--check: validate only, exit 1 on errors)
Standard library only.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources" / "tables"
RELEASE = "brazil"

GROUP_ORDER = ["platform", "people", "org", "asset", "cmdb-core", "cmdb-hardware", "cmdb-network",
               "cmdb-lb", "cmdb-virtual", "cmdb-app", "cmdb-service", "cmdb-rel",
               "task", "task-link", "journal", "catalog"]
CONFIDENCE = {"instance", "documented", "crosscheck", "inferred"}
KNOWN_TYPES = {
    "string", "integer", "decimal", "float", "currency", "currency2", "price", "boolean", "glide_date",
    "glide_date_time", "due_date", "glide_time", "glide_duration", "timer", "reference", "glide_list",
    "journal", "journal_input", "journal_list", "html", "url", "email", "ip_addr", "sys_class_name",
    "GUID", "document_id", "table_name", "field_name", "domain_id", "domain_path", "translated_text",
    "translated_field", "translated_html", "user_image", "image", "conditions", "script", "script_plain",
    "phone_number_e164", "ph_number", "longint", "counter", "password2", "password", "multi_two_lines",
    "variables", "name_values", "json", "geo_point", "percent_complete", "sys_class_path", "char",
    "workflow", "user_roles", "wiki_text", "short_table_name", "compressed", "unknown",
    # further internal types seen in a Brazil instance's sys_dictionary
    "wide_text", "short_field_name", "documentation_field", "user_input", "record_hierarchy_path",
    "glide_action_list", "catalog_preview", "color", "dynamic_attribute_store", "expression", "hash",
    "markdown", "sys_class_code", "table_type", "template_value", "glide_var", "simple_name_values",
    "collection", "ip_address",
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

    report = ["# Build report", "", f"Tables: {len(tables)}  Edges: {len(edges)}", "", "## Errors", ""]
    report += [f"- {e}" for e in errs] or ["- none"]
    report += ["", "## Warnings", ""] + ([f"- {w}" for w in sorted(set(warns))] or ["- none"])
    conf = defaultdict(int)
    for d in tables.values():
        for c in d["columns"]:
            conf[c.get("confidence")] += 1
    report += ["", "## Column confidence", ""] + [f"- {k}: {v}" for k, v in sorted(conf.items(), key=str)]
    (ROOT / "build_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"{len(tables)} tables, {len(edges)} edges, {len(errs)} errors, {len(set(warns))} warnings -> build_report.md")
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
        (ROOT / "tables" / f"{t}.md").write_text(render_md(t, d, ch, cols, children, incoming, tables, descendants(t)),
                                                 encoding="utf-8")

    (ROOT / "graph" / "references.json").write_text(json.dumps(edges, indent=1), encoding="utf-8")
    write_by_target(incoming, tables, descendants)
    write_hierarchy(tables, children)
    write_llms(tables)
    return 1 if errs else 0


def render_md(t, d, ch, cols, children, incoming, tables, desc) -> str:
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
        L += [f"> **Plugin table:** created by the **{d['plugin']}** plugin; not on a base instance.", ""]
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
            s += f", plugin: {c['plugin']}"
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
                         + (f" {esc(x.get('plugin') or 'base')} |" if plg else ""))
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


def write_llms(tables):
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
    qdir = ROOT / "queries"
    qs = sorted(p for p in qdir.rglob("*.md"))
    if qs:
        L += ["## Queries", ""] + [f"- [{p.relative_to(ROOT).as_posix()}]({p.relative_to(ROOT).as_posix()})" for p in qs]
    (ROOT / "llms.txt").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(build("--check" in sys.argv))
