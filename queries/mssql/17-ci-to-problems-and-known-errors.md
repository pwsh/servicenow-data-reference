---
title: "SQL Server (T-SQL): CI → problems and known errors (reverse): problems linked directly or through incidents, with counts per CI"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci
source_query: queries/17-ci-to-problems-and-known-errors.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): CI → problems and known errors (reverse): problems linked directly or through incidents, with counts per CI

Microsoft SQL Server version of the warehouse SQL in [17-ci-to-problems-and-known-errors.md](../17-ci-to-problems-and-known-errors.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Problems per CI

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
target_ci AS (                              -- pick ONE
  SELECT s.sys_id AS ci_sys_id FROM cmdb_ci_server s WHERE s.install_status = 1
  -- SELECT sys_id FROM cmdb_ci WHERE sys_id = '<ci>'
  -- SELECT sys_id FROM cmdb_ci WHERE sys_id IN ('<ci1>', '<ci2>')
),
inc_prb AS (                                -- incident ↔ problem, all three links
  SELECT p.first_reported_by_task AS incident_sys_id, p.sys_id AS problem_sys_id,
         'problem.first_reported_by_task' AS link_source
  FROM problem p JOIN incident i ON i.sys_id = p.first_reported_by_task
  UNION ALL
  SELECT i.sys_id, i.parent, 'incident.parent'
  FROM incident i JOIN problem p ON p.sys_id = i.parent
  UNION ALL
  -- incident.problem_id: added by the ITSM apps; drop this branch if the column is missing
  SELECT i.sys_id, i.problem_id, 'incident.problem_id'
  FROM incident i JOIN problem p ON p.sys_id = i.problem_id
),
prob_links AS (
  SELECT p.cmdb_ci AS ci_sys_id, p.sys_id AS problem_sys_id, 'problem_primary' AS link_path,
         'problem.cmdb_ci' AS link_source, CAST(NULL AS nvarchar(32)) AS via_incident_sys_id
  FROM problem p WHERE p.cmdb_ci IS NOT NULL
  UNION ALL
  SELECT tc.ci_item, p.sys_id, 'problem_affected', 'task_ci', NULL
  FROM task_ci tc JOIN problem p ON p.sys_id = tc.task
  UNION ALL
  SELECT i.cmdb_ci, ip.problem_sys_id, 'via_incident', ip.link_source, i.sys_id   -- incident primary CI
  FROM inc_prb ip JOIN incident i ON i.sys_id = ip.incident_sys_id
  WHERE i.cmdb_ci IS NOT NULL
  UNION ALL
  SELECT tc.ci_item, ip.problem_sys_id, 'via_incident', ip.link_source, ip.incident_sys_id  -- incident affected CI
  FROM inc_prb ip JOIN task_ci tc ON tc.task = ip.incident_sys_id
),
hits AS (
  SELECT l.ci_sys_id, l.problem_sys_id, l.link_path, l.link_source,
         COUNT(DISTINCT l.via_incident_sys_id) AS via_incident_count,
         MIN(vi.number)                        AS sample_incident_number,
         COUNT(DISTINCT CASE WHEN vi.active = 'true' THEN vi.sys_id END) AS via_incident_open_count
  FROM prob_links l
  JOIN target_ci c        ON c.ci_sys_id = l.ci_sys_id
  LEFT JOIN incident vi   ON vi.sys_id   = l.via_incident_sys_id
  GROUP BY l.ci_sys_id, l.problem_sys_id, l.link_path, l.link_source
)
SELECT
  h.ci_sys_id,
  ci.name                                   AS ci_name,
  ccls.label                                AS ci_class_label,
  h.link_path,
  h.link_source,
  p.sys_id                                  AS task_sys_id,
  p.number,
  p.short_description,
  COALESCE(pst.label, pst_task.label)       AS state_label,
  plg.label                                 AS legacy_problem_state_label,
  rc.label                                  AS resolution_code_label,
  CASE WHEN p.active = 'true' THEN 'open' ELSE 'closed' END AS open_closed,
  p.known_error,
  CASE WHEN p.known_error = 'true'
         OR p.primary_known_error_article IS NOT NULL
         OR p.state = 2 OR p.problem_state = 2 THEN 'Y' ELSE 'N' END AS is_known_error,
  kb.number                                 AS known_error_article_number,
  kb.workflow_state                         AS known_error_article_state,
  p.major_problem,
  ag.name                                   AS assignment_group_name,
  p.opened_at,
  p.resolved_at,
  h.via_incident_count,
  h.via_incident_open_count,
  h.sample_incident_number
FROM hits h
JOIN problem p               ON p.sys_id   = h.problem_sys_id
JOIN cmdb_ci ci              ON ci.sys_id  = h.ci_sys_id
LEFT JOIN sys_db_object ccls ON ccls.name  = ci.sys_class_name
LEFT JOIN kb_knowledge kb    ON kb.sys_id  = p.primary_known_error_article
LEFT JOIN sys_user_group ag  ON ag.sys_id  = p.assignment_group
LEFT JOIN choice_en pst      ON pst.name = 'problem' AND pst.element = 'state'
                            AND pst.value = CAST(p.state AS nvarchar(40))
LEFT JOIN choice_en pst_task ON pst_task.name = 'task' AND pst_task.element = 'state'
                            AND pst_task.value = CAST(p.state AS nvarchar(40))
LEFT JOIN choice_en plg      ON plg.name = 'problem' AND plg.element = 'problem_state'
                            AND plg.value = CAST(p.problem_state AS nvarchar(40))
LEFT JOIN choice_en rc       ON rc.name = 'problem' AND rc.element = 'resolution_code'
                            AND rc.value = p.resolution_code
ORDER BY ci.name, p.active DESC, p.opened_at DESC;
```

## 2. Counts per CI

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
target_ci AS (                              -- pick ONE
  SELECT s.sys_id AS ci_sys_id FROM cmdb_ci_server s WHERE s.install_status = 1
  -- SELECT sys_id FROM cmdb_ci WHERE sys_id = '<ci>'
  -- SELECT sys_id FROM cmdb_ci WHERE sys_id IN ('<ci1>', '<ci2>')
),
inc_prb AS (                                -- incident ↔ problem, all three links
  SELECT p.first_reported_by_task AS incident_sys_id, p.sys_id AS problem_sys_id,
         'problem.first_reported_by_task' AS link_source
  FROM problem p JOIN incident i ON i.sys_id = p.first_reported_by_task
  UNION ALL
  SELECT i.sys_id, i.parent, 'incident.parent'
  FROM incident i JOIN problem p ON p.sys_id = i.parent
  UNION ALL
  -- incident.problem_id: added by the ITSM apps; drop this branch if the column is missing
  SELECT i.sys_id, i.problem_id, 'incident.problem_id'
  FROM incident i JOIN problem p ON p.sys_id = i.problem_id
),
prob_links AS (
  SELECT p.cmdb_ci AS ci_sys_id, p.sys_id AS problem_sys_id, 'problem_primary' AS link_path,
         'problem.cmdb_ci' AS link_source, CAST(NULL AS nvarchar(32)) AS via_incident_sys_id
  FROM problem p WHERE p.cmdb_ci IS NOT NULL
  UNION ALL
  SELECT tc.ci_item, p.sys_id, 'problem_affected', 'task_ci', NULL
  FROM task_ci tc JOIN problem p ON p.sys_id = tc.task
  UNION ALL
  SELECT i.cmdb_ci, ip.problem_sys_id, 'via_incident', ip.link_source, i.sys_id   -- incident primary CI
  FROM inc_prb ip JOIN incident i ON i.sys_id = ip.incident_sys_id
  WHERE i.cmdb_ci IS NOT NULL
  UNION ALL
  SELECT tc.ci_item, ip.problem_sys_id, 'via_incident', ip.link_source, ip.incident_sys_id  -- incident affected CI
  FROM inc_prb ip JOIN task_ci tc ON tc.task = ip.incident_sys_id
),
hits AS (
  SELECT l.ci_sys_id, l.problem_sys_id, l.link_path, l.link_source,
         COUNT(DISTINCT l.via_incident_sys_id) AS via_incident_count,
         MIN(vi.number)                        AS sample_incident_number,
         COUNT(DISTINCT CASE WHEN vi.active = 'true' THEN vi.sys_id END) AS via_incident_open_count
  FROM prob_links l
  JOIN target_ci c        ON c.ci_sys_id = l.ci_sys_id
  LEFT JOIN incident vi   ON vi.sys_id   = l.via_incident_sys_id
  GROUP BY l.ci_sys_id, l.problem_sys_id, l.link_path, l.link_source
)
SELECT
  h.ci_sys_id,
  ci.name                                                         AS ci_name,
  sg.name                                                         AS ci_support_group,
  cc.name                                                         AS ci_cost_center,
  COUNT(DISTINCT p.sys_id)                                        AS problems_total,
  COUNT(DISTINCT CASE WHEN p.active = 'true' THEN p.sys_id END)     AS problems_open,
  COUNT(DISTINCT CASE WHEN p.known_error = 'true' OR p.primary_known_error_article IS NOT NULL
                        OR p.state = 2 OR p.problem_state = 2
                      THEN p.sys_id END)                          AS known_errors,
  COUNT(DISTINCT CASE WHEN p.active = 'true'
                       AND (p.known_error = 'true' OR p.primary_known_error_article IS NOT NULL
                            OR p.state = 2 OR p.problem_state = 2)
                      THEN p.sys_id END)                          AS known_errors_open,
  COUNT(DISTINCT CASE WHEN h.link_path IN ('problem_primary', 'problem_affected')
                      THEN p.sys_id END)                          AS problems_direct,
  COUNT(DISTINCT CASE WHEN h.link_path = 'via_incident' THEN p.sys_id END) AS problems_via_incident,
  COUNT(DISTINCT CASE WHEN p.major_problem = 'true' THEN p.sys_id END)       AS major_problems,
  MAX(p.opened_at)                                                AS last_problem_opened_at
FROM hits h
JOIN problem p                ON p.sys_id  = h.problem_sys_id
JOIN cmdb_ci ci               ON ci.sys_id = h.ci_sys_id
LEFT JOIN sys_user_group sg   ON sg.sys_id = ci.support_group
LEFT JOIN cmn_cost_center cc  ON cc.sys_id = ci.cost_center
GROUP BY h.ci_sys_id, ci.name, sg.name, cc.name
ORDER BY problems_open DESC, known_errors_open DESC, problems_total DESC;
```
