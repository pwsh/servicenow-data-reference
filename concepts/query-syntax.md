---
title: Encoded query syntax and operators
kind: concept
release: brazil
tags: [encoded-query, sysparm_query, operators, LIKE, STARTSWITH, IN, ISEMPTY, ISNOTEMPTY, NQ, ORDERBY, RELATIVE, DATEPART, dynamic-operator, IN_HIERARCHY, dot-walking, sys_class_name, INSTANCEOF, RLQUERY, 123TEXTQUERY321]
sources:
  - https://www.servicenow.com/docs/r/platform-user-interface/c_EncodedQueryStrings.html
  - https://www.servicenow.com/docs/r/platform-user-interface/r_OpAvailableFiltersQueries.html
  - https://www.servicenow.com/docs/r/platform-user-interface/r_UsingTheDynamicOperator.html
  - https://www.servicenow.com/docs/r/platform-user-interface/c_DotWalking.html
  - https://www.servicenow.com/docs/r/platform-user-interface/dot-walking-examples.html
  - https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html
updated: September 10, 2026
---

# Encoded query syntax

**TL;DR for models:** An encoded query is `<column><OPERATOR><value>` conditions joined by `^` (AND), `^OR` (OR) and `^NQ` (new OR-ed query block), with `^ORDERBY<col>` / `^ORDERBYDESC<col>` for sorting. Column names, operators and values are case-sensitive. Use stored values (sys_ids, choice values, UTC dates), not labels. Dot-walk with `ref.field`. Invalid parts are **silently ignored** unless `glide.invalid_query.returns_no_rows=true` — double-check column names.

## Grammar

```
query      := block ( "^NQ" block )*
block      := cond ( ("^" | "^OR") cond )* ( "^ORDERBY" col | "^ORDERBYDESC" col )*
cond       := column OPERATOR value
column     := field | field "." field ...      (dot-walk)
```

- `^` = AND; `^OR` = OR with the **immediately preceding** condition, so `A^B^ORC` means `A AND (B OR C)` (grouping: general platform knowledge — verify on instance).
- `^NQ` starts a new query whose result is OR-ed with the previous block (e.g. `(A AND B) OR (C AND D)` = `A^B^NQC^D`).
- Values are not quoted. URL-encode the whole string when used in a URL (`^` → `%5E`, `=` → `%3D`, space → `%20`).
- Best way to obtain a correct string: build the filter in a list and "Copy query".

## Operator table (compact)

| Code | Meaning | Example |
|---|---|---|
| `=` | equals | `active=true`, `install_status=1` |
| `!=` | not equal (for boolean, also matches empty) | `operational_status!=1` |
| `LIKE` | contains (string/reference display) | `nameLIKEsql` |
| `NOT LIKE` | does not contain | `nameNOT LIKEtest` |
| `STARTSWITH` | begins with | `nameSTARTSWITHlnx` |
| `ENDSWITH` | ends with | `fqdnENDSWITH.example.com` |
| `IN` | one of (comma list) | `sys_class_nameINcmdb_ci_linux_server,cmdb_ci_win_server` |
| `NOT IN` | none of | `install_statusNOT IN7,8` |
| `ISEMPTY` / `ISNOTEMPTY` | null/empty test | `support_groupISEMPTY` |
| `EMPTYSTRING` | empty string | `short_descriptionEMPTYSTRING` |
| `ANYTHING` | any value incl. empty | `nameANYTHING` |
| `<` `<=` `>` `>=` | comparisons (numbers, dates, strings) | `ram>=16384` |
| `BETWEEN` | inclusive range, `@`-separated | `reassignment_countBETWEEN1@3` |
| `SAMEAS` / `NSAMEAS` | equal / different to another field | `caller_idSAMEASassigned_to` |
| `GT_FIELD`, `LT_FIELD`, `GT_OR_EQUALS_FIELD`, `LT_OR_EQUALS_FIELD` | numeric field-to-field compare | `reassignment_countGT_FIELDreopen_count` |
| `DYNAMIC` | dynamic filter option (by sys_id) | `assigned_toDYNAMIC90d1921e5f510100a9ad2572f2b477fe` (Me) |
| `IN_HIERARCHY`, `IN_HIERARCHY_DYNAMIC` | in a self-referencing hierarchy | `managerIN_HIERARCHY<hierarchy_id>@<user_sys_id>` |
| `ON` / `NOTON` | on/not on a date (named range) | `sys_updated_onONToday@javascript:gs.daysAgoStart(0)@javascript:gs.daysAgoEnd(0)` |
| `RELATIVEGT` / `RELATIVELT` | after/before relative time | `sys_updated_onRELATIVEGT@hour@ago@1` |
| `DATEPART` | trend (weekday, hour…) | `sla_dueDATEPARTMonday@javascript:gs.datePart('dayofweek','monday','EE')` |
| `MORETHAN` / `LESSTHAN` | date difference vs another field | `sla_dueMORETHANactivity_due@day@before@1` |
| `VALCHANGES`, `CHANGESFROM`, `CHANGESTO` | change detection (notifications/business rules only) | `stateCHANGESTO4` |
| `DOESNOTHAVE`, `EXCLUDING` | tag filters on `sys_tags` | |
| `INSTANCEOF` | class or any subclass (sys_class_name) | `sys_class_nameINSTANCEOFcmdb_ci_server` (general platform knowledge — verify on instance) |

- Operators available depend on the field type. "less than or is"/"greater than or is" are not offered for integer choice fields in the condition builder.
- For reference fields, `=`/`!=`/`IN` compare **sys_ids**; `LIKE`/`STARTSWITH` compare the **display value**.

## Values by field type

| Field type | Use in query | Example |
|---|---|---|
| boolean | `true` / `false` | `active=true` |
| choice | choice **value**, never the label | `install_status=1` (Installed) |
| reference | target sys_id | `assigned_to=46b87022a9fe198101a78787e40d7547` |
| reference by name | dot-walk the display column | `assigned_to.name=Fred Luddy` / `assigned_to.user_name=fred.luddy` |
| glide_list | contains sys_id | `watch_listLIKE<sys_id>` (general platform knowledge — verify on instance) |
| date/time | `YYYY-MM-DD HH:MM:SS` in UTC, or `javascript:gs.*` helper | `sys_updated_on>=2026-01-01 00:00:00` or `sys_created_on>javascript:gs.daysAgoStart(30)` |
| date helper | `javascript:gs.dateGenerate('2026-01-01','00:00:00')` | (general platform knowledge — verify on instance) |

## Dot-walking in queries

- `<reference>.<field>` filters on a field of the referenced record, e.g. `assigned_to.roles=itil`, `assignment_group.manager.name=Beth Anglin`, `cmdb_ci.sys_class_name=cmdb_ci_linux_server`.
- Recommended depth: three levels.
- Dot-walking to a child-class field through a parent-typed reference uses `ref.ref_<child_table>.<field>` (general platform knowledge — verify on instance).

## Filtering by class (sys_class_name)

| Need | Query (on parent table, e.g. `cmdb_ci`) |
|---|---|
| exactly one class | `sys_class_name=cmdb_ci_server` |
| class and subclasses | `sys_class_nameINSTANCEOFcmdb_ci_server` or query `/table/cmdb_ci_server` |
| several exact classes | `sys_class_nameINcmdb_ci_linux_server,cmdb_ci_win_server` |
| exclude a class | `sys_class_name!=cmdb_ci_appl` |

See table-inheritance-and-storage.md.

## Dynamic operators

`is (dynamic)` = `DYNAMIC<dynamic_filter_option_sys_id>`; the condition value is computed at run time. Default options: Me, One of My Assignments, One of My Approvals, Users With Roles (target `sys_user`), One of My Groups (target `sys_user_group`). Avoid in reusable/batch queries: results depend on the calling user.

## Related-list and text-search queries

- Related list condition (requires List v3 property): `^RLQUERYproblem_task.problem,>=1,active=true^ENDRLQUERY` on `problem` — problems with ≥1 open problem task. The form is `<child table>.<reference column back to this table>,<operator><count>[,<condition on the child>]`. (For incidents of a problem use `incident.problem_id` on an ITSM instance; it was missing on the checked Brazil instance, where ITSM - Foundation was blocked, so confirm it in `sys_dictionary`. `incident.parent` is the verified alternative.)
- Keyword search: `123TEXTQUERY321=email` (text index; reserved variable).
- Text index group: `123TEXTINDEXGROUP321=portal_index_group`.

## JavaScript in queries

- `javascript:` prefixes are evaluated server-side: `caller_id=javascript:gs.getUserID()^active=true`.
- Script queries may be blocked for some API users/contexts (general platform knowledge — verify on instance).

## Common CMDB/user examples

```
# Installed Linux servers supported by a given group (by sys_id)
sys_class_name=cmdb_ci_linux_server^install_status=1^support_group=<group_sys_id>
# CIs with no owner, operational or not
assigned_toISEMPTY^ORowned_byISEMPTY
# Active users in a cost center, newest first
active=true^cost_center=<cost_center_sys_id>^ORDERBYDESCsys_created_on
# Group members of a named group (on sys_user_grmember)
group.name=Service Desk^user.active=true
# CIs updated in the last 7 days
sys_updated_on>=javascript:gs.daysAgoStart(7)
```

## Sources

- Encoded query strings — https://www.servicenow.com/docs/r/platform-user-interface/c_EncodedQueryStrings.html
- Operators available for filters and queries — https://www.servicenow.com/docs/r/platform-user-interface/r_OpAvailableFiltersQueries.html
- Dynamic operators — https://www.servicenow.com/docs/r/platform-user-interface/r_UsingTheDynamicOperator.html
- Dot-walking to data in related tables — https://www.servicenow.com/docs/r/platform-user-interface/c_DotWalking.html
- Dot-walking examples — https://www.servicenow.com/docs/r/platform-user-interface/dot-walking-examples.html
- Table API (sysparm_query, ORDERBY, invalid query behavior) — https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html
