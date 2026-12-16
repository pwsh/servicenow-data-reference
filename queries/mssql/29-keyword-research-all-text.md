---
title: "SQL Server (T-SQL): Research search: a keyword across every ticket field, work note, request answer, CI, asset and article"
kind: query
dialect: tsql
release: brazil
base_table: task
source_query: queries/29-keyword-research-all-text.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Research search: a keyword across every ticket field, work note, request answer, CI, asset and article

Microsoft SQL Server version of the warehouse SQL in [29-keyword-research-all-text.md](../29-keyword-research-all-text.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Every hit, newest ticket first

```sql
WITH params AS (
  SELECT CAST('2026-06-01T00:00:00' AS datetime2(0)) AS since,       -- tickets touched after this
         CAST('2026-12-31T00:00:00' AS datetime2(0)) AS until_date   -- and opened before this
),
keyword AS (                                -- one line per spelling, host name, alias or IP address
  SELECT 'lnx-web-01' AS term
  UNION ALL
  SELECT '10.20.30.41'
),
scope AS (                                  -- every ticket type, cut by date first
  SELECT t.sys_id, t.number, t.sys_class_name, t.short_description, t.description, t.close_notes,
         t.correlation_id, t.correlation_display, t.cmdb_ci, t.active, t.state, t.priority,
         t.assignment_group, t.assigned_to, t.opened_at, t.closed_at, t.sys_updated_on
  FROM task t
  CROSS JOIN params p
  WHERE t.sys_updated_on >= p.since
    AND t.opened_at <= p.until_date
),
ticket_text AS (                            -- every free-text field of a ticket, one row per field
  SELECT s.sys_id AS task_sys_id, 'number' AS matched_field, s.number AS body, CAST(NULL AS datetime2(0)) AS matched_at, CAST(NULL AS nvarchar(40)) AS written_by FROM scope s
  UNION ALL
  SELECT s.sys_id, 'short_description', s.short_description, NULL, NULL FROM scope s
  UNION ALL
  SELECT s.sys_id, 'description', s.description, NULL, NULL FROM scope s
  UNION ALL
  SELECT s.sys_id, 'close_notes', s.close_notes, NULL, NULL FROM scope s
  UNION ALL
  SELECT s.sys_id, 'correlation_id', s.correlation_id, NULL, NULL FROM scope s
  UNION ALL
  SELECT s.sys_id, 'correlation_display', s.correlation_display, NULL, NULL FROM scope s
  UNION ALL
  SELECT inc.sys_id, 'incident.cause', inc.cause, NULL, NULL FROM incident inc
  UNION ALL
  SELECT inc.sys_id, 'incident.business_impact', inc.business_impact, NULL, NULL FROM incident inc
  UNION ALL
  SELECT chg.sys_id, 'change_request.justification', chg.justification, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.implementation_plan', chg.implementation_plan, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.backout_plan', chg.backout_plan, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.test_plan', chg.test_plan, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.change_plan', chg.change_plan, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.risk_impact_analysis', chg.risk_impact_analysis, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.cab_recommendation', chg.cab_recommendation, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.review_comments', chg.review_comments, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.on_hold_reason', chg.on_hold_reason, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT ctk.sys_id, 'change_task.on_hold_reason', ctk.on_hold_reason, NULL, NULL FROM change_task ctk
  UNION ALL
  SELECT req.sys_id, 'sc_request.special_instructions', req.special_instructions, NULL, NULL FROM sc_request req
  UNION ALL
  SELECT req.sys_id, 'sc_request.delivery_address', req.delivery_address, NULL, NULL FROM sc_request req
  UNION ALL
  SELECT prb.sys_id, 'problem.workaround', prb.workaround, NULL, NULL FROM problem prb
  UNION ALL
  SELECT prb.sys_id, 'problem.cause_notes', prb.cause_notes, NULL, NULL FROM problem prb
  UNION ALL
  SELECT prb.sys_id, 'problem.fix_notes', prb.fix_notes, NULL, NULL FROM problem prb
  UNION ALL
  SELECT prb.sys_id, 'problem.review_outcome', prb.review_outcome, NULL, NULL FROM problem prb
  UNION ALL
  SELECT ptk.sys_id, 'problem_task.workaround', ptk.workaround, NULL, NULL FROM problem_task ptk
  UNION ALL
  SELECT ptk.sys_id, 'problem_task.cause_notes', ptk.cause_notes, NULL, NULL FROM problem_task ptk
  UNION ALL
  SELECT ptk.sys_id, 'problem_task.fix_notes', ptk.fix_notes, NULL, NULL FROM problem_task ptk
  UNION ALL
  SELECT ptk.sys_id, 'problem_task.other_reason', ptk.other_reason, NULL, NULL FROM problem_task ptk
  UNION ALL
  SELECT ritm.sys_id, 'catalog item name', cat.name, NULL, NULL
  FROM sc_req_item ritm JOIN sc_cat_item cat ON cat.sys_id = ritm.cat_item
  UNION ALL
  SELECT io.request_item, 'request form answer', opt.value, opt.sys_created_on, opt.sys_created_by
  FROM sc_item_option_mtom io JOIN sc_item_option opt ON opt.sys_id = io.sc_item_option
  UNION ALL
  SELECT jt.element_id, 'journal:' + jt.element, jt.value, jt.sys_created_on, jt.sys_created_by
  FROM sys_journal_field jt JOIN scope sj ON sj.sys_id = jt.element_id
  UNION ALL
  SELECT apr.sysapproval, 'approval reason', apr.approval_reason, apr.sys_updated_on, NULL FROM sysapproval_approver apr
  UNION ALL
  SELECT apj.sysapproval, 'approval comment', ja.value, ja.sys_created_on, ja.sys_created_by
  FROM sysapproval_approver apj JOIN sys_journal_field ja ON ja.element_id = apj.sys_id
  UNION ALL
  SELECT att.table_sys_id, 'attachment name', att.file_name, att.sys_created_on, att.sys_created_by FROM sys_attachment att
),
config_text AS (                            -- the same for CIs and assets
  SELECT 'CI' AS record_type, ci.sys_id AS record_sys_id, ci.sys_id AS ci_sys_id, 'name' AS matched_field, ci.name AS body FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'short_description', ci.short_description FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'comments', ci.comments FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'attributes', ci.attributes FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'serial_number', ci.serial_number FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'asset_tag', ci.asset_tag FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'fqdn', ci.fqdn FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'ip_address', ci.ip_address FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'mac_address', ci.mac_address FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'correlation_id', ci.correlation_id FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', jc.element_id, jc.element_id, 'journal:' + jc.element, jc.value
  FROM sys_journal_field jc JOIN cmdb_ci cij ON cij.sys_id = jc.element_id
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'display_name', ast.display_name FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'asset_tag', ast.asset_tag FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'serial_number', ast.serial_number FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'comments', ast.comments FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'disposal_reason', ast.disposal_reason FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', jn.element_id, asj.ci, 'journal:' + jn.element, jn.value
  FROM sys_journal_field jn JOIN alm_asset asj ON asj.sys_id = jn.element_id
),
config_hit AS (
  SELECT x.record_type, x.record_sys_id, NULLIF(x.ci_sys_id, '') AS ci_sys_id, x.matched_field, x.body AS matched_text, k.term
  FROM config_text x
  JOIN keyword k ON LOWER(x.body) LIKE '%' + LOWER(k.term) + '%'
),
ci_link AS (                                -- every way a ticket points at a CI
  SELECT s.sys_id AS task_sys_id, s.cmdb_ci AS ci_sys_id, 'primary CI' AS link_type FROM scope s
  UNION ALL
  SELECT tc.task, tc.ci_item, 'affected CI' FROM task_ci tc
  UNION ALL
  SELECT ts.task, ts.cmdb_ci_service, 'impacted service' FROM task_cmdb_ci_service ts
),
hit AS (
  SELECT x.task_sys_id, 'Text' AS found_by, x.matched_field, x.body AS matched_text, x.matched_at, x.written_by, k.term,
         CAST(NULL AS nvarchar(32)) AS ci_sys_id
  FROM ticket_text x
  JOIN scope sc  ON sc.sys_id = x.task_sys_id
  JOIN keyword k ON LOWER(x.body) LIKE '%' + LOWER(k.term) + '%'
  UNION ALL                                 -- tickets that do not name the keyword, but are linked to a CI that does
  SELECT l.task_sys_id, 'Linked CI', l.link_type + ': ' + c.record_type + ' ' + c.matched_field, c.matched_text, NULL, NULL, c.term, c.ci_sys_id
  FROM config_hit c
  JOIN ci_link l ON l.ci_sys_id = c.ci_sys_id
  JOIN scope sl  ON sl.sys_id = l.task_sys_id
)
SELECT
  s.number,
  cls.label                AS ticket_type,
  s.short_description,
  h.term                   AS keyword_found,
  h.found_by,
  h.matched_field,
  h.matched_at,
  h.written_by,
  SUBSTRING(h.matched_text,
            CASE WHEN CHARINDEX(LOWER(h.term), LOWER(h.matched_text)) > 80
                 THEN CHARINDEX(LOWER(h.term), LOWER(h.matched_text)) - 80
                 ELSE 1 END,
            200) AS snippet,
  s.active,
  s.state,
  s.priority,
  s.opened_at,
  s.closed_at,
  cr.start_date            AS change_planned_start,
  cr.end_date              AS change_planned_end,
  ag.name                  AS assignment_group_name,
  asg.name                 AS assigned_to_name,
  s.cmdb_ci                AS primary_ci_sys_id,
  pci.name                 AS primary_ci_name,
  h.ci_sys_id,
  mci.name                 AS matched_ci_name,
  s.sys_id                 AS task_sys_id,
  s.sys_class_name         AS ticket_table
FROM hit h
JOIN scope s                 ON s.sys_id   = h.task_sys_id
LEFT JOIN sys_db_object cls  ON cls.name   = s.sys_class_name
LEFT JOIN change_request cr  ON cr.sys_id  = s.sys_id
LEFT JOIN sys_user_group ag  ON ag.sys_id  = s.assignment_group
LEFT JOIN sys_user asg       ON asg.sys_id = s.assigned_to
LEFT JOIN cmdb_ci pci        ON pci.sys_id = s.cmdb_ci
LEFT JOIN cmdb_ci mci        ON mci.sys_id = h.ci_sys_id
ORDER BY s.opened_at DESC, s.number, h.found_by DESC, h.matched_field;
```

## 2. One row per ticket, best match first

```sql
WITH params AS (
  SELECT CAST('2026-06-01T00:00:00' AS datetime2(0)) AS since,       -- tickets touched after this
         CAST('2026-12-31T00:00:00' AS datetime2(0)) AS until_date   -- and opened before this
),
keyword AS (                                -- one line per spelling, host name, alias or IP address
  SELECT 'lnx-web-01' AS term
  UNION ALL
  SELECT '10.20.30.41'
),
scope AS (                                  -- every ticket type, cut by date first
  SELECT t.sys_id, t.number, t.sys_class_name, t.short_description, t.description, t.close_notes,
         t.correlation_id, t.correlation_display, t.cmdb_ci, t.active, t.state, t.priority,
         t.assignment_group, t.assigned_to, t.opened_at, t.closed_at, t.sys_updated_on
  FROM task t
  CROSS JOIN params p
  WHERE t.sys_updated_on >= p.since
    AND t.opened_at <= p.until_date
),
ticket_text AS (                            -- every free-text field of a ticket, one row per field
  SELECT s.sys_id AS task_sys_id, 'number' AS matched_field, s.number AS body, CAST(NULL AS datetime2(0)) AS matched_at, CAST(NULL AS nvarchar(40)) AS written_by FROM scope s
  UNION ALL
  SELECT s.sys_id, 'short_description', s.short_description, NULL, NULL FROM scope s
  UNION ALL
  SELECT s.sys_id, 'description', s.description, NULL, NULL FROM scope s
  UNION ALL
  SELECT s.sys_id, 'close_notes', s.close_notes, NULL, NULL FROM scope s
  UNION ALL
  SELECT s.sys_id, 'correlation_id', s.correlation_id, NULL, NULL FROM scope s
  UNION ALL
  SELECT s.sys_id, 'correlation_display', s.correlation_display, NULL, NULL FROM scope s
  UNION ALL
  SELECT inc.sys_id, 'incident.cause', inc.cause, NULL, NULL FROM incident inc
  UNION ALL
  SELECT inc.sys_id, 'incident.business_impact', inc.business_impact, NULL, NULL FROM incident inc
  UNION ALL
  SELECT chg.sys_id, 'change_request.justification', chg.justification, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.implementation_plan', chg.implementation_plan, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.backout_plan', chg.backout_plan, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.test_plan', chg.test_plan, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.change_plan', chg.change_plan, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.risk_impact_analysis', chg.risk_impact_analysis, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.cab_recommendation', chg.cab_recommendation, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.review_comments', chg.review_comments, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT chg.sys_id, 'change_request.on_hold_reason', chg.on_hold_reason, NULL, NULL FROM change_request chg
  UNION ALL
  SELECT ctk.sys_id, 'change_task.on_hold_reason', ctk.on_hold_reason, NULL, NULL FROM change_task ctk
  UNION ALL
  SELECT req.sys_id, 'sc_request.special_instructions', req.special_instructions, NULL, NULL FROM sc_request req
  UNION ALL
  SELECT req.sys_id, 'sc_request.delivery_address', req.delivery_address, NULL, NULL FROM sc_request req
  UNION ALL
  SELECT prb.sys_id, 'problem.workaround', prb.workaround, NULL, NULL FROM problem prb
  UNION ALL
  SELECT prb.sys_id, 'problem.cause_notes', prb.cause_notes, NULL, NULL FROM problem prb
  UNION ALL
  SELECT prb.sys_id, 'problem.fix_notes', prb.fix_notes, NULL, NULL FROM problem prb
  UNION ALL
  SELECT prb.sys_id, 'problem.review_outcome', prb.review_outcome, NULL, NULL FROM problem prb
  UNION ALL
  SELECT ptk.sys_id, 'problem_task.workaround', ptk.workaround, NULL, NULL FROM problem_task ptk
  UNION ALL
  SELECT ptk.sys_id, 'problem_task.cause_notes', ptk.cause_notes, NULL, NULL FROM problem_task ptk
  UNION ALL
  SELECT ptk.sys_id, 'problem_task.fix_notes', ptk.fix_notes, NULL, NULL FROM problem_task ptk
  UNION ALL
  SELECT ptk.sys_id, 'problem_task.other_reason', ptk.other_reason, NULL, NULL FROM problem_task ptk
  UNION ALL
  SELECT ritm.sys_id, 'catalog item name', cat.name, NULL, NULL
  FROM sc_req_item ritm JOIN sc_cat_item cat ON cat.sys_id = ritm.cat_item
  UNION ALL
  SELECT io.request_item, 'request form answer', opt.value, opt.sys_created_on, opt.sys_created_by
  FROM sc_item_option_mtom io JOIN sc_item_option opt ON opt.sys_id = io.sc_item_option
  UNION ALL
  SELECT jt.element_id, 'journal:' + jt.element, jt.value, jt.sys_created_on, jt.sys_created_by
  FROM sys_journal_field jt JOIN scope sj ON sj.sys_id = jt.element_id
  UNION ALL
  SELECT apr.sysapproval, 'approval reason', apr.approval_reason, apr.sys_updated_on, NULL FROM sysapproval_approver apr
  UNION ALL
  SELECT apj.sysapproval, 'approval comment', ja.value, ja.sys_created_on, ja.sys_created_by
  FROM sysapproval_approver apj JOIN sys_journal_field ja ON ja.element_id = apj.sys_id
  UNION ALL
  SELECT att.table_sys_id, 'attachment name', att.file_name, att.sys_created_on, att.sys_created_by FROM sys_attachment att
),
config_text AS (                            -- the same for CIs and assets
  SELECT 'CI' AS record_type, ci.sys_id AS record_sys_id, ci.sys_id AS ci_sys_id, 'name' AS matched_field, ci.name AS body FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'short_description', ci.short_description FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'comments', ci.comments FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'attributes', ci.attributes FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'serial_number', ci.serial_number FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'asset_tag', ci.asset_tag FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'fqdn', ci.fqdn FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'ip_address', ci.ip_address FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'mac_address', ci.mac_address FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'correlation_id', ci.correlation_id FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', jc.element_id, jc.element_id, 'journal:' + jc.element, jc.value
  FROM sys_journal_field jc JOIN cmdb_ci cij ON cij.sys_id = jc.element_id
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'display_name', ast.display_name FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'asset_tag', ast.asset_tag FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'serial_number', ast.serial_number FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'comments', ast.comments FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'disposal_reason', ast.disposal_reason FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', jn.element_id, asj.ci, 'journal:' + jn.element, jn.value
  FROM sys_journal_field jn JOIN alm_asset asj ON asj.sys_id = jn.element_id
),
config_hit AS (
  SELECT x.record_type, x.record_sys_id, NULLIF(x.ci_sys_id, '') AS ci_sys_id, x.matched_field, x.body AS matched_text, k.term
  FROM config_text x
  JOIN keyword k ON LOWER(x.body) LIKE '%' + LOWER(k.term) + '%'
),
ci_link AS (                                -- every way a ticket points at a CI
  SELECT s.sys_id AS task_sys_id, s.cmdb_ci AS ci_sys_id, 'primary CI' AS link_type FROM scope s
  UNION ALL
  SELECT tc.task, tc.ci_item, 'affected CI' FROM task_ci tc
  UNION ALL
  SELECT ts.task, ts.cmdb_ci_service, 'impacted service' FROM task_cmdb_ci_service ts
),
hit AS (
  SELECT x.task_sys_id, 'Text' AS found_by, x.matched_field, x.body AS matched_text, x.matched_at, x.written_by, k.term,
         CAST(NULL AS nvarchar(32)) AS ci_sys_id
  FROM ticket_text x
  JOIN scope sc  ON sc.sys_id = x.task_sys_id
  JOIN keyword k ON LOWER(x.body) LIKE '%' + LOWER(k.term) + '%'
  UNION ALL                                 -- tickets that do not name the keyword, but are linked to a CI that does
  SELECT l.task_sys_id, 'Linked CI', l.link_type + ': ' + c.record_type + ' ' + c.matched_field, c.matched_text, NULL, NULL, c.term, c.ci_sys_id
  FROM config_hit c
  JOIN ci_link l ON l.ci_sys_id = c.ci_sys_id
  JOIN scope sl  ON sl.sys_id = l.task_sys_id
),
weighted AS (
  SELECT h.task_sys_id, h.term, h.found_by, h.matched_field, h.matched_at,
         CASE WHEN h.matched_field = 'short_description' THEN 5
              WHEN h.found_by = 'Linked CI' THEN 2
              WHEN h.matched_field LIKE 'journal:%' OR h.matched_field IN ('request form answer', 'approval comment', 'attachment name') THEN 1
              ELSE 3 END AS weight
  FROM hit h
)
SELECT
  s.number,
  cls.label                AS ticket_type,
  s.short_description,
  s.active,
  s.opened_at,
  s.closed_at,
  cr.start_date            AS change_planned_start,
  cr.end_date              AS change_planned_end,
  pci.name                 AS primary_ci_name,
  s.cmdb_ci                AS ci_sys_id,
  SUM(w.weight)            AS score,
  COUNT(DISTINCT w.term)   AS keywords_found,
  SUM(CASE WHEN w.found_by = 'Text' THEN 1 ELSE 0 END)      AS text_hits,
  SUM(CASE WHEN w.found_by = 'Linked CI' THEN 1 ELSE 0 END) AS linked_ci_hits,
  MAX(w.matched_at)        AS last_note_hit,
  s.sys_id                 AS task_sys_id
FROM weighted w
JOIN scope s                 ON s.sys_id   = w.task_sys_id
LEFT JOIN sys_db_object cls  ON cls.name   = s.sys_class_name
LEFT JOIN change_request cr  ON cr.sys_id  = s.sys_id
LEFT JOIN cmdb_ci pci        ON pci.sys_id = s.cmdb_ci
GROUP BY s.sys_id, s.number, cls.label, s.short_description, s.active, s.opened_at, s.closed_at,
         cr.start_date, cr.end_date, pci.name, s.cmdb_ci
ORDER BY score DESC, s.opened_at DESC;
```

## 3. CIs, assets and knowledge articles that match

```sql
WITH keyword AS (
  SELECT 'lnx-web-01' AS term
  UNION ALL
  SELECT '10.20.30.41'
),
record_text AS (
  SELECT 'CI' AS record_type, ci.sys_id AS record_sys_id, ci.sys_id AS ci_sys_id, 'name' AS matched_field, ci.name AS body FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'short_description', ci.short_description FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'comments', ci.comments FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'attributes', ci.attributes FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'serial_number', ci.serial_number FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'asset_tag', ci.asset_tag FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'fqdn', ci.fqdn FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'ip_address', ci.ip_address FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'mac_address', ci.mac_address FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', ci.sys_id, ci.sys_id, 'correlation_id', ci.correlation_id FROM cmdb_ci ci
  UNION ALL
  SELECT 'CI', jc.element_id, jc.element_id, 'journal:' + jc.element, jc.value
  FROM sys_journal_field jc JOIN cmdb_ci cij ON cij.sys_id = jc.element_id
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'display_name', ast.display_name FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'asset_tag', ast.asset_tag FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'serial_number', ast.serial_number FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'comments', ast.comments FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.ci, 'disposal_reason', ast.disposal_reason FROM alm_asset ast
  UNION ALL
  SELECT 'Asset', jn.element_id, asj.ci, 'journal:' + jn.element, jn.value
  FROM sys_journal_field jn JOIN alm_asset asj ON asj.sys_id = jn.element_id
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS nvarchar(32)), 'number', kb.number FROM kb_knowledge kb
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS nvarchar(32)), 'short_description', kb.short_description FROM kb_knowledge kb
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS nvarchar(32)), 'description', kb.description FROM kb_knowledge kb
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS nvarchar(32)), 'text', kb.text FROM kb_knowledge kb
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS nvarchar(32)), 'meta', kb.meta FROM kb_knowledge kb
),
hit AS (
  SELECT x.record_type, x.record_sys_id, x.ci_sys_id, x.matched_field, x.body AS matched_text, k.term
  FROM record_text x
  JOIN keyword k ON LOWER(x.body) LIKE '%' + LOWER(k.term) + '%'
)
SELECT
  h.record_type,
  COALESCE(ci.name, a.display_name, kn.number) AS record_name,
  ci.sys_class_name        AS ci_class,
  h.term                   AS keyword_found,
  h.matched_field,
  SUBSTRING(h.matched_text,
            CASE WHEN CHARINDEX(LOWER(h.term), LOWER(h.matched_text)) > 80
                 THEN CHARINDEX(LOWER(h.term), LOWER(h.matched_text)) - 80
                 ELSE 1 END,
            200) AS snippet,
  h.ci_sys_id,
  h.record_sys_id
FROM hit h
LEFT JOIN cmdb_ci ci         ON ci.sys_id = h.record_sys_id
LEFT JOIN alm_asset a        ON a.sys_id  = h.record_sys_id
LEFT JOIN kb_knowledge kn    ON kn.sys_id = h.record_sys_id
ORDER BY h.record_type, record_name, h.matched_field;
```

## 4. Optional: text that was changed or removed later

```sql
WITH params AS (
  SELECT CAST('2026-11-01T00:00:00' AS datetime2(0)) AS since
),
keyword AS (
  SELECT 'lnx-web-01' AS term
)
SELECT
  au.tablename             AS record_table,
  au.documentkey           AS record_sys_id,
  tk.number,
  au.fieldname             AS changed_field,
  k.term                   AS keyword_found,
  au.oldvalue              AS old_value,
  au.newvalue              AS new_value,
  au.[user]                AS changed_by,
  au.sys_created_on        AS changed_at,
  tk.cmdb_ci               AS ci_sys_id
FROM sys_audit au
CROSS JOIN params p
JOIN keyword k       ON LOWER(au.oldvalue) LIKE '%' + LOWER(k.term) + '%'
                     OR LOWER(au.newvalue) LIKE '%' + LOWER(k.term) + '%'
LEFT JOIN task tk    ON tk.sys_id = au.documentkey
WHERE au.sys_created_on >= p.since
ORDER BY au.sys_created_on DESC;
```

## Notes

- With a case-insensitive collation you can remove `LOWER` on both sides.
- `hit` is evaluated several times. For repeated searches, write `ticket_text` to a table with a full-text index on `body` and use `CONTAINS`.
- `%`, `_` and `[` in a keyword are wildcards in T-SQL `LIKE`. Escape `[` as `[[]`.
