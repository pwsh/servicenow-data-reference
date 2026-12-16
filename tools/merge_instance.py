"""Merge an instance export (tools/export_instance.py) into the curated tables.

Changes sources/tables/*.json in place, so review the git diff afterwards. Running it twice
gives the same result.

What it does
  table level
    - table missing on the instance  -> instance_status "absent" plus a note (it is kept, not deleted)
    - extends / label / display_field -> taken from the instance (the old docs label goes into a note)
    - parent classes the instance has but the reference lacked -> new stub tables (source "instance")
  column level (a curated column is matched on the table or any instance ancestor)
    - found     -> confidence "instance"; type, reference and label taken from the instance;
                   the earlier confidence is kept in doc_confidence
    - inactive  -> inactive: true
    - not found but another column has the same label -> renamed (former_name records the old name)
    - not found -> instance_status "absent" (kept: it may come from a plugin)
    - curated on a child but defined only on an ancestor and carrying no choice list -> moved to that ancestor
    - choices   -> instance values with English labels (label_de when German exists); descriptions
                   are carried over by value or label; curated values the instance lacks are dropped
                   (they are listed in merge_log.json)
  new columns
    - columns the instance defines on a curated table (not inherited, not curated) -> added with
      confidence "instance". They get no description because sys_documentation hints are not copied.

Note: on Brazil, sys_dictionary repeats inherited columns on many CMDB child classes (separate rows).
A column therefore counts as "defined on" the highest instance ancestor that has it.

Plugin exports: pass --base-dir with a base-instance export. Tables, columns and choice values present in
--instance-dir but not in the base get "plugin": "<plugin name>" (from sys_package, else --plugin-label), so
plugin-provided structure never passes for base platform. Always merge a plugin export with --base-dir.

Usage: python -I tools/merge_instance.py [--instance-dir sources/instance] [--base-dir DIR --plugin-label NAME]
                                         [--dry-run]
Writes sources/instance/merge_log.json. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURATED = ROOT / "sources" / "tables"
GUID = re.compile(r"^[0-9a-f]{32}$")
SYSTEM = {"sys_id", "sys_class_name", "sys_created_on", "sys_created_by", "sys_updated_on", "sys_updated_by",
          "sys_mod_count", "sys_tags", "sys_domain", "sys_domain_path", "sys_class_path"}
MAX_NEW_CHOICES = 40          # attach instance choice lists up to this size
NOTE_PREFIX = "Instance check:"
STUB_GROUPS = {"cmdb": "cmdb-core", "cmdb_ci_unix_server": "cmdb-hardware",
               "cmdb_ci_vcenter_server_obj": "cmdb-virtual", "cmdb_ci_vm_object": "cmdb-virtual",
               "cmdb_ci_infra_service": "cmdb-app", "sys_metadata": "platform"}


def jload(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def is_true(v) -> bool:
    return str(v).lower() in ("true", "1")


class Instance:
    def __init__(self, d: Path):
        objs = jload(d / "sys_db_object.json")
        self.meta = jload(d / "meta.json")
        self.objects = {o["name"]: o for o in objs}
        by_id = {o["sys_id"]: o["name"] for o in objs}
        self.cols: dict[str, dict[str, dict]] = defaultdict(dict)
        self.inactive: dict[str, dict[str, dict]] = defaultdict(dict)
        for e in jload(d / "sys_dictionary.json"):
            if not e.get("element"):
                continue
            for k in ("reference", "internal_type"):
                v = e.get(k) or None
                if v and GUID.match(v):
                    v = by_id.get(v, e.get(f"{k}__display"))
                e["_" + k] = v
            (self.cols if is_true(e.get("active", "true")) else self.inactive)[e["name"]][e["element"]] = e
        self.docs = {}
        for s in jload(d / "sys_documentation.json"):
            self.docs[(s["name"], s["element"], s.get("language", "en"))] = s.get("label")
        self.choices: dict[tuple, list] = defaultdict(list)
        for c in jload(d / "sys_choice.json"):
            if not is_true(c.get("inactive", "false")):
                self.choices[(c["name"], c["element"], c.get("language", "en"))].append(c)

    def ancestors(self, t):
        out, cur = [], self.objects.get(t, {}).get("super_class_name")
        while cur and cur not in out:
            out.append(cur)
            cur = self.objects.get(cur, {}).get("super_class_name")
        return out

    def chain(self, t):
        return [t] + self.ancestors(t)

    def entry(self, t, e):
        """Closest dictionary entry (child rows may carry their own label / reference)."""
        for a in self.chain(t):
            if e in self.cols.get(a, {}):
                return a, self.cols[a][e]
        return None, None

    def owner(self, t, e):
        """Highest table in the chain that has the column: where it is really defined."""
        own = None
        for a in self.chain(t):
            if e in self.cols.get(a, {}):
                own = a
        return own

    def label(self, t, e, lang):
        for a in self.chain(t):
            v = self.docs.get((a, e, lang))
            if v:
                return v
        return None

    def choice_list(self, t, e):
        for a in self.chain(t):
            en = self.choices.get((a, e, "en"))
            if en:
                de = {str(c["value"]): c.get("label") for c in self.choices.get((a, e, "de"), [])}
                en = sorted(en, key=lambda c: (float(c.get("sequence") or 0), str(c.get("value"))))
                seen, out = set(), []
                for c in en:
                    v = str(c.get("value"))
                    if v in seen or c.get("dependent_value"):
                        continue
                    seen.add(v)
                    item = {"value": v, "label": c.get("label")}
                    if de.get(v) and de[v] != c.get("label"):
                        item["label_de"] = de[v]
                    out.append(item)
                return a, out
        return None, []

    def display_field(self, t):
        for a in self.chain(t):
            for e, d in self.cols.get(a, {}).items():
                if is_true(d.get("display", "false")):
                    return e
        return None


BASE: "Instance | None" = None   # base-instance export when merging a plugin export
PLUGIN_LABEL = "plugin"


BASE_TABLE_PKGS: set = set()   # packages that own at least one table of the base export
NO_STUB = {"sn_audit_advanced_plan", "sn_vul_pen_test_assessment_request"}  # reference targets left to the plugin catalogs
NO_STUB_VIA = {"sys_metadata"}  # never stub reference targets just because they extend these


def pkg(rec):
    return (rec or {}).get("sys_package__display") or None


def label_of(p) -> str:
    return p if p and p not in ("Global", "?") else PLUGIN_LABEL


def table_plugin(t, inst) -> str | None:
    """Plugin that creates table t; None for base tables (also base tables the base export did not include)."""
    if BASE is None or t in BASE.objects or t not in inst.objects:
        return None
    p = pkg(inst.objects[t])
    return None if p in BASE_TABLE_PKGS else label_of(p)


def col_plugin(t, name, inst) -> str | None:
    """Plugin that provides column t.name, or None when the base instance has it too."""
    if BASE is None or BASE.entry(t, name)[1] or any(name in BASE.inactive.get(a, {}) for a in BASE.chain(t)):
        return None
    p = pkg(inst.entry(t, name)[1])
    if t in BASE.objects:                  # known base table, column appeared with the plugins
        return label_of(p)
    tp = table_plugin(t, inst)
    if tp:                                 # plugin table: its own package, or the table's for repeated base rows
        return tp if (not p or p in BASE_TABLE_PKGS) else label_of(p)
    return None if (not p or p in BASE_TABLE_PKGS) else label_of(p)


def set_note(d, key, text):
    """Idempotent note keyed by '<prefix> <key>:'."""
    tag = f"{NOTE_PREFIX} {key}:"
    notes = d.setdefault("notes", [])
    idx = next((i for i, n in enumerate(notes) if n.startswith(tag)), None)
    if idx is None:
        notes.append(f"{tag} {text}")
    else:
        notes[idx] = f"{tag} {text}"


def apply_instance(c, t, inst: Instance, log):
    """Column exists on the instance: adopt its facts."""
    _, e = inst.entry(t, c["name"])
    typ = e["_internal_type"] or c.get("type")
    if typ == "choice":
        typ, c["choice"] = "string", True
    changes = {}
    if typ != c.get("type"):
        changes["type"] = [c.get("type"), typ]
        c["type"] = typ
    ref = e["_reference"] if typ in ("reference", "glide_list") else None
    if typ in ("reference", "glide_list") and not ref:
        ref = c.get("reference")
    if ref != c.get("reference"):
        changes["reference"] = [c.get("reference"), ref]
        c["reference"] = ref
    lab = inst.label(t, c["name"], "en") or e.get("column_label")
    if lab and lab != c.get("label"):
        changes["label"] = [c.get("label"), lab]
        c["label"] = lab
    de = inst.label(t, c["name"], "de")
    if de and de != c.get("label"):
        c["label_de"] = de
    if str(e.get("choice", "0")) not in ("0", "") and not c.get("choice"):
        c["choice"] = True
    try:
        c["max_length"] = int(e.get("max_length") or 0) or None
    except ValueError:
        pass
    if c.get("max_length") is None:
        c.pop("max_length", None)
    if c.get("confidence") != "instance":
        c["doc_confidence"] = c.get("confidence")
        c["confidence"] = "instance"
    c.pop("instance_status", None)
    c.pop("inactive", None)
    plug = col_plugin(t, c["name"], inst)
    if plug:
        # a fallback label (generic package) must not overwrite a tag from an earlier plugin pass
        c["plugin"] = c["plugin"] if (plug == PLUGIN_LABEL and c.get("plugin")) else plug
    elif BASE is not None:
        c.pop("plugin", None)
    # choices
    src, inst_ch = inst.choice_list(t, c["name"])
    if inst_ch and (c.get("choices") or len(inst_ch) <= MAX_NEW_CHOICES):
        old = {str(x.get("value")): x for x in c.get("choices", [])}
        old_by_label = {str(x.get("label") or "").strip().lower(): x for x in c.get("choices", [])}
        new = []
        for x in inst_ch:
            prev = old.get(x["value"]) or old_by_label.get(str(x["label"] or "").strip().lower()) or {}
            if prev.get("description"):
                x["description"] = prev["description"]
            new.append(x)
        inst_vals = {x["value"] for x in inst_ch}
        for v in old:
            if v not in inst_vals:   # docs often list labels as values; the instance list is authoritative
                log["choice_values_dropped"].append(f"{t}.{c['name']}={v}")
        if BASE is not None:
            base_vals = {x["value"] for x in BASE.choice_list(t, c["name"])[1]}
            for x in new:
                if x["value"] not in base_vals and not c.get("plugin") and t in BASE.objects:
                    x["plugin"] = old.get(x["value"], {}).get("plugin") or PLUGIN_LABEL
                else:
                    x.pop("plugin", None)
        c["choices"] = new
        c["choice"] = True
    elif inst_ch:
        c["choice"] = True
        c["choices_note"] = f"{len(inst_ch)} values on the instance (sys_choice name={src}, element={c['name']})"
    if changes:
        log["column_changes"].append({"column": f"{t}.{c['name']}", **changes})


def new_column(t, e, inst: Instance):
    d = inst.cols[t][e] if e in inst.cols.get(t, {}) else inst.entry(t, e)[1]
    c = {"name": e, "label": inst.label(t, e, "en") or d.get("column_label") or e, "type": "string",
         "choice": False, "reference": None, "description": "", "confidence": "instance", "sources": []}
    apply_instance(c, t, inst, defaultdict(list))
    c.pop("doc_confidence", None)
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--instance-dir", default=str(ROOT / "sources" / "instance"))
    ap.add_argument("--base-dir", help="base-instance export; marks what the plugin export adds")
    ap.add_argument("--plugin-label", default="plugin", help="name for plugin additions without sys_package")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    global BASE, PLUGIN_LABEL
    PLUGIN_LABEL = args.plugin_label
    if args.base_dir:
        BASE = Instance(Path(args.base_dir))
    inst = Instance(Path(args.instance_dir))
    if BASE is not None:
        BASE_TABLE_PKGS.update(pkg(o) for n, o in inst.objects.items() if n in BASE.objects and pkg(o))
    build = (inst.meta.get("build") or {}).get("glide.war", "")
    log = defaultdict(list)

    tables = {p.stem: jload(p) for p in sorted(CURATED.glob("*.json"))}

    # ---- stub tables the instance has but the reference lacks:
    #      (1) parents of curated tables, (2) reference targets that extend a curated table
    def stub(a, why):
        o = inst.objects[a]
        group = STUB_GROUPS.get(a)
        if not group:
            cur_anc = next((x for x in inst.ancestors(a) if x in tables and x not in STUB_GROUPS), None)
            group = tables[cur_anc].get("group") if cur_anc else "platform"
        tables[a] = {"table": a, "label": o.get("label") or a, "extends": o.get("super_class_name") or None,
                     "group": group, "source": "instance", "description": why,
                     "display_field": inst.display_field(a) or ("name" if inst.entry(a, "name")[1] else None),
                     "display_field_confidence": "instance" if inst.display_field(a) else "inferred",
                     "doc_sources": [], "notes": [], "related_tables": [], "columns": []}
        if table_plugin(a, inst):
            tables[a]["plugin"] = table_plugin(a, inst)
        log["stub_tables"].append(a)

    def add_stubs():
        targets = sorted({c.get("reference") for d in tables.values() for c in d["columns"] if c.get("reference")})
        for r in targets:
            if r not in tables and r not in NO_STUB and r in inst.objects and any(x in tables and x not in NO_STUB_VIA
                                                              for x in inst.ancestors(r)):
                stub(r, "Subclass found on the instance export (no docs page curated). Columns in this reference "
                        "point at it; it inherits every column of its parent classes.")
        for t in list(tables):
            for a in inst.ancestors(t):
                if a not in tables and a in inst.objects:
                    stub(a, "Parent class found on the instance export (no docs page curated). It sits between the "
                            "classes in this reference; its columns are inherited by every subclass.")

    add_stubs()

    def curated_chain(t):
        out, cur = [], t
        while cur and cur in tables and cur not in out:
            out.append(cur)
            cur = tables[cur].get("extends")
        return out

    # ---- table level
    for t, d in tables.items():
        if t not in inst.objects:
            d["instance_status"] = "absent"
            set_note(d, "absent", f"This class is not on a base Brazil PDI (build {build}). It is created by a "
                                  "plugin or Store app (usually the discovery pattern that populates it); its "
                                  "columns are docs-derived only.")
            log["tables_absent"].append(t)
            continue
        d.pop("instance_status", None)
        d["notes"] = [n for n in d.get("notes", []) if not n.startswith(f"{NOTE_PREFIX} absent:")]
        plug = table_plugin(t, inst)
        if plug:
            plug = d["plugin"] if (plug == PLUGIN_LABEL and d.get("plugin")) else plug
            d["plugin"] = plug
            if not d.get("preinstalled"):   # set by hand: the base export did not cover the table, but it was there
                set_note(d, "plugin", f"Not on a base instance; created by the {plug} plugin.")
            log["tables_from_plugin"].append([t, plug])
        elif BASE is not None:
            d.pop("plugin", None)
            d["notes"] = [n for n in d["notes"] if not n.startswith(f"{NOTE_PREFIX} plugin:")]
        o = inst.objects[t]
        parent = o.get("super_class_name") or None
        if (d.get("extends") or None) != parent:
            log["extends"].append([t, d.get("extends"), parent])
            d["extends"] = parent
        if o.get("label") and o["label"] != d.get("label"):
            set_note(d, "label", f"The docs call this table \"{d.get('label')}\"; the instance label is "
                                 f"\"{o['label']}\".")
            log["labels"].append([t, d.get("label"), o["label"]])
            d["label"] = o["label"]
        de = inst.docs.get((t, "", "de"))  # table label rows have empty element in some exports
        if de:
            d["label_de"] = de
        disp = inst.display_field(t)
        if disp and disp != d.get("display_field"):
            log["display_field"].append([t, d.get("display_field"), disp])
            d["display_field"] = disp
        if disp:
            d["display_field_confidence"] = "instance"

    # ---- columns
    renames = []
    for t, d in tables.items():
        if t not in inst.objects:
            continue
        chain_names = {c["name"] for x in curated_chain(t) for c in tables[x]["columns"]}
        label_index = {}
        for a in inst.chain(t):
            for e, x in inst.cols.get(a, {}).items():
                lab = (inst.label(t, e, "en") or x.get("column_label") or "").strip().lower()
                if lab:
                    label_index.setdefault(lab, e)
        keep = []
        for c in d["columns"]:
            n = c["name"]
            _, e = inst.entry(t, n)
            if not e and any(n in inst.inactive.get(a, {}) for a in inst.chain(t)):
                c["inactive"] = True
                if c.get("confidence") != "instance":
                    c["doc_confidence"] = c.get("confidence")
                    c["confidence"] = "instance"
                c.pop("instance_status", None)
                log["inactive"].append(f"{t}.{n}")
                keep.append(c)
                continue
            if not e:
                sugg = label_index.get((c.get("label") or "").strip().lower())
                if sugg and sugg not in chain_names and sugg != n:
                    renames.append([t, n, sugg])
                    c["former_name"] = n
                    c["name"] = n = sugg
                    chain_names.add(sugg)
                    _, e = inst.entry(t, n)
            if not e:
                c["instance_status"] = "absent"
                log["columns_absent"].append(f"{t}.{n}")
                keep.append(c)
                continue
            own = inst.owner(t, n)
            if own != t and own in tables and not c.get("choices") and n not in inst.cols.get(t, {}):
                if n not in {x["name"] for x in tables[own]["columns"]}:
                    apply_instance(c, own, inst, log)
                    tables[own]["columns"].append(c)
                    log["moved"].append([f"{t}.{n}", own])
                else:
                    log["dropped_duplicate"].append([f"{t}.{n}", own])
                continue
            apply_instance(c, t, inst, log)
            keep.append(c)
        d["columns"] = keep
    log["renamed"] = renames
    add_stubs()   # renamed / re-targeted references can point at further instance subclasses

    # ---- new columns (after renames and moves so nothing is added twice). New columns can reference
    #      further instance subclasses, so stubs and columns are added until nothing changes.
    def add_new_columns():
        curated_all = {t: {c["name"] for c in d["columns"]} for t, d in tables.items()}
        descendants = defaultdict(set)
        for t in tables:
            for a in curated_chain(t)[1:]:
                descendants[a].add(t)
        for t, d in tables.items():
            if t not in inst.objects:
                continue
            inherited = set().union(*[set(inst.cols.get(a, {})) for a in inst.ancestors(t)] or [set()])
            taken = set().union(*[curated_all.get(x, set()) for x in curated_chain(t)])
            if d.get("source") == "instance":   # stubs: leave columns documented on curated subclasses there
                taken |= set().union(*[curated_all[x] for x in descendants[t]] or [set()])
            added = []
            for e in sorted(inst.cols.get(t, {})):
                if e in SYSTEM or e in inherited or e in taken:
                    continue
                d["columns"].append(new_column(t, e, inst))
                added.append(e)
                if d["columns"][-1].get("plugin"):
                    log["plugin_columns_added"].append(f"{t}.{e}")
            if added:
                log["columns_added"].append([t, len(added)])
                curated_all[t] |= set(added)

    while True:
        n = len(tables)
        add_new_columns()
        add_stubs()
        if len(tables) == n:
            break

    log["types_seen"] = sorted({c.get("type") for d in tables.values() for c in d["columns"]})
    if args.dry_run:
        print(json.dumps({k: (v if len(v) < 40 else f"{len(v)} items") for k, v in log.items()}, indent=1))
        return
    for t, d in tables.items():
        (CURATED / f"{t}.json").write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (Path(args.instance_dir) / "merge_log.json").write_text(json.dumps(log, indent=1, ensure_ascii=False),
                                                           encoding="utf-8")
    for k, v in log.items():
        if k != "types_seen":
            print(f"{k}: {len(v)}")
    print(f"added columns: {sum(n for _, n in log['columns_added'])}")


if __name__ == "__main__":
    main()
