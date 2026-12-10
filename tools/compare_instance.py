"""Compare the curated reference (sources/tables/*.json) with an instance export.

Reads the output of tools/export_instance.py (sources/instance/*.json) and writes
  sources/instance/compare_report.md   human/LLM-readable findings
  sources/instance/compare.json        machine-readable findings (input for a later merge step)

Read-only with respect to the curated files: nothing in sources/tables/ is changed.

Per curated table it checks
  - the table exists, its parent (extends) and label
  - each curated column: found on the table or an ancestor? wrong name (with label-based suggestion)?
    type / reference-target mismatch? defined on a different table than curated?
  - the display field
  - curated choice values vs sys_choice
  - instance columns defined on the table that are not curated yet

Usage: python -I tools/compare_instance.py [--language en] [--max-uncurated 40]
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURATED = ROOT / "sources" / "tables"
INST = ROOT / "sources" / "instance"
GUID = re.compile(r"^[0-9a-f]{32}$")
SYSTEM = {"sys_id", "sys_class_name", "sys_created_on", "sys_created_by", "sys_updated_on", "sys_updated_by",
          "sys_mod_count", "sys_tags", "sys_domain", "sys_domain_path", "sys_class_path"}
# curated type names that the dictionary reports differently but mean the same thing
TYPE_EQUIV = {("string", "choice"), ("integer", "choice"), ("ip_addr", "string"), ("decimal", "float"),
              ("journal_input", "journal"), ("currency", "currency2"), ("glide_date_time", "due_date"),
              ("phone_number_e164", "ph_number"), ("translated_field", "string"), ("table_name", "string")}


def load(name, inst_dir=None):
    p = (inst_dir or INST) / name
    if not p.exists():
        raise SystemExit(f"missing {p}; run tools/export_instance.py first")
    return json.loads(p.read_text(encoding="utf-8"))


def ref_name(val, disp, by_id):
    """sys_dictionary.reference / internal_type may come back as a name or a sys_id."""
    if not val:
        return None
    if GUID.match(val):
        return by_id.get(val) or disp
    return val


def types_match(curated: str, inst: str) -> bool:
    if not curated or curated == "unknown" or curated == inst:
        return True
    return (curated, inst) in TYPE_EQUIV or (inst, curated) in TYPE_EQUIV


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--language", default="en")
    ap.add_argument("--max-uncurated", type=int, default=40)
    ap.add_argument("--instance-dir", default=str(INST), help="export folder (default sources/instance)")
    args = ap.parse_args()
    inst_dir = Path(args.instance_dir)

    objects = {o["name"]: o for o in load("sys_db_object.json", inst_dir)}
    by_id = {o["sys_id"]: o["name"] for o in objects.values()}
    dic = load("sys_dictionary.json", inst_dir)
    choices = load("sys_choice.json", inst_dir)
    meta = load("meta.json", inst_dir)

    cols: dict[str, dict[str, dict]] = defaultdict(dict)      # table -> element -> active entry
    inactive: dict[str, dict[str, dict]] = defaultdict(dict)  # table -> element -> inactive entry
    for d in dic:
        if not d.get("element"):
            continue
        d["_type"] = ref_name(d.get("internal_type"), d.get("internal_type__display"), {})
        d["_ref"] = ref_name(d.get("reference"), d.get("reference__display"), by_id)
        if str(d.get("active", "true")).lower() == "false":
            inactive[d["name"]][d["element"]] = d
        else:
            cols[d["name"]][d["element"]] = d
    ch = defaultdict(set)
    for c in choices:
        if c.get("language", "en") == args.language and str(c.get("inactive", "false")).lower() != "true":
            ch[(c["name"], c["element"])].add(str(c.get("value")))

    def ancestors(t):
        out, cur = [], t
        while cur and cur in objects and cur not in out:
            out.append(cur)
            cur = objects[cur].get("super_class_name")
        return out

    def lookup(t, element):
        for a in ancestors(t):
            if element in cols.get(a, {}):
                return a, cols[a][element]
        return None, None

    def display_field(t):
        for a in ancestors(t):
            for e, d in cols.get(a, {}).items():
                if str(d.get("display", "false")).lower() == "true":
                    return e
        return None

    findings = {}
    totals = defaultdict(int)
    for p in sorted(CURATED.glob("*.json")):
        cur = json.loads(p.read_text(encoding="utf-8"))
        t = cur["table"]
        f = {"table": t, "issues": [], "columns": {}, "uncurated": []}
        findings[t] = f
        if t not in objects:
            f["issues"].append("table not found on instance")
            totals["tables_missing"] += 1
            continue
        inst_parent = objects[t].get("super_class_name")
        if (cur.get("extends") or None) != (inst_parent or None):
            f["issues"].append(f"extends: curated {cur.get('extends')!r}, instance {inst_parent!r}")
            totals["extends_wrong"] += 1
        if cur.get("label") and objects[t].get("label") and cur["label"] != objects[t]["label"]:
            f["issues"].append(f"label: curated {cur['label']!r}, instance {objects[t]['label']!r}")
        disp = display_field(t)
        if disp and cur.get("display_field") and disp != cur["display_field"]:
            f["issues"].append(f"display_field: curated {cur['display_field']!r}, instance {disp!r}")
            totals["display_wrong"] += 1

        label_index = {}
        for a in ancestors(t):
            for e, d in cols.get(a, {}).items():
                lab = (d.get("column_label") or "").strip().lower()
                if lab:
                    label_index.setdefault(lab, (a, e))

        for c in cur.get("columns", []):
            n = c["name"]
            conf = c.get("confidence")
            defined_on, d = lookup(t, n)
            r = {"curated_confidence": conf}
            inactive_on = next((a for a in ancestors(t) if n in inactive.get(a, {})), None)
            if not d and inactive_on:
                r["status"] = "inactive"
                r["defined_on"] = inactive_on
                totals[f"inactive:{conf}"] += 1
            elif not d:
                sugg = label_index.get((c.get("label") or "").strip().lower())
                r["status"] = "not_found"
                if sugg:
                    r["suggest"] = f"{sugg[0]}.{sugg[1]}"
                totals[f"not_found:{conf}"] += 1
            else:
                r["status"] = "confirmed"
                r["defined_on"] = defined_on
                r["instance_type"] = d["_type"]
                r["instance_reference"] = d["_ref"]
                r["instance_label"] = d.get("column_label")
                r["max_length"] = d.get("max_length")
                if defined_on != t:
                    r["note"] = f"defined on {defined_on}, curated on {t}"
                if not types_match(c.get("type"), d["_type"] or ""):
                    r["status"] = "type_mismatch"
                    r["curated_type"] = c.get("type")
                if (c.get("reference") or None) and d["_ref"] and c["reference"] != d["_ref"]:
                    r["status"] = "reference_mismatch"
                    r["curated_reference"] = c.get("reference")
                if c.get("choices"):
                    inst_vals = set()
                    for a in ancestors(t):
                        inst_vals |= ch.get((a, n), set())
                    cur_vals = {str(x.get("value")) for x in c["choices"]}
                    if inst_vals and not cur_vals <= inst_vals:
                        r["choice_values_not_on_instance"] = sorted(cur_vals - inst_vals)
                        r["instance_choice_values"] = sorted(inst_vals)
                totals[f"{r['status']}:{conf}"] += 1
            f["columns"][n] = r

        curated_names = {c["name"] for c in cur.get("columns", [])}
        # Brazil repeats inherited columns as separate dictionary rows on many CMDB child classes: skip those
        inherited = set().union(*[set(cols.get(a, {})) for a in ancestors(t)[1:]] or [set()])
        f["uncurated"] = sorted(e for e in cols.get(t, {})
                                if e not in curated_names and e not in SYSTEM and e not in inherited)
        totals["uncurated_columns"] += len(f["uncurated"])

    (inst_dir / "compare.json").write_text(json.dumps({"meta": meta, "totals": totals, "tables": findings},
                                                  indent=1, ensure_ascii=False), encoding="utf-8")

    # ---- markdown report
    L = ["# Instance comparison report", "",
         f"Export: {meta.get('exported_at')}  build: {meta.get('build')}", "",
         "## Totals", "", "| Finding | Count |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(totals.items())]
    L += ["", "Reading the keys: `<status>:<curated confidence>`. E.g. `confirmed:inferred` = an inferred "
          "column that the instance confirms; `not_found:documented` = a docs-derived name that does not exist.", ""]
    for t, f in findings.items():
        bad = {n: r for n, r in f["columns"].items() if r["status"] != "confirmed" or r.get("note")
               or r.get("choice_values_not_on_instance")}
        if not (f["issues"] or bad or f["uncurated"]):
            continue
        L += [f"## `{t}`", ""]
        L += [f"- {i}" for i in f["issues"]]
        for n, r in bad.items():
            extra = []
            if r.get("suggest"):
                extra.append(f"suggest `{r['suggest']}`")
            if r.get("curated_type"):
                extra.append(f"type {r['curated_type']} → {r.get('instance_type')}")
            if r.get("curated_reference"):
                extra.append(f"reference {r['curated_reference']} → {r.get('instance_reference')}")
            if r.get("note"):
                extra.append(r["note"])
            if r.get("choice_values_not_on_instance"):
                extra.append(f"choice values not on instance {r['choice_values_not_on_instance']} "
                             f"(instance has {r['instance_choice_values'][:15]})")
            L.append(f"- `{n}` ({r['curated_confidence']}): **{r['status']}** {'; '.join(extra)}")
        if f["uncurated"]:
            shown = f["uncurated"][:args.max_uncurated]
            more = len(f["uncurated"]) - len(shown)
            L.append(f"- uncurated instance columns ({len(f['uncurated'])}): "
                     + ", ".join(f"`{x}`" for x in shown) + (f" … +{more}" if more > 0 else ""))
        L.append("")
    (inst_dir / "compare_report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {inst_dir / 'compare_report.md'} and compare.json")
    for k, v in sorted(totals.items()):
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
