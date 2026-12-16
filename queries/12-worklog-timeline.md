---
title: "Worklog timeline: work notes and comments of a task (or of all tasks of a CI), with author names, plus audit history and attachments"
kind: query
release: brazil
base_table: sys_journal_field
tags: [journal, work_notes, comments, sys_journal_field, activity, timeline, author, sys_audit, sys_attachment, history]
uses:
  - sys_journal_field.sys_id
  - sys_journal_field.name
  - sys_journal_field.element_id
  - sys_journal_field.element
  - sys_journal_field.value
  - sys_journal_field.sys_created_on
  - sys_journal_field.sys_created_by
  - task.sys_id
  - task.number
  - task.sys_class_name
  - task.short_description
  - task.cmdb_ci
  - task_ci.task
  - task_ci.ci_item
  - sys_user.user_name
  - sys_user.name
  - sys_audit.tablename
  - sys_audit.documentkey
  - sys_audit.fieldname
  - sys_audit.oldvalue
  - sys_audit.newvalue
  - sys_audit.user
  - sys_audit.sys_created_on
  - sys_attachment.sys_id
  - sys_attachment.table_name
  - sys_attachment.table_sys_id
  - sys_attachment.file_name
  - sys_attachment.content_type
  - sys_attachment.size_bytes
  - sys_attachment.sys_created_on
  - sys_attachment.sys_created_by
  - sys_documentation.name
  - sys_documentation.element
  - sys_documentation.label
  - sys_documentation.language
  - task.approval_history
  - sysapproval_approver.comments
rest_paths: []
---

# Worklog timeline of a task

**TL;DR for models:** Work notes and additional comments are **not stored on the task row**. Each entry is one row in `sys_journal_field`, linked to its record by **`element_id = <task sys_id>` AND `name = <concrete table>`** (for example `incident`, i.e. the task's `sys_class_name`). `element` says which journal field (`work_notes`, `comments`), `value` holds the text, `sys_created_on` is the timestamp, and `sys_created_by` is the author's **`user_name`** (a string, not a sys_id), resolved to a person via `sys_user.user_name` → `sys_user.name`. Field-change history is in `sys_audit` (`tablename` + `documentkey`), files in `sys_attachment` (`table_name` + `table_sys_id`). Background: [concepts/journals-and-history.md](../concepts/journals-and-history.md), [tables/sys_journal_field.md](../tables/sys_journal_field.md).

Column confidence: `sys_journal_field.element_id` and `.element` are `documented` (the docs show querying with `element_id` = the incident's sys_id and `element` = `comments`). `name` and `value` are **inferred**. The system fields (`sys_created_on`, `sys_created_by`) are inferred on every table. All `sys_audit` columns except `record_checkpoint` / `internal_checkpoint`, and all `sys_attachment` columns, are **inferred**.

## REST Table API

### A. One task by number

Step 1, resolve the number to sys_id and table:

```http
GET https://<instance>.service-now.com/api/now/table/task?sysparm_query=number%3DINC0010001&sysparm_fields=sys_id,number,sys_class_name,short_description&sysparm_limit=1
```

Use `sys_class_name` from the response as `<table>` (here `incident`). Numbers are unique per table, not across `task`, so add `^sys_class_name=incident` if two classes share a prefix.

Step 2, the journal entries, oldest first:

```text
element_id=<sys_id>^name=incident^elementINwork_notes,comments^ORDERBYsys_created_on
```

```http
GET https://<instance>.service-now.com/api/now/table/sys_journal_field?sysparm_query=element_id%3D<sys_id>%5Ename%3Dincident%5EelementINwork_notes%2Ccomments%5EORDERBYsys_created_on&sysparm_fields=sys_id,name,element_id,element,value,sys_created_on,sys_created_by&sysparm_limit=500
```

- Leave `sysparm_display_value` off (default `false`): `sys_created_on` then comes back in UTC (`YYYY-MM-DD HH:MM:SS`), which sorts and merges cleanly. With `true` it comes back in the API user's time zone and date format.
- `element` is the journal **column name**. Map `work_notes` → "Work notes" (internal), `comments` → "Additional comments" (customer-visible). Labels come from `sys_documentation` (see SQL).
- `name=incident` is optional when you already filter on a sys_id (sys_ids are unique), but keeps the query on the documented join and helps the index.

Step 3, author names (one call for all distinct `sys_created_by` values):

```http
GET https://<instance>.service-now.com/api/now/table/sys_user?sysparm_query=user_nameINjane.doe%2Craj.patel&sysparm_fields=user_name,name&sysparm_limit=100
```

`sys_created_by` values without a match (`system`, `admin`, integration users, deleted users) keep the raw `user_name` as the author label.

### B. All tasks of one CI

Get the task sys_ids from [11](11-ci-to-tasks-reverse.md) (every link path), then:

```text
element_idIN<id1>,<id2>,<id3>^elementINwork_notes,comments^ORDERBYsys_created_on
```

```http
GET https://<instance>.service-now.com/api/now/table/sys_journal_field?sysparm_query=element_idIN<id1>%2C<id2>%2C<id3>%5EelementINwork_notes%2Ccomments%5EORDERBYsys_created_on&sysparm_fields=element_id,name,element,value,sys_created_on,sys_created_by&sysparm_limit=1000
```

Map `element_id` back to the task's `number` and to `ci_sys_id` client-side.

### C. Field-change history (sys_audit)

```text
tablename=incident^documentkey=<sys_id>^ORDERBYsys_created_on
```

```http
GET https://<instance>.service-now.com/api/now/table/sys_audit?sysparm_query=tablename%3Dincident%5Edocumentkey%3D<sys_id>%5EORDERBYsys_created_on&sysparm_fields=fieldname,oldvalue,newvalue,user,sys_created_on&sysparm_limit=500
```

- Only audited tables have rows (task tables normally are). Journal fields are **not** in `sys_audit`; read them from `sys_journal_field`.
- `oldvalue` / `newvalue` are raw stored values: sys_ids for references (`assigned_to`, `assignment_group`), choice values for `state` / `priority`. Resolve them the same way as task columns (sys_user / sys_user_group by sys_id, `sys_choice` by `name`, `element = fieldname`, `value`).
- `user` is the `user_name` of whoever made the change (inferred).
- Add `^fieldnameINstate,assignment_group,assigned_to,priority` to keep only the interesting fields.

### D. Attachments (sys_attachment)

```http
GET https://<instance>.service-now.com/api/now/table/sys_attachment?sysparm_query=table_name%3Dincident%5Etable_sys_id%3D<sys_id>%5EORDERBYsys_created_on&sysparm_fields=sys_id,file_name,content_type,size_bytes,sys_created_on,sys_created_by&sysparm_limit=100
```

This lists metadata only. File bytes are stored in chunks in `sys_attachment_doc`; download through the Attachment API, not the Table API.

## Database view (sys_db_view)

View `u_task_journal_v`:

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `task` | `tsk` | *(blank)* | — |
| 200 | `sys_journal_field` | `jf` | `jf_element_id=tsk_sys_id && jf_name=tsk_sys_class_name` | false |
| 300 | `sys_user` | `usr` | `jf_sys_created_by=usr_user_name` | true |

```http
GET https://<instance>.service-now.com/api/now/table/u_task_journal_v?sysparm_query=tsk_number%3DINC0010001%5Ejf_elementINwork_notes%2Ccomments%5EORDERBYjf_sys_created_on&sysparm_fields=tsk_sys_id,tsk_number,jf_element,jf_value,jf_sys_created_on,jf_sys_created_by,usr_name&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- The where-clause syntax for two conditions (`&&` above) is an assumption. Database views support AND/OR in where clauses ([concepts/database-views.md](../concepts/database-views.md)), but the harvested docs don't show the exact operator. If it fails, join on `jf_element_id=tsk_sys_id` only: sys_ids are unique, so the `name` condition is a safety net, not required.
- **Always filter the view** by task number, sys_id or date. An unfiltered view over `sys_journal_field` is extremely expensive.
- The `sys_user` join is on a string (`user_name`), not a sys_id. It works, but it is not an indexed reference join.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/12-worklog-timeline.md](mssql/12-worklog-timeline.md), which has complete T-SQL statements.

### One task by number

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

### All tasks of a CI (primary + affected), newest first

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
WHERE j.sys_created_on >= TIMESTAMP '2026-01-01 00:00:00'
ORDER BY j.sys_created_on DESC;
```

### Combined timeline: journal + field changes + attachments

```sql
WITH tk AS (
  SELECT sys_id, number, sys_class_name FROM task WHERE number = 'INC0010001' AND sys_class_name = 'incident'
),
events AS (
  SELECT j.sys_created_on AS event_at, 'journal:' || j.element AS event_type,
         j.sys_created_by AS actor_user_name, j.value AS detail
  FROM tk JOIN sys_journal_field j ON j.element_id = tk.sys_id AND j.name = tk.sys_class_name
  WHERE j.element IN ('work_notes', 'comments')
  UNION ALL
  SELECT a.sys_created_on, 'field:' || a.fieldname,
         a.user, COALESCE(a.oldvalue, '') || ' -> ' || COALESCE(a.newvalue, '')
  FROM tk JOIN sys_audit a ON a.documentkey = tk.sys_id AND a.tablename = tk.sys_class_name
  UNION ALL
  SELECT f.sys_created_on, 'attachment',
         f.sys_created_by, f.file_name || ' (' || f.content_type || ', ' || CAST(f.size_bytes AS VARCHAR(20)) || ' bytes)'
  FROM tk JOIN sys_attachment f ON f.table_sys_id = tk.sys_id AND f.table_name = tk.sys_class_name
)
SELECT e.event_at, e.event_type, COALESCE(u.name, e.actor_user_name) AS actor_name, e.detail
FROM events e
LEFT JOIN sys_user u ON u.user_name = e.actor_user_name
ORDER BY e.event_at;
```

`sys_audit.oldvalue` / `newvalue` for reference fields are sys_ids. Resolve them with an extra `LEFT JOIN sys_user` / `sys_user_group` per field if you need names.

### Replicator notes

- **Many replicators skip `sys_journal_field`, `sys_audit` and `sys_attachment`** by default because of their size. Check that they are in your extract and how far back.
- Some extracts instead add a concatenated `work_notes` / `comments` column on the task (the platform's rendered journal text). That loses per-entry author and time. Prefer `sys_journal_field`.
- Incremental loads: `sys_journal_field` rows are append-only in practice; load on `sys_created_on`.
- `sys_documentation` is platform metadata. If it is not replicated, hard-code the two labels.

## Notes / pitfalls

- **Join rule.** `element_id` holds the sys_id of the parent record and `name` its table. There is **no reference column**, so REST cannot dot-walk from a journal entry to its task, and `rest_paths` is empty here.
- **`name` is the concrete class** (`incident`), not `task`. Joining with `name = 'task'` returns nothing.
- **Other journal elements** exist: `approval_history` (on task), `comments` on `sysapproval_approver`, custom `u_` journals. Filter `element` explicitly.
- **`work_notes` is internal.** Only `comments` are visible to the caller. Mind this when exposing text to end users.
- **Size.** `sys_journal_field` and `sys_audit` are among the largest tables. Always filter on `element_id` / `documentkey` (indexed) or a date range first. Never scan by `value LIKE`. For keyword search see [13](13-keyword-search-across-tasks.md).
- **Edits.** Journal entries are normally not edited after creation. Treat `sys_created_on` as the entry time.

## Gaps

- `sys_journal_field.name` and `.value` are inferred (only `element` and `element_id` are named in the Brazil docs).
- No column on `sys_journal_field` holds the author's sys_id. Author resolution through `sys_created_by` = `sys_user.user_name` breaks when a user is renamed or deleted.
- The history caches `sys_history_set` / `sys_history_line` are not in schema/ and are not used.
- `sys_attachment_doc` (file content) is not in schema/.
- `sys_documentation` is platform metadata, not covered by schema/.
