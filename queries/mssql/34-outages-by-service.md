---
title: "SQL Server (T-SQL): Outages by service, with minutes lost and availability"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci_outage
source_query: queries/34-outages-by-service.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Outages by service, with minutes lost and availability

Microsoft SQL Server version of the warehouse SQL in [34-outages-by-service.md](../34-outages-by-service.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Every outage in the period

```sql
WITH params AS (
  SELECT CAST('2026-12-01 00:00:00' AS datetime2(0)) AS period_from,
         CAST('2027-01-01 00:00:00' AS datetime2(0)) AS period_to,
         'yes' AS include_affected
),
span AS (                                  -- a running period ends now, not in the future
  SELECT p.period_from,
         CASE WHEN SYSUTCDATETIME() < p.period_to THEN SYSUTCDATETIME() ELSE p.period_to END AS period_to
  FROM params p
),
outage_ci AS (                             -- each CI of an outage once: the main one, then the others
  SELECT mo.sys_id AS outage_id, mo.cmdb_ci AS ci_id, 'Main' AS ci_role
  FROM cmdb_ci_outage mo
  WHERE mo.cmdb_ci IS NOT NULL AND mo.cmdb_ci <> ''
  UNION
  SELECT m.outage, m.ci_item, 'Affected'
  FROM cmdb_outage_ci_mtom m
  JOIN cmdb_ci_outage ao ON ao.sys_id = m.outage
  JOIN params p          ON p.include_affected = 'yes'
  WHERE m.ci_item IS NOT NULL AND m.ci_item <> ''
    AND m.ci_item <> COALESCE(ao.cmdb_ci, '')
),
outage AS (                                -- each outage cut to the period
  SELECT o.sys_id AS outage_id, oc.ci_id, oc.ci_role, o.type AS outage_type, o.number AS outage_number,
         o.short_description, o.task_number, o.[begin] AS began_at, o.[end] AS ended_at,
         CASE WHEN o.[begin] < s.period_from THEN s.period_from ELSE o.[begin] END AS counted_from,
         CASE WHEN o.[end] IS NULL OR o.[end] > s.period_to THEN s.period_to ELSE o.[end] END AS counted_to
  FROM cmdb_ci_outage o
  JOIN outage_ci oc ON oc.outage_id = o.sys_id
  CROSS JOIN span s
  WHERE o.[begin] < s.period_to
    AND (o.[end] IS NULL OR o.[end] > s.period_from)
),
linked_task AS (
  SELECT k.outage, COUNT(DISTINCT k.task) AS linked_tasks FROM task_outage k GROUP BY k.outage
)
SELECT
  x.outage_id             AS outage_sys_id,
  x.outage_number,
  x.outage_type,
  x.short_description,
  ci.sys_id               AS ci_sys_id,
  ci.name                 AS ci_name,
  ci.sys_class_name       AS ci_class,
  x.ci_role,
  svc.name                AS parent_service_name,
  sg.name                 AS support_group_name,
  x.began_at,
  x.ended_at,
  CASE WHEN x.ended_at IS NULL THEN 'yes' ELSE 'no' END AS still_open,
  DATEDIFF(minute, x.counted_from, x.counted_to) AS minutes_in_period,
  tsk.number              AS main_task_number,
  COALESCE(lt.linked_tasks, 0) AS linked_tasks
FROM outage x
LEFT JOIN cmdb_ci ci           ON ci.sys_id = x.ci_id
LEFT JOIN service_offering so  ON so.sys_id = x.ci_id
LEFT JOIN cmdb_ci_service svc  ON svc.sys_id = so.parent
LEFT JOIN sys_user_group sg    ON sg.sys_id = ci.support_group
LEFT JOIN task tsk             ON tsk.sys_id = x.task_number
LEFT JOIN linked_task lt       ON lt.outage = x.outage_id
ORDER BY x.began_at, x.outage_number, x.ci_role DESC, ci.name;
```

## 2. Totals per service

```sql
WITH params AS (
  SELECT CAST('2026-12-01 00:00:00' AS datetime2(0)) AS period_from,
         CAST('2027-01-01 00:00:00' AS datetime2(0)) AS period_to,
         'yes' AS include_affected
),
span AS (                                  -- a running period ends now, not in the future
  SELECT p.period_from,
         CASE WHEN SYSUTCDATETIME() < p.period_to THEN SYSUTCDATETIME() ELSE p.period_to END AS period_to
  FROM params p
),
outage_ci AS (                             -- each CI of an outage once: the main one, then the others
  SELECT mo.sys_id AS outage_id, mo.cmdb_ci AS ci_id, 'Main' AS ci_role
  FROM cmdb_ci_outage mo
  WHERE mo.cmdb_ci IS NOT NULL AND mo.cmdb_ci <> ''
  UNION
  SELECT m.outage, m.ci_item, 'Affected'
  FROM cmdb_outage_ci_mtom m
  JOIN cmdb_ci_outage ao ON ao.sys_id = m.outage
  JOIN params p          ON p.include_affected = 'yes'
  WHERE m.ci_item IS NOT NULL AND m.ci_item <> ''
    AND m.ci_item <> COALESCE(ao.cmdb_ci, '')
),
outage AS (                                -- each outage cut to the period
  SELECT o.sys_id AS outage_id, oc.ci_id, oc.ci_role, o.type AS outage_type, o.number AS outage_number,
         o.short_description, o.task_number, o.[begin] AS began_at, o.[end] AS ended_at,
         CASE WHEN o.[begin] < s.period_from THEN s.period_from ELSE o.[begin] END AS counted_from,
         CASE WHEN o.[end] IS NULL OR o.[end] > s.period_to THEN s.period_to ELSE o.[end] END AS counted_to
  FROM cmdb_ci_outage o
  JOIN outage_ci oc ON oc.outage_id = o.sys_id
  CROSS JOIN span s
  WHERE o.[begin] < s.period_to
    AND (o.[end] IS NULL OR o.[end] > s.period_from)
),
linked_task AS (
  SELECT k.outage, COUNT(DISTINCT k.task) AS linked_tasks FROM task_outage k GROUP BY k.outage
),
ordered AS (
  SELECT x.*,
         MAX(x.counted_to) OVER (PARTITION BY x.ci_id, x.outage_type ORDER BY x.counted_from, x.outage_id
                                 ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS covered_to
  FROM outage x
),
piece AS (                                 -- only the part that no earlier outage covers
  SELECT d.ci_id, d.ci_role, d.outage_type, d.outage_id, d.ended_at,
         CASE WHEN d.covered_to IS NULL OR d.covered_to <= d.counted_from
                THEN DATEDIFF(minute, d.counted_from, d.counted_to)
              WHEN d.covered_to >= d.counted_to THEN 0
              ELSE DATEDIFF(minute, d.covered_to, d.counted_to) END AS new_minutes
  FROM ordered d
),
total AS (
  SELECT q.ci_id,
         SUM(CASE WHEN q.outage_type = 'outage'      THEN 1 ELSE 0 END) AS outages,
         SUM(CASE WHEN q.outage_type = 'degradation' THEN 1 ELSE 0 END) AS degradations,
         SUM(CASE WHEN q.outage_type = 'planned'     THEN 1 ELSE 0 END) AS planned_downtimes,
         SUM(CASE WHEN q.ended_at IS NULL            THEN 1 ELSE 0 END) AS still_open,
         SUM(CASE WHEN q.ci_role = 'Affected'        THEN 1 ELSE 0 END) AS as_affected_ci,
         SUM(CASE WHEN q.outage_type = 'outage'      THEN q.new_minutes ELSE 0 END) AS down_minutes,
         SUM(CASE WHEN q.outage_type = 'degradation' THEN q.new_minutes ELSE 0 END) AS degraded_minutes,
         SUM(CASE WHEN q.outage_type = 'planned'     THEN q.new_minutes ELSE 0 END) AS planned_minutes
  FROM piece q
  GROUP BY q.ci_id
)
SELECT
  ci.sys_id               AS ci_sys_id,
  ci.name                 AS ci_name,
  ci.sys_class_name       AS ci_class,
  svc.name                AS parent_service_name,
  ow.name                 AS owned_by_name,
  sg.name                 AS support_group_name,
  t.outages,
  t.degradations,
  t.planned_downtimes,
  t.still_open,
  t.as_affected_ci,
  t.down_minutes,
  t.degraded_minutes,
  t.planned_minutes,
  CAST(100.0 - 100.0 * t.down_minutes / NULLIF(DATEDIFF(minute, s.period_from, s.period_to), 0)
       AS DECIMAL(7,3))   AS availability_percent
FROM total t
CROSS JOIN span s
JOIN cmdb_ci ci                ON ci.sys_id = t.ci_id
LEFT JOIN service_offering so  ON so.sys_id = t.ci_id
LEFT JOIN cmdb_ci_service svc  ON svc.sys_id = so.parent
LEFT JOIN sys_user ow          ON ow.sys_id = ci.owned_by
LEFT JOIN sys_user_group sg    ON sg.sys_id = ci.support_group
ORDER BY t.down_minutes DESC, ci.name;
```

## Notes

- `DATEDIFF(minute, ...)` counts minute boundaries, so a result can differ by one minute from the exact length.
- Times are compared with `SYSUTCDATETIME()`, so the replica must hold UTC.
