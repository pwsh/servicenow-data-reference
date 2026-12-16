---
title: "Research search: a keyword across every ticket field, work note, request answer, CI, asset and article"
kind: query
release: brazil
base_table: task
tags: [search, keyword, research, root-cause, discovery, incident, change_request, problem, sc_request, sc_req_item, sc_item_option, work_notes, comments, sys_journal_field, cmdb_ci, alm_asset, kb_knowledge, sys_audit, attachment, LIKE]
uses:
  - task.sys_id
  - task.number
  - task.sys_class_name
  - task.short_description
  - task.description
  - task.close_notes
  - task.correlation_id
  - task.correlation_display
  - task.cmdb_ci
  - task.active
  - task.state
  - task.priority
  - task.assignment_group
  - task.assigned_to
  - task.opened_at
  - task.closed_at
  - task.sys_updated_on
  - incident.sys_id
  - incident.cause
  - incident.business_impact
  - change_request.sys_id
  - change_request.justification
  - change_request.implementation_plan
  - change_request.backout_plan
  - change_request.test_plan
  - change_request.change_plan
  - change_request.risk_impact_analysis
  - change_request.cab_recommendation
  - change_request.review_comments
  - change_request.on_hold_reason
  - change_task.sys_id
  - change_task.on_hold_reason
  - sc_request.sys_id
  - sc_request.special_instructions
  - sc_request.delivery_address
  - problem.sys_id
  - problem.workaround
  - problem.cause_notes
  - problem.fix_notes
  - problem.review_outcome
  - problem_task.sys_id
  - problem_task.workaround
  - problem_task.cause_notes
  - problem_task.fix_notes
  - problem_task.other_reason
  - sc_req_item.sys_id
  - sc_cat_item.name
  - sc_cat_item.sys_id
  - sc_req_item.cat_item
  - sc_item_option_mtom.request_item
  - sc_item_option.value
  - sc_item_option.sys_created_on
  - sc_item_option.sys_created_by
  - sc_item_option.sys_id
  - sc_item_option_mtom.sc_item_option
  - sys_journal_field.element_id
  - sys_journal_field.element
  - sys_journal_field.value
  - sys_journal_field.sys_created_on
  - sys_journal_field.sys_created_by
  - sysapproval_approver.sysapproval
  - sysapproval_approver.approval_reason
  - sysapproval_approver.sys_updated_on
  - sysapproval_approver.sys_id
  - sys_attachment.table_sys_id
  - sys_attachment.file_name
  - sys_attachment.sys_created_on
  - sys_attachment.sys_created_by
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.short_description
  - cmdb_ci.comments
  - cmdb_ci.attributes
  - cmdb_ci.serial_number
  - cmdb_ci.asset_tag
  - cmdb_ci.fqdn
  - cmdb_ci.ip_address
  - cmdb_ci.mac_address
  - cmdb_ci.correlation_id
  - alm_asset.sys_id
  - alm_asset.ci
  - alm_asset.display_name
  - alm_asset.asset_tag
  - alm_asset.serial_number
  - alm_asset.comments
  - alm_asset.disposal_reason
  - task_ci.task
  - task_ci.ci_item
  - task_cmdb_ci_service.task
  - task_cmdb_ci_service.cmdb_ci_service
  - sys_db_object.label
  - change_request.start_date
  - change_request.end_date
  - sys_user_group.name
  - sys_user.name
  - sys_db_object.name
  - sys_user_group.sys_id
  - sys_user.sys_id
  - kb_knowledge.sys_id
  - kb_knowledge.number
  - kb_knowledge.short_description
  - kb_knowledge.description
  - kb_knowledge.text
  - kb_knowledge.meta
  - cmdb_ci.sys_class_name
  - sys_audit.tablename
  - sys_audit.documentkey
  - sys_audit.fieldname
  - sys_audit.oldvalue
  - sys_audit.newvalue
  - sys_audit.user
  - sys_audit.sys_created_on
  - sc_item_option.item_option_new
  - sys_journal_field.name
rest_paths:
  - task:cmdb_ci.name
  - task:assignment_group.name
  - change_request:cmdb_ci.name
  - problem:cmdb_ci.name
  - sc_item_option_mtom:sc_item_option.value
  - sc_item_option_mtom:request_item.number
  - sc_item_option_mtom:request_item.sys_updated_on
  - sc_item_option_mtom:request_item.short_description
  - sc_item_option_mtom:sc_item_option.item_option_new
  - task_ci:task.number
  - task_ci:task.sys_class_name
  - task_ci:task.short_description
  - task_ci:ci_item.name
---

# Research search: one keyword across every text field

**TL;DR for models:** Use this to find **every ticket that mentions a device, service, IP address or error text**, when looking for causes or past changes. It searches ticket text, plans and notes, work notes and comments, request form answers, approvals, attachment names, CI and asset fields and notes, and knowledge articles. It also finds tickets that never mention the keyword but are **linked to a CI or asset that does**. `found_by` tells the two apart. Keys: `task_sys_id`, `ci_sys_id`. It is slow by design. For a quick look use [query 13](13-keyword-search-across-tasks.md), which covers the main fields only.

All columns were checked on a Brazil base instance. The SQL was tested on a small made-up dataset, not yet on a real replica. The REST calls have not been run.

## What is searched

| Area | Fields |
|---|---|
| Every ticket (`task` and all its classes) | `number`, `short_description`, `description`, `close_notes`, `correlation_id`, `correlation_display` |
| Work notes, comments and other journals | `sys_journal_field.value` of tickets, CIs, assets and approvals |
| Incident | `cause`, `business_impact` |
| Change, change task | `justification`, `implementation_plan`, `backout_plan`, `test_plan`, `change_plan`, `risk_impact_analysis`, `cab_recommendation`, `review_comments`, `on_hold_reason` |
| Problem, problem task | `workaround`, `cause_notes`, `fix_notes`, `review_outcome`, `other_reason` |
| Request | `special_instructions`, `delivery_address`, catalog item name, **answers typed on the request form** (`sc_item_option.value`) |
| Approvals | `approval_reason`, comments |
| Attachments | File name only, not the content |
| CI | `name`, `short_description`, `comments`, `attributes`, `serial_number`, `asset_tag`, `fqdn`, `ip_address`, `mac_address`, `correlation_id`, notes |
| Asset | `display_name`, `asset_tag`, `serial_number`, `comments`, `disposal_reason`, notes |
| Knowledge (statement 3) | `number`, `short_description`, `description`, `text`, `meta` |
| Old and new values of changed fields (statement 4) | `sys_audit.oldvalue`, `sys_audit.newvalue` |

Because `task` holds every class, tickets of store apps (security incidents, customer cases, GRC issues, work orders) are found by their common fields and work notes. Add their own text columns as extra lines in `ticket_text`.

## How to search well

- **Enter every name of the thing.** Put the host name, the short name, the IP address, the serial number and the service name in `keyword`, one line each. `term` in the result shows which one matched.
- **Avoid very short keywords.** `db` also matches `sandbox`.
- **Look at `change_planned_start` and `change_planned_end`** to see which changes ran just before the trouble began.
- **`_` and `%` are wildcards** in `LIKE`. `srv_01` also matches `srv-01`, which is often welcome.

## REST Table API

No single call can do this. Run these and merge the results on the ticket's sys_id. Encode the keyword. Always keep the date filter.

**1. Common fields of all tickets.** The filter reads: updated since the date, and any of the fields contains the keyword.

```http
GET https://<instance>.service-now.com/api/now/table/task?sysparm_query=sys_updated_on%3E%3Djavascript%3Ags.daysAgoStart(180)%5Eshort_descriptionLIKE<keyword>%5EORdescriptionLIKE<keyword>%5EORclose_notesLIKE<keyword>%5EORcorrelation_idLIKE<keyword>%5EORDERBYDESCopened_at&sysparm_fields=sys_id,number,sys_class_name,short_description,active,opened_at,closed_at,cmdb_ci,cmdb_ci.name,assignment_group.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

**2. Fields of one class.** Same pattern, one call per table, with the fields from the list above:

```http
GET https://<instance>.service-now.com/api/now/table/change_request?sysparm_query=sys_updated_on%3E%3Djavascript%3Ags.daysAgoStart(180)%5EjustificationLIKE<keyword>%5EORimplementation_planLIKE<keyword>%5EORbackout_planLIKE<keyword>%5EORtest_planLIKE<keyword>%5EORchange_planLIKE<keyword>%5EORrisk_impact_analysisLIKE<keyword>%5EORreview_commentsLIKE<keyword>&sysparm_fields=sys_id,number,short_description,start_date,end_date,cmdb_ci.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/problem?sysparm_query=sys_updated_on%3E%3Djavascript%3Ags.daysAgoStart(180)%5EworkaroundLIKE<keyword>%5EORcause_notesLIKE<keyword>%5EORfix_notesLIKE<keyword>&sysparm_fields=sys_id,number,short_description,cmdb_ci.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

**3. Work notes and comments** (the slowest call; shorten the window if it times out):

```http
GET https://<instance>.service-now.com/api/now/table/sys_journal_field?sysparm_query=sys_created_on%3E%3Djavascript%3Ags.daysAgoStart(90)%5EvalueLIKE<keyword>&sysparm_fields=name,element_id,element,value,sys_created_on,sys_created_by&sysparm_limit=1000
```

`name` is the table and `element_id` the record: a ticket, CI, asset or approval.

**4. Request form answers:**

```http
GET https://<instance>.service-now.com/api/now/table/sc_item_option_mtom?sysparm_query=sc_item_option.valueLIKE<keyword>%5Erequest_item.sys_updated_on%3E%3Djavascript%3Ags.daysAgoStart(180)&sysparm_fields=request_item,request_item.number,request_item.short_description,sc_item_option.value,sc_item_option.item_option_new&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

**5. CIs and assets, then the tickets linked to them:**

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=nameLIKE<keyword>%5EORshort_descriptionLIKE<keyword>%5EORcommentsLIKE<keyword>%5EORfqdnLIKE<keyword>%5EORip_addressLIKE<keyword>%5EORserial_numberLIKE<keyword>%5EORasset_tagLIKE<keyword>&sysparm_fields=sys_id,name,sys_class_name,ip_address&sysparm_display_value=all&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/alm_asset?sysparm_query=display_nameLIKE<keyword>%5EORcommentsLIKE<keyword>%5EORserial_numberLIKE<keyword>%5EORasset_tagLIKE<keyword>&sysparm_fields=sys_id,display_name,asset_tag,ci&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/task?sysparm_query=cmdb_ciIN<ci ids>&sysparm_fields=sys_id,number,sys_class_name,short_description,opened_at&sysparm_display_value=all&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=ci_itemIN<ci ids>&sysparm_fields=task,task.number,task.sys_class_name,task.short_description,ci_item.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

**6. The rest:** `sysapproval_approver` with `approval_reasonLIKE`, `sys_attachment` with `file_nameLIKE`, `kb_knowledge` with `short_descriptionLIKE` or `textLIKE`.

The text index (`123TEXTQUERY321`) is faster but cannot say which field matched. See [query 13](13-keyword-search-across-tasks.md).

## Database view (sys_db_view)

Not suited. A view joins tables side by side, while this search stacks many fields of unrelated tables. Use REST or SQL.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/29-keyword-research-all-text.md](mssql/29-keyword-research-all-text.md), which has complete T-SQL statements.

Set the dates in `params` and the search words in `keyword`.

### Every hit, newest ticket first

```sql
WITH params AS (
  SELECT TIMESTAMP '2026-06-01 00:00:00' AS since,       -- tickets touched after this
         TIMESTAMP '2026-12-31 00:00:00' AS until_date   -- and opened before this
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
  SELECT s.sys_id AS task_sys_id, 'number' AS matched_field, s.number AS body, CAST(NULL AS TIMESTAMP) AS matched_at, CAST(NULL AS VARCHAR(40)) AS written_by FROM scope s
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
  SELECT jt.element_id, 'journal:' || jt.element, jt.value, jt.sys_created_on, jt.sys_created_by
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
  SELECT 'CI', jc.element_id, jc.element_id, 'journal:' || jc.element, jc.value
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
  SELECT 'Asset', jn.element_id, asj.ci, 'journal:' || jn.element, jn.value
  FROM sys_journal_field jn JOIN alm_asset asj ON asj.sys_id = jn.element_id
),
config_hit AS (
  SELECT x.record_type, x.record_sys_id, NULLIF(x.ci_sys_id, '') AS ci_sys_id, x.matched_field, x.body AS matched_text, k.term
  FROM config_text x
  JOIN keyword k ON LOWER(x.body) LIKE '%' || LOWER(k.term) || '%'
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
         CAST(NULL AS VARCHAR(32)) AS ci_sys_id
  FROM ticket_text x
  JOIN scope sc  ON sc.sys_id = x.task_sys_id
  JOIN keyword k ON LOWER(x.body) LIKE '%' || LOWER(k.term) || '%'
  UNION ALL                                 -- tickets that do not name the keyword, but are linked to a CI that does
  SELECT l.task_sys_id, 'Linked CI', l.link_type || ': ' || c.record_type || ' ' || c.matched_field, c.matched_text, NULL, NULL, c.term, c.ci_sys_id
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
  SUBSTRING(h.matched_text
            FROM CASE WHEN POSITION(LOWER(h.term) IN LOWER(h.matched_text)) > 80
                      THEN POSITION(LOWER(h.term) IN LOWER(h.matched_text)) - 80
                      ELSE 1 END
            FOR 200)       AS snippet,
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

### One row per ticket, best match first

Start here when there are many hits. The score is a simple weight: 5 for the short description, 3 for other ticket fields, 2 for a linked CI, 1 for each note or answer.

```sql
-- add after the CTEs of the first statement:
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

### CIs, assets and knowledge articles that match

These are not tickets. Use them to find more names to search for. No date filter applies.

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
  SELECT 'CI', jc.element_id, jc.element_id, 'journal:' || jc.element, jc.value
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
  SELECT 'Asset', jn.element_id, asj.ci, 'journal:' || jn.element, jn.value
  FROM sys_journal_field jn JOIN alm_asset asj ON asj.sys_id = jn.element_id
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS VARCHAR(32)), 'number', kb.number FROM kb_knowledge kb
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS VARCHAR(32)), 'short_description', kb.short_description FROM kb_knowledge kb
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS VARCHAR(32)), 'description', kb.description FROM kb_knowledge kb
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS VARCHAR(32)), 'text', kb.text FROM kb_knowledge kb
  UNION ALL
  SELECT 'Knowledge', kb.sys_id, CAST(NULL AS VARCHAR(32)), 'meta', kb.meta FROM kb_knowledge kb
),
hit AS (
  SELECT x.record_type, x.record_sys_id, x.ci_sys_id, x.matched_field, x.body AS matched_text, k.term
  FROM record_text x
  JOIN keyword k ON LOWER(x.body) LIKE '%' || LOWER(k.term) || '%'
)
SELECT
  h.record_type,
  COALESCE(ci.name, a.display_name, kn.number) AS record_name,
  ci.sys_class_name        AS ci_class,
  h.term                   AS keyword_found,
  h.matched_field,
  SUBSTRING(h.matched_text
            FROM CASE WHEN POSITION(LOWER(h.term) IN LOWER(h.matched_text)) > 80
                      THEN POSITION(LOWER(h.term) IN LOWER(h.matched_text)) - 80
                      ELSE 1 END
            FOR 200)       AS snippet,
  h.ci_sys_id,
  h.record_sys_id
FROM hit h
LEFT JOIN cmdb_ci ci         ON ci.sys_id = h.record_sys_id
LEFT JOIN alm_asset a        ON a.sys_id  = h.record_sys_id
LEFT JOIN kb_knowledge kn    ON kn.sys_id = h.record_sys_id
ORDER BY h.record_type, record_name, h.matched_field;
```

### Optional: text that was changed or removed later

The audit history keeps the old value of audited fields. This finds a keyword that somebody has since edited out. It is the slowest statement, so keep the dates narrow.

```sql
WITH params AS (
  SELECT TIMESTAMP '2026-11-01 00:00:00' AS since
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
  au."user"                AS changed_by,
  au.sys_created_on        AS changed_at,
  tk.cmdb_ci               AS ci_sys_id
FROM sys_audit au
CROSS JOIN params p
JOIN keyword k       ON LOWER(au.oldvalue) LIKE '%' || LOWER(k.term) || '%'
                     OR LOWER(au.newvalue) LIKE '%' || LOWER(k.term) || '%'
LEFT JOIN task tk    ON tk.sys_id = au.documentkey
WHERE au.sys_created_on >= p.since
ORDER BY au.sys_created_on DESC;
```

### Making it bearable on a large system

- **Run it on a replica**, outside busy hours, never on the production instance's own database.
- **Shorten the window first.** `since` limits tickets by last update, so an old ticket with a fresh work note is still found.
- **Delete lines you do not need** from `ticket_text` and `config_text`. Each line is one scan. Journals are the most expensive.
- **Searching often?** Write `ticket_text` and `config_text` to a table every night and put a full-text index on `body`. Then only the last step runs per search.

### Replicator notes

- **Per-class tables.** If your replica keeps only a class's own columns in `incident` or `change_request`, the query still works, because it reads the common fields from `task`.
- **HTML.** `workaround`, `cause_notes`, `fix_notes` and article text are HTML. Formatting tags can split a phrase, so also try a single word.
- **Cut text.** Some replicas shorten long text. Text beyond the cut cannot be found.
- **Missing tables.** `sys_journal_field`, `sys_audit`, `sys_attachment` and `sc_item_option` are often left out of replicas. Remove their lines if so, and remember the gap when nothing is found.

## Notes / pitfalls

- **No hits does not mean no ticket.** Check the list above for what your replica holds, and read access when using REST.
- **A linked ticket is a weaker clue.** With `found_by` = `Linked CI`, the ticket itself may not mention the keyword.
- **Form answers can be sys_ids.** When the form has a lookup field, `sc_item_option.value` holds the sys_id of the chosen CI. Add that sys_id as another keyword to find those requests.
- **Passwords and personal data** can appear in notes and form answers. Treat the result as confidential.
- **Next step:** [query 11](11-ci-to-tasks-reverse.md) lists all tickets of a CI, [query 12](12-worklog-timeline.md) shows the full history of one ticket, and [query 18](18-incident-problem-change-chain.md) follows incident, problem and change.

## Gaps

- Attachment content, emails (`sys_email`), multi-row form answers (`sc_multi_row_question_answer`) and monitoring events are not searched.
- The weights in the score are our choice.
