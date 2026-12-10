---
title: Database views (sys_db_view, sys_db_view_table)
kind: concept
release: brazil
tags: [database-view, sys_db_view, sys_db_view_table, join, left-join, variable-prefix, where-clause, reporting, acl, base-system-views]
sources:
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DatabaseViews.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_CreatingDatabaseViews.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/example-left-join-db-view.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DatabaseViewsInTheBaseSystem.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/table-relationships.html
updated: September 10, 2026
---

# Database views

**TL;DR for models:** A database view is a read-only virtual table that joins tables for reporting. The view is a row in `sys_db_view`; each joined table is a row in `sys_db_view_table` with a **variable prefix**, an **order** (join order, ascending), a **where clause** written with prefixed column names (e.g. `cat_parent=item_sys_id`) and an optional **left join** flag. View columns are named `<prefix>_<column>` (e.g. `ci_name`, `usr_sys_id`). Query a view like a table: `GET /api/now/table/<view_name>`.

## Tables that define a view

| Table | Key columns | Meaning |
|---|---|---|
| `sys_db_view` | `name`, `label` | the view; `name` is what you query |
| `sys_db_view_table` | `view` → `sys_db_view`, `table`, `variable_prefix`, `order`, `where_clause`, `left_join`, `active` | one joined table |
| `sys_db_view_table_field` | `view_table`, `field`, `label` | optional: restrict/relabel returned fields |

(Column names other than those shown on the forms in the docs: general platform knowledge — verify on instance.)

- UI: System Definition > Database Views.
- Tables are joined left to right from lowest to highest `order`.
- The first table (lowest order) has no where clause; each later table's where clause links it to earlier prefixes.

## Field naming in views

- Every column is exposed as `<variable_prefix>_<element>`, e.g. prefix `ci` + `name` → `ci_name`; prefix `usr` + `sys_id` → `usr_sys_id`.
- Where clauses use the same prefixed names: `ci_assigned_to=usr_sys_id`.
- Reference columns in the view keep their reference type, so `sysparm_display_value` and dot-walking still work on them (general platform knowledge — verify on instance).
- If two tables have same-named fields (e.g. `sys_updated_on`), relabel one via the view field list for clarity.
- By default all columns of each table are returned; you can list specific fields to return.

## Join semantics

| `left_join` | Row returned when no match |
|---|---|
| false (default) | no — inner join; base row dropped |
| true | yes — joined columns empty |

- Where clauses should use indexed columns (`sys_id`, references) for performance.
- Where clauses support `AND`/`OR`; the platform evaluates conjunctions before disjunctions (see "Using disjunctions in complex queries").
- Avoid MySQL reserved words in view definitions.

## Worked example from the docs: catalog tasks with parent and opener

| Order | Table | Prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sc_task` | `cat` | — | — |
| 200 | `sc_req_item` | `item` | `cat_parent=item_sys_id` | true |
| 300 | `sc_request` | `req` | `cat_parent=req_sys_id` | true |
| 400 | `sys_user` | `user` | `cat_opened_by=user_sys_id` | false |

- Parent is an RITM → `req_*` columns empty; parent is a request → `item_*` columns empty.
- Tasks with no/other parent still return (two left joins).
- Tasks whose `opened_by` user does not exist are dropped (inner join).

## Mini example: CI with owner, support group and cost center (display values)

| Order | Table | Prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci` | `ci` | — | — |
| 200 | `sys_user` | `own` | `ci_assigned_to=own_sys_id` | true |
| 300 | `sys_user_group` | `grp` | `ci_support_group=grp_sys_id` | true |
| 400 | `cmn_cost_center` | `cc` | `ci_cost_center=cc_sys_id` | true |

Query:

```
GET /api/now/table/u_ci_owner_view
    ?sysparm_query=ci_sys_id=<ci_sys_id>
    &sysparm_fields=ci_sys_id,ci_name,ci_sys_class_name,own_name,own_email,grp_name,cc_name,cc_code
```

- Use left joins so CIs without owner/group/cost center still appear.
- Custom view names start with `u_` in the global scope (general platform knowledge — verify on instance). Column `cmn_cost_center.code` is general platform knowledge — verify on instance.

## Limitations and security

- Read-only: data cannot be edited through the view.
- Cannot be built on tables that use table rotation.
- Not usable as a clone data preserver; not included in FTP exports.
- Cross-scope rule: a Table Name field on a `sys_metadata`-extending table may only reference views in the same scope.
- No licensing impact (not a custom table).
- Performance degrades with more tables and rows.
- ACLs: if the view has ACLs, they are evaluated and take precedence; otherwise underlying table ACLs apply (property `glide.security.expander.view.legacy=true` ignores table ACLs and requires view ACLs). Field ACLs of underlying tables are evaluated. ACLs of the **parent** table of an included table are evaluated.
- Querying a child class through a view: include the child table (e.g. `cmdb_ci_server`) to get its columns; including `cmdb_ci` only exposes base columns.
- A row-count limit for scripted access can be configured on the view.

## Base-system views (Database Views plugins)

All join a task table to metrics, SLAs or time worked — none cover CMDB/users:

| Pattern | Views |
|---|---|
| `<task>_metric` (task → metric definition → metric instance) | `incident_metric`, `problem_metric`, `change_request_metric`, `change_task_metric`, `sc_request_metric`, `sc_req_item_metric`, `sc_task_metric`, `pm_project_metric`, `pm_project_task_metric`, `release_feature_metric`, `release_project_metric`, `release_task_metric` |
| `<task>_sla` (task → `task_sla`) | `incident_sla`, `problem_sla`, `change_request_sla`, `change_task_sla`, `sc_request_sla`, `sc_req_item_sla`, `sc_task_sla`, `pm_project_sla`, `pm_project_task_sla`, `release_task_sla` |
| `<task>_time_worked` (task → `task_time_worked`) | `incident_time_worked`, `change_task_time_worked`, `pm_project_task_time_worked` |

## Sources

- Work with database views — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DatabaseViews.html
- Joining tables using database views — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_CreatingDatabaseViews.html
- Example left join in creating a database view — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/example-left-join-db-view.html
- Database views in the base system — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DatabaseViewsInTheBaseSystem.html
- Table relationships — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/table-relationships.html
