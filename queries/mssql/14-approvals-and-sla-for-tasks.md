---
title: "SQL Server (T-SQL): Approvals and SLAs per change / requested item, with the CI; reverse: CIs with the most breached SLAs"
kind: query
dialect: tsql
release: brazil
base_table: task
source_query: queries/14-approvals-and-sla-for-tasks.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Approvals and SLAs per change / requested item, with the CI; reverse: CIs with the most breached SLAs

Microsoft SQL Server version of the warehouse SQL in [14-approvals-and-sla-for-tasks.md](../14-approvals-and-sla-for-tasks.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Approvals per task

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
tk AS (
  SELECT t.sys_id, t.number, t.sys_class_name, t.short_description, t.state, t.approval, t.cmdb_ci
  FROM task t
  WHERE t.sys_class_name IN ('change_request', 'sc_req_item')
    AND t.active = 'true'
)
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
LEFT JOIN sys_user_group g   ON g.sys_id = a.[group]         -- GROUP is a reserved word: quote it
LEFT JOIN cmdb_ci ci         ON ci.sys_id = tk.cmdb_ci
LEFT JOIN sys_db_object tcls ON tcls.name = tk.sys_class_name
LEFT JOIN choice_en apst     ON apst.name = 'sysapproval_approver' AND apst.element = 'state'
                            AND apst.value = a.state
LEFT JOIN choice_en ap_roll  ON ap_roll.name = 'task' AND ap_roll.element = 'approval'
                            AND ap_roll.value = tk.approval
ORDER BY tk.number, a.sys_updated_on;
```

## 2. SLAs per task

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
tk AS (
  SELECT t.sys_id, t.number, t.sys_class_name, t.short_description, t.state, t.approval, t.cmdb_ci
  FROM task t
  WHERE t.sys_class_name IN ('change_request', 'sc_req_item')
    AND t.active = 'true'
)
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

## 3. Counts per task

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
tk AS (
  SELECT t.sys_id, t.number, t.sys_class_name, t.short_description, t.state, t.approval, t.cmdb_ci
  FROM task t
  WHERE t.sys_class_name IN ('change_request', 'sc_req_item')
    AND t.active = 'true'
)
SELECT
  tk.sys_id AS task_sys_id, tk.number, tk.cmdb_ci AS ci_sys_id, ci.name AS ci_name,
  (SELECT COUNT(*) FROM sysapproval_approver a WHERE a.sysapproval = tk.sys_id AND a.state = 'requested') AS approvals_pending,
  (SELECT COUNT(*) FROM sysapproval_approver a WHERE a.sysapproval = tk.sys_id AND a.state = 'approved')  AS approvals_approved,
  (SELECT COUNT(*) FROM sysapproval_approver a WHERE a.sysapproval = tk.sys_id AND a.state = 'rejected')  AS approvals_rejected,
  (SELECT COUNT(*) FROM task_sla s WHERE s.task = tk.sys_id)                                              AS sla_count,
  (SELECT COUNT(*) FROM task_sla s WHERE s.task = tk.sys_id AND s.has_breached = 'true')                    AS sla_breached,
  (SELECT MIN(s.planned_end_time) FROM task_sla s
     WHERE s.task = tk.sys_id AND s.has_breached = 'false' AND s.end_time IS NULL)                          AS next_breach_at
FROM tk
LEFT JOIN cmdb_ci ci ON ci.sys_id = tk.cmdb_ci
ORDER BY sla_breached DESC, tk.number;
```

## 4. CIs with the most breached SLAs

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
WHERE s.has_breached = 'true'
  AND t.opened_at >= CAST('2026-09-01T00:00:00' AS datetime2(0))
GROUP BY tc.ci_sys_id, ci.name, ccls.label
ORDER BY breached_slas DESC
OFFSET 0 ROWS FETCH NEXT 25 ROWS ONLY;
```
