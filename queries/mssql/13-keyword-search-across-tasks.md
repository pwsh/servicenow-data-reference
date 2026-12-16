---
title: "SQL Server (T-SQL): Keyword search across tasks: short description, description, close notes, work notes / comments and related CI names"
kind: query
dialect: tsql
release: brazil
base_table: task
source_query: queries/13-keyword-search-across-tasks.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Keyword search across tasks: short description, description, close notes, work notes / comments and related CI names

Microsoft SQL Server version of the warehouse SQL in [13-keyword-search-across-tasks.md](../13-keyword-search-across-tasks.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Every hit with a snippet

```sql
WITH params AS (
  SELECT 'database timeout' AS term,          -- searched in text fields and worklogs
         'database timeout' AS ci_term,       -- searched in CI names (often shorter, e.g. 'db')
         CAST('2026-06-01T00:00:00' AS datetime2(0)) AS since
),
scope AS (                                  -- 1. cut by class and date FIRST
  SELECT t.sys_id, t.number, t.sys_class_name, t.short_description, t.description,
         t.close_notes, t.cmdb_ci, t.active, t.opened_at
  FROM task t, params p
  WHERE t.sys_class_name IN ('incident', 'change_request', 'sc_req_item', 'problem')
    AND t.opened_at >= p.since
),
hits AS (                                   -- 2. one row per (task, field, hit)
  SELECT s.sys_id AS task_sys_id, 'short_description' AS matched_field,
         s.short_description AS matched_text, CAST(NULL AS nvarchar(32)) AS ci_sys_id,
         CAST(NULL AS datetime2(0)) AS matched_at
  FROM scope s, params p
  WHERE LOWER(s.short_description) LIKE '%' + LOWER(p.term) + '%'
  UNION ALL
  SELECT s.sys_id, 'description', s.description, NULL, NULL
  FROM scope s, params p
  WHERE LOWER(s.description) LIKE '%' + LOWER(p.term) + '%'
  UNION ALL
  SELECT s.sys_id, 'close_notes', s.close_notes, NULL, NULL
  FROM scope s, params p
  WHERE LOWER(s.close_notes) LIKE '%' + LOWER(p.term) + '%'
  UNION ALL
  SELECT s.sys_id, 'journal:' + j.element, j.value, NULL, j.sys_created_on
  FROM scope s
  JOIN sys_journal_field j
    ON  j.element_id = s.sys_id
    AND j.name       = s.sys_class_name
    AND j.element IN ('work_notes', 'comments')
  CROSS JOIN params p
  WHERE j.sys_created_on >= p.since           -- prune the journal before LIKE
    AND LOWER(j.value) LIKE '%' + LOWER(p.term) + '%'
  UNION ALL
  SELECT s.sys_id, 'ci_name:primary', ci.name, ci.sys_id, NULL
  FROM scope s
  JOIN cmdb_ci ci ON ci.sys_id = s.cmdb_ci
  CROSS JOIN params p
  WHERE LOWER(ci.name) LIKE '%' + LOWER(p.ci_term) + '%'
  UNION ALL
  SELECT s.sys_id, 'ci_name:affected', ci.name, ci.sys_id, NULL
  FROM scope s
  JOIN task_ci tc ON tc.task  = s.sys_id
  JOIN cmdb_ci ci ON ci.sys_id = tc.ci_item
  CROSS JOIN params p
  WHERE LOWER(ci.name) LIKE '%' + LOWER(p.ci_term) + '%'
)
-- Detail view
SELECT
  s.sys_id                 AS task_sys_id,
  s.number,
  s.sys_class_name         AS task_table,
  h.matched_field,
  h.ci_sys_id,
  h.matched_at,
  SUBSTRING(h.matched_text,
            CASE WHEN CHARINDEX(LOWER(p.term), LOWER(h.matched_text)) > 80
                 THEN CHARINDEX(LOWER(p.term), LOWER(h.matched_text)) - 80
                 ELSE 1 END,
            200) AS snippet
FROM hits h
JOIN scope s ON s.sys_id = h.task_sys_id
CROSS JOIN params p
ORDER BY s.opened_at DESC, s.number, h.matched_field;
```

## 2. One row per task, scored

```sql
WITH params AS (
  SELECT 'database timeout' AS term,          -- searched in text fields and worklogs
         'database timeout' AS ci_term,       -- searched in CI names (often shorter, e.g. 'db')
         CAST('2026-06-01T00:00:00' AS datetime2(0)) AS since
),
scope AS (                                  -- 1. cut by class and date FIRST
  SELECT t.sys_id, t.number, t.sys_class_name, t.short_description, t.description,
         t.close_notes, t.cmdb_ci, t.active, t.opened_at
  FROM task t, params p
  WHERE t.sys_class_name IN ('incident', 'change_request', 'sc_req_item', 'problem')
    AND t.opened_at >= p.since
),
hits AS (                                   -- 2. one row per (task, field, hit)
  SELECT s.sys_id AS task_sys_id, 'short_description' AS matched_field,
         s.short_description AS matched_text, CAST(NULL AS nvarchar(32)) AS ci_sys_id,
         CAST(NULL AS datetime2(0)) AS matched_at
  FROM scope s, params p
  WHERE LOWER(s.short_description) LIKE '%' + LOWER(p.term) + '%'
  UNION ALL
  SELECT s.sys_id, 'description', s.description, NULL, NULL
  FROM scope s, params p
  WHERE LOWER(s.description) LIKE '%' + LOWER(p.term) + '%'
  UNION ALL
  SELECT s.sys_id, 'close_notes', s.close_notes, NULL, NULL
  FROM scope s, params p
  WHERE LOWER(s.close_notes) LIKE '%' + LOWER(p.term) + '%'
  UNION ALL
  SELECT s.sys_id, 'journal:' + j.element, j.value, NULL, j.sys_created_on
  FROM scope s
  JOIN sys_journal_field j
    ON  j.element_id = s.sys_id
    AND j.name       = s.sys_class_name
    AND j.element IN ('work_notes', 'comments')
  CROSS JOIN params p
  WHERE j.sys_created_on >= p.since           -- prune the journal before LIKE
    AND LOWER(j.value) LIKE '%' + LOWER(p.term) + '%'
  UNION ALL
  SELECT s.sys_id, 'ci_name:primary', ci.name, ci.sys_id, NULL
  FROM scope s
  JOIN cmdb_ci ci ON ci.sys_id = s.cmdb_ci
  CROSS JOIN params p
  WHERE LOWER(ci.name) LIKE '%' + LOWER(p.ci_term) + '%'
  UNION ALL
  SELECT s.sys_id, 'ci_name:affected', ci.name, ci.sys_id, NULL
  FROM scope s
  JOIN task_ci tc ON tc.task  = s.sys_id
  JOIN cmdb_ci ci ON ci.sys_id = tc.ci_item
  CROSS JOIN params p
  WHERE LOWER(ci.name) LIKE '%' + LOWER(p.ci_term) + '%'
),
weighted AS (
  SELECT h.task_sys_id, h.matched_field,
         CASE WHEN h.matched_field = 'short_description' THEN 5
              WHEN h.matched_field IN ('close_notes', 'ci_name:primary', 'ci_name:affected') THEN 3
              WHEN h.matched_field = 'description' THEN 2
              ELSE 1 END AS weight                        -- each journal hit = 1
  FROM hits h
),
fields AS (SELECT DISTINCT task_sys_id, matched_field FROM weighted)
SELECT
  s.sys_id                    AS task_sys_id,
  s.number,
  tcls.label                  AS task_table_label,
  s.short_description,
  s.cmdb_ci                   AS primary_ci_sys_id,
  ci.name                     AS primary_ci_name,
  (SELECT STRING_AGG(CAST(f.matched_field AS nvarchar(4000)), ', ') WITHIN GROUP (ORDER BY f.matched_field)
     FROM fields f WHERE f.task_sys_id = s.sys_id) AS matched_fields,
  COUNT(*)                    AS hit_count,
  SUM(w.weight)               AS score
FROM weighted w
JOIN scope s                 ON s.sys_id  = w.task_sys_id
LEFT JOIN cmdb_ci ci         ON ci.sys_id = s.cmdb_ci
LEFT JOIN sys_db_object tcls ON tcls.name = s.sys_class_name
GROUP BY s.sys_id, s.number, tcls.label, s.short_description, s.cmdb_ci, ci.name, s.opened_at
ORDER BY score DESC, s.opened_at DESC;
```

## Notes

- `STRING_AGG` needs SQL Server 2017 or later. For large tables, a full-text index with `CONTAINS` is faster than `LIKE '%term%'`, but it matches words, not substrings.
- `%`, `_` and `[` in the search term are wildcards in T-SQL `LIKE`. Escape `[` as `[[]`.
