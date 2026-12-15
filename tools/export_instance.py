"""Read-only export of dictionary metadata from a ServiceNow instance.

Exports, for every table curated in sources/tables/ (plus all their ancestors and,
optionally, their subclasses), the platform metadata that makes the reference
authoritative:

  sys_db_object      table name, label, parent (super_class)
  sys_dictionary     every column: type, reference target, length, display flag, mandatory...
  sys_documentation  column labels / hints per language
  sys_choice         choice values and labels per language
  cmdb_rel_type      relationship type names (parent::child descriptors)
  counts.json        optional row counts per table (--counts)

Only GET requests against the REST Table / Aggregate APIs. No records are changed.
No business data is exported (only metadata, plus counts if asked).

Credentials come from environment variables, never from arguments or files:
  SN_INSTANCE   e.g. dev12345  (or a full https://dev12345.service-now.com URL)
  SN_USER       user with read access to sys_dictionary etc. (PDI admin works)
  SN_PASSWORD   that user's password
  (or SN_TOKEN  an OAuth bearer token instead of user/password)

Usage:
  python -I tools/export_instance.py --dry-run          # show what would be requested
  python -I tools/export_instance.py                    # export to sources/instance/
  python -I tools/export_instance.py --languages en,de --subclasses --counts
  python -I tools/export_instance.py --extra-tables sys_history_set,sys_history_line,sc_item_option
  python -I tools/export_instance.py --prefix sn_si_,sn_vul_ --out sources/instance-sir   # whole plugin table families
  python -I tools/export_instance.py --catalog --out sources/instance-sir   # instance-wide inventory only

--catalog writes an inventory of the WHOLE instance, not just curated tables: every table
(catalog_tables.json), package (catalog_packages.json), plugin (catalog_plugins.json, from v_plugin)
and store app (catalog_store_apps.json). Diff two catalogs to see everything a plugin install added.

Output goes to sources/instance/ (the instance URL and user are NOT written to disk).
Then run tools/compare_instance.py to see how the curated reference differs.
Standard library only.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURATED = ROOT / "sources" / "tables"
OUT = ROOT / "sources" / "instance"
PAGE = 1000          # records per request
CHUNK = 40           # table names per IN-query (keeps URLs short)
DELAY_S = 0.2

NO_SUBCLASS_EXPANSION = {"sys_metadata", "cmdb"}
DICT_FIELDS = ["name", "element", "column_label", "internal_type", "reference", "max_length", "display",
               "mandatory", "active", "read_only", "choice", "default_value", "attributes", "virtual",
               "dependent", "sys_package", "sys_scope", "sys_id"]
DOC_FIELDS = ["name", "element", "language", "label", "plural", "hint", "sys_id"]
CHOICE_FIELDS = ["name", "element", "language", "value", "label", "sequence", "inactive", "dependent_value", "sys_id"]
OBJ_FIELDS = ["name", "label", "super_class", "is_extendable", "number_ref", "sys_package", "sys_scope", "sys_id"]
REL_FIELDS = ["name", "parent_descriptor", "child_descriptor", "sys_id"]
# --catalog: fields that do not exist on a release are simply left out by the Table API
PKG_FIELDS = ["name", "source", "version", "active", "license_category", "license_model", "sys_class_name", "sys_id"]
PLUGIN_FIELDS = ["id", "name", "description", "active", "version", "provider", "requires", "dependencies",
                 "scope", "state", "sys_id"]
APP_FIELDS = ["name", "scope", "version", "short_description", "active", "dependencies", "vendor", "sys_id"]
SCOPE_FIELDS = ["name", "scope", "version", "short_description", "active", "sys_class_name", "vendor", "sys_id"]
PKG_DEP_FIELDS = ["sys_package", "dependency", "min_version", "sys_id"]
MAX_ROWS = 200000    # safety stop for remote/scripted tables that ignore sysparm_offset
# Always useful even if not curated: the metadata tables themselves and common link/history tables.
DEFAULT_EXTRA = ["sys_db_object", "sys_dictionary", "sys_documentation", "sys_choice", "cmdb_rel_type",
                 "sys_history_set", "sys_history_line", "sc_item_option", "sc_item_option_mtom", "item_option_new",
                 "kb_template_known_error_article", "sys_attachment", "sys_journal_field", "sys_audit"]


# ---------------------------------------------------------------- http
class Client:
    def __init__(self, base: str, auth_header: str, dry_run: bool = False):
        self.base = base.rstrip("/")
        self.auth = auth_header
        self.dry = dry_run
        self.requests = 0

    def get(self, path: str, params: dict) -> dict:
        url = f"{self.base}{path}?{urllib.parse.urlencode(params, safe=',^=@')}"
        self.requests += 1
        if self.dry:
            print("  GET", url.replace(self.base, "<instance>"))
            return {"result": []}
        req = urllib.request.Request(url, headers={"Authorization": self.auth, "Accept": "application/json"})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    data = json.loads(r.read().decode("utf-8"))
                    total = r.headers.get("X-Total-Count")
                    if total is not None:
                        data["_total"] = int(total)
                    return data
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    raise PermissionError(f"HTTP {e.code} on {path}: check SN_USER/SN_PASSWORD and that "
                                          f"the user can read this table.") from None
                if e.code == 429 or e.code >= 500:
                    time.sleep(2 ** attempt)
                    continue
                body = e.read().decode("utf-8", "replace")[:300]
                raise RuntimeError(f"HTTP {e.code} on {path}: {body}") from None
            except urllib.error.URLError as e:
                if attempt == 3:
                    raise
                time.sleep(2 ** attempt)
        raise RuntimeError(f"giving up on {path}")

    def table(self, table: str, query: str, fields: list[str]) -> list[dict]:
        """All rows. display_value=all so references come back as {value, display_value}.

        Paging is made reliable by (1) a stable sort (ORDERBYsys_id) so offsets don't skip or repeat
        rows, (2) continuing until an EMPTY page (a short page is not proof of the end: the instance
        applies ACLs after the limit), and (3) checking the X-Total-Count header at the end.
        """
        if "ORDERBY" not in query:
            query = f"{query}^ORDERBYsys_id" if query else "ORDERBYsys_id"
        rows, offset, total = [], 0, None
        while True:
            data = self.get(f"/api/now/table/{table}", {
                "sysparm_query": query, "sysparm_fields": ",".join(fields),
                "sysparm_display_value": "all", "sysparm_exclude_reference_link": "true",
                "sysparm_limit": PAGE, "sysparm_offset": offset,
            })
            batch = data.get("result", [])
            total = data.get("_total", total)
            if not batch or self.dry:
                break
            if rows and len(rows) >= len(batch) and batch == rows[-len(batch):]:
                break        # remote/scripted table ignored the offset and repeated the page
            rows.extend(batch)
            if len(rows) >= MAX_ROWS:
                print(f"  WARNING {table}: stopped at {MAX_ROWS} rows", file=sys.stderr)
                break
            offset += PAGE
            time.sleep(DELAY_S)
        seen, unique = set(), []
        for r in rows:
            sid = (r.get("sys_id") or {}).get("value") if isinstance(r.get("sys_id"), dict) else r.get("sys_id")
            if sid and sid in seen:
                continue
            seen.add(sid)
            unique.append(r)
        if total is not None and len(unique) < total:
            print(f"  WARNING {table}: got {len(unique)} of {total} rows (X-Total-Count); "
                  f"the user may lack read access to some rows", file=sys.stderr)
        return unique

    def count(self, table: str) -> int | None:
        if self.dry:
            self.get(f"/api/now/stats/{table}", {"sysparm_count": "true"})
            return None
        try:
            d = self.get(f"/api/now/stats/{table}", {"sysparm_count": "true"})
            return int(d["result"]["stats"]["count"])
        except (PermissionError, Exception) as e:  # noqa: BLE001 - counts are best effort
            print(f"  count skipped for {table}: {e}", file=sys.stderr)
            return None


def make_client(dry_run: bool) -> Client:
    inst = os.environ.get("SN_INSTANCE", "")
    if not inst:
        if dry_run:
            inst = "https://example.service-now.com"
        else:
            sys.exit("Set SN_INSTANCE (e.g. dev12345) and SN_USER/SN_PASSWORD or SN_TOKEN.")
    base = inst if inst.startswith("http") else f"https://{inst}.service-now.com"
    if not base.startswith("https://"):
        sys.exit("SN_INSTANCE must use https.")
    token = os.environ.get("SN_TOKEN")
    if token:
        auth = f"Bearer {token}"
    else:
        user, pw = os.environ.get("SN_USER", ""), os.environ.get("SN_PASSWORD", "")
        if not (user and pw) and not dry_run:
            sys.exit("Set SN_USER and SN_PASSWORD (or SN_TOKEN).")
        auth = "Basic " + base64.b64encode(f"{user}:{pw}".encode()).decode()
    return Client(base, auth, dry_run)


# ---------------------------------------------------------------- helpers
def flat(row: dict) -> dict:
    """{'f': {'value': v, 'display_value': d}} -> {'f': v, 'f__display': d (only if different)}."""
    out = {}
    for k, v in row.items():
        if isinstance(v, dict) and "value" in v:
            out[k] = v.get("value")
            dv = v.get("display_value")
            if dv not in (None, "", v.get("value")):
                out[f"{k}__display"] = dv
        else:
            out[k] = v
    return out


def chunks(items: list[str], n: int):
    for i in range(0, len(items), n):
        yield items[i:i + n]


def in_query(field: str, names: list[str], extra: str = "") -> str:
    q = f"{field}IN{','.join(names)}"
    return f"{q}^{extra}" if extra else q


def curated_tables() -> list[str]:
    return sorted(p.stem for p in CURATED.glob("*.json"))


# ---------------------------------------------------------------- export
def find_references(args) -> None:
    """Every column on the whole instance that references the given tables (no table scope)."""
    c = make_client(args.dry_run)
    targets = [t.strip() for t in args.references_to.split(",") if t.strip()]
    rows = c.table("sys_dictionary", in_query("reference", targets), DICT_FIELDS)
    if args.dry_run:
        return
    rows = sorted((flat(r) for r in rows), key=lambda r: (r.get("reference") or "", r.get("name") or "",
                                                         r.get("element") or ""))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "references_to.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False, sort_keys=True),
                                            encoding="utf-8")
    print(f"{len(rows)} columns reference {targets} -> {out / 'references_to.json'}")
    for r in rows:
        if not str(r.get("name", "")).startswith(("var__", "sys_hub", "atf_")):
            print(f"  {r.get('name')}.{r.get('element')} -> {r.get('reference')}  active={r.get('active')}  "
                  f"{r.get('sys_package__display') or ''}")


def catalog(args) -> None:
    """Instance-wide inventory: all tables, packages, plugins and store apps (metadata only)."""
    c = make_client(args.dry_run)
    # Each output file has fallback sources: a PDI admin often gets HTTP 403 on sys_package and
    # sys_store_app over REST, while sys_scope (their parent) stays readable.
    parts = {
        "catalog_tables.json": [("sys_db_object", "", OBJ_FIELDS)],
        "catalog_packages.json": [("sys_package", "", PKG_FIELDS)],
        "catalog_plugins.json": [("v_plugin", "", PLUGIN_FIELDS)],
        "catalog_store_apps.json": [("sys_store_app", "", APP_FIELDS), ("sys_scope", "", SCOPE_FIELDS)],
        "catalog_package_dependencies.json": [("sys_package_dependency_m2m", "", PKG_DEP_FIELDS)],
    }
    out = Path(args.out)
    for fname, sources in parts.items():
        rows, table = None, None
        for table, query, fields in sources:
            try:
                rows = [flat(r) for r in c.table(table, query, fields)]
                break
            except (PermissionError, RuntimeError) as e:
                print(f"  skipped {table}: {str(e).split(':')[0]}", file=sys.stderr)
        if rows is None:
            continue
        if args.dry_run:
            continue
        if table == "sys_db_object":     # add the parent's table name (super_class display is the label)
            by_id = {r["sys_id"]: r["name"] for r in rows}
            for r in rows:
                r["super_class_name"] = by_id.get(r.get("super_class") or "")
        out.mkdir(parents=True, exist_ok=True)
        key = lambda r: (str(r.get("name") or r.get("id") or ""), str(r.get("sys_id") or ""))
        (out / fname).write_text(json.dumps(sorted(rows, key=key), indent=1, ensure_ascii=False, sort_keys=True),
                                 encoding="utf-8")
        for r in rows:
            r["_source_table"] = table
        print(f"  {table}: {len(rows)} rows -> {out / fname}")
    if args.dry_run:
        print(f"dry run: {c.requests} requests shown, nothing written")


def export(args) -> None:
    c = make_client(args.dry_run)
    wanted = set(curated_tables()) | set(DEFAULT_EXTRA)
    if args.extra_tables:
        wanted |= {t.strip() for t in args.extra_tables.split(",") if t.strip()}
    for pre in [p.strip() for p in args.prefix.split(",") if p.strip()]:
        found = [flat(r)["name"] for r in c.table("sys_db_object", f"nameSTARTSWITH{pre}", ["name", "sys_id"])]
        print(f"  prefix {pre}: {len(found)} tables")
        wanted |= set(found)
    langs = [l.strip() for l in args.languages.split(",") if l.strip()]
    print(f"{len(wanted)} starting tables; languages {langs}")

    # 1. sys_db_object for wanted tables, then walk super_class up to the roots.
    objects: dict[str, dict] = {}
    for part in chunks(sorted(wanted), CHUNK):
        for r in c.table("sys_db_object", in_query("name", part), OBJ_FIELDS):
            r = flat(r)
            objects[r["name"]] = r
    # super_class is a reference to sys_db_object whose display value is the table LABEL,
    # so walk parents by sys_id until every ancestor is loaded.
    by_id = {o["sys_id"]: o["name"] for o in objects.values()}
    missing_ids = {o["super_class"] for o in objects.values() if o.get("super_class") and o["super_class"] not in by_id}
    while missing_ids and not args.dry_run:
        for part in chunks(sorted(missing_ids), CHUNK):
            for r in c.table("sys_db_object", in_query("sys_id", part), OBJ_FIELDS):
                r = flat(r)
                objects[r["name"]] = r
                by_id[r["sys_id"]] = r["name"]
        missing_ids = {o["super_class"] for o in objects.values() if o.get("super_class") and o["super_class"] not in by_id}
    for o in objects.values():
        o["super_class_name"] = by_id.get(o.get("super_class") or "", None)

    # 2. optional: direct subclasses of wanted tables (discover classes we have not curated)
    if args.subclasses and not args.dry_run:
        # sys_metadata and cmdb are huge generic parents: expanding them pulls thousands of unrelated tables
        ids = [objects[t]["sys_id"] for t in wanted if t in objects and t not in NO_SUBCLASS_EXPANSION]
        for part in chunks(ids, CHUNK):
            for r in c.table("sys_db_object", in_query("super_class", part), OBJ_FIELDS):
                r = flat(r)
                r["super_class_name"] = by_id.get(r.get("super_class") or "")
                objects.setdefault(r["name"], r)

    tables = sorted(objects) if not args.dry_run else sorted(wanted)
    print(f"{len(tables)} tables incl. ancestors{' and subclasses' if args.subclasses else ''}")

    # 3. dictionary, labels, choices
    dictionary, docs, choices = [], [], []
    for part in chunks(tables, CHUNK):
        dictionary += [flat(r) for r in c.table("sys_dictionary", in_query("name", part), DICT_FIELDS)]
        docs += [flat(r) for r in c.table("sys_documentation", in_query("name", part, in_query("language", langs)), DOC_FIELDS)]
        choices += [flat(r) for r in c.table("sys_choice", in_query("name", part, in_query("language", langs)), CHOICE_FIELDS)]
        time.sleep(DELAY_S)
    rel_types = [flat(r) for r in c.table("cmdb_rel_type", "ORDERBYname", REL_FIELDS)]

    if args.dry_run:
        print(f"dry run: {c.requests} requests shown, nothing written")
        return

    # build tag (best effort; needs read on sys_properties)
    build = None
    try:
        props = c.table("sys_properties", "nameINglide.buildtag,glide.buildname,glide.war", ["name", "value"])
        build = {flat(p)["name"]: flat(p)["value"] for p in props}
    except Exception:  # noqa: BLE001
        pass

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    def dump(name, data):
        (out / name).write_text(json.dumps(data, indent=1, ensure_ascii=False, sort_keys=True), encoding="utf-8")

    key = lambda r: (r.get("name") or "", r.get("element") or "", r.get("language") or "", str(r.get("value") or ""))
    dump("sys_db_object.json", sorted(objects.values(), key=lambda r: r["name"]))
    dump("sys_dictionary.json", sorted(dictionary, key=key))
    dump("sys_documentation.json", sorted(docs, key=key))
    dump("sys_choice.json", sorted(choices, key=key))
    dump("cmdb_rel_type.json", sorted(rel_types, key=lambda r: r.get("name") or ""))
    dump("meta.json", {
        "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "build": build, "languages": langs, "tables": len(tables),
        "dictionary_entries": len(dictionary), "labels": len(docs), "choices": len(choices),
        "relationship_types": len(rel_types), "subclasses": bool(args.subclasses),
        "prefixes": [p.strip() for p in args.prefix.split(",") if p.strip()],
        "note": "Instance URL and user intentionally not recorded.",
    })
    print(f"wrote sources/instance/: {len(tables)} tables, {len(dictionary)} dictionary entries, "
          f"{len(docs)} labels, {len(choices)} choices, {len(rel_types)} relationship types "
          f"({c.requests} requests)")

    # Row counts last and best effort: some add-on tables deny stats even to admin.
    if args.counts:
        counts = {t: c.count(t) for t in tables}
        dump("counts.json", counts)
        skipped = sum(1 for v in counts.values() if v is None)
        print(f"wrote counts.json ({len(counts) - skipped} counted, {skipped} skipped)")


def run(args) -> None:
    try:
        if args.references_to:
            find_references(args)
        elif args.catalog:
            catalog(args)
        else:
            export(args)
    except PermissionError as e:
        sys.exit(str(e))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--languages", default="en", help="comma-separated language codes for labels/choices (default en)")
    ap.add_argument("--subclasses", action="store_true", help="also export direct subclasses of curated tables")
    ap.add_argument("--counts", action="store_true", help="also record row counts per table (Aggregate API)")
    ap.add_argument("--extra-tables", default="", help="comma-separated extra tables to include")
    ap.add_argument("--dry-run", action="store_true", help="print the requests, call nothing, write nothing")
    ap.add_argument("--references-to", default="", help="only list every column on the instance that "
                    "references these comma-separated tables (e.g. problem,change_request); skips the export")
    ap.add_argument("--prefix", default="", help="comma-separated table-name prefixes; every table starting "
                    "with one is added to the export (e.g. sn_si_,sn_vul_,sn_grc_)")
    ap.add_argument("--catalog", action="store_true", help="only write the instance-wide inventory of tables, "
                    "packages, plugins and store apps; skips the export")
    ap.add_argument("--out", default=str(OUT), help="output folder (default sources/instance); use a separate "
                    "folder per plugin set, e.g. sources/instance-discovery")
    run(ap.parse_args())


if __name__ == "__main__":
    main()
