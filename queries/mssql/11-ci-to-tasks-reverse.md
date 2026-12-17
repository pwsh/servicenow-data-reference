---
title: "SQL Server (T-SQL): CI → tasks (reverse): every incident, change and requested item touching a CI, with counts per CI"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci
source_query: queries/11-ci-to-tasks-reverse.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): CI → tasks (reverse): every incident, change and requested item touching a CI, with counts per CI

Microsoft SQL Server version of the warehouse SQL in [11-ci-to-tasks-reverse.md](../11-ci-to-tasks-reverse.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Tasks per CI

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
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
  CASE WHEN t.active = 'true' THEN 'open' ELSE 'closed' END AS open_closed,
  t.opened_at,
  t.closed_at,
  t.short_description
FROM hits h
JOIN task t                  ON t.sys_id   = h.task_sys_id
JOIN cmdb_ci ci              ON ci.sys_id  = h.ci_sys_id
LEFT JOIN sys_db_object ccls ON ccls.name  = ci.sys_class_name
LEFT JOIN sys_db_object tcls ON tcls.name  = t.sys_class_name
LEFT JOIN choice_en st_cls   ON st_cls.name = t.sys_class_name AND st_cls.element = 'state'
                            AND st_cls.value = CAST(t.state AS nvarchar(40))
LEFT JOIN choice_en st_base  ON st_base.name = 'task' AND st_base.element = 'state'
                            AND st_base.value = CAST(t.state AS nvarchar(40))
WHERE t.sys_class_name IN ('incident', 'change_request', 'sc_req_item')
ORDER BY ci.name, t.opened_at DESC;
```

## 2. Counts per CI and task type

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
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
  ci.name                                            AS ci_name,
  tcls.label                                         AS task_table_label,
  COUNT(DISTINCT t.sys_id)                           AS tasks_total,
  COUNT(DISTINCT CASE WHEN t.active = 'true'  THEN t.sys_id END) AS tasks_open,
  COUNT(DISTINCT CASE WHEN t.active = 'false' THEN t.sys_id END) AS tasks_closed,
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

## 3. Tasks on related CIs, one hop

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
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
),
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
