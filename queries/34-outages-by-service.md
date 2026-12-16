---
title: "Outages by service, with minutes lost and availability"
kind: query
release: brazil
base_table: cmdb_ci_outage
tags: [outage, downtime, availability, degradation, service, service_offering, task_outage]
uses:
  - cmdb_ci_outage.sys_id
  - cmdb_ci_outage.cmdb_ci
  - cmdb_ci_outage.type
  - cmdb_ci_outage.number
  - cmdb_ci_outage.short_description
  - cmdb_ci_outage.task_number
  - cmdb_ci_outage.begin
  - cmdb_ci_outage.end
  - task_outage.outage
  - task_outage.task
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci_service.name
  - sys_user_group.name
  - task.number
  - service_offering.sys_id
  - cmdb_ci_service.sys_id
  - service_offering.parent
  - sys_user_group.sys_id
  - cmdb_ci.support_group
  - task.sys_id
  - sys_user.name
  - sys_user.sys_id
  - cmdb_ci.owned_by
  - cmdb_ci_outage.duration
rest_paths:
  - cmdb_ci_outage:cmdb_ci.name
  - cmdb_ci_outage:cmdb_ci.sys_class_name
  - cmdb_ci_outage:cmdb_ci.support_group.name
  - cmdb_ci_outage:cmdb_ci.owned_by.name
  - cmdb_ci_outage:task_number.number
  - task_outage:task.number
  - task_outage:task.sys_class_name
  - task_outage:task.short_description
---

# Outages by service: time lost and availability

**TL;DR for models:** One `cmdb_ci_outage` row is one period in which the CI in `cmdb_ci` was down (`outage`), slow (`degradation`) or in planned downtime (`planned`). An empty `end` means it is still going on. Do not add up `duration`: overlapping outages would count twice and open ones are missing. This page cuts every outage to the reporting period and counts overlapping minutes once. Key: `ci_sys_id` = the service or CI that was down.

The columns and choice values were checked on a Brazil instance. The SQL was tested on a small made-up dataset, not yet on a real replica. The REST calls have not been run.

## REST Table API

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_outage?sysparm_query=begin<2027-01-01 00:00:00^end>2026-12-01 00:00:00^ORendISEMPTY^ORDERBYbegin&sysparm_fields=sys_id,number,type,begin,end,duration,short_description,cmdb_ci,cmdb_ci.name,cmdb_ci.sys_class_name,cmdb_ci.support_group.name,cmdb_ci.owned_by.name,task_number,task_number.number&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/task_outage?sysparm_query=outageIN<outage sys_ids>&sysparm_fields=outage,task,task.number,task.sys_class_name,task.short_description&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

With `sysparm_display_value=all`, use `value` for the times: it is UTC. `display_value` is in the time zone of the API user.

## Database view (sys_db_view)

View `u_outage_ci_v`: one row per outage.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci_outage` | `otg` | *(blank)* | — |
| 200 | `cmdb_ci` | `ci` | `ci_sys_id=otg_cmdb_ci` | true |
| 300 | `sys_user_group` | `sg` | `sg_sys_id=ci_support_group` | true |

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/34-outages-by-service.md](mssql/34-outages-by-service.md), which has complete T-SQL statements.

`TIMESTAMPDIFF` works on Snowflake, Databricks and MySQL. On PostgreSQL write `EXTRACT(EPOCH FROM (b - a)) / 60` instead. `begin` and `end` are reserved words, so they are quoted. Times are UTC. `period_to` is the first moment after the period.

### Every outage in the period

```sql
WITH params AS (
  SELECT CAST('2026-12-01 00:00:00' AS TIMESTAMP) AS period_from,
         CAST('2027-01-01 00:00:00' AS TIMESTAMP) AS period_to
),
span AS (                                  -- a running period ends now, not in the future
  SELECT p.period_from,
         CASE WHEN CURRENT_TIMESTAMP < p.period_to THEN CURRENT_TIMESTAMP ELSE p.period_to END AS period_to
  FROM params p
),
outage AS (                                -- each outage cut to the period
  SELECT o.sys_id AS outage_id, o.cmdb_ci AS ci_id, o.type AS outage_type, o.number AS outage_number,
         o.short_description, o.task_number, o."begin" AS began_at, o."end" AS ended_at,
         CASE WHEN o."begin" < s.period_from THEN s.period_from ELSE o."begin" END AS counted_from,
         CASE WHEN o."end" IS NULL OR o."end" > s.period_to THEN s.period_to ELSE o."end" END AS counted_to
  FROM cmdb_ci_outage o
  CROSS JOIN span s
  WHERE o."begin" < s.period_to
    AND (o."end" IS NULL OR o."end" > s.period_from)
    AND o.cmdb_ci IS NOT NULL AND o.cmdb_ci <> ''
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
  svc.name                AS parent_service_name,
  sg.name                 AS support_group_name,
  x.began_at,
  x.ended_at,
  CASE WHEN x.ended_at IS NULL THEN 'yes' ELSE 'no' END AS still_open,
  TIMESTAMPDIFF(MINUTE, x.counted_from, x.counted_to) AS minutes_in_period,
  tsk.number              AS main_task_number,
  COALESCE(lt.linked_tasks, 0) AS linked_tasks
FROM outage x
LEFT JOIN cmdb_ci ci           ON ci.sys_id = x.ci_id
LEFT JOIN service_offering so  ON so.sys_id = x.ci_id
LEFT JOIN cmdb_ci_service svc  ON svc.sys_id = so.parent
LEFT JOIN sys_user_group sg    ON sg.sys_id = ci.support_group
LEFT JOIN task tsk             ON tsk.sys_id = x.task_number
LEFT JOIN linked_task lt       ON lt.outage = x.outage_id
ORDER BY x.began_at, x.outage_number;
```

### Totals per service

`down_minutes` counts only type `outage`. Minutes covered by two outages of the same CI count once. `availability_percent` is based on the whole calendar time of the period.

```sql
-- add after the CTEs of the first statement:
, ordered AS (
  SELECT x.*,
         MAX(x.counted_to) OVER (PARTITION BY x.ci_id, x.outage_type ORDER BY x.counted_from, x.outage_id
                                 ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS covered_to
  FROM outage x
),
piece AS (                                 -- only the part that no earlier outage covers
  SELECT d.ci_id, d.outage_type, d.outage_id, d.ended_at,
         CASE WHEN d.covered_to IS NULL OR d.covered_to <= d.counted_from
                THEN TIMESTAMPDIFF(MINUTE, d.counted_from, d.counted_to)
              WHEN d.covered_to >= d.counted_to THEN 0
              ELSE TIMESTAMPDIFF(MINUTE, d.covered_to, d.counted_to) END AS new_minutes
  FROM ordered d
),
total AS (
  SELECT q.ci_id,
         SUM(CASE WHEN q.outage_type = 'outage'      THEN 1 ELSE 0 END) AS outages,
         SUM(CASE WHEN q.outage_type = 'degradation' THEN 1 ELSE 0 END) AS degradations,
         SUM(CASE WHEN q.outage_type = 'planned'     THEN 1 ELSE 0 END) AS planned_downtimes,
         SUM(CASE WHEN q.ended_at IS NULL            THEN 1 ELSE 0 END) AS still_open,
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
  t.down_minutes,
  t.degraded_minutes,
  t.planned_minutes,
  CAST(100.0 - 100.0 * t.down_minutes / NULLIF(TIMESTAMPDIFF(MINUTE, s.period_from, s.period_to), 0)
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

## Notes / pitfalls

- **Any CI can have an outage**, not only a service. Add `ci.sys_class_name IN (...)` if you want services only, for example `cmdb_ci_service_auto`, `cmdb_ci_service_discovered` and `service_offering`.
- **Services without an outage are not in the result.** That means 100 percent only if outages are recorded reliably.
- **Availability here is calendar time.** It takes no account of agreed service hours, so it can differ from the figure in a service contract.
- **An offering and its service are separate CIs.** An outage on an offering is not added to its parent service. `parent_service_name` lets you group them, but overlapping outages of two offerings would then count twice.
- **Outage links say nothing about cause.** A linked task can be the incident, the change that caused it or the one that fixed it.

## Gaps

- One outage can affect more CIs, listed in `cmdb_outage_ci_mtom`. The columns of that table were not in any export, so it is not used here. Results cover only the main CI of each outage.
