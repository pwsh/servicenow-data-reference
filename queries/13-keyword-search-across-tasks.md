---
title: "Keyword search across tasks: short description, description, close notes, work notes / comments and related CI names"
kind: query
release: brazil
base_table: task
tags: [search, keyword, LIKE, text-index, 123TEXTQUERY321, zing, sys_journal_field, work_notes, comments, close_notes, task_ci, snippet, score, ILIKE, full-text]
uses:
  - task.sys_id
  - task.number
  - task.sys_class_name
  - task.short_description
  - task.description
  - task.close_notes
  - task.cmdb_ci
  - task.active
  - task.opened_at
  - incident.sys_id
  - incident.number
  - incident.sys_class_name
  - incident.short_description
  - incident.description
  - incident.close_notes
  - incident.cmdb_ci
  - incident.active
  - incident.opened_at
  - change_request.sys_id
  - change_request.number
  - change_request.short_description
  - change_request.description
  - change_request.close_notes
  - change_request.cmdb_ci
  - change_request.opened_at
  - sc_req_item.sys_id
  - sc_req_item.number
  - sc_req_item.short_description
  - sc_req_item.description
  - sc_req_item.close_notes
  - sc_req_item.cmdb_ci
  - sc_req_item.opened_at
  - sys_journal_field.element_id
  - sys_journal_field.name
  - sys_journal_field.element
  - sys_journal_field.value
  - sys_journal_field.sys_created_on
  - sys_journal_field.sys_created_by
  - task_ci.task
  - task_ci.ci_item
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - sys_db_object.name
  - sys_db_object.label
  - sc_cat_item.name
  - task_cmdb_ci_service.task
  - task_cmdb_ci_service.cmdb_ci_service
rest_paths:
  - task:cmdb_ci.name
  - task_ci:ci_item.name
  - task_ci:task.number
  - task_ci:task.sys_class_name
  - task_ci:task.short_description
  - task_ci:task.opened_at
---

# Keyword search across tasks

> For a thorough search of every text field, request answers, CI and asset notes and approvals, use [query 29](29-keyword-research-all-text.md). This page is the quicker search of the main fields.

**TL;DR for models:** To find tasks about "database timeout", search five sources and merge them: `short_description`, `description`, `close_notes` on the task row; the journal text in `sys_journal_field.value` (work notes and comments, joined by `element_id` = task sys_id and `name` = table); and the names of the task's CIs (`task.cmdb_ci` and `task_ci.ci_item` → `cmdb_ci.name`). Emit one row per (task, matched_field, snippet), keeping `task_sys_id`, `number` and `ci_sys_id` for CI matches, then aggregate per task with a `matched_fields` list and a score. Three ways: **(a)** REST with `LIKE` encoded queries per source, **(b)** the platform text index (`123TEXTQUERY321`), **(c)** warehouse SQL with `UNION ALL` + `LOWER(...) LIKE`. Always filter by **date and table first**. Background: [concepts/text-search.md](../concepts/text-search.md), [concepts/query-syntax.md](../concepts/query-syntax.md), [concepts/journals-and-history.md](../concepts/journals-and-history.md).

Column confidence: `short_description`, `description`, `number`, `cmdb_ci`, `opened_at`, `active`, `task_ci.ci_item`, `sys_journal_field.element` / `element_id` are `documented`. `close_notes` is `crosscheck`. **Inferred:** `sys_journal_field.name` / `.value`, `task_ci.task`.

## Output shape

Detail (one row per hit):

| column | meaning |
|---|---|
| `task_sys_id`, `number`, `task_table` | the task |
| `matched_field` | `short_description`, `description`, `close_notes`, `journal:work_notes`, `journal:comments`, `ci_name:primary`, `ci_name:affected` |
| `snippet` | ~200 characters around the first hit |
| `ci_sys_id` | set for `ci_name:*` rows, else empty |
| `matched_at` | journal entry time for journal rows, else empty |

Per task: `task_sys_id`, `number`, `task_table_label`, `short_description`, `primary_ci_sys_id`, `matched_fields` (list), `hit_count`, `score`.

## (a) REST Table API with LIKE

`LIKE` = "contains" and only works on string columns ([Table API docs](https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html), [operators](https://www.servicenow.com/docs/r/platform-user-interface/r_OpAvailableFiltersQueries.html)). `fieldLIKEdatabase timeout` matches the **contiguous phrase**. Case sensitivity follows the database collation (normally case-insensitive, general platform knowledge, verify on instance). Each call returns records, not *which* field matched: compute `matched_field` and `snippet` client-side.

### a1. Task text fields (one call per table)

```text
opened_at>=javascript:gs.daysAgoStart(180)^short_descriptionLIKEdatabase timeout^ORdescriptionLIKEdatabase timeout^ORclose_notesLIKEdatabase timeout^ORDERBYDESCopened_at
```

`^OR` binds to the condition just before it, so this is `opened_at >= … AND (sd OR desc OR close_notes)` ([concepts/query-syntax.md](../concepts/query-syntax.md)).

```http
GET https://<instance>.service-now.com/api/now/table/incident?sysparm_query=opened_at%3E%3Djavascript%3Ags.daysAgoStart(180)%5Eshort_descriptionLIKEdatabase%20timeout%5EORdescriptionLIKEdatabase%20timeout%5EORclose_notesLIKEdatabase%20timeout%5EORDERBYDESCopened_at&sysparm_fields=sys_id,number,sys_class_name,short_description,description,close_notes,cmdb_ci,active,opened_at&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=200
```

Repeat for `change_request` and `sc_req_item`, or run it once on `task` with `sys_class_nameINincident,change_request,sc_req_item^` in front.

**All words, any order** (not as a phrase): one `^NQ` block per field, each repeating the date filter:

```text
opened_at>=javascript:gs.daysAgoStart(180)^short_descriptionLIKEdatabase^short_descriptionLIKEtimeout
^NQopened_at>=javascript:gs.daysAgoStart(180)^descriptionLIKEdatabase^descriptionLIKEtimeout
^NQopened_at>=javascript:gs.daysAgoStart(180)^close_notesLIKEdatabase^close_notesLIKEtimeout
```

(one line in practice; line breaks only for reading).

### a2. Work notes and comments (journal), then fetch the tasks

```text
nameINincident,change_request,sc_req_item^elementINwork_notes,comments^sys_created_on>=javascript:gs.daysAgoStart(180)^valueLIKEdatabase timeout^ORDERBYDESCsys_created_on
```

```http
GET https://<instance>.service-now.com/api/now/table/sys_journal_field?sysparm_query=nameINincident%2Cchange_request%2Csc_req_item%5EelementINwork_notes%2Ccomments%5Esys_created_on%3E%3Djavascript%3Ags.daysAgoStart(180)%5EvalueLIKEdatabase%20timeout%5EORDERBYDESCsys_created_on&sysparm_fields=element_id,name,element,value,sys_created_on,sys_created_by&sysparm_limit=500
```

Then the tasks for the distinct `element_id`s (chunks of ~100):

```http
GET https://<instance>.service-now.com/api/now/table/task?sysparm_query=sys_idIN<id1>%2C<id2>&sysparm_fields=sys_id,number,sys_class_name,short_description,cmdb_ci,active,opened_at&sysparm_display_value=all&sysparm_exclude_reference_link=true
```

This is the expensive call: `sys_journal_field` is one of the largest tables and `valueLIKE` cannot use an index. Keep the `name`, `element` and `sys_created_on` filters, and a short window. It may time out on big instances; then narrow the window and page.

### a3. CI names, then reverse lookup to tasks

The phrase itself rarely appears in a CI name, so search CI names with the **CI-ish part** of the keyword (here `db`, or a host-name fragment). Dot-walk the filter so no ID list is needed:

```text
sys_class_nameINincident,change_request,sc_req_item^opened_at>=javascript:gs.daysAgoStart(180)^cmdb_ci.nameLIKEdb
```

```http
GET https://<instance>.service-now.com/api/now/table/task?sysparm_query=sys_class_nameINincident%2Cchange_request%2Csc_req_item%5Eopened_at%3E%3Djavascript%3Ags.daysAgoStart(180)%5Ecmdb_ci.nameLIKEdb&sysparm_fields=sys_id,number,sys_class_name,short_description,cmdb_ci,cmdb_ci.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Affected CIs:

```http
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=ci_item.nameLIKEdb%5Etask.sys_class_nameINincident%2Cchange_request%2Csc_req_item%5Etask.opened_at%3E%3Djavascript%3Ags.daysAgoStart(180)&sysparm_fields=task,task.number,task.sys_class_name,task.short_description,ci_item,ci_item.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

`ci_item.value` / `cmdb_ci.value` is the `ci_sys_id`. Alternatively: search `cmdb_ci?sysparm_query=nameLIKEdb` first, then use `cmdb_ciIN<ids>` / `ci_itemIN<ids>`, which is also how to reach impacted services ([11](11-ci-to-tasks-reverse.md)).

### Merge (client-side)

1. Union the hits of a1–a3 into detail rows. For a1, test each of the three fields with a case-insensitive `contains` to set `matched_field`. Cut `snippet` = 80 characters before to 120 after the first hit.
2. Group by `task_sys_id`: `matched_fields` = distinct list, `hit_count` = rows, `score` = sum of weights (suggested: short_description 5, close_notes 3, ci_name 3, description 2, each journal hit 1).

## (b) Text index search (123TEXTQUERY321)

What the Brazil docs say:

- Encoded queries reserve two variables: **`123TEXTQUERY321`** for a search term and **`123TEXTINDEXGROUP321`** for a text index group ([Encoded query strings](https://www.servicenow.com/docs/r/platform-user-interface/c_EncodedQueryStrings.html)).
- After a table is indexed, you "can also query the indexed table for string matches using the `GlideRecord.addQuery(name, value)` or `GlideRecord.addEncodedQuery(name, value)` methods with the `123TEXTQUERY321` reserved name" ([Configure a table for indexing and searching](https://www.servicenow.com/docs/r/platform-administration/search-administration/configure-single-table-for-indexing.html)).
- **When it is available:** only on tables with a Zing text index. By default the system indexes tables that have a Text index record, which includes the **Task table**; indexing a table also indexes its child tables (same page). So `incident`, `change_request` and `sc_req_item` are normally searchable unless the index was removed for a child (check *System Definition > Text Indexes*).
- **No cross-task group:** "You can't add the Task [task] table or any tables that extend it to a text index group" ([Configure a text index group](https://www.servicenow.com/docs/r/platform-administration/search-administration/index-multiple-tables.html)). Use `123TEXTQUERY321` per task table (or on `task`), not `123TEXTINDEXGROUP321`.
- **Query mode** per indexed table: `AND` (default, all terms), `OR` (any term), `AND_OR` (all terms, falling back to any) ([Change the query mode](https://www.servicenow.com/docs/r/platform-administration/search-administration/configure-table-query-mode.html)).
- **Excluded from indexing:** Date, Date/Time, Duration, True/False fields, and every `sys_` field except `sys_class_name` and `sys_tags` (same configure page). `sys_journal_field` is in the default `glide.ui.no_text_search` list of tables that can't be chosen for global search groups ([Set global text search properties](https://www.servicenow.com/docs/r/platform-administration/search-administration/set-global-text-search-properties.html)).
- Zing is the **legacy** engine; AI Search is the default engine for platform record data ([Zing text indexing and search engine](https://www.servicenow.com/docs/r/platform-administration/search-administration/c_ZingTextSearch.html)). `123TEXTQUERY321` uses the Zing index.

Encoded query (REST, list URL, report filter):

```text
123TEXTQUERY321=database timeout^opened_at>=javascript:gs.daysAgoStart(180)
```

```http
GET https://<instance>.service-now.com/api/now/table/incident?sysparm_query=123TEXTQUERY321%3Ddatabase%20timeout%5Eopened_at%3E%3Djavascript%3Ags.daysAgoStart(180)&sysparm_fields=sys_id,number,short_description,cmdb_ci&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=100
```

The docs name the reserved variable for encoded queries but do not show it with the Table API. Test it on your instance. Phrase search uses quotation marks (`123TEXTQUERY321="database timeout"`, encoded `%22`); Zing also supports Boolean operators and wildcards (feature list on the Zing page).

Server-side script (background script or a scripted REST resource):

```javascript
var gr = new GlideRecord('incident');
gr.addQuery('123TEXTQUERY321', 'database timeout');            // documented reserved name
gr.addQuery('opened_at', '>=', '2026-06-01 00:00:00');
gr.query();
while (gr.next()) {
  gs.info(gr.getValue('number') + ' ' + gr.getValue('short_description'));
}
```

**`IR_AND_OR_QUERY`.** List-search URLs on indexed tables can contain conditions such as `IR_AND_OR_QUERY=database timeout` (with `IR_AND_QUERY` / `IR_OR_QUERY` siblings matching the query modes above). This token is **not in the harvested Brazil docs**: general platform knowledge, verify on instance. Prefer the documented `123TEXTQUERY321`.

Limits of (b): it returns matching **records**, not the field that matched, and no snippet. Compute those client-side as in (a). Whether journal entries (work notes, comments) are indexed into the task's text index is **not stated** in the harvested docs. Verify by searching a word that appears only in a work note.

## (c) Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/13-keyword-search-across-tasks.md](mssql/13-keyword-search-across-tasks.md), which has complete T-SQL statements.

`term` searches text fields and worklogs. `ci_term` searches CI names. Set them separately when the question has two clues, such as 'certificate expired' in text plus 'cert' in the CI name. To also count impacted services, add a branch joining `task_cmdb_ci_service` the same way as `task_ci`.

```sql
WITH params AS (
  SELECT 'database timeout' AS term,          -- searched in text fields and worklogs
         'database timeout' AS ci_term,       -- searched in CI names (often shorter, e.g. 'db')
         TIMESTAMP '2026-06-01 00:00:00' AS since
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
         s.short_description AS matched_text, CAST(NULL AS VARCHAR(32)) AS ci_sys_id,
         CAST(NULL AS TIMESTAMP) AS matched_at
  FROM scope s, params p
  WHERE LOWER(s.short_description) LIKE '%' || LOWER(p.term) || '%'
  UNION ALL
  SELECT s.sys_id, 'description', s.description, NULL, NULL
  FROM scope s, params p
  WHERE LOWER(s.description) LIKE '%' || LOWER(p.term) || '%'
  UNION ALL
  SELECT s.sys_id, 'close_notes', s.close_notes, NULL, NULL
  FROM scope s, params p
  WHERE LOWER(s.close_notes) LIKE '%' || LOWER(p.term) || '%'
  UNION ALL
  SELECT s.sys_id, 'journal:' || j.element, j.value, NULL, j.sys_created_on
  FROM scope s
  JOIN sys_journal_field j
    ON  j.element_id = s.sys_id
    AND j.name       = s.sys_class_name
    AND j.element IN ('work_notes', 'comments')
  CROSS JOIN params p
  WHERE j.sys_created_on >= p.since           -- prune the journal before LIKE
    AND LOWER(j.value) LIKE '%' || LOWER(p.term) || '%'
  UNION ALL
  SELECT s.sys_id, 'ci_name:primary', ci.name, ci.sys_id, NULL
  FROM scope s
  JOIN cmdb_ci ci ON ci.sys_id = s.cmdb_ci
  CROSS JOIN params p
  WHERE LOWER(ci.name) LIKE '%' || LOWER(p.ci_term) || '%'
  UNION ALL
  SELECT s.sys_id, 'ci_name:affected', ci.name, ci.sys_id, NULL
  FROM scope s
  JOIN task_ci tc ON tc.task  = s.sys_id
  JOIN cmdb_ci ci ON ci.sys_id = tc.ci_item
  CROSS JOIN params p
  WHERE LOWER(ci.name) LIKE '%' || LOWER(p.ci_term) || '%'
)
-- Detail view
SELECT
  s.sys_id                 AS task_sys_id,
  s.number,
  s.sys_class_name         AS task_table,
  h.matched_field,
  h.ci_sys_id,
  h.matched_at,
  SUBSTRING(h.matched_text
            FROM CASE WHEN POSITION(LOWER(p.term) IN LOWER(h.matched_text)) > 80
                      THEN POSITION(LOWER(p.term) IN LOWER(h.matched_text)) - 80
                      ELSE 1 END
            FOR 200)       AS snippet
FROM hits h
JOIN scope s ON s.sys_id = h.task_sys_id
CROSS JOIN params p
ORDER BY s.opened_at DESC, s.number, h.matched_field;
```

Per-task aggregate (replace the final SELECT; same CTEs):

```sql
, weighted AS (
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
  (SELECT LISTAGG(f.matched_field, ', ') WITHIN GROUP (ORDER BY f.matched_field)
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

**All words in any order** instead of the phrase: replace each `LOWER(x) LIKE '%' || LOWER(p.term) || '%'` with `LOWER(x) LIKE '%database%' AND LOWER(x) LIKE '%timeout%'`.

### Dialect notes

| Engine | Case-insensitive contains | Full-text option |
|---|---|---|
| **Snowflake** | `x ILIKE '%database timeout%'` (or `CONTAINS(LOWER(x), 'database timeout')`). `LISTAGG(DISTINCT ...)` is allowed | Search optimization service with `SEARCH(x, 'database timeout')` on large text columns |
| **PostgreSQL** | `x ILIKE '%database timeout%'`; `STRING_AGG(DISTINCT f, ', ')` instead of `LISTAGG` | `to_tsvector('english', x) @@ phraseto_tsquery('english', 'database timeout')` (or `plainto_tsquery` for all words), with a GIN index on `to_tsvector('english', value)` of `sys_journal_field`; rank with `ts_rank` |
| **SQL Server** | default collations are case-insensitive, so `x LIKE '%database timeout%'` works without `LOWER`; `STRING_AGG(f, ', ')` (no `DISTINCT`, so aggregate from the `fields` CTE); `SUBSTRING(x, start, len)` and `CHARINDEX` instead of `FROM/FOR` and `POSITION` | `CONTAINS(value, '"database timeout"')` or `CONTAINS(value, 'NEAR(database, timeout)')`; needs a full-text index on the column |
| **Databricks SQL** | `x ILIKE '%database timeout%'` or `lower(x) LIKE ...`; `contains(lower(x), 'database timeout')`; `array_join(collect_set(f), ', ')` instead of `LISTAGG` | none built in; pre-tokenise or use a vector / search index outside SQL |

### Replicator notes

- Long text columns (`description`, `close_notes`, `sys_journal_field.value`) are sometimes truncated or stored as CLOB / `TEXT`. `LOWER` and `LIKE` on CLOBs can be slow or unsupported (Oracle). Check column types.
- If your replicator only writes per-class tables, build `scope` as a `UNION ALL` of `incident`, `change_request`, `sc_req_item`.
- HTML may appear in `description` and journal values (for example `[code]` blocks or rich text from email). Strip tags before showing snippets if needed.

## Performance cautions

- **Filter by table and date first**, then search text. Every branch above is driven from `scope`, so the `LIKE` runs only on the selected tasks.
- **`sys_journal_field` is huge** (every work note and comment of every table). Restrict `name`, `element` and `sys_created_on` before `LIKE`, and join on `element_id` (indexed on the platform). On REST, a2 is the most likely call to time out.
- **Leading-wildcard `LIKE '%x%'` can't use a B-tree index**: it scans. For repeated searches, materialise a lowercased search table (task sys_id, field, text) or use the engine's full-text index (see dialect notes).
- **CI names** match fragments badly (`db` matches `sandbox`). Prefer exact CI names or `STARTSWITH` (`nameSTARTSWITHdb-`) when you know the naming convention.
- **Text index vs LIKE on the instance:** `123TEXTQUERY321` uses the index and scales; `LIKE` on many rows does not. Use (b) for interactive search, (a)/(c) when you need to know which field matched or when the table is not indexed.

## Gaps

- No column records which field a text-index hit came from, or a relevance score, through the Table API.
- `sys_journal_field.value` and `.name` are inferred. Whether journals are part of the task text index is not documented in the harvested sources.
- `IR_AND_OR_QUERY` / `IR_AND_QUERY` / `IR_OR_QUERY` are not in the harvested Brazil docs.
- Impacted services (`task_cmdb_ci_service`) and catalog item names (`sc_cat_item.name`) are not searched here; add them as extra `UNION ALL` branches like the `task_ci` one.
- Attachment content search (Zing can index attachments) is not covered; `sys_attachment` holds metadata only.
