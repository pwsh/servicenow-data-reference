"""Generate queries/mssql/*.md: Microsoft SQL Server (T-SQL) versions of the warehouse SQL in queries/*.md.

The ANSI blocks in queries/*.md are the single source. This script rewrites what differs in T-SQL and joins
fragments ("add after the CTEs above") into complete statements. Never edit queries/mssql/ by hand.

It then lints each statement: no leftover ANSI-only syntax, balanced parentheses, reserved words bracketed,
every alias defined, and every alias.column that points at a table of this reference present in schema/.
This is static. It does not replace running the statements on SQL Server.

Usage: python -I tools/build_mssql.py [--check]     (--check: write nothing, exit 1 if files are out of date)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QDIR = ROOT / "queries"
OUT = QDIR / "mssql"

# Statements per query file: (title, recipe). A recipe is a block number (complete statement) or
# ("ctes", n, m): the CTEs of block n followed by block m
# ("wrap", n, cte, m): block n turned into CTE <cte>, followed by block m
# ("swap", n, m): block n with its CTE of the same name replaced by block m
PLAN = {
    "01": [("CIs with owner, groups, cost center and labels", 1), ("Servers only, with server columns", ("wrap", 1, "ci_ownership", 2))],
    "02": [("Cost centers with CI and asset counts", 1), ("CI counts including child cost centers", 2),
           ("CIs with effective cost center", 3)],
    "03": [("Groups with manager, parent, cost center and type", 1), ("Group members", 2), ("CIs per support group with members", 3)],
    "04": [("CIs of one person, by role", 1), ("Assets of one person, with the linked CI", 2)],
    "05": [("Relationships of servers, both directions", 1), ("Network adapters and IP addresses", 2)],
    "06": [("Business application to server", 1)],
    "07": [("Load balancer to backend server", 1)],
    "08": [("Offerings with parent service", 1), ("Offerings with service instances", 2)],
    "09": [("Everything that depends on a server, up to 4 levels", 1)],
    "10": [("Open incidents, changes and requested items with every linked CI", 1), ("Incidents only", 2)],
    "11": [("Tasks per CI", 1), ("Counts per CI and task type", ("ctes", 1, 2)), ("Tasks on related CIs, one hop", ("ctes", 1, 3))],
    "12": [("Work notes and comments of one task", 1), ("Worklogs of every task on one CI", 2),
           ("Full timeline: journal, field changes, attachments", 3)],
    "13": [("Every hit with a snippet", 1), ("One row per task, scored", ("ctes", 1, 2))],
    "14": [("Approvals per task", ("ctes", 1, 2)), ("SLAs per task", ("ctes", 1, 3)), ("Counts per task", ("ctes", 1, 4)),
           ("CIs with the most breached SLAs", 5)],
    "15": [("Request, item, catalog tasks", 1), ("Pending approvals of one item", 2)],
    "16": [("Problem with every related record", 1), ("One row per problem, with counts", 2)],
    "17": [("Problems per CI", 1), ("Counts per CI", ("ctes", 1, 2))],
    "18": [("Incident to problem to fixing change", 1), ("CIs of the fixing changes", ("ctes", 1, 2)),
           ("Changes that caused incidents", 3), ("Fallback without caused_by: changes linked by task.parent (unverified)", ("swap", 3, 4))],
    "19": [("Open vulnerable items", 1), ("Summary per support group and severity", 2)],
    "20": [("Security incidents with every related record", 1), ("One row per security incident, with counts", 2)],
    "21": [("Impact analyses with dependencies", 1)],
    "22": [("Controls per CI with their open issues", 1), ("All open issues per CI", 2)],
    "23": [("Risks with every control", 1), ("One row per risk, with control counts", 2)],
    "24": [("Open failed tests on servers", 1), ("Summary per server", 2)],
    "25": [("Items that point at the group", 1), ("Items of the group's members", ("ctes", 1, 2)), ("Counts per group, relation and status", ("ctes", 1, 3))],
    "26": [("Every item with person, relation and group", 1), ("Counts per person", ("ctes", 1, 2)), ("Counts per direct report", ("ctes", 1, 3))],
    "27": [("Items of the cost center and its children", 1), ("Counts per cost center in the tree", ("ctes", 1, 2))],
    "28": [("Every item with responsible and accountable person", 1), ("Counts per business unit, cost center and accountable person", ("ctes", 1, 2))],
    "29": [("Every hit, newest ticket first", 1), ("One row per ticket, best match first", ("ctes", 1, 2)),
           ("CIs, assets and knowledge articles that match", 3), ("Optional: text that was changed or removed later", 4)],
    "30": [("Every endpoint with its backend servers and owning business unit", 1),
           ("Every business unit connected to an endpoint, with the evidence", ("ctes", 1, 2))],
    "31": [("One row per contract", 1), ("What each of these contracts covers", ("ctes", 1, 2))],
    "32": [("Every order line with its assets", 1), ("One row per order line: ordered, received, assets", ("ctes", 1, 2)),
           ("Purchased assets per cost center", ("ctes", 1, 3))],
    "33": [("Every technology of every application", 1), ("One row per application", ("ctes", 1, 2))],
    "34": [("Every outage in the period", 1), ("Totals per service", ("ctes", 1, 2))],
}

# Rewrites that need knowledge of the statement. Each must match exactly `count` times.
SID = "nvarchar(32)"
SNIPPET_TERM = [(re.compile(r"SUBSTRING\(h\.matched_text\s+FROM CASE.*?FOR\s+200\)\s+AS snippet", re.S),
                 "SUBSTRING(h.matched_text,\n"
                 "            CASE WHEN CHARINDEX(LOWER(h.term), LOWER(h.matched_text)) > 80\n"
                 "                 THEN CHARINDEX(LOWER(h.term), LOWER(h.matched_text)) - 80\n"
                 "                 ELSE 1 END,\n"
                 "            200) AS snippet", 1)]
MANUAL = {
    # recursive CTEs: anchor and recursive member must have identical types and lengths
    ("02", 2): [("SELECT sys_id, sys_id FROM cmn_cost_center", f"SELECT CAST(sys_id AS {SID}), CAST(sys_id AS {SID}) FROM cmn_cost_center", 1),
                ("SELECT t.ancestor_sys_id, child.sys_id", f"SELECT t.ancestor_sys_id, CAST(child.sys_id AS {SID})", 1)],
    # SQL Server has no boolean expressions in SELECT: return a bit
    ("03", 2): [("CASE WHEN pr.user_id IS NULL THEN false ELSE true END", "CAST(CASE WHEN pr.user_id IS NULL THEN 0 ELSE 1 END AS bit)", 1)],
    ("09", 1): [("SELECT s.sys_id, s.sys_id, 0,", f"SELECT CAST(s.sys_id AS {SID}), CAST(s.sys_id AS {SID}), 0,", 1),
                ("SELECT up.ci_sys_id, r.parent, up.depth + 1, up.path || '>' || r.parent",
                 f"SELECT up.ci_sys_id, CAST(r.parent AS {SID}), up.depth + 1, CAST(up.path || '>' || r.parent AS VARCHAR(4000))", 1)],
    ("13", 1): [(re.compile(r"SUBSTRING\(h\.matched_text\s+FROM CASE.*?FOR\s+200\)\s+AS snippet", re.S),
                 "SUBSTRING(h.matched_text,\n"
                 "            CASE WHEN CHARINDEX(LOWER(p.term), LOWER(h.matched_text)) > 80\n"
                 "                 THEN CHARINDEX(LOWER(p.term), LOWER(h.matched_text)) - 80\n"
                 "                 ELSE 1 END,\n"
                 "            200) AS snippet", 1)],
    ("29", 1): SNIPPET_TERM,
    ("29", 3): SNIPPET_TERM,
    ("13", 2): [("LISTAGG(f.matched_field, ', ')", "STRING_AGG(CAST(f.matched_field AS VARCHAR(4000)), ', ')", 1)],
    ("14", 5): [(re.compile(r"FETCH FIRST 25 ROWS ONLY;[^\n]*"), "OFFSET 0 ROWS FETCH NEXT 25 ROWS ONLY;", 1)],
    ("18", 3): [],
    # SQL Server sorts NULL first in ascending order; keep "strictest RTO first"
    ("21", 1): [("ORDER BY rto.starts_at, b.name, dci.name", "ORDER BY CASE WHEN rto.starts_at IS NULL THEN 1 ELSE 0 END, rto.starts_at, b.name, dci.name", 1)],
}

NOTES = {
    "02": ["The second statement is recursive. SQL Server stops with an error after 100 levels, which also catches a cost center that is its own ancestor."],
    "09": ["The recursive statement casts the sys_ids and `path` in both halves, because SQL Server requires identical types there. If your replica stores sys_ids as another type, change `nvarchar(32)` in both places."],
    "13": ["`STRING_AGG` needs SQL Server 2017 or later. For large tables, a full-text index with `CONTAINS` is faster than `LIKE '%term%'`, but it matches words, not substrings.",
           "`%`, `_` and `[` in the search term are wildcards in T-SQL `LIKE`. Escape `[` as `[[]`."],
    "18": ["The fallback's count columns keep the names `incidents_caused*`, but this link does not show cause. Rename them before reporting."],
    "21": ["`starts_at` must arrive as a date/time or a sortable string. Rows without a finalized RTO are sorted last."],
    "25": ["The group tree is recursive. SQL Server stops after 100 levels.", "For a large CMDB, write `item_record` to an indexed temporary table first."],
    "26": ["The reporting line is recursive. SQL Server stops after 100 levels.", "For a large CMDB, write `item_record` and `relation` to indexed temporary tables first."],
    "27": ["The cost center tree is recursive. SQL Server stops after 100 levels."],
    "29": ["With a case-insensitive collation you can remove `LOWER` on both sides.",
           "`hit` is evaluated several times. For repeated searches, write `ticket_text` to a table with a full-text index on `body` and use `CONTAINS`.",
           "`%`, `_` and `[` in a keyword are wildcards in T-SQL `LIKE`. Escape `[` as `[[]`."],
    "34": ["`DATEDIFF(minute, ...)` counts minute boundaries, so a result can differ by one minute from the exact length.",
           "Times are compared with `SYSUTCDATETIME()`, so the replica must hold UTC."],
    "30": ["For a large CMDB, write `ci_unit`, `ci_service` and `ci_app` to indexed temporary tables first."],
}

RESERVED = set("""add all alter and any as asc authorization backup begin between break browse bulk by cascade case check
checkpoint close clustered coalesce collate column commit compute constraint contains containstable continue convert create
cross current current_date current_time current_timestamp current_user cursor database dbcc deallocate declare default delete
deny desc disk distinct distributed double drop dump else end errlvl escape except exec execute exists exit external fetch
file fillfactor for foreign freetext freetexttable from full function goto grant group having holdlock identity
identity_insert identitycol if in index inner insert intersect into is join key kill left like lineno load merge national
nocheck nonclustered not null nullif of off offsets on open opendatasource openquery openrowset openxml option or order outer
over percent pivot plan precision primary print proc procedure public raiserror read readtext reconfigure references
replication restore restrict return revert revoke right rollback rowcount rowguidcol rule save schema securityaudit select
semantickeyphrasetable semanticsimilaritydetailstable semanticsimilaritytable session_user set setuser shutdown some
statistics system_user table tablesample textsize then to top tran transaction trigger truncate try_convert tsequal union
unique unpivot update updatetext use user values varying view waitfor when where while with within writetext""".split())
META_OK = {"sys_choice", "sys_db_object", "sys_documentation"}
TOKEN = re.compile(r"--[^\n]*|'(?:[^']|'')*'")


def code_parts(sql: str) -> list[tuple[bool, str]]:
    """[(is_code, text)]; comments and string literals are not code."""
    out, pos = [], 0
    for m in TOKEN.finditer(sql):
        out += [(True, sql[pos:m.start()]), (False, m.group(0))]
        pos = m.end()
    return out + [(True, sql[pos:])]


def blank(sql: str) -> str:
    """Same length, with comments and literals blanked, so positions still match."""
    return TOKEN.sub(lambda m: " " * len(m.group(0)), sql)


def split_ctes(sql: str) -> tuple[str, str]:
    """(everything up to and including the last CTE, main SELECT)."""
    b, depth = blank(sql), 0
    if not re.match(r"\s*WITH\b", b):
        raise ValueError("block has no WITH")
    last = None
    for m in re.finditer(r"[()]|\bSELECT\b", b):
        if m.group(0) == "(":
            depth += 1
        elif m.group(0) == ")":
            depth -= 1
            last = m.end()
        elif depth == 0:
            return sql[:last], sql[last:].lstrip("\n")
    return sql[:last], ""


def compose(recipe, blocks):
    if isinstance(recipe, int):
        return blocks[recipe - 1]
    kind = recipe[0]
    if kind == "ctes":
        ctes, _ = split_ctes(blocks[recipe[1] - 1])
        add = re.sub(r"\A\s*-- add after[^\n]*\n", "", blocks[recipe[2] - 1]).strip()
        if add.startswith(","):
            add = add[1:].strip()
        return ctes + ("\n" if re.match(r"SELECT\b", add) else ",\n") + add + "\n"
    if kind == "wrap":
        ctes, main = split_ctes(blocks[recipe[1] - 1])
        body = "\n".join("  " + x if x else x for x in main.strip().rstrip(";").split("\n"))
        return f"{ctes},\n{recipe[2]} AS (\n{body}\n)\n{blocks[recipe[3] - 1].strip()}\n"
    if kind == "swap":
        base, new = blocks[recipe[1] - 1], blocks[recipe[2] - 1].strip()
        name = re.match(r"(\w+) AS \(", new).group(1)
        b = blank(base)
        start = re.search(rf"\b{name} AS \(", b).start()
        depth = 0
        for i in range(b.index("(", start), len(b)):
            depth += {"(": 1, ")": -1}.get(b[i], 0)
            if depth == 0:
                return base[:start] + new + base[i + 1:]
    raise ValueError(recipe)


def manual(sql: str, qid: str, n: int) -> str:
    for pat, new, count in MANUAL.get((qid, n), []):
        if isinstance(pat, str):        # alignment spaces in the source do not matter
            pat = re.compile(r"\s+".join(re.escape(w) for w in pat.split()))
        sql, k = pat.subn(lambda _m, new=new: new, sql)
        if k != count:
            raise ValueError(f"query {qid} block {n}: expected {count} match(es), found {k}: {pat}")
    return sql


def to_tsql(sql: str) -> str:
    sql = re.sub(r"\bTIMESTAMP '(\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d)'", r"CAST('\1T\2' AS datetime2(0))", sql)
    out = []
    for is_code, s in code_parts(sql):
        if is_code:
            s = s.replace("||", "+")
            # a quoted literal works for bit and for text columns; any other bare true/false is left for lint() to report
            s = re.sub(r"= *(true|false)\b", r"= '\1'", s)
            s = re.sub(r"\bWITH RECURSIVE\b", "WITH", s)
            s = re.sub(r"\bAS TIMESTAMP\)", "AS datetime2(0))", s)
            s = re.sub(r"\bAS VARCHAR\((\d+)\)", r"AS nvarchar(\1)", s)
            s = re.sub(r"\bTIMESTAMPDIFF\(MINUTE,", "DATEDIFF(minute,", s)
            s = re.sub(r"\bTIMESTAMPADD\(DAY,", "DATEADD(day,", s)
            s = re.sub(r"\bCURRENT_TIMESTAMP\b", "SYSUTCDATETIME()", s)
            s = re.sub(r"\bCURRENT_DATE\b", "CAST(SYSUTCDATETIME() AS date)", s)
            s = re.sub(r'"(\w+)"', r"[\1]", s)
            s = re.sub(r"\.(\w+)\b", lambda m: f".[{m.group(1)}]" if m.group(1).lower() in RESERVED else m.group(0), s)
        else:
            s = s.replace(" -- GROUP is a reserved word: quote it", "")
            if s.startswith("--"):      # commented-out alternatives stay valid T-SQL
                s = re.sub(r"= *(true|false)\b", r"= '\1'", s)
        out.append(s)
    return "".join(out).strip() + "\n"


def lint(sql: str, schema: dict) -> list[str]:
    errs, b = [], blank(sql)
    for pat in (r"\|\|", r'"', r"\btrue\b", r"\bfalse\b", r"\bRECURSIVE\b", r"\bTIMESTAMP\b", r"\bTIMESTAMP(ADD|DIFF)\b", r"\bLISTAGG\b", r"\bPOSITION\(",
                r"\bLIMIT\b", r"FETCH FIRST", r"\bVARCHAR\(", r"\bINTERVAL\b", r"\bEXTRACT\b", r"NULLS (FIRST|LAST)",
                r"\bCURRENT_DATE\b", r"\bUSING\b", r"\bLENGTH\("):
        if re.search(pat, b):
            errs.append(f"ANSI-only syntax left: {pat}")
    if b.count("(") != b.count(")"):
        errs.append("unbalanced parentheses")
    if not re.match(r"\s*(WITH|SELECT)\b", b):
        errs.append("does not start with WITH or SELECT")
    if b.count(";") != 1 or not b.rstrip().endswith(";"):
        errs.append("must be one statement ending in ;")
    # ORDER BY inside a CTE or subquery is an error without TOP/OFFSET (OVER and WITHIN GROUP are fine)
    depth_start = []
    for m in re.finditer(r"[()]|\bORDER BY\b", b):
        if m.group(0) == "(":
            depth_start.append(m.start())
        elif m.group(0) == ")":
            depth_start.pop()
        elif depth_start and not re.search(r"(OVER|WITHIN GROUP)\s*$", b[:depth_start[-1]]):
            errs.append("ORDER BY inside a CTE or subquery")
    ctes = re.findall(r"(?:\bWITH|,)\s+(\w+)\s*(?:\([\w\s,]+\))?\s+AS\s*\(", b)
    dup = {c for c in ctes if ctes.count(c) > 1}
    if dup:
        errs.append(f"CTE defined twice: {sorted(dup)}")
    alias: dict[str, set] = {}
    for m in re.finditer(r"\b(?:FROM|JOIN)\s+(\w+)(?:\s+(?!ON\b|WHERE\b|JOIN\b|LEFT\b|CROSS\b|GROUP\b|ORDER\b|UNION\b)(\w+))?"
                         r"((?:\s*,\s*\w+\s+\w+)*)", b):
        pairs = [(m.group(1), m.group(2) or m.group(1))]
        pairs += [tuple(x.split()) for x in (m.group(3) or "").split(",") if x.strip()]
        for t, a in pairs:
            alias.setdefault(a, set()).add(t)
            if t not in ctes and t not in schema and t not in META_OK:
                errs.append(f"unknown table {t}")
            if a.lower() in RESERVED:
                errs.append(f"reserved word as alias: {a}")
    for a in re.findall(r"\)\s+(\w+)\s+ON\b", b):      # derived tables
        alias.setdefault(a, set()).add("(derived)")
    for a, c in sorted(set(re.findall(r"\b([a-z_]\w*)\.\[?(\w+)\]?", b))):
        if a not in alias:
            errs.append(f"alias not defined: {a}.{c}")
        elif all(t in schema and t not in ctes for t in alias[a]) and not any(c in schema[t] for t in alias[a]):
            errs.append(f"column not in schema: {a}.{c} ({', '.join(sorted(alias[a]))})")
    for m in re.finditer(r"\bAS\s+(\w+)", b):
        if m.group(1).lower() in RESERVED:
            errs.append(f"reserved word as column alias: {m.group(1)}")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    schema = {}
    for p in (ROOT / "schema").glob("*.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        schema[d["table"]] = {c["name"] for c in d["columns"]}
    errs, pages, n_stmt = [], {}, 0
    for src in sorted(QDIR.glob("[0-9][0-9]-*.md")):
        qid, text = src.name[:2], src.read_text(encoding="utf-8")
        if qid not in PLAN:
            errs.append(f"{src.name}: not in PLAN; add its statements to tools/build_mssql.py")
            continue
        blocks = re.findall(r"^```sql\n(.*?)^```", text, re.S | re.M)
        used = set()
        for _t, r in PLAN[qid]:
            used |= {r} if isinstance(r, int) else {x for x in r if isinstance(x, int)}
        if used != set(range(1, len(blocks) + 1)):
            errs.append(f"{src.name}: {len(blocks)} SQL blocks, but PLAN uses {sorted(used)}")
            continue
        blocks = [manual(b, qid, i) for i, b in enumerate(blocks, 1)]
        fm = text.split("---\n", 2)[1]
        title = json.loads(re.search(r"^title: (.*)$", fm, re.M).group(1))
        base = re.search(r"^base_table: (.*)$", fm, re.M).group(1)
        L = ["---", f"title: {json.dumps('SQL Server (T-SQL): ' + title, ensure_ascii=False)}", "kind: query", "dialect: tsql",
             "release: brazil", f"base_table: {base}", f"source_query: queries/{src.name}", "generated_by: tools/build_mssql.py",
             "---", "", f"# SQL Server (T-SQL): {title}", "",
             f"Microsoft SQL Server version of the warehouse SQL in [{src.name}](../{src.name}). That page explains the joins, the "
             "values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).", ""]
        for i, (name, recipe) in enumerate(PLAN[qid], 1):
            sql = to_tsql(compose(recipe, blocks))
            n_stmt += 1
            errs += [f"{src.name} statement {i}: {e}" for e in lint(sql, schema)]
            L += [f"## {i}. {name}", "", "```sql", sql.rstrip("\n"), "```", ""]
        if NOTES.get(qid):
            L += ["## Notes", ""] + [f"- {x}" for x in NOTES[qid]] + [""]
        pages[src.name] = "\n".join(L)
    for e in errs:
        print("ERROR", e)
    stale = [n for n, t in pages.items() if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != t]
    extra = [p for p in OUT.glob("[0-9][0-9]-*.md") if p.name not in pages] if OUT.exists() else []
    if not args.check:
        OUT.mkdir(exist_ok=True)
        for n in stale:
            (OUT / n).write_text(pages[n], encoding="utf-8", newline="\n")
        for p in extra:
            p.unlink()
    print(f"{len(pages)} files, {n_stmt} T-SQL statements, {len(errs)} errors, {len(stale) + len(extra)} "
          + ("out of date" if args.check else "updated"))
    return 1 if errs or (args.check and (stale or extra)) else 0


if __name__ == "__main__":
    sys.exit(main())
