---
title: "SQL Server (T-SQL): Problem with its incidents, fixing changes, problem tasks, CIs and known error article (one problem or all open problems)"
kind: query
dialect: tsql
release: brazil
base_table: problem
source_query: queries/16-problem-with-incidents-changes-cis.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Problem with its incidents, fixing changes, problem tasks, CIs and known error article (one problem or all open problems)

Microsoft SQL Server version of the warehouse SQL in [16-problem-with-incidents-changes-cis.md](../16-problem-with-incidents-changes-cis.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Problem with every related record

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
prb AS (                                   -- pick ONE filter
  SELECT p.* FROM problem p
  WHERE p.active = 'true'                    -- all open problems
  -- WHERE p.number = 'PRB0040001'         -- one problem
),
related AS (
  -- origin incident (problem.first_reported_by_task; joining incident keeps only incident origins)
  SELECT p.sys_id AS problem_sys_id, 'incident' AS related_type, 'problem.first_reported_by_task' AS link_source,
         'incident' AS related_table, 'state' AS state_element,
         i.sys_id AS related_sys_id, i.number AS related_number,
         CAST(i.state AS nvarchar(40)) AS related_state_value, i.active AS related_active,
         i.opened_at AS related_opened_at, i.closed_at AS related_closed_at, i.cmdb_ci AS ci_sys_id
  FROM prb p JOIN incident i ON i.sys_id = p.first_reported_by_task
  UNION ALL
  -- linked incidents (incident.problem_id = problem; added by the ITSM apps, drop if the column is missing)
  SELECT i.problem_id, 'incident', 'incident.problem_id', 'incident', 'state',
         i.sys_id, i.number, CAST(i.state AS nvarchar(40)), i.active, i.opened_at, i.closed_at, i.cmdb_ci
  FROM incident i JOIN prb p ON p.sys_id = i.problem_id
  UNION ALL
  -- child incidents (incident.parent = problem)
  SELECT i.parent, 'incident', 'incident.parent', 'incident', 'state',
         i.sys_id, i.number, CAST(i.state AS nvarchar(40)), i.active, i.opened_at, i.closed_at, i.cmdb_ci
  FROM incident i JOIN prb p ON p.sys_id = i.parent
  UNION ALL
  -- fixing change, single field (problem.rfc; verified in data)
  SELECT p.sys_id, 'change', 'problem.rfc', 'change_request', 'state',
         c.sys_id, c.number, CAST(c.state AS nvarchar(40)), c.active, c.opened_at, c.closed_at, c.cmdb_ci
  FROM prb p JOIN change_request c ON c.sys_id = p.rfc
  UNION ALL
  -- fixing changes, related list (change_request.parent = problem; verified in data)
  SELECT c.parent, 'change', 'change_request.parent', 'change_request', 'state',
         c.sys_id, c.number, CAST(c.state AS nvarchar(40)), c.active, c.opened_at, c.closed_at, c.cmdb_ci
  FROM change_request c JOIN prb p ON p.sys_id = c.parent
  UNION ALL
  -- problem tasks
  SELECT pt.problem, 'problem_task', 'problem_task.problem', 'problem_task', 'state',
         pt.sys_id, pt.number, CAST(pt.state AS nvarchar(40)), pt.active, pt.opened_at, pt.closed_at, pt.cmdb_ci
  FROM problem_task pt JOIN prb p ON p.sys_id = pt.problem
  UNION ALL
  -- CIs: primary
  SELECT p.sys_id, 'ci', 'problem.cmdb_ci', NULL, NULL,
         NULL, NULL, NULL, NULL, NULL, NULL, p.cmdb_ci
  FROM prb p WHERE p.cmdb_ci IS NOT NULL
  UNION ALL
  -- CIs: affected (task_ci)
  SELECT tc.task, 'ci', 'task_ci', NULL, NULL,
         tc.sys_id, NULL, NULL, NULL, NULL, NULL, tc.ci_item
  FROM task_ci tc JOIN prb p ON p.sys_id = tc.task
  UNION ALL
  -- CIs: impacted services (task_cmdb_ci_service)
  SELECT ts.task, 'ci', 'task_cmdb_ci_service', NULL, NULL,
         ts.sys_id, NULL, NULL, NULL, NULL, NULL, ts.cmdb_ci_service
  FROM task_cmdb_ci_service ts JOIN prb p ON p.sys_id = ts.task
  UNION ALL
  -- primary known error article (problem.primary_known_error_article)
  SELECT p.sys_id, 'kb_article', 'problem.primary_known_error_article', 'kb_knowledge', 'workflow_state',
         kb.sys_id, kb.number, kb.workflow_state, NULL, kb.sys_created_on, NULL, NULL
  FROM prb p JOIN kb_knowledge kb ON kb.sys_id = p.primary_known_error_article
  UNION ALL
  -- any article created from the problem (kb_knowledge.source)
  SELECT kb.source, 'kb_article', 'kb_knowledge.source', 'kb_knowledge', 'workflow_state',
         kb.sys_id, kb.number, kb.workflow_state, NULL, kb.sys_created_on, NULL, NULL
  FROM kb_knowledge kb JOIN prb p ON p.sys_id = kb.source
)
SELECT
  p.sys_id                                  AS task_sys_id,
  p.number,
  p.short_description,
  COALESCE(pst.label, pst_task.label)       AS state_label,
  plg.label                                 AS legacy_problem_state_label,
  rc.label                                  AS resolution_code_label,
  p.known_error,
  p.major_problem,
  ag.name                                   AS assignment_group_name,
  asg.name                                  AS coordinator_name,       -- assigned_to
  r.related_type,
  r.link_source,
  r.related_sys_id,
  r.related_number,
  COALESCE(rst.label, rst_task.label, r.related_state_value) AS related_state_label,
  CASE WHEN r.related_active = 'true' THEN 'open'
       WHEN r.related_active = 'false' THEN 'closed' END AS related_open_closed,
  r.related_opened_at,
  r.related_closed_at,
  r.ci_sys_id,
  ci.name                                   AS ci_name,
  ccls.label                                AS ci_class_label
FROM prb p
LEFT JOIN related r           ON r.problem_sys_id = p.sys_id
LEFT JOIN cmdb_ci ci          ON ci.sys_id  = r.ci_sys_id
LEFT JOIN sys_db_object ccls  ON ccls.name  = ci.sys_class_name
LEFT JOIN sys_user_group ag   ON ag.sys_id  = p.assignment_group
LEFT JOIN sys_user asg        ON asg.sys_id = p.assigned_to
LEFT JOIN choice_en pst       ON pst.name = 'problem' AND pst.element = 'state'
                             AND pst.value = CAST(p.state AS nvarchar(40))
LEFT JOIN choice_en pst_task  ON pst_task.name = 'task' AND pst_task.element = 'state'
                             AND pst_task.value = CAST(p.state AS nvarchar(40))
LEFT JOIN choice_en plg       ON plg.name = 'problem' AND plg.element = 'problem_state'
                             AND plg.value = CAST(p.problem_state AS nvarchar(40))
LEFT JOIN choice_en rc        ON rc.name = 'problem' AND rc.element = 'resolution_code'
                             AND rc.value = p.resolution_code
LEFT JOIN choice_en rst       ON rst.name = r.related_table AND rst.element = r.state_element
                             AND rst.value = r.related_state_value
LEFT JOIN choice_en rst_task  ON rst_task.name = 'task' AND rst_task.element = 'state'
                             AND r.state_element = 'state'
                             AND rst_task.value = r.related_state_value
ORDER BY p.number, r.related_type, r.related_number, ci.name;
```

## 2. One row per problem, with counts

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
)
SELECT
  p.sys_id                                    AS task_sys_id,
  p.number,
  p.short_description,
  COALESCE(pst.label, pst_task.label)         AS state_label,
  plg.label                                   AS legacy_problem_state_label,
  rc.label                                    AS resolution_code_label,
  p.known_error,
  p.major_problem,
  p.opened_at,
  p.resolved_at,
  ag.name                                     AS assignment_group_name,
  cc.name                                     AS assignment_group_cost_center,
  asg.name                                    AS coordinator_name,
  opn.name                                    AS opened_by_name,
  cnf.name                                    AS confirmed_by_name,
  fxb.name                                    AS fix_by_name,
  rsv.name                                    AS resolved_by_name,
  p.cmdb_ci                                   AS ci_sys_id,             -- primary CI
  ci.name                                     AS ci_name,
  CASE WHEN COALESCE(p.cause_notes, '') <> '' THEN 'Y' ELSE 'N' END AS has_cause_notes,
  CASE WHEN COALESCE(p.workaround,  '') <> '' THEN 'Y' ELSE 'N' END AS has_workaround,
  CASE WHEN COALESCE(p.fix_notes,   '') <> '' THEN 'Y' ELSE 'N' END AS has_fix_notes,
  (SELECT COUNT(*) FROM incident i                -- drop i.problem_id if the column is missing
     WHERE i.problem_id = p.sys_id OR i.sys_id = p.first_reported_by_task
        OR i.parent = p.sys_id)                                                         AS incidents_total,
  (SELECT COUNT(*) FROM incident i
     WHERE (i.problem_id = p.sys_id OR i.sys_id = p.first_reported_by_task
            OR i.parent = p.sys_id)
       AND i.active = 'true')                                                             AS incidents_open,
  ot.number                                   AS origin_task_number,
  ot.sys_class_name                           AS origin_task_class,
  (SELECT COUNT(DISTINCT c.sys_id) FROM change_request c
     WHERE c.sys_id = p.rfc OR c.parent = p.sys_id)                                     AS changes_total,
  (SELECT COUNT(DISTINCT c.sys_id) FROM change_request c
     WHERE (c.sys_id = p.rfc OR c.parent = p.sys_id) AND c.active = 'true')               AS changes_open,
  rfc.number                                  AS rfc_number,
  (SELECT COUNT(*) FROM problem_task pt WHERE pt.problem = p.sys_id)                     AS problem_tasks_total,
  (SELECT COUNT(*) FROM problem_task pt WHERE pt.problem = p.sys_id AND pt.active = 'true') AS problem_tasks_open,
  (SELECT COUNT(DISTINCT tc.ci_item) FROM task_ci tc WHERE tc.task = p.sys_id)           AS affected_ci_count,
  kb.number                                   AS known_error_article_number,
  kb.workflow_state                           AS known_error_article_state,
  (SELECT COUNT(*) FROM sys_journal_field j
     WHERE j.name = 'problem' AND j.element_id = p.sys_id AND j.element = 'work_notes')  AS work_note_count
FROM problem p
LEFT JOIN sys_user_group ag    ON ag.sys_id  = p.assignment_group
LEFT JOIN cmn_cost_center cc   ON cc.sys_id  = ag.cost_center
LEFT JOIN sys_user asg         ON asg.sys_id = p.assigned_to
LEFT JOIN sys_user opn         ON opn.sys_id = p.opened_by
LEFT JOIN sys_user cnf         ON cnf.sys_id = p.confirmed_by
LEFT JOIN sys_user fxb         ON fxb.sys_id = p.fix_by
LEFT JOIN sys_user rsv         ON rsv.sys_id = p.resolved_by
LEFT JOIN cmdb_ci ci           ON ci.sys_id  = p.cmdb_ci
LEFT JOIN change_request rfc   ON rfc.sys_id = p.rfc
LEFT JOIN task ot               ON ot.sys_id  = p.first_reported_by_task
LEFT JOIN kb_knowledge kb      ON kb.sys_id  = p.primary_known_error_article
LEFT JOIN choice_en pst        ON pst.name = 'problem' AND pst.element = 'state'
                              AND pst.value = CAST(p.state AS nvarchar(40))
LEFT JOIN choice_en pst_task   ON pst_task.name = 'task' AND pst_task.element = 'state'
                              AND pst_task.value = CAST(p.state AS nvarchar(40))
LEFT JOIN choice_en plg        ON plg.name = 'problem' AND plg.element = 'problem_state'
                              AND plg.value = CAST(p.problem_state AS nvarchar(40))
LEFT JOIN choice_en rc         ON rc.name = 'problem' AND rc.element = 'resolution_code'
                              AND rc.value = p.resolution_code
WHERE p.active = 'true'               -- or: p.number = 'PRB0040001'
ORDER BY incidents_open DESC, p.number;
```
