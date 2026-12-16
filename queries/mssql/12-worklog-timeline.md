---
title: "SQL Server (T-SQL): Worklog timeline: work notes and comments of a task (or of all tasks of a CI), with author names, plus audit history and attachments"
kind: query
dialect: tsql
release: brazil
base_table: sys_journal_field
source_query: queries/12-worklog-timeline.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Worklog timeline: work notes and comments of a task (or of all tasks of a CI), with author names, plus audit history and attachments

Microsoft SQL Server version of the warehouse SQL in [12-worklog-timeline.md](../12-worklog-timeline.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Work notes and comments of one task

```sql
SELECT
  t.sys_id                       AS task_sys_id,
  t.number,
  t.sys_class_name               AS task_table,
  j.sys_id                       AS journal_sys_id,
  j.sys_created_on               AS entry_at,          -- UTC
  j.element                      AS entry_type,        -- 'work_notes' | 'comments'
  COALESCE(doc.label, j.element) AS entry_type_label,  -- 'Work notes' | 'Additional comments'
  j.sys_created_by               AS author_user_name,
  COALESCE(u.name, j.sys_created_by) AS author_name,
  j.value                        AS entry_text
FROM task t
JOIN sys_journal_field j
  ON  j.element_id = t.sys_id
  AND j.name       = t.sys_class_name                  -- the join rule
  AND j.element IN ('work_notes', 'comments')
LEFT JOIN sys_user u
  ON  u.user_name = j.sys_created_by                    -- author: string join on user_name
LEFT JOIN sys_documentation doc
  ON  doc.name = 'task' AND doc.element = j.element AND doc.language = 'en'
WHERE t.number = 'INC0010001'
  AND t.sys_class_name = 'incident'
ORDER BY j.sys_created_on, j.sys_id;
```

## 2. Worklogs of every task on one CI

```sql
WITH ci_tasks AS (
  SELECT t.cmdb_ci AS ci_sys_id, t.sys_id AS task_sys_id FROM task t WHERE t.cmdb_ci = '<ci>'
  UNION
  SELECT tc.ci_item, tc.task FROM task_ci tc WHERE tc.ci_item = '<ci>'
  -- add the other link paths from query 11 if needed
)
SELECT
  ct.ci_sys_id,
  t.sys_id   AS task_sys_id,
  t.number,
  t.short_description,
  j.sys_created_on AS entry_at,
  j.element  AS entry_type,
  COALESCE(u.name, j.sys_created_by) AS author_name,
  j.value    AS entry_text
FROM ci_tasks ct
JOIN task t              ON t.sys_id = ct.task_sys_id
JOIN sys_journal_field j ON j.element_id = t.sys_id AND j.name = t.sys_class_name
                        AND j.element IN ('work_notes', 'comments')
LEFT JOIN sys_user u     ON u.user_name = j.sys_created_by
WHERE j.sys_created_on >= CAST('2026-01-01T00:00:00' AS datetime2(0))
ORDER BY j.sys_created_on DESC;
```

## 3. Full timeline: journal, field changes, attachments

```sql
WITH tk AS (
  SELECT sys_id, number, sys_class_name FROM task WHERE number = 'INC0010001' AND sys_class_name = 'incident'
),
events AS (
  SELECT j.sys_created_on AS event_at, 'journal:' + j.element AS event_type,
         j.sys_created_by AS actor_user_name, j.value AS detail
  FROM tk JOIN sys_journal_field j ON j.element_id = tk.sys_id AND j.name = tk.sys_class_name
  WHERE j.element IN ('work_notes', 'comments')
  UNION ALL
  SELECT a.sys_created_on, 'field:' + a.fieldname,
         a.[user], COALESCE(a.oldvalue, '') + ' -> ' + COALESCE(a.newvalue, '')
  FROM tk JOIN sys_audit a ON a.documentkey = tk.sys_id AND a.tablename = tk.sys_class_name
  UNION ALL
  SELECT f.sys_created_on, 'attachment',
         f.sys_created_by, f.file_name + ' (' + f.content_type + ', ' + CAST(f.size_bytes AS nvarchar(20)) + ' bytes)'
  FROM tk JOIN sys_attachment f ON f.table_sys_id = tk.sys_id AND f.table_name = tk.sys_class_name
)
SELECT e.event_at, e.event_type, COALESCE(u.name, e.actor_user_name) AS actor_name, e.detail
FROM events e
LEFT JOIN sys_user u ON u.user_name = e.actor_user_name
ORDER BY e.event_at;
```
