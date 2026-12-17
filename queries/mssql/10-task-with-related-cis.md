---
title: "SQL Server (T-SQL): Tasks with their CIs: primary CI, affected CIs, impacted services and service offerings (incident, change, requested item)"
kind: query
dialect: tsql
release: brazil
base_table: task
source_query: queries/10-task-with-related-cis.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Tasks with their CIs: primary CI, affected CIs, impacted services and service offerings (incident, change, requested item)

Microsoft SQL Server version of the warehouse SQL in [10-task-with-related-cis.md](../10-task-with-related-cis.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Open incidents, changes and requested items with every linked CI

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
scope AS (                      -- filter tasks FIRST: class, open/closed, date
  SELECT t.*
  FROM task t
  WHERE t.sys_class_name IN ('incident', 'change_request', 'sc_req_item')
    AND t.active = 'true'
    AND t.opened_at >= CAST('2026-09-01T00:00:00' AS datetime2(0))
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
                           AND st_cls.value = CAST(s.state AS nvarchar(40))
LEFT JOIN choice_en st_base ON st_base.name = 'task' AND st_base.element = 'state'
                           AND st_base.value = CAST(s.state AS nvarchar(40))
LEFT JOIN choice_en pr_cls  ON pr_cls.name = s.sys_class_name AND pr_cls.element = 'priority'
                           AND pr_cls.value = CAST(s.priority AS nvarchar(40))
LEFT JOIN choice_en pr_base ON pr_base.name = 'task' AND pr_base.element = 'priority'
                           AND pr_base.value = CAST(s.priority AS nvarchar(40))
ORDER BY s.number, d.link_type, ci.name;
```

## 2. Incidents only

```sql
-- incident: caller_id instead of requested_by / requested_for
WITH scope AS (
  SELECT * FROM incident WHERE active = 'true'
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
