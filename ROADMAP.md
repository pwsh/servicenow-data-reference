# Roadmap

## Current phase (Brazil, v1)
CI records (core `cmdb_ci` tree, applications, services, load balancers), people (`sys_user`), groups (`sys_user_group`, `sys_user_grmember`), cost centers (`cmn_cost_center`) and supporting org tables. Includes example display-value queries (REST Table API, `sys_db_view`, ANSI SQL) keyed on the CI `sys_id`.

## Next phase: task records and journals
In-scope tables (to confirm against docs):
- `task` (base), `incident`, `change_request` (+ `change_task`), `sc_request`, `sc_req_item`, `sc_task`
- Journal / worklog: `sys_journal_field` (`element` = `work_notes` / `comments`, `element_id` = task sys_id, `name` = table), `sys_audit` (history, reference only)
- Task ↔ CI links: `task_ci` (Affected CIs), `task_cmdb_ci_service` (Impacted services), the `cmdb_ci` field on task, `change_request` ↔ CI via `task_ci`

Planned views / examples:
1. Task → related CIs (each task with its primary CI plus affected CIs and impacted services, display values).
2. **Reverse view**: CI → incidents, changes and requests that reference it (via `task.cmdb_ci`, `task_ci`, `task_cmdb_ci_service`). Keep the CI `sys_id` as the key.
3. Worklog timeline per task: `sys_journal_field` joined to the task, with author (`sys_created_by` → `sys_user`) and type (work note vs comment).
4. **Keyword search across everything**: short_description, description, close_notes, work notes, comments, and related CI names. Results return the task number, table, matched field, snippet, and related CI sys_ids. Given in REST (`sysparm_query` with `LIKE` / `123TEXTQUERY321`), Zing text-search notes, and SQL (`LIKE` / full-text per dialect) forms.

Design hooks already in v1 so this phase drops in cleanly:
- `tables/` and `schema/` are table-generic, not CMDB-specific.
- `graph/references.json` will gain task → CI edges.
- `queries/` is organized by use case, not by table.
