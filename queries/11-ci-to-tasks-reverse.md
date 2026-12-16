---
title: "CI → tasks (reverse): every incident, change and requested item touching a CI, with counts per CI"
kind: query
release: brazil
base_table: cmdb_ci
tags: [reverse, ci-to-task, task_ci, task_cmdb_ci_service, task_service_offering, incident, change_request, sc_req_item, open-vs-closed, counts, cmdb_rel_ci, one-hop]
uses:
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci_server.sys_id
  - cmdb_ci_server.name
  - cmdb_ci_server.install_status
  - task.sys_id
  - task.number
  - task.sys_class_name
  - task.short_description
  - task.state
  - task.active
  - task.opened_at
  - task.closed_at
  - task.cmdb_ci
  - task.business_service
  - task.service_offering
  - sc_req_item.sys_id
  - sc_req_item.number
  - sc_req_item.sys_class_name
  - sc_req_item.short_description
  - sc_req_item.state
  - sc_req_item.active
  - sc_req_item.opened_at
  - sc_req_item.closed_at
  - sc_req_item.configuration_item
  - task_ci.task
  - task_ci.ci_item
  - task_cmdb_ci_service.task
  - task_cmdb_ci_service.cmdb_ci_service
  - task_service_offering.task
  - task_service_offering.service_offering
  - cmdb_rel_ci.parent
  - cmdb_rel_ci.child
  - cmdb_rel_ci.type
  - cmdb_rel_type.sys_id
  - cmdb_rel_type.name
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
  - sys_db_object.name
  - sys_db_object.label
  - change_task.cmdb_ci
rest_paths:
  - task_ci:task.number
  - task_ci:task.sys_class_name
  - task_ci:task.state
  - task_ci:task.active
  - task_ci:task.opened_at
  - task_ci:task.closed_at
  - task_ci:task.short_description
  - task_cmdb_ci_service:task.number
  - task_cmdb_ci_service:task.sys_class_name
  - task_cmdb_ci_service:task.state
  - task_cmdb_ci_service:task.active
  - task_cmdb_ci_service:task.opened_at
  - task_cmdb_ci_service:task.closed_at
  - task_cmdb_ci_service:task.short_description
  - task_service_offering:task.number
  - task_service_offering:task.sys_class_name
  - task_service_offering:task.state
  - task_service_offering:task.active
  - task_service_offering:task.opened_at
  - task_service_offering:task.closed_at
  - task_service_offering:task.short_description
---

# CI → tasks: everything that touches a CI

**TL;DR for models:** Reverse of [10](10-task-with-related-cis.md). Start from one CI, a list of CIs, or every server, and search **every** link path: `task.cmdb_ci`, `sc_req_item.configuration_item`, `task_ci.ci_item`, `task_cmdb_ci_service.cmdb_ci_service`, `task.business_service`, `task.service_offering`, `task_service_offering.service_offering`. Output one row per (CI, task, link_type) with `ci_sys_id`, `task_sys_id`, `number`, table label, state label, `opened_at`, `closed_at`, `short_description`. Then count per CI by task type, open (`active = true`) vs closed. Optional: add tasks on CIs **one relationship hop** away (`cmdb_rel_ci`), as in [05](05-server-relationships.md) and [09](09-impact-upward-from-ci.md). Background: [concepts/task-ci-links.md](../concepts/task-ci-links.md).

`link_type` values are the same as in 10: `primary`, `affected`, `impacted_service`, `offering`. Inferred columns: `task_ci.task`, all `task_cmdb_ci_service` / `task_service_offering` columns, `sc_req_item.configuration_item`, and all `cmdb_rel_ci` / `cmdb_rel_type` columns. `task.closed_at` is `crosscheck`.


## Starting from a CI name instead of a sys_id

Resolve the name first: `GET /api/now/table/cmdb_ci?sysparm_query=name=db01&sysparm_fields=sys_id,name,sys_class_name`. Names are not unique, so check `sys_class_name` and use the sys_id from then on. For **open** tasks only, add `^active=true` to the task-side queries (REST), or `AND t.active = true` (SQL). For a single task type, add `^sys_class_name=incident`.

## REST Table API

`<ci>` is the CI's sys_id. For a list of CIs use `IN<id1>,<id2>,...` instead of `=<ci>` (keep each list to about 100 ids for URL length).

Step 0 (all servers): read the server sys_ids, then run steps 1–4 in chunks.

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_server?sysparm_query=install_status%3D1%5EORDERBYname&sysparm_fields=sys_id,name&sysparm_limit=1000
```

Step 1, primary CI, service and offering references on the task row (one call covers all three classes):

```text
sys_class_nameINincident,change_request,sc_req_item^cmdb_ci=<ci>^ORbusiness_service=<ci>^ORservice_offering=<ci>^ORDERBYDESCopened_at
```

```http
GET https://<instance>.service-now.com/api/now/table/task?sysparm_query=sys_class_nameINincident%2Cchange_request%2Csc_req_item%5Ecmdb_ci%3D<ci>%5EORbusiness_service%3D<ci>%5EORservice_offering%3D<ci>%5EORDERBYDESCopened_at&sysparm_fields=sys_id,number,sys_class_name,state,active,opened_at,closed_at,short_description,cmdb_ci,business_service,service_offering&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

`^OR` binds to the condition just before it, so the query reads `class IN (...) AND (cmdb_ci OR business_service OR service_offering)`. Set `link_type` client-side by checking which of the three `.value`s equals `<ci>`.

Step 1b, requested items with the CI in `configuration_item`:

```http
GET https://<instance>.service-now.com/api/now/table/sc_req_item?sysparm_query=configuration_item%3D<ci>&sysparm_fields=sys_id,number,sys_class_name,state,active,opened_at,closed_at,short_description,configuration_item&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Step 2, affected CI (`task_ci`), with the task columns dot-walked:

```text
ci_item=<ci>^task.sys_class_nameINincident,change_request,sc_req_item
```

```http
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=ci_item%3D<ci>%5Etask.sys_class_nameINincident%2Cchange_request%2Csc_req_item&sysparm_fields=ci_item,task,task.number,task.sys_class_name,task.state,task.active,task.opened_at,task.closed_at,task.short_description&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Step 3, impacted service (`task_cmdb_ci_service`): same as step 2 with table `task_cmdb_ci_service` and `cmdb_ci_service%3D<ci>`.

Step 4, offering related list (only when the CI is a `service_offering`): table `task_service_offering`, `service_offering%3D<ci>`.

Combine: `ci_sys_id` = `<ci>` (or the link column's `.value`), `task_sys_id` = `sys_id` (step 1) or `task.value` (steps 2–4), `table_label` = `sys_class_name.display_value` / `task.sys_class_name.display_value`.

**Counts.** Count client-side after combining and de-duplicating on (`ci_sys_id`, `task_sys_id`). The Aggregate API (`/api/now/stats/task_ci?sysparm_count=true&sysparm_group_by=...`) counts one path at a time, so a task linked as primary **and** affected is counted twice if you add the per-path counts.

**State labels via dot-walk.** `task.state` reached through the `task` reference may be labelled with the base `task` choice list, not the class override (general platform knowledge, verify on instance). Change requests use negative state values, so `task.state.display_value` can be wrong for changes. Use `task.active` for open/closed and, if labels matter, re-read the tasks from their class table with `sys_idIN<ids>`.

## Database view

Use the four views from [10](10-task-with-related-cis.md) (`u_task_primary_ci_v`, `u_task_affected_ci_v`, `u_task_impacted_svc_v`, `u_task_offering_v`) and filter them on the CI:

```http
GET https://<instance>.service-now.com/api/now/table/u_task_affected_ci_v?sysparm_query=ci_sys_id%3D<ci>%5Etsk_sys_class_nameINincident%2Cchange_request%2Csc_req_item%5EORDERBYDESCtsk_opened_at&sysparm_fields=ci_sys_id,ci_name,tsk_sys_id,tsk_number,tsk_sys_class_name,tsk_state,tsk_active,tsk_opened_at,tsk_closed_at,tsk_short_description&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

For "all servers" build the view with `cmdb_ci_server` (prefix `ci`) instead of `cmdb_ci`. That inner join keeps only server CIs.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/11-ci-to-tasks-reverse.md](mssql/11-ci-to-tasks-reverse.md), which has complete T-SQL statements.

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
target_ci AS (                     -- pick ONE of these
  SELECT s.sys_id AS ci_sys_id FROM cmdb_ci_server s          -- all servers
  -- SELECT sys_id FROM cmdb_ci WHERE sys_id = '<ci>'          -- one CI
  -- SELECT sys_id FROM cmdb_ci WHERE sys_id IN ('<ci1>', '<ci2>')
),
links AS (                         -- same link CTE as query 10, without the task filter
  SELECT t.cmdb_ci AS ci_sys_id, t.sys_id AS task_sys_id, 'primary' AS link_type FROM task t WHERE t.cmdb_ci IS NOT NULL
  UNION ALL SELECT r.configuration_item, r.sys_id, 'primary' FROM sc_req_item r WHERE r.configuration_item IS NOT NULL
  UNION ALL SELECT tc.ci_item, tc.task, 'affected' FROM task_ci tc
  UNION ALL SELECT ts.cmdb_ci_service, ts.task, 'impacted_service' FROM task_cmdb_ci_service ts
  UNION ALL SELECT t.business_service, t.sys_id, 'impacted_service' FROM task t WHERE t.business_service IS NOT NULL
  UNION ALL SELECT t.service_offering, t.sys_id, 'offering' FROM task t WHERE t.service_offering IS NOT NULL
  UNION ALL SELECT tso.service_offering, tso.task, 'offering' FROM task_service_offering tso
),
hits AS (
  SELECT DISTINCT l.ci_sys_id, l.task_sys_id, l.link_type
  FROM links l
  JOIN target_ci c ON c.ci_sys_id = l.ci_sys_id
)
SELECT
  h.ci_sys_id,
  ci.name                                AS ci_name,
  ccls.label                             AS ci_class_label,
  h.link_type,
  t.sys_id                               AS task_sys_id,
  t.number,
  t.sys_class_name                       AS task_table,
  tcls.label                             AS task_table_label,
  COALESCE(st_cls.label, st_base.label)  AS state_label,
  CASE WHEN t.active = true THEN 'open' ELSE 'closed' END AS open_closed,
  t.opened_at,
  t.closed_at,
  t.short_description
FROM hits h
JOIN task t                  ON t.sys_id   = h.task_sys_id
JOIN cmdb_ci ci              ON ci.sys_id  = h.ci_sys_id
LEFT JOIN sys_db_object ccls ON ccls.name  = ci.sys_class_name
LEFT JOIN sys_db_object tcls ON tcls.name  = t.sys_class_name
LEFT JOIN choice_en st_cls   ON st_cls.name = t.sys_class_name AND st_cls.element = 'state'
                            AND st_cls.value = CAST(t.state AS VARCHAR(40))
LEFT JOIN choice_en st_base  ON st_base.name = 'task' AND st_base.element = 'state'
                            AND st_base.value = CAST(t.state AS VARCHAR(40))
WHERE t.sys_class_name IN ('incident', 'change_request', 'sc_req_item')
ORDER BY ci.name, t.opened_at DESC;
```

Performance: for "all servers" the `links` CTE scans every task. Add `WHERE t.opened_at >= <date>` to each task branch (and join `task` in the link-table branches to filter them) if you only need recent work.

### Counts per CI by task type, open vs closed

Reuse `target_ci`, `links`, `hits` from above:

```sql
SELECT
  h.ci_sys_id,
  ci.name                                            AS ci_name,
  tcls.label                                         AS task_table_label,
  COUNT(DISTINCT t.sys_id)                           AS tasks_total,
  COUNT(DISTINCT CASE WHEN t.active = true  THEN t.sys_id END) AS tasks_open,
  COUNT(DISTINCT CASE WHEN t.active = false THEN t.sys_id END) AS tasks_closed,
  COUNT(DISTINCT CASE WHEN h.link_type = 'primary'  THEN t.sys_id END) AS as_primary,
  COUNT(DISTINCT CASE WHEN h.link_type = 'affected' THEN t.sys_id END) AS as_affected,
  MAX(t.opened_at)                                   AS last_opened_at
FROM hits h
JOIN task t                  ON t.sys_id  = h.task_sys_id
JOIN cmdb_ci ci              ON ci.sys_id = h.ci_sys_id
LEFT JOIN sys_db_object tcls ON tcls.name = t.sys_class_name
WHERE t.sys_class_name IN ('incident', 'change_request', 'sc_req_item')
GROUP BY h.ci_sys_id, ci.name, tcls.label
ORDER BY tasks_open DESC, tasks_total DESC;
```

`COUNT(DISTINCT ...)` is required: one task can reach the same CI through several link types.

### Optional extension: also via relationships (one hop)

Tasks that touch a CI's **direct** neighbours in `cmdb_rel_ci`. `via_direction = 'dependent'` means the neighbour is the **parent** (it depends on / runs on the start CI, the upward direction of [09](09-impact-upward-from-ci.md)). `'dependency'` means the neighbour is the **child**. See [05](05-server-relationships.md) for the full both-ways `rel_sides` pattern and [concepts/cmdb-relationships.md](../concepts/cmdb-relationships.md) for direction rules.

```sql
-- add after hits:
neighbours AS (
  SELECT c.ci_sys_id, r.parent AS via_ci_sys_id, 'dependent'  AS via_direction, rt.name AS rel_type_name
  FROM target_ci c
  JOIN cmdb_rel_ci r        ON r.child = c.ci_sys_id
  LEFT JOIN cmdb_rel_type rt ON rt.sys_id = r.type
  UNION ALL
  SELECT c.ci_sys_id, r.child, 'dependency', rt.name
  FROM target_ci c
  JOIN cmdb_rel_ci r        ON r.parent = c.ci_sys_id
  LEFT JOIN cmdb_rel_type rt ON rt.sys_id = r.type
),
related_hits AS (
  SELECT DISTINCT n.ci_sys_id, n.via_ci_sys_id, n.via_direction, n.rel_type_name,
         l.task_sys_id, l.link_type
  FROM neighbours n
  JOIN links l ON l.ci_sys_id = n.via_ci_sys_id
)
SELECT rh.ci_sys_id, rh.via_ci_sys_id, via.name AS via_ci_name, rh.via_direction, rh.rel_type_name,
       rh.link_type, t.sys_id AS task_sys_id, t.number, t.sys_class_name AS task_table,
       t.active, t.opened_at, t.closed_at, t.short_description
FROM related_hits rh
JOIN task t     ON t.sys_id   = rh.task_sys_id
JOIN cmdb_ci via ON via.sys_id = rh.via_ci_sys_id
WHERE t.sys_class_name IN ('incident', 'change_request', 'sc_req_item');
```

REST equivalent: read `cmdb_rel_ci?sysparm_query=child=<ci>^ORparent=<ci>&sysparm_fields=parent,child,type`, collect the other side's sys_ids, then run steps 1–4 with `IN<neighbour ids>`. Filter the relationship type (for example `Runs on::Runs`, `Depends on::Used by`) to avoid pulling in every IP address and NIC.

### Replicator notes

- The SQL needs `task` to hold all task rows (single-table or both layouts). If you only have per-class tables, replace `task` with `SELECT ... FROM incident UNION ALL SELECT ... FROM change_request UNION ALL SELECT ... FROM sc_req_item` exposing the same columns.
- `active` may arrive as `0/1` or `'true'/'false'`. Adjust the predicates.
- `dv_state` / `dv_sys_class_name` columns, if present, replace the `sys_choice` / `sys_db_object` joins.

## Notes / pitfalls

- **Check every path.** An empty `task.cmdb_ci` doesn't mean no tasks: the CI may be only in `task_ci` or `task_cmdb_ci_service`. A service CI usually shows up as `impacted_service`, a server as `primary` or `affected`.
- **Open vs closed.** Use `active`. `closed_at` is empty for open tasks and may also be empty for canceled ones. Resolved incidents are still `active = true` until Closed (general platform knowledge, verify on instance).
- **Requested items** rarely carry CIs. `configuration_item` (inferred) is the usual place; `task_ci` is used only if `sc_req_item` is added to `com.snc.task.associate_ci`.
- **Relationship hop explodes fast.** One server can have hundreds of neighbours (IPs, NICs, file systems). Filter by relationship type or neighbour class.

## Gaps

- No `change_task`, `sc_task`, `problem` or `incident_task` here. `change_task.cmdb_ci` is in schema/ and can be added as another `UNION ALL` branch; `problem` and `incident_task` are not in schema/.
- `task_cmdb_ci_business_app` (business application related list) is not included. Its app column is inferred (`business_application`).
- `sys_choice` and `sys_db_object` are platform metadata tables, not covered by schema/.
