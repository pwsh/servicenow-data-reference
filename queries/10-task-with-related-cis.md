---
title: "Tasks with their CIs: primary CI, affected CIs, impacted services and service offerings (incident, change, requested item)"
kind: query
release: brazil
base_table: task
tags: [task, incident, change_request, sc_req_item, cmdb_ci, task_ci, task_cmdb_ci_service, task_service_offering, affected-ci, impacted-services, link_type, display-values, choice-labels]
uses:
  - task.sys_id
  - task.number
  - task.sys_class_name
  - task.short_description
  - task.state
  - task.priority
  - task.active
  - task.opened_at
  - task.assignment_group
  - task.assigned_to
  - task.cmdb_ci
  - task.business_service
  - task.service_offering
  - incident.sys_id
  - incident.number
  - incident.sys_class_name
  - incident.short_description
  - incident.state
  - incident.priority
  - incident.active
  - incident.opened_at
  - incident.assignment_group
  - incident.assigned_to
  - incident.caller_id
  - incident.cmdb_ci
  - incident.business_service
  - incident.service_offering
  - change_request.sys_id
  - change_request.number
  - change_request.sys_class_name
  - change_request.short_description
  - change_request.state
  - change_request.priority
  - change_request.active
  - change_request.assignment_group
  - change_request.assigned_to
  - change_request.requested_by
  - change_request.cmdb_ci
  - change_request.business_service
  - change_request.service_offering
  - sc_req_item.sys_id
  - sc_req_item.number
  - sc_req_item.sys_class_name
  - sc_req_item.short_description
  - sc_req_item.state
  - sc_req_item.priority
  - sc_req_item.active
  - sc_req_item.assignment_group
  - sc_req_item.assigned_to
  - sc_req_item.requested_for
  - sc_req_item.cat_item
  - sc_req_item.cmdb_ci
  - sc_req_item.configuration_item
  - sc_req_item.business_service
  - sc_req_item.service_offering
  - task_ci.task
  - task_ci.ci_item
  - task_cmdb_ci_service.task
  - task_cmdb_ci_service.cmdb_ci_service
  - task_cmdb_ci_service.manually_added
  - task_service_offering.task
  - task_service_offering.service_offering
  - task_cmdb_ci_business_app.task
  - task_cmdb_ci_business_app.business_application
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - sc_cat_item.sys_id
  - sc_cat_item.name
  - sys_user.sys_id
  - sys_user.name
  - sys_user_group.sys_id
  - sys_user_group.name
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
  - incident:cmdb_ci.sys_class_name
  - change_request:cmdb_ci.sys_class_name
  - sc_req_item:cmdb_ci.sys_class_name
  - sc_req_item:configuration_item.sys_class_name
  - task:cmdb_ci.sys_class_name
  - task_ci:ci_item.sys_class_name
  - task_ci:task.sys_class_name
  - task_ci:task.active
  - task_ci:task.opened_at
  - task_cmdb_ci_service:cmdb_ci_service.sys_class_name
  - task_cmdb_ci_service:task.sys_class_name
  - task_cmdb_ci_service:task.active
  - task_service_offering:task.sys_class_name
  - task_service_offering:task.active
---

# Tasks with their related CIs (one row per task–CI pair)

**TL;DR for models:** A task can point at CIs in several places. Collect them all, then emit **one row per (task, CI, link_type)**:

| `link_type` | Source | Column → target |
|---|---|---|
| `primary` | reference on the task row | `task.cmdb_ci` → `cmdb_ci` (for requested items also `sc_req_item.configuration_item`) |
| `affected` | `task_ci` rows (Affected CIs list) | `task_ci.task` → `task`, `task_ci.ci_item` → `cmdb_ci` |
| `impacted_service` | `task_cmdb_ci_service` rows (Impacted Services/CIs list), plus `task.business_service` | `task_cmdb_ci_service.cmdb_ci_service` → `cmdb_ci_service` |
| `offering` | `task.service_offering`, plus `task_service_offering` rows | → `service_offering` (a CI class, extends `cmdb_ci_service`) |

Every row keeps `task_sys_id`, `number` and `ci_sys_id`. Everything else is a label: CI name and class label, assignment group, assigned to, caller / requested by / requested for, state label, priority label. A `link_source` column says which column or table the link came from. Background: [concepts/task-ci-links.md](../concepts/task-ci-links.md), [concepts/task-model.md](../concepts/task-model.md).

Column confidence: `task.number`, `short_description`, `state`, `priority`, `active`, `opened_at`, `assigned_to`, `cmdb_ci` and `task_ci.ci_item` are `documented`. `task.assignment_group`, `business_service`, `service_offering`, `incident.caller_id`, `change_request.requested_by` are `crosscheck`. **Inferred:** `task_ci.task`, all `task_cmdb_ci_service`, `task_service_offering` and `task_cmdb_ci_business_app` columns, and every `sc_req_item` own column (`requested_for`, `cat_item`, `configuration_item`). Verify those in `sys_dictionary`.

## REST Table API

REST has no UNION. Read the task rows once, then read each link table for the same tasks, and assemble the rows client-side. Use `sysparm_display_value=all` so every reference gives both the label (`display_value`) and the sys_id (`value`): the CI sys_id is `cmdb_ci.value`, `ci_item.value` and so on.

### A. Incident variant

Step 1, the incidents (primary CI, service, offering are on the row):

```text
active=true^opened_at>=javascript:gs.daysAgoStart(30)^ORDERBYnumber
```

```http
GET https://<instance>.service-now.com/api/now/table/incident?sysparm_query=active%3Dtrue%5Eopened_at%3E%3Djavascript%3Ags.daysAgoStart(30)%5EORDERBYnumber&sysparm_fields=sys_id,number,sys_class_name,short_description,state,priority,assignment_group,assigned_to,caller_id,cmdb_ci,cmdb_ci.sys_class_name,business_service,service_offering&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0
```

Step 2, affected CIs of the same incidents (dot-walk the filter, so no ID list is needed):

```text
task.sys_class_name=incident^task.active=true^task.opened_at>=javascript:gs.daysAgoStart(30)
```

```http
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=task.sys_class_name%3Dincident%5Etask.active%3Dtrue%5Etask.opened_at%3E%3Djavascript%3Ags.daysAgoStart(30)&sysparm_fields=sys_id,task,ci_item,ci_item.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Step 3, impacted services (same filter, other table):

```http
GET https://<instance>.service-now.com/api/now/table/task_cmdb_ci_service?sysparm_query=task.sys_class_name%3Dincident%5Etask.active%3Dtrue&sysparm_fields=sys_id,task,cmdb_ci_service,cmdb_ci_service.sys_class_name,manually_added&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Step 4, service offerings related list:

```http
GET https://<instance>.service-now.com/api/now/table/task_service_offering?sysparm_query=task.sys_class_name%3Dincident%5Etask.active%3Dtrue&sysparm_fields=sys_id,task,service_offering&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Assemble client-side, keyed on the task sys_id (`task.value` in steps 2–4 = `sys_id` in step 1):

| Output column | From |
|---|---|
| `task_sys_id`, `number`, `table_label` | step 1 `sys_id`, `number`, `sys_class_name.display_value` |
| `link_type` = `primary` | step 1 `cmdb_ci` (skip if empty) |
| `link_type` = `affected` | step 2 `ci_item` |
| `link_type` = `impacted_service` | step 3 `cmdb_ci_service`, and step 1 `business_service` |
| `link_type` = `offering` | step 1 `service_offering`, and step 4 `service_offering` |
| `ci_sys_id`, `ci_name` | the link column's `.value` and `.display_value` |
| `ci_class_label` | `cmdb_ci.sys_class_name.display_value` (step 1), `ci_item.sys_class_name.display_value` (step 2), `cmdb_ci_service.sys_class_name.display_value` (step 3) |
| `state_label`, `priority_label`, `assignment_group_name`, `assigned_to_name`, `caller_name` | step 1 `.display_value` |

De-duplicate on (`task_sys_id`, `ci_sys_id`, `link_type`): the primary CI is often also in `task_ci`, and an offering can be both on the row and in the related list. Keep it as two rows if you want both `link_type`s, or one row with a `link_types` list.

### B. Change request variant

Same four steps. Step 1 is on `change_request` and has `requested_by` instead of `caller_id`:

```http
GET https://<instance>.service-now.com/api/now/table/change_request?sysparm_query=active%3Dtrue%5EORDERBYnumber&sysparm_fields=sys_id,number,sys_class_name,short_description,state,priority,assignment_group,assigned_to,requested_by,cmdb_ci,cmdb_ci.sys_class_name,business_service,service_offering&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Steps 2–4: replace `task.sys_class_name%3Dincident` with `task.sys_class_name%3Dchange_request`. Change `state` labels come from negative values (-5 New … 0 Review, 3 Closed, 4 Canceled, see task-model.md). With `display_value=all` you get both.

### C. Requested item (RITM) variant

`sc_req_item` has its own CI column `configuration_item` (inferred) besides the inherited `cmdb_ci`. Treat both as `primary` with different `link_source`.

```http
GET https://<instance>.service-now.com/api/now/table/sc_req_item?sysparm_query=active%3Dtrue%5EORDERBYnumber&sysparm_fields=sys_id,number,sys_class_name,short_description,state,priority,assignment_group,assigned_to,requested_for,cat_item,cmdb_ci,cmdb_ci.sys_class_name,configuration_item,configuration_item.sys_class_name,business_service,service_offering&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Steps 2–4: `task.sys_class_name%3Dsc_req_item`. Affected CIs on RITMs exist only if `sc_req_item` is listed in the property `com.snc.task.associate_ci` (default `change_request,incident`), so `task_ci` is usually empty for RITMs.

### D. Generic task variant (all three classes in one call)

```text
sys_class_nameINincident,change_request,sc_req_item^active=true^ORDERBYnumber
```

```http
GET https://<instance>.service-now.com/api/now/table/task?sysparm_query=sys_class_nameINincident%2Cchange_request%2Csc_req_item%5Eactive%3Dtrue%5EORDERBYnumber&sysparm_fields=sys_id,number,sys_class_name,short_description,state,priority,assignment_group,assigned_to,cmdb_ci,cmdb_ci.sys_class_name,business_service,service_offering&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `sys_class_name.display_value` is the table label (Incident, Change Request, Requested Item). `sys_class_name.value` is the table name.
- Class-only columns (`caller_id`, `requested_by`, `requested_for`, `configuration_item`) are **not** on `task`. Fetch them with the per-table calls (A–C) for the returned sys_ids (`sys_idIN<ids>`).
- `state` labels: on the `task` table the label may come from the base `task.state` choice list rather than the class override (general platform knowledge, verify on instance). If labels look wrong, take `state.value` and map it per `sys_class_name` with `sys_choice`, or use the per-table calls.
- Steps 2–4 become `task.sys_class_nameINincident,change_request,sc_req_item^task.active=true`.

## Database view (sys_db_view)

A view cannot UNION, so build **one view per link path** and concatenate the results client-side (adding `link_type` yourself). Each view gives the CI table the prefix `ci`, so the CI key comes out as `ci_sys_id`.

View `u_task_affected_ci_v` (`link_type` = `affected`):

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `task` | `tsk` | *(blank)* | — |
| 200 | `task_ci` | `tci` | `tci_task=tsk_sys_id` | false |
| 300 | `cmdb_ci` | `ci` | `ci_sys_id=tci_ci_item` | false |
| 400 | `sys_user_group` | `ag` | `tsk_assignment_group=ag_sys_id` | true |
| 410 | `sys_user` | `asg` | `tsk_assigned_to=asg_sys_id` | true |

- `u_task_primary_ci_v` (`primary`): drop `task_ci`, and join `cmdb_ci` (prefix `ci`) with `ci_sys_id=tsk_cmdb_ci`.
- `u_task_impacted_svc_v` (`impacted_service`): `task_cmdb_ci_service` (prefix `tsv`, `tsv_task=tsk_sys_id`), then `cmdb_ci` with `ci_sys_id=tsv_cmdb_ci_service`.
- `u_task_offering_v` (`offering`): `task_service_offering` (prefix `tso`, `tso_task=tsk_sys_id`), then `cmdb_ci` with `ci_sys_id=tso_service_offering`.

```http
GET https://<instance>.service-now.com/api/now/table/u_task_affected_ci_v?sysparm_query=tsk_sys_class_nameINincident%2Cchange_request%2Csc_req_item%5Etsk_active%3Dtrue%5EORDERBYtsk_number&sysparm_fields=tsk_sys_id,tsk_number,tsk_sys_class_name,tsk_short_description,tsk_state,tsk_priority,ag_name,asg_name,ci_sys_id,ci_name,ci_sys_class_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

`tsk_state`, `tsk_priority`, `tsk_sys_class_name` and `ci_sys_class_name` are raw values in the view. `sysparm_display_value=true` turns them into labels. Caller / requested-for are not on `task`: add a left-joined `incident` (prefix `inc`, `inc_sys_id=tsk_sys_id`) plus `sys_user` (`inc_caller_id=clr_sys_id`) if you need them.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/10-task-with-related-cis.md](mssql/10-task-with-related-cis.md), which has complete T-SQL statements.

### Generic version: task + sys_class_name

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
scope AS (                      -- filter tasks FIRST: class, open/closed, date
  SELECT t.*
  FROM task t
  WHERE t.sys_class_name IN ('incident', 'change_request', 'sc_req_item')
    AND t.active = true
    AND t.opened_at >= TIMESTAMP '2026-09-01 00:00:00'
),
links AS (
  SELECT s.sys_id AS task_sys_id, s.cmdb_ci AS ci_sys_id,
         'primary' AS link_type, 'task.cmdb_ci' AS link_source
  FROM scope s WHERE s.cmdb_ci IS NOT NULL
  UNION ALL
  SELECT r.sys_id, r.configuration_item, 'primary', 'sc_req_item.configuration_item'
  FROM sc_req_item r JOIN scope s ON s.sys_id = r.sys_id
  WHERE r.configuration_item IS NOT NULL
  UNION ALL
  SELECT tc.task, tc.ci_item, 'affected', 'task_ci'
  FROM task_ci tc JOIN scope s ON s.sys_id = tc.task
  UNION ALL
  SELECT ts.task, ts.cmdb_ci_service, 'impacted_service', 'task_cmdb_ci_service'
  FROM task_cmdb_ci_service ts JOIN scope s ON s.sys_id = ts.task
  UNION ALL
  SELECT s.sys_id, s.business_service, 'impacted_service', 'task.business_service'
  FROM scope s WHERE s.business_service IS NOT NULL
  UNION ALL
  SELECT s.sys_id, s.service_offering, 'offering', 'task.service_offering'
  FROM scope s WHERE s.service_offering IS NOT NULL
  UNION ALL
  SELECT tso.task, tso.service_offering, 'offering', 'task_service_offering'
  FROM task_service_offering tso JOIN scope s ON s.sys_id = tso.task
  -- Optional: business applications related list
  -- UNION ALL
  -- SELECT tba.task, tba.business_application, 'business_app', 'task_cmdb_ci_business_app'
  -- FROM task_cmdb_ci_business_app tba JOIN scope s ON s.sys_id = tba.task
),
dedup AS (                      -- same CI via the same link_type twice → one row
  SELECT task_sys_id, ci_sys_id, link_type, MIN(link_source) AS link_source
  FROM links
  GROUP BY task_sys_id, ci_sys_id, link_type
)
SELECT
  s.sys_id                                AS task_sys_id,
  s.number,
  s.sys_class_name                        AS task_table,
  tcls.label                              AS task_table_label,
  s.short_description,
  COALESCE(st_cls.label, st_base.label)   AS state_label,
  COALESCE(pr_cls.label, pr_base.label)   AS priority_label,
  ag.name                                 AS assignment_group_name,
  asg.name                                AS assigned_to_name,
  COALESCE(clr.name, rqf.name, rqb.name)  AS caller_or_requester_name,
  d.link_type,
  d.link_source,
  d.ci_sys_id,
  ci.name                                 AS ci_name,
  ci.sys_class_name                       AS ci_class,
  ccls.label                              AS ci_class_label,
  cat.name                                AS catalog_item_name   -- RITM only
FROM dedup d
JOIN scope s                ON s.sys_id   = d.task_sys_id
LEFT JOIN cmdb_ci ci        ON ci.sys_id  = d.ci_sys_id
LEFT JOIN sys_db_object ccls ON ccls.name = ci.sys_class_name
LEFT JOIN sys_db_object tcls ON tcls.name = s.sys_class_name
LEFT JOIN sys_user_group ag ON ag.sys_id  = s.assignment_group
LEFT JOIN sys_user asg      ON asg.sys_id = s.assigned_to
-- class-only columns: left join each class table on the same sys_id
LEFT JOIN incident inc        ON inc.sys_id = s.sys_id
LEFT JOIN sys_user clr        ON clr.sys_id = inc.caller_id
LEFT JOIN change_request chg  ON chg.sys_id = s.sys_id
LEFT JOIN sys_user rqb        ON rqb.sys_id = chg.requested_by
LEFT JOIN sc_req_item ritm    ON ritm.sys_id = s.sys_id
LEFT JOIN sys_user rqf        ON rqf.sys_id = ritm.requested_for
LEFT JOIN sc_cat_item cat     ON cat.sys_id = ritm.cat_item
-- state/priority labels: class override first (name = incident / change_request / sc_req_item), then task
LEFT JOIN choice_en st_cls  ON st_cls.name = s.sys_class_name AND st_cls.element = 'state'
                           AND st_cls.value = CAST(s.state AS VARCHAR(40))
LEFT JOIN choice_en st_base ON st_base.name = 'task' AND st_base.element = 'state'
                           AND st_base.value = CAST(s.state AS VARCHAR(40))
LEFT JOIN choice_en pr_cls  ON pr_cls.name = s.sys_class_name AND pr_cls.element = 'priority'
                           AND pr_cls.value = CAST(s.priority AS VARCHAR(40))
LEFT JOIN choice_en pr_base ON pr_base.name = 'task' AND pr_base.element = 'priority'
                           AND pr_base.value = CAST(s.priority AS VARCHAR(40))
ORDER BY s.number, d.link_type, ci.name;
```

### Per-table variants

Swap `task` for the class table and keep the class-only people column. Incident:

```sql
-- incident: caller_id instead of requested_by / requested_for
WITH scope AS (
  SELECT * FROM incident WHERE active = true
),
links AS (
  SELECT sys_id AS task_sys_id, cmdb_ci AS ci_sys_id, 'primary' AS link_type FROM scope WHERE cmdb_ci IS NOT NULL
  UNION ALL SELECT tc.task, tc.ci_item, 'affected' FROM task_ci tc JOIN scope s ON s.sys_id = tc.task
  UNION ALL SELECT ts.task, ts.cmdb_ci_service, 'impacted_service' FROM task_cmdb_ci_service ts JOIN scope s ON s.sys_id = ts.task
  UNION ALL SELECT sys_id, service_offering, 'offering' FROM scope WHERE service_offering IS NOT NULL
  UNION ALL SELECT tso.task, tso.service_offering, 'offering' FROM task_service_offering tso JOIN scope s ON s.sys_id = tso.task
)
SELECT DISTINCT
  s.sys_id AS task_sys_id, s.number, l.link_type, l.ci_sys_id,
  ci.name AS ci_name, ccls.label AS ci_class_label,
  ag.name AS assignment_group_name, asg.name AS assigned_to_name, clr.name AS caller_name,
  s.state AS state_value, s.priority AS priority_value      -- labels: join choice_en as above with name = 'incident'
FROM links l
JOIN scope s                 ON s.sys_id   = l.task_sys_id
LEFT JOIN cmdb_ci ci         ON ci.sys_id  = l.ci_sys_id
LEFT JOIN sys_db_object ccls ON ccls.name  = ci.sys_class_name
LEFT JOIN sys_user_group ag  ON ag.sys_id  = s.assignment_group
LEFT JOIN sys_user asg       ON asg.sys_id = s.assigned_to
LEFT JOIN sys_user clr       ON clr.sys_id = s.caller_id;
```

- **change_request:** `FROM change_request`, people column `requested_by`, choice `name = 'change_request'`.
- **sc_req_item:** `FROM sc_req_item`, people column `requested_for`, add `UNION ALL SELECT sys_id, configuration_item, 'primary' FROM scope WHERE configuration_item IS NOT NULL`, catalog item via `LEFT JOIN sc_cat_item cat ON cat.sys_id = s.cat_item`, choice `name = 'sc_req_item'`.

### Replicator notes

- **Per-class tables vs one `task` table.** Some replicators write `incident`, `change_request`, `sc_req_item` with all inherited columns; others write only `task` (with every column, discriminated by `sys_class_name`); others write both, where the class table holds only its own columns plus `sys_id`. The generic version needs `task` to hold every task row and joins the class tables only for class-only columns, so it works in all three layouts.
- **Glommed columns.** On the platform, class-only columns can be stored in shared physical columns of the flattened `task` table (see [concepts/table-inheritance-and-storage.md](../concepts/table-inheritance-and-storage.md)). Replicators export the logical names. Don't read physical column names.
- **`dv_` columns.** If your replicator adds `dv_state`, `dv_priority`, `dv_assignment_group` … use them for labels and drop the `sys_choice` / lookup joins, but keep the raw columns for filters.
- **JSON references.** `{"link": ..., "value": ...}` → extract `value` before joining.

## Notes / pitfalls

- **One task, many rows.** A task with one primary CI, three affected CIs and one service gives five rows. Count tasks with `COUNT(DISTINCT task_sys_id)`.
- **Primary CI in `task_ci`.** The primary CI is often also an affected CI (business rules may copy it, general platform knowledge, verify on instance). Keep both rows, or collapse on (`task_sys_id`, `ci_sys_id`) with a list of link types.
- **`task_cmdb_ci_service.cmdb_ci_service` may hold any CI**, not only services (table note). `manually_added = false` rows come from *Refresh Impacted Services*.
- **Offering is a CI.** `service_offering` extends `cmdb_ci_service` → `cmdb_ci`, so its sys_id joins to `cmdb_ci` and its class label is "Service Offering".
- **State numbers differ per class.** Never compare `state` across classes. Use `active` for open/closed, and map labels per `sys_class_name`.
- **Filter on values.** `sys_class_name`, `active`, sys_ids. Display only the labels.

## Gaps

- `task_cmdb_ci_business_app` column for the app is `business_application` in schema/; [concepts/task-ci-links.md](../concepts/task-ci-links.md) calls it `business_app`. Both are inferred. Verify before using the optional branch.
- `change_task.cmdb_ci`, `problem` and `incident_task` links are not covered (problem and incident_task are not in schema/).
- No column tells *why* a CI is affected (role, impact level). The HAM columns `asset_action` / `swapped_ci` that some sources list are not on a base instance.
- `sys_choice` and `sys_db_object` columns are platform metadata, not covered by schema/.
