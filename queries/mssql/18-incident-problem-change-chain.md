---
title: "SQL Server (T-SQL): Root-cause chain: incident → problem → fixing change → change CIs, plus changes that caused incidents (incident.caused_by)"
kind: query
dialect: tsql
release: brazil
base_table: incident
source_query: queries/18-incident-problem-change-chain.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Root-cause chain: incident → problem → fixing change → change CIs, plus changes that caused incidents (incident.caused_by)

Microsoft SQL Server version of the warehouse SQL in [18-incident-problem-change-chain.md](../18-incident-problem-change-chain.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Incident to problem to fixing change

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
inc AS (                                     -- pick ONE filter
  SELECT i.* FROM incident i
  WHERE i.opened_at >= CAST('2026-09-01T00:00:00' AS datetime2(0))
  -- WHERE i.number = 'INC0010001'
),
inc_prb AS (                                 -- incident → problem, all three links
  -- incident.problem_id: added by the ITSM apps; drop this branch if the column is missing
  SELECT i.sys_id AS incident_sys_id, i.problem_id AS problem_sys_id,
         'incident.problem_id' AS problem_link_source
  FROM inc i JOIN problem p ON p.sys_id = i.problem_id
  UNION ALL
  SELECT p.first_reported_by_task, p.sys_id, 'problem.first_reported_by_task'
  FROM problem p JOIN inc i ON i.sys_id = p.first_reported_by_task
  UNION ALL
  SELECT i.sys_id, i.parent, 'incident.parent'
  FROM inc i JOIN problem p ON p.sys_id = i.parent
),
fix_changes AS (                             -- problem → change, both mechanisms
  SELECT p.sys_id AS problem_sys_id, p.rfc AS change_sys_id, 'problem.rfc' AS fix_link_source
  FROM problem p WHERE p.rfc IS NOT NULL
  UNION ALL
  SELECT c.parent, c.sys_id, 'change_request.parent'           -- related list; verified in data
  FROM change_request c JOIN problem p ON p.sys_id = c.parent
),
chain AS (
  SELECT ip.incident_sys_id, ip.problem_sys_id, ip.problem_link_source,
         fc.change_sys_id AS fix_change_sys_id, fc.fix_link_source
  FROM inc_prb ip
  LEFT JOIN fix_changes fc ON fc.problem_sys_id = ip.problem_sys_id
  UNION ALL
  -- incident.rfc: direct fix change, no problem hop (added by the ITSM apps; drop if missing)
  SELECT i.sys_id, CAST(NULL AS nvarchar(32)), CAST(NULL AS nvarchar(40)), i.rfc, 'incident.rfc'
  FROM inc i WHERE i.rfc IS NOT NULL
)
SELECT
  i.sys_id                                   AS task_sys_id,
  i.number                                   AS incident_number,
  COALESCE(ist.label, ist_task.label)        AS incident_state_label,
  i.opened_at                                AS incident_opened_at,
  i.resolved_at                              AS incident_resolved_at,
  i.closed_at                                AS incident_closed_at,
  i.cmdb_ci                                  AS ci_sys_id,
  ici.name                                   AS ci_name,
  ch.problem_link_source,
  p.sys_id                                   AS problem_sys_id,
  p.number                                   AS problem_number,
  COALESCE(pst.label, plg.label)             AS problem_state_label,
  prc.label                                  AS problem_resolution_code_label,
  p.known_error,
  p.opened_at                                AS problem_opened_at,
  p.resolved_at                              AS problem_resolved_at,
  ch.fix_link_source,
  fx.sys_id                                  AS fix_change_sys_id,
  fx.number                                  AS fix_change_number,
  fxt.label                                  AS fix_change_type_label,
  fst.label                                  AS fix_change_state_label,
  fx.start_date                              AS fix_planned_start,
  fx.end_date                                AS fix_planned_end,
  fx.closed_at                               AS fix_closed_at,
  fx.close_code                              AS fix_close_code,
  CASE WHEN fx.sys_id IS NULL THEN NULL
       WHEN fx.state = 3 AND fx.active = 'false' THEN 'closed'
       WHEN fx.state = 4 THEN 'canceled'
       WHEN fx.active = 'true' THEN 'open'
       ELSE 'other' END                      AS fix_change_outcome,
  fx.cmdb_ci                                 AS fix_change_ci_sys_id,
  fci.name                                   AS fix_change_ci_name
FROM chain ch
JOIN inc i                    ON i.sys_id    = ch.incident_sys_id
LEFT JOIN cmdb_ci ici         ON ici.sys_id  = i.cmdb_ci
LEFT JOIN problem p           ON p.sys_id    = ch.problem_sys_id
LEFT JOIN change_request fx   ON fx.sys_id   = ch.fix_change_sys_id
LEFT JOIN cmdb_ci fci         ON fci.sys_id  = fx.cmdb_ci
LEFT JOIN choice_en ist       ON ist.name = 'incident' AND ist.element = 'state'
                             AND ist.value = CAST(i.state AS nvarchar(40))
LEFT JOIN choice_en ist_task  ON ist_task.name = 'task' AND ist_task.element = 'state'
                             AND ist_task.value = CAST(i.state AS nvarchar(40))
LEFT JOIN choice_en pst       ON pst.name = 'problem' AND pst.element = 'state'
                             AND pst.value = CAST(p.state AS nvarchar(40))
LEFT JOIN choice_en plg       ON plg.name = 'problem' AND plg.element = 'problem_state'
                             AND plg.value = CAST(p.problem_state AS nvarchar(40))
LEFT JOIN choice_en prc       ON prc.name = 'problem' AND prc.element = 'resolution_code'
                             AND prc.value = p.resolution_code
LEFT JOIN choice_en fst       ON fst.name = 'change_request' AND fst.element = 'state'
                             AND fst.value = CAST(fx.state AS nvarchar(40))
LEFT JOIN choice_en fxt       ON fxt.name = 'change_request' AND fxt.element = 'type'
                             AND fxt.value = fx.type
ORDER BY i.number, p.number, ch.fix_link_source, fx.number;
```

## 2. CIs of the fixing changes

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
inc AS (                                     -- pick ONE filter
  SELECT i.* FROM incident i
  WHERE i.opened_at >= CAST('2026-09-01T00:00:00' AS datetime2(0))
  -- WHERE i.number = 'INC0010001'
),
inc_prb AS (                                 -- incident → problem, all three links
  -- incident.problem_id: added by the ITSM apps; drop this branch if the column is missing
  SELECT i.sys_id AS incident_sys_id, i.problem_id AS problem_sys_id,
         'incident.problem_id' AS problem_link_source
  FROM inc i JOIN problem p ON p.sys_id = i.problem_id
  UNION ALL
  SELECT p.first_reported_by_task, p.sys_id, 'problem.first_reported_by_task'
  FROM problem p JOIN inc i ON i.sys_id = p.first_reported_by_task
  UNION ALL
  SELECT i.sys_id, i.parent, 'incident.parent'
  FROM inc i JOIN problem p ON p.sys_id = i.parent
),
fix_changes AS (                             -- problem → change, both mechanisms
  SELECT p.sys_id AS problem_sys_id, p.rfc AS change_sys_id, 'problem.rfc' AS fix_link_source
  FROM problem p WHERE p.rfc IS NOT NULL
  UNION ALL
  SELECT c.parent, c.sys_id, 'change_request.parent'           -- related list; verified in data
  FROM change_request c JOIN problem p ON p.sys_id = c.parent
),
chain AS (
  SELECT ip.incident_sys_id, ip.problem_sys_id, ip.problem_link_source,
         fc.change_sys_id AS fix_change_sys_id, fc.fix_link_source
  FROM inc_prb ip
  LEFT JOIN fix_changes fc ON fc.problem_sys_id = ip.problem_sys_id
  UNION ALL
  -- incident.rfc: direct fix change, no problem hop (added by the ITSM apps; drop if missing)
  SELECT i.sys_id, CAST(NULL AS nvarchar(32)), CAST(NULL AS nvarchar(40)), i.rfc, 'incident.rfc'
  FROM inc i WHERE i.rfc IS NOT NULL
),
chain_changes AS (
  SELECT DISTINCT fix_change_sys_id AS change_sys_id, 'fix' AS change_role
  FROM chain WHERE fix_change_sys_id IS NOT NULL
),
change_cis AS (
  SELECT c.sys_id AS change_sys_id, c.cmdb_ci AS ci_sys_id, 'primary' AS link_type
  FROM change_request c JOIN chain_changes cc ON cc.change_sys_id = c.sys_id
  WHERE c.cmdb_ci IS NOT NULL
  UNION
  SELECT tc.task, tc.ci_item, 'affected'
  FROM task_ci tc JOIN chain_changes cc ON cc.change_sys_id = tc.task
)
SELECT cc.change_role,
       c.sys_id     AS change_sys_id,
       c.number     AS change_number,
       c.active,
       c.closed_at,
       x.link_type,
       x.ci_sys_id,
       ci.name      AS ci_name,
       ccls.label   AS ci_class_label
FROM chain_changes cc
JOIN change_request c         ON c.sys_id   = cc.change_sys_id
JOIN change_cis x             ON x.change_sys_id = c.sys_id
LEFT JOIN cmdb_ci ci          ON ci.sys_id  = x.ci_sys_id
LEFT JOIN sys_db_object ccls  ON ccls.name  = ci.sys_class_name
ORDER BY cc.change_role, c.number, x.link_type, ci.name;
```

## 3. Changes that caused incidents

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
inc_chg AS (
  SELECT i.sys_id AS incident_sys_id, i.caused_by AS change_sys_id,
         'incident.caused_by' AS change_link_source
  FROM incident i
  WHERE i.caused_by IS NOT NULL
)
SELECT
  c.sys_id                                                     AS change_sys_id,
  c.number                                                     AS change_number,
  x.change_link_source,
  ct.label                                                     AS change_type_label,
  cs.label                                                     AS change_state_label,
  c.start_date                                                 AS planned_start,
  c.end_date                                                   AS planned_end,
  c.closed_at,
  c.close_code,
  ag.name                                                      AS change_assignment_group,
  c.cmdb_ci                                                    AS ci_sys_id,
  ci.name                                                      AS ci_name,
  COUNT(DISTINCT i.sys_id)                                     AS incidents_caused,
  COUNT(DISTINCT CASE WHEN i.active = 'true' THEN i.sys_id END)  AS incidents_caused_open,
  MIN(i.opened_at)                                             AS first_incident_opened_at,
  MIN(i.number)                                                AS sample_incident_number
FROM inc_chg x
JOIN change_request c        ON c.sys_id  = x.change_sys_id
JOIN incident i              ON i.sys_id  = x.incident_sys_id
LEFT JOIN cmdb_ci ci         ON ci.sys_id = c.cmdb_ci
LEFT JOIN sys_user_group ag  ON ag.sys_id = c.assignment_group
LEFT JOIN choice_en cs       ON cs.name = 'change_request' AND cs.element = 'state'
                            AND cs.value = CAST(c.state AS nvarchar(40))
LEFT JOIN choice_en ct       ON ct.name = 'change_request' AND ct.element = 'type'
                            AND ct.value = c.type
WHERE i.opened_at >= CAST('2026-09-01T00:00:00' AS datetime2(0))
GROUP BY c.sys_id, c.number, x.change_link_source, ct.label, cs.label, c.start_date, c.end_date,
         c.closed_at, c.close_code, ag.name, c.cmdb_ci, ci.name
ORDER BY incidents_caused DESC, c.number;
```

## 4. Fallback without caused_by: changes linked by task.parent (unverified)

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
inc_chg AS (
  SELECT c.parent AS incident_sys_id, c.sys_id AS change_sys_id,
         'change_request.parent' AS change_link_source        -- change is a child of the incident
  FROM change_request c JOIN incident i ON i.sys_id = c.parent
  UNION ALL
  SELECT i.sys_id, i.parent, 'incident.parent'                  -- incident is a child of the change
  FROM incident i JOIN change_request c ON c.sys_id = i.parent
)
SELECT
  c.sys_id                                                     AS change_sys_id,
  c.number                                                     AS change_number,
  x.change_link_source,
  ct.label                                                     AS change_type_label,
  cs.label                                                     AS change_state_label,
  c.start_date                                                 AS planned_start,
  c.end_date                                                   AS planned_end,
  c.closed_at,
  c.close_code,
  ag.name                                                      AS change_assignment_group,
  c.cmdb_ci                                                    AS ci_sys_id,
  ci.name                                                      AS ci_name,
  COUNT(DISTINCT i.sys_id)                                     AS incidents_caused,
  COUNT(DISTINCT CASE WHEN i.active = 'true' THEN i.sys_id END)  AS incidents_caused_open,
  MIN(i.opened_at)                                             AS first_incident_opened_at,
  MIN(i.number)                                                AS sample_incident_number
FROM inc_chg x
JOIN change_request c        ON c.sys_id  = x.change_sys_id
JOIN incident i              ON i.sys_id  = x.incident_sys_id
LEFT JOIN cmdb_ci ci         ON ci.sys_id = c.cmdb_ci
LEFT JOIN sys_user_group ag  ON ag.sys_id = c.assignment_group
LEFT JOIN choice_en cs       ON cs.name = 'change_request' AND cs.element = 'state'
                            AND cs.value = CAST(c.state AS nvarchar(40))
LEFT JOIN choice_en ct       ON ct.name = 'change_request' AND ct.element = 'type'
                            AND ct.value = c.type
WHERE i.opened_at >= CAST('2026-09-01T00:00:00' AS datetime2(0))
GROUP BY c.sys_id, c.number, x.change_link_source, ct.label, cs.label, c.start_date, c.end_date,
         c.closed_at, c.close_code, ag.name, c.cmdb_ci, ci.name
ORDER BY incidents_caused DESC, c.number;
```

## Notes

- The fallback's count columns keep the names `incidents_caused*`, but this link does not show cause. Rename them before reporting.
