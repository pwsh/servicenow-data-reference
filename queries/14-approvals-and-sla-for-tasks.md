---
title: "Approvals and SLAs per change / requested item, with the CI; reverse: CIs with the most breached SLAs"
kind: query
release: brazil
base_table: task
tags: [approval, sysapproval_approver, sla, task_sla, contract_sla, has_breached, planned_end_time, change_request, sc_req_item, breached-by-ci, choice-labels]
uses:
  - task.sys_id
  - task.number
  - task.sys_class_name
  - task.short_description
  - task.state
  - task.active
  - task.approval
  - task.opened_at
  - task.cmdb_ci
  - change_request.sys_id
  - change_request.number
  - change_request.short_description
  - change_request.state
  - change_request.approval
  - change_request.cmdb_ci
  - sysapproval_approver.sys_id
  - sysapproval_approver.sysapproval
  - sysapproval_approver.approver
  - sysapproval_approver.group
  - sysapproval_approver.state
  - sysapproval_approver.sys_created_on
  - sysapproval_approver.sys_updated_on
  - task_sla.sys_id
  - task_sla.task
  - task_sla.sla
  - task_sla.stage
  - task_sla.has_breached
  - task_sla.start_time
  - task_sla.end_time
  - task_sla.planned_end_time
  - task_sla.percentage
  - task_sla.business_percentage
  - contract_sla.sys_id
  - contract_sla.name
  - task_ci.task
  - task_ci.ci_item
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - sys_user.sys_id
  - sys_user.name
  - sys_user.user_name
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
  - task.made_sla
  - task.sla_due
  - task_sla.time_left
  - task_sla.business_time_left
  - contract_sla.duration
  - contract_sla.schedule
  - sysapproval_approver.source_table
  - sysapproval_approver.document_id
rest_paths:
  - change_request:cmdb_ci.sys_class_name
  - sysapproval_approver:approver.user_name
  - task_sla:task.number
  - task_sla:task.sys_class_name
  - task_sla:task.active
  - task_sla:task.opened_at
  - task_sla:task.cmdb_ci
---

# Approvals and SLAs per change / requested item

**TL;DR for models:** Approvals are rows in `sysapproval_approver`, one per approver, linked to the task by **`sysapproval` = task sys_id**; `approver` → `sys_user`, `group` → `sys_user_group`, `state` (Not Yet Requested / Requested / Approved / Rejected). The rolled-up result is `task.approval`. SLAs are rows in `task_sla`, one per SLA instance, linked by **`task` → `task`**; `sla` → `contract_sla` (definition, display `name`), `stage`, `has_breached`, `planned_end_time` (= breach time, adjusted for pauses), `percentage`. Add the task's CI (`task.cmdb_ci`, plus `task_ci` for affected CIs) and keep `task_sys_id`, `number`, `ci_sys_id`. Reverse: count breached `task_sla` rows per CI. Background: [concepts/approvals-and-slas.md](../concepts/approvals-and-slas.md), [tables/sysapproval_approver.md](../tables/sysapproval_approver.md), [tables/task_sla.md](../tables/task_sla.md).

Column confidence: `sysapproval_approver.approver`, `.state`, `.sysapproval` and `task_sla.task`, `.stage`, `.has_breached`, `.start_time`, `.end_time`, `.planned_end_time`, `.percentage`, `.business_percentage` are `documented`. `task.approval` is `crosscheck`. **Inferred:** `sysapproval_approver.group`, `task_sla.sla`, all `contract_sla` columns, `sc_req_item.requested_for`, `task_ci.task`. Stored choice values (`requested`, `approved`, `in_progress`, …) are inferred; the labels are documented.

## REST Table API

### A. One change: approvals

Step 1, the change and its CI:

```http
GET https://<instance>.service-now.com/api/now/table/change_request?sysparm_query=number%3DCHG0030001&sysparm_fields=sys_id,number,short_description,state,approval,cmdb_ci,cmdb_ci.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true
```

Step 2, its approvals:

```text
sysapproval=<chg_sys_id>^ORDERBYsys_updated_on
```

```http
GET https://<instance>.service-now.com/api/now/table/sysapproval_approver?sysparm_query=sysapproval%3D<chg_sys_id>%5EORDERBYsys_updated_on&sysparm_fields=sys_id,sysapproval,approver,approver.user_name,group,state,sys_created_on,sys_updated_on&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=200
```

- `approver.display_value` = approver name, `state.display_value` = "Approved" etc., `sys_updated_on` = when the decision (or last change) happened.
- For many tasks use `sysapprovalIN<id1>,<id2>`. `sysapproval` is a reference to `task` (see [tables/sysapproval_approver.md](../tables/sysapproval_approver.md)), so you can also add `sysapproval.number` and `sysapproval.sys_class_name` to `sysparm_fields`. For approvals on non-task records, use `document_id` and `source_table` instead.
- Group approvals create one row per member plus a group link (`group` is inferred).

### B. One change or RITM: SLAs

```text
task=<task_sys_id>^ORDERBYstart_time
```

```http
GET https://<instance>.service-now.com/api/now/table/task_sla?sysparm_query=task%3D<task_sys_id>%5EORDERBYstart_time&sysparm_fields=sys_id,task,task.number,sla,stage,has_breached,start_time,end_time,planned_end_time,percentage,business_percentage&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=100
```

- `sla.display_value` is the SLA definition name (`contract_sla.name`).
- `planned_end_time` is the breach time. `percentage` > 100 means breached.
- With `display_value=all`, dates come back as `{display_value: <user TZ>, value: <UTC>}`. Use `value` for comparisons.

### C. All open changes and RITMs: SLAs with the task's CI (one call)

```text
task.sys_class_nameINchange_request,sc_req_item^task.active=true^ORDERBYtask
```

```http
GET https://<instance>.service-now.com/api/now/table/task_sla?sysparm_query=task.sys_class_nameINchange_request%2Csc_req_item%5Etask.active%3Dtrue%5EORDERBYtask&sysparm_fields=task,task.number,task.sys_class_name,task.cmdb_ci,sla,stage,has_breached,planned_end_time,percentage&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

`task.cmdb_ci.value` is the `ci_sys_id` and `task.cmdb_ci.display_value` the CI name.

### D. Reverse: CIs with the most breached SLAs

```text
has_breached=true^task.cmdb_ciISNOTEMPTY^task.opened_at>=javascript:gs.daysAgoStart(90)
```

```http
GET https://<instance>.service-now.com/api/now/stats/task_sla?sysparm_query=has_breached%3Dtrue%5Etask.cmdb_ciISNOTEMPTY%5Etask.opened_at%3E%3Djavascript%3Ags.daysAgoStart(90)&sysparm_count=true&sysparm_group_by=task.cmdb_ci&sysparm_order_by=COUNT%5EDESC&sysparm_display_value=all
```

Grouping the Aggregate API by a **dot-walked** field (`task.cmdb_ci`) is not shown in the harvested docs. If it is rejected, page through `task_sla` with `sysparm_fields=task.cmdb_ci` and count client-side. This counts only the **primary** CI. For affected CIs, combine with `task_ci` (see SQL).

## Database view (sys_db_view)

View `u_task_approval_v` (approvals with approver):

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `task` | `tsk` | *(blank)* | — |
| 200 | `sysapproval_approver` | `apv` | `apv_sysapproval=tsk_sys_id` | false |
| 300 | `sys_user` | `usr` | `apv_approver=usr_sys_id` | true |
| 310 | `sys_user_group` | `grp` | `apv_group=grp_sys_id` | true |
| 400 | `cmdb_ci` | `ci` | `tsk_cmdb_ci=ci_sys_id` | true |

View `u_task_sla_ci_v` (SLAs with definition and primary CI):

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `task_sla` | `ts` | *(blank)* | — |
| 200 | `task` | `tsk` | `ts_task=tsk_sys_id` | false |
| 300 | `contract_sla` | `def` | `ts_sla=def_sys_id` | true |
| 400 | `cmdb_ci` | `ci` | `tsk_cmdb_ci=ci_sys_id` | true |

```http
GET https://<instance>.service-now.com/api/now/table/u_task_sla_ci_v?sysparm_query=tsk_sys_class_nameINchange_request%2Csc_req_item%5Etsk_active%3Dtrue%5EORDERBYtsk_number&sysparm_fields=tsk_sys_id,tsk_number,tsk_sys_class_name,def_name,ts_stage,ts_has_breached,ts_planned_end_time,ts_percentage,ci_sys_id,ci_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Breached per CI from the view: `/api/now/stats/u_task_sla_ci_v?sysparm_query=ts_has_breached%3Dtrue&sysparm_count=true&sysparm_group_by=ci_sys_id` (Aggregate API on views is unverified, as noted in [02](02-cost-center-rollup.md)).

`ts_stage`, `apv_state`, `tsk_state` are raw values in the views; `sysparm_display_value=true` gives labels.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/14-approvals-and-sla-for-tasks.md](mssql/14-approvals-and-sla-for-tasks.md), which has complete T-SQL statements.

Shared CTEs:

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
tk AS (
  SELECT t.sys_id, t.number, t.sys_class_name, t.short_description, t.state, t.approval, t.cmdb_ci
  FROM task t
  WHERE t.sys_class_name IN ('change_request', 'sc_req_item')
    AND t.active = true
)
```

### 1. Approvals per task

```sql
SELECT
  tk.sys_id                     AS task_sys_id,
  tk.number,
  tcls.label                    AS task_table_label,
  tk.cmdb_ci                    AS ci_sys_id,
  ci.name                       AS ci_name,
  ap_roll.label                 AS task_approval_label,      -- rolled-up task.approval
  a.sys_id                      AS approval_sys_id,
  u.name                        AS approver_name,
  u.user_name                   AS approver_user_name,
  g.name                        AS approval_group_name,
  a.state                       AS approval_state_value,
  apst.label                    AS approval_state_label,
  a.sys_created_on              AS requested_at,
  a.sys_updated_on              AS updated_at
FROM tk
JOIN sysapproval_approver a  ON a.sysapproval = tk.sys_id
LEFT JOIN sys_user u         ON u.sys_id = a.approver
LEFT JOIN sys_user_group g   ON g.sys_id = a."group"         -- GROUP is a reserved word: quote it
LEFT JOIN cmdb_ci ci         ON ci.sys_id = tk.cmdb_ci
LEFT JOIN sys_db_object tcls ON tcls.name = tk.sys_class_name
LEFT JOIN choice_en apst     ON apst.name = 'sysapproval_approver' AND apst.element = 'state'
                            AND apst.value = a.state
LEFT JOIN choice_en ap_roll  ON ap_roll.name = 'task' AND ap_roll.element = 'approval'
                            AND ap_roll.value = tk.approval
ORDER BY tk.number, a.sys_updated_on;
```

### 2. SLAs per task

```sql
SELECT
  tk.sys_id                     AS task_sys_id,
  tk.number,
  tk.cmdb_ci                    AS ci_sys_id,
  ci.name                       AS ci_name,
  s.sys_id                      AS task_sla_sys_id,
  d.name                        AS sla_name,
  s.stage                       AS stage_value,
  stg.label                     AS stage_label,
  s.has_breached,
  s.start_time,
  s.planned_end_time,                                       -- breach time
  s.end_time,
  s.percentage,
  s.business_percentage
FROM tk
JOIN task_sla s              ON s.task   = tk.sys_id
LEFT JOIN contract_sla d     ON d.sys_id = s.sla
LEFT JOIN cmdb_ci ci         ON ci.sys_id = tk.cmdb_ci
LEFT JOIN choice_en stg      ON stg.name = 'task_sla' AND stg.element = 'stage' AND stg.value = s.stage
ORDER BY tk.number, s.start_time;
```

### 3. One summary row per task

```sql
SELECT
  tk.sys_id AS task_sys_id, tk.number, tk.cmdb_ci AS ci_sys_id, ci.name AS ci_name,
  (SELECT COUNT(*) FROM sysapproval_approver a WHERE a.sysapproval = tk.sys_id AND a.state = 'requested') AS approvals_pending,
  (SELECT COUNT(*) FROM sysapproval_approver a WHERE a.sysapproval = tk.sys_id AND a.state = 'approved')  AS approvals_approved,
  (SELECT COUNT(*) FROM sysapproval_approver a WHERE a.sysapproval = tk.sys_id AND a.state = 'rejected')  AS approvals_rejected,
  (SELECT COUNT(*) FROM task_sla s WHERE s.task = tk.sys_id)                                              AS sla_count,
  (SELECT COUNT(*) FROM task_sla s WHERE s.task = tk.sys_id AND s.has_breached = true)                    AS sla_breached,
  (SELECT MIN(s.planned_end_time) FROM task_sla s
     WHERE s.task = tk.sys_id AND s.has_breached = false AND s.end_time IS NULL)                          AS next_breach_at
FROM tk
LEFT JOIN cmdb_ci ci ON ci.sys_id = tk.cmdb_ci
ORDER BY sla_breached DESC, tk.number;
```

Approval and stage values (`requested`, `approved`, `rejected`) are inferred. Check them with `SELECT DISTINCT state FROM sysapproval_approver` first.

### 4. Reverse: CIs with the most breached SLAs (primary + affected)

```sql
WITH task_cis AS (
  SELECT t.sys_id AS task_sys_id, t.cmdb_ci AS ci_sys_id, 'primary' AS link_type
  FROM task t WHERE t.cmdb_ci IS NOT NULL
  UNION
  SELECT tc.task, tc.ci_item, 'affected' FROM task_ci tc
)
SELECT
  tc.ci_sys_id,
  ci.name                                  AS ci_name,
  ccls.label                               AS ci_class_label,
  COUNT(DISTINCT s.sys_id)                 AS breached_slas,
  COUNT(DISTINCT s.task)                   AS tasks_with_breach,
  COUNT(DISTINCT CASE WHEN t.sys_class_name = 'incident'       THEN s.sys_id END) AS breached_incident_slas,
  COUNT(DISTINCT CASE WHEN t.sys_class_name = 'change_request' THEN s.sys_id END) AS breached_change_slas,
  COUNT(DISTINCT CASE WHEN t.sys_class_name = 'sc_req_item'    THEN s.sys_id END) AS breached_ritm_slas,
  MAX(s.planned_end_time)                  AS last_breach_at
FROM task_sla s
JOIN task t                  ON t.sys_id = s.task
JOIN task_cis tc             ON tc.task_sys_id = t.sys_id
JOIN cmdb_ci ci              ON ci.sys_id = tc.ci_sys_id
LEFT JOIN sys_db_object ccls ON ccls.name = ci.sys_class_name
WHERE s.has_breached = true
  AND t.opened_at >= TIMESTAMP '2026-09-01 00:00:00'
GROUP BY tc.ci_sys_id, ci.name, ccls.label
ORDER BY breached_slas DESC
FETCH FIRST 25 ROWS ONLY;            -- LIMIT 25 (Snowflake/Postgres/Databricks), TOP 25 (SQL Server)
```

### Replicator notes

- `sysapproval_approver.sysapproval` may arrive as a plain sys_id string or as a `{link, value}` JSON object. Extract the sys_id before joining.
- Booleans (`has_breached`, `active`) may be `0/1` or `'true'/'false'`.
- The column `group` is a reserved word in SQL; most replicators keep the name, so quote it (`"group"`, `[group]` or `` `group` ``).
- `task_sla` timers (`percentage`, `time_left`) are recalculated by a scheduled job on the instance; a replica shows the value at extract time.

## Notes / pitfalls

- **Approvals history.** Re-requested approvals create new rows; older rows may be `cancelled` or `not_required` (inferred values). Filter state if you only want the current round.
- **Which record is approved.** For catalog orders approvals usually sit on the **RITM**, not the REQ, unless the flow targets the request (table note).
- **SLA stages.** Labels: In progress, Paused, Completed, Cancelled, and Breached with the 2010 engine. `has_breached` is the reliable flag; the task-level `made_sla` / `sla_due` are legacy and not updated by the SLA engine.
- **Change SLAs** are less common than incident / RITM SLAs. Section 4 includes incidents for that reason.
- **Labels vs values.** Filter on `has_breached`, `stage` value, `state` value; show labels only.

## Gaps

- `sysapproval_approver.sysapproval` is a reference to `task`. Its type is inferred (general platform knowledge — verify in `sys_dictionary`). Approvals on non-task records use `document_id` + `source_table` (both inferred) instead.
- No approval "decision time" column: `sys_updated_on` is a proxy (it also changes on later edits).
- `contract_sla` holds the definition (`name`, `duration`, `schedule`, conditions, all inferred). Target / type (response vs resolution) columns are not in schema/.
- `task_sla.time_left` / `business_time_left` exist in schema/ but are not used (they are snapshots).
- `sys_choice` and `sys_db_object` are platform metadata, not covered by schema/.
