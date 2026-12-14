"""Statically verify queries/*.md against schema/*.json (no instance needed).

Each query file's YAML front matter must carry:
  base_table: <table>
  uses: [table.column, ...]            every column referenced in the file
  rest_paths: [table:dot.walk.path, ...] every dot-walked REST field/query path

Checks
  - every `table.column` in `uses` exists in schema/<table>.json (inherited columns count)
  - every rest path walks valid reference columns hop by hop (glide_list cannot be dot-walked)
  - files whose base table is a CI class (or that select from cmdb_ci*) output `ci_sys_id`
  - SQL/view sections mention every table listed in uses (rough sanity)
Platform metadata tables used for labels (sys_choice, sys_db_object, sys_documentation,
sys_db_view, sys_db_view_table) are accepted with their well-known columns.

Usage: python -I tools/check_queries.py      (exit 1 on any error)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META = {
    "sys_choice": {"name", "element", "value", "label", "language", "inactive", "sequence", "dependent_value", "sys_id"},
    "sys_db_object": {"name", "label", "super_class", "sys_id"},
    "sys_documentation": {"name", "element", "label", "language", "plural", "hint", "help", "sys_id"},
    "sys_dictionary": {"name", "element", "internal_type", "reference", "max_length", "display", "mandatory", "column_label", "sys_id"},
    "sys_db_view": {"name", "label", "sys_id"},
    "sys_db_view_table": {"view", "table", "variable_prefix", "order", "where_clause", "left_join", "sys_id"},
}


def load_schema() -> dict[str, dict]:
    out = {}
    for p in (ROOT / "schema").glob("*.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        out[d["table"]] = {c["name"]: c for c in d["columns"]}
        out[d["table"]]["__desc__"] = set(d.get("descendants", [])) | {d["table"]}
    return out


def front_matter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    fm: dict = {}
    key = None
    for line in m.group(1).splitlines():
        if re.match(r"^\s+-\s+", line) and key:
            fm.setdefault(key, [])
            if isinstance(fm[key], list):
                fm[key].append(line.split("-", 1)[1].strip().strip("'\""))
            continue
        km = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if km:
            key, val = km.group(1), km.group(2).strip()
            if val.startswith("[") and val.endswith("]"):
                fm[key] = [v.strip().strip("'\"") for v in val[1:-1].split(",") if v.strip()]
            elif val:
                fm[key] = val.strip("'\"")
            else:
                fm[key] = []
    return fm


def has_col(schema, table, col) -> bool:
    if table in META:
        return col in META[table]
    return table in schema and col in schema[table]


def walk(schema, base, path) -> str | None:
    cur = base
    hops = path.split(".")
    for i, hop in enumerate(hops):
        if cur in META:
            return None if hop in META[cur] and i == len(hops) - 1 else f"cannot dot-walk through {cur}.{hop}"
        if cur not in schema:
            return f"table {cur} not in schema (hop {i})"
        col = schema[cur].get(hop)
        if not col:
            return f"{cur}.{hop} not found"
        if i < len(hops) - 1:
            if col.get("type") != "reference":
                return f"{cur}.{hop} is {col.get('type')}, cannot dot-walk"
            cur = col["reference"]
    return None


def main() -> int:
    schema = load_schema()
    cmdb_desc = schema.get("cmdb_ci", {}).get("__desc__", set())
    errors, warnings, checked = [], [], 0
    files = sorted(p for p in (ROOT / "queries").glob("*.md") if p.name.lower() != "readme.md")
    for p in files:
        text = p.read_text(encoding="utf-8")
        fm = front_matter(text)
        name = p.name
        if not fm:
            errors.append(f"{name}: no front matter")
            continue
        uses = fm.get("uses") or []
        paths = fm.get("rest_paths") or []
        if not uses:
            errors.append(f"{name}: empty 'uses'")
        for u in uses:
            checked += 1
            if "." not in u:
                errors.append(f"{name}: bad uses entry {u!r}")
                continue
            t, c = u.split(".", 1)
            if not has_col(schema, t, c):
                errors.append(f"{name}: column {u} not in schema")
            elif t in schema and schema[t][c].get("instance_status") == "absent" and not schema[t][c].get("plugin"):
                warnings.append(f"{name}: {u} is not on a base instance (keep only with a caveat in the body)")
            elif t in schema and schema[t][c].get("inactive"):
                warnings.append(f"{name}: {u} is inactive on a base instance")
        for rp in paths:
            checked += 1
            if ":" not in rp:
                errors.append(f"{name}: bad rest_paths entry {rp!r}")
                continue
            base, path = rp.split(":", 1)
            err = walk(schema, base, path)
            if err:
                errors.append(f"{name}: rest path {rp}: {err}")
        base = fm.get("base_table")
        if base in cmdb_desc and "ci_sys_id" not in text:
            errors.append(f"{name}: CI-based query does not output ci_sys_id")
        for t in sorted({u.split('.', 1)[0] for u in uses}):
            if t not in text.split("---", 2)[-1]:
                errors.append(f"{name}: table {t} listed in uses but not referenced in body")
    print(f"{len(files)} query files, {checked} references checked, {len(errors)} errors, {len(warnings)} warnings")
    for e in errors:
        print("  -", e)
    for w in warnings:
        print("  warning:", w)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
