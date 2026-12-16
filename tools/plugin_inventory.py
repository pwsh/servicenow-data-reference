"""Inventory of what each plugin install added, from the per-install instance exports.

The exports in sources/instance-*/ are snapshots of the same instance taken after each plugin
install. Sorted by exported_at, each snapshot is compared with the one before it; whatever is new
(tables, owned columns, choice values) was added by that install. The first snapshot is the base.

Writes sources/plugins/inventory.json (metadata only: names, labels, types, packages; no
ServiceNow help text). Raw dumps (sys_dictionary.json etc.) must be present locally; they are
git-ignored, so run this where the exports were made. Standard library only.

Usage: python -I tools/plugin_inventory.py [--base sources/instance-base]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources"
CURATED = SOURCES / "tables"
OUT = SOURCES / "plugins" / "inventory.json"
# The Discovery export also pulled every sys_metadata subclass (a since-fixed export bug), so tables
# under sys_metadata are only compared when curated: they were never in the other snapshots' scope.
OUT_OF_SCOPE_ROOTS = {"sys_metadata"}
# Part of the platform before the first plugin was installed, but curated only later.
PREINSTALLED = {p.stem for p in CURATED.glob("*.json") if json.loads(p.read_text(encoding="utf-8")).get("preinstalled")}

# Export folder -> what the user installed before taking it (from the session record).
INSTALLED = {
    "instance-base": "Base Brazil Patch 2 PDI (no extra plugins)",
    "instance-discovery": "Discovery (com.snc.discovery)",
    "instance-servicemapping": "Service Mapping (com.snc.service-mapping)",
    "instance-itsm": "SOW ITSM Advanced Applications (sn_sow_itsm_adv_ct 9.4.2) and its required apps",
    "instance-vr": "Vulnerability Response Dependencies (com.snc.vul_dep)",
    "instance-grc": "GRC: GRC Profile Dependencies (com.snc.grc_profile_dep)",
    "instance-sir": "Security Incident Response Dependencies (com.snc.si_dep)",
    "instance-bia": "GRC: Business Impact Analysis (store app sn_bia)",
    "instance-vr-app": "Vulnerability Response (store app sn_vul 30.10.4)",
    "instance-sir-app": "Security Incident Response (store app sn_si 14.4.4)",
    "instance-modules": "Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration "
                        "Compliance, Customer Service, Field Service, project and financial management, AI Control Tower "
                        "and Service Graph Connectors",
    "instance-hr": "HR Service Delivery (core, Employee Relations, Lifecycle Events), Performance Analytics Premium, CSDM "
                   "Activation, AIOps Experience and Cloud Discovery Workspace",
    "instance-planning": "On-Call Scheduling, Major Incident Management, Enterprise Architecture, Change Risk Assessment, "
                         "Procurement, Certificate Inventory and Management, Firewall Audits and Reporting, Contracts Core, "
                         "DevOps Change Velocity and Technology Portfolio Management",
}
NOTES = {
    "instance-discovery": "Compared with the base export, which predates sys_package in the export and covered fewer "
                          "curated tables. Some classes listed here (for example Configuration Management (CMDB) "
                          "subclasses of tables first curated later) may be base classes that only came into scope. "
                          "Software Asset Management items first appear here too. Confirm with a --catalog export.",
    "instance-grc": "The Security Incident Response Dependencies install may already have been running while "
                    "this export was taken. The instance catalog shows com.snc.grc_profile_dep requires "
                    "com.snc.planned_task_v2, so planned_task belongs to this install.",
    "instance-vr-app": "Between the previous export and this one, 901 dictionary entries that had been inactive became "
                       "active, 890 of them from CMDB CI Class Models; most of the choice values listed on CI classes "
                       "belong to those columns. The comparison lists only entries that did not exist before, so the "
                       "activated columns are not under new_columns. The link to this install is inferred from timing.",
    "instance-modules": "Many apps were installed before this export, so it shows which package owns each table and column "
                        "but not which install brought it.",
    "instance-hr": "Several plugins and store apps were installed before this export, so it shows which package owns each "
                   "table and column but not which install brought it.",
    "instance-planning": "Eleven plugins and store apps were installed before this export, so it shows which package owns "
                         "each table and column but not which install brought it.",
}


def load(d: Path, name: str) -> list[dict]:
    p = d / f"{name}.json"
    if not p.exists():
        return []
    data = json.loads(p.read_text(encoding="utf-8"))
    return data["result"] if isinstance(data, dict) else data


def pkg(r: dict) -> str:
    return r.get("sys_package__display") or r.get("sys_package") or ""


class Snap:
    def __init__(self, d: Path):
        self.dir = d
        self.meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        self.objects = {r["name"]: r for r in load(d, "sys_db_object")}
        self.parent = {n: r.get("super_class_name") for n, r in self.objects.items()}
        self.dict = {(r["name"], r.get("element") or ""): r for r in load(d, "sys_dictionary")}
        self.labels = {(r["name"], r.get("element") or ""): r.get("label")
                       for r in load(d, "sys_documentation") if r.get("language") == "en"}
        self.choices = {(r["name"], r.get("element"), str(r.get("value"))): r
                        for r in load(d, "sys_choice") if r.get("language", "en") == "en"}

    def ancestors(self, t: str) -> list[str]:
        out, seen = [], set()
        p = self.parent.get(t)
        while p and p not in seen:
            out.append(p)
            seen.add(p)
            p = self.parent.get(p)
        return out

    def owned(self, t: str, e: str) -> bool:
        """True if t defines e itself (not a repeated row of an ancestor's column)."""
        return not any((a, e) in self.dict for a in self.ancestors(t))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", default=str(SOURCES / "instance-base"))
    args = ap.parse_args()
    base = Path(args.base)
    dirs = [d for d in SOURCES.glob("instance-*") if (d / "meta.json").exists() and (d / "sys_dictionary.json").exists()]
    dirs = sorted(dirs, key=lambda d: json.loads((d / "meta.json").read_text(encoding="utf-8"))["exported_at"])
    dirs = [base] + [d for d in dirs if d.resolve() != base.resolve()]
    # A --prefix export pulls whole table families regardless of when they were installed, so it is
    # not a snapshot step: its tables are listed per owning package instead.
    prefix_dirs = [d for d in dirs[1:] if json.loads((d / "meta.json").read_text(encoding="utf-8")).get("prefixes")]
    dirs = [d for d in dirs if d not in prefix_dirs]
    curated = {p.stem for p in CURATED.glob("*.json")}
    # Tables a prefix export already listed existed by then, even if no snapshot covered them.
    seen_at = [(json.loads((d / "meta.json").read_text(encoding="utf-8"))["exported_at"],
                {r["name"] for r in load(d, "sys_db_object")}, d.name) for d in prefix_dirs]
    steps = []
    prev = Snap(dirs[0])
    for d in dirs[1:]:
        cur = Snap(d)

        def in_scope(t: str) -> bool:
            if t in PREINSTALLED and t not in prev.objects:
                return False
            return t in curated or not (OUT_OF_SCOPE_ROOTS & set(cur.ancestors(t)))

        # A table missing from the previous snapshot is only NEW if the previous export already listed
        # subclasses of its parent (or the parent is itself new). Otherwise it merely came into the
        # export's scope (the curated set grew between exports) and says nothing about the install.
        expanded = {p for p in prev.parent.values() if p}
        # ... except the prefix export of the same step (folder <snapshot>-apps).
        known = set().union(*[names for at, names, folder in seen_at
                              if at < cur.meta["exported_at"] and not folder.startswith(d.name)])
        cand = {n for n in cur.objects if n not in prev.objects and n not in known and in_scope(n)}
        new_names: set[str] = set()
        changed = True
        while changed:
            changed = False
            for n in cand - new_names:
                p = cur.parent.get(n)
                if p in expanded or p in new_names or (p is None and n in curated):
                    new_names.add(n)
                    changed = True
        new_tables = [{
            "name": n, "label": r.get("label"), "extends": r.get("super_class_name"), "package": pkg(r),
            "curated": n in curated,
        } for n, r in sorted(cur.objects.items()) if n in new_names]
        cur_new = {x["name"] for x in new_tables}
        new_cols = []
        for (t, e), r in sorted(cur.dict.items()):
            if not e or (t, e) in prev.dict or e == "sys_id" or not cur.owned(t, e) or not in_scope(t):
                continue
            if t not in prev.objects and t not in {x["name"] for x in new_tables}:
                continue
            new_cols.append({
                "table": t, "column": e, "label": cur.labels.get((t, e)) or r.get("column_label"),
                "type": r.get("internal_type"), "reference": r.get("reference") or None,
                "max_length": int(r["max_length"]) if str(r.get("max_length") or "").isdigit() else None,
                "active": str(r.get("active")) == "true", "package": pkg(r),
                "table_curated": t in curated, "table_is_new": t not in prev.objects,
            })
        new_choices = [{
            "table": t, "column": e, "value": v, "label": r.get("label"),
            "inactive": str(r.get("inactive")) == "true", "table_curated": t in curated,
        } for (t, e, v), r in sorted(cur.choices.items())
            if (t, e, v) not in prev.choices and in_scope(t) and (t in prev.objects or t in cur_new)]
        steps.append({
            "export": d.name, "exported_at": cur.meta.get("exported_at"),
            "installed": INSTALLED.get(d.name, "unknown"), "note": NOTES.get(d.name),
            "compared_with": prev.dir.name,
            "counts": {"tables": len(new_tables), "columns": len(new_cols), "choices": len(new_choices)},
            "new_tables": new_tables, "new_columns": new_cols, "new_choices": new_choices,
        })
        prev = cur
    app_tables = []
    for d in prefix_dirs:
        cur = Snap(d)
        prefixes = tuple(cur.meta["prefixes"])
        by_pkg: dict[str, list] = {}
        for n, r in sorted(cur.objects.items()):
            if not n.startswith(prefixes):
                continue
            cols = [(e, c) for (t, e), c in cur.dict.items() if t == n and e and e != "sys_id" and cur.owned(t, e)]
            by_pkg.setdefault(pkg(r) or "unknown", []).append({
                "name": n, "label": r.get("label"), "extends": r.get("super_class_name"),
                "own_columns": len(cols),
                "references": sorted({f"{e}->{c['reference']}" for e, c in cols if c.get("reference")}),
            })
        app_tables.append({"export": d.name, "exported_at": cur.meta.get("exported_at"), "prefixes": list(prefixes),
                           "packages": {k: v for k, v in sorted(by_pkg.items())}})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "about": "What each plugin install added, from consecutive snapshots of one Brazil Patch 2 PDI. "
                 "Only tables in each export's scope (curated tables, ancestors, subclasses, reference targets "
                 "and --prefix families) are visible; a plugin's other tables need a --prefix or --catalog export.",
        "steps": steps,
        "app_tables": app_tables,
    }, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    for s in steps:
        print(f"{s['export']:28} {s['counts']}")
    for a in app_tables:
        print(f"{a['export']:28} prefix export: " + ", ".join(f"{k} {len(v)}" for k, v in a["packages"].items()))
    print(f"-> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
