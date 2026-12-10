---
title: Journals, work notes, comments, audit and history (sys_journal_field, sys_audit, sys_history_set/line)
kind: concept
release: brazil
tags: [journal, journal_input, journal_list, work_notes, comments, sys_journal_field, getJournalEntry, setJournalEntry, activity-stream, activity-formatter, sys_audit, sys_history_set, sys_history_line, HistoryWalker, sys_attachment, glide.history.max_entries]
sources:
  - https://www.servicenow.com/docs/r/platform-administration/c_JournalFields.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_JournalFields.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_ImportantTaskTableFields.html
  - https://www.servicenow.com/docs/r/platform-administration/c_JournalFieldDisplayLimits.html
  - https://www.servicenow.com/docs/r/platform-administration/render-journal-field-entries-as-html.html
  - https://www.servicenow.com/docs/r/platform-administration/t_RestrictTheCODETagInJrnalFlds.html
  - https://www.servicenow.com/docs/r/servicenow-platform/c_WorkNotes.html
  - https://www.servicenow.com/docs/r/service-management-for-the-enterprise/c_WorkNotesInStateFlows.html
  - https://www.servicenow.com/docs/r/api-reference/web-services/retrieving-journal-entries.html
  - https://www.servicenow.com/docs/r/platform-administration/limit-activity-stream-entries.html
  - https://www.servicenow.com/docs/r/platform-user-interface/c_activity-streams.html
  - https://www.servicenow.com/docs/r/platform-administration/currency-administration/audit-currency-fields.html
  - https://www.servicenow.com/docs/r/api-reference/server-api-reference/HistoryWalkerScopedAPI.html
  - https://www.servicenow.com/docs/r/api-reference/server-api-reference/c_ActivityHistoryRecordAPI.html
  - https://www.servicenow.com/docs/r/api-reference/server-api-reference/c_GlideRecordAPI.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DictionaryAttributes.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/set-global-text-search-properties.html
updated: December 10, 2026
---

# Journals, work notes, comments, audit and history

**TL;DR for models:** `work_notes` (internal) and `comments` (Additional comments, customer-visible) are **journal_input** fields on `task`. Their text is **not** stored on the task row. Each entry is one row in `sys_journal_field`: `element_id` = the task sys_id, `element` = field name (`work_notes` / `comments`), `name` = table, `value` = text, `sys_created_on` / `sys_created_by` = when and who. Field-value changes (state, assignment, priority…) go to `sys_audit`. `sys_history_set` / `sys_history_line` are a per-record cache built from the audit data. The activity stream on a form merges journal entries, audited field changes and emails. Attachments are separate (`sys_attachment`).

## Journal field types

| Type | Accepts input | Stores entries | Shows previous entries |
|---|---|---|---|
| `journal` | yes | yes | below the input box; also in activity stream and list view |
| `journal_input` | yes | yes | not under the box. Entries go into the Activity field / activity formatter of that record |
| `journal_list` | no | no | displays entries of the journal field(s) it depends on, interleaved in date order, in its own block |

Journal fields on `task` (documented):

| Column | Type | Who can write | Notes |
|---|---|---|---|
| `comments` (Additional comments) | journal_input | any user | customer-visible |
| `work_notes` (Work notes) | journal_input | ITIL users | internal. `work_notes_list` users are notified |
| `approval_history` | journal | system | approval log |

- Journal fields display regardless of whether the table is audited.
- Previous journal entries cannot be edited.
- Other text fields such as `close_notes` (Resolution notes) and `description` are ordinary string columns on the task row, not journals (general platform knowledge — verify on instance).
- Applications also write **system work notes**: state flows add a configured work note on a transition, problem fixes and workarounds are posted to linked incidents' work notes, and copied incidents get "Created from a similar incident: INC…".

## Storage: sys_journal_field

| Column | Meaning | Provenance |
|---|---|---|
| `element_id` | sys_id of the record the entry belongs to | documented (SOAP example) |
| `element` | journal field name, e.g. `comments`, `work_notes` | documented |
| `name` | table name of the record (e.g. `incident`) | general platform knowledge — verify on instance |
| `value` | entry text (may contain `[code]` HTML) | general platform knowledge — verify on instance |
| `sys_created_on`, `sys_created_by` | timestamp and **user name** (not sys_id) of the author | general platform knowledge — verify on instance |

- `name` stores the record's **actual class** (e.g. `incident`, not `task`), so filter on `element_id` and don't rely on `name` (general platform knowledge — verify on instance).
- `sys_journal_field` is very large. Always filter on `element_id` (indexed) first, never on `value` alone. See text-search.md.
- `sys_journal_field`, `sys_audit`, `sys_audit_delete`, `sys_audit_relation` and `sys_attachment_doc` are in the default `glide.ui.no_text_search` list. They cannot be chosen as global text search tables.

## Display limits and rendering

| Property | Default | Effect |
|---|---|---|
| `glide.max_journal_list_size` | 10 (MB) | above this, the journal shows a preview + Show All |
| `glide.shortened_journal_length` | 512000 (chars) | preview length |
| `glide.history.max_entries` | 250 | max entries in the activity formatter / stream (newest first) |
| `glide.email.journal.lines` | 3 (`-1` = all) | journal entries included in notification emails |
| `glide.ui.security.allow_codetag` | true | allow `[code]…[/code]` HTML rendering in journal entries |
| `glide.ui.activity.displayname` | — | show full name or user ID in the stream |
| `glide.ui.incident_activity.fields` | — | fields shown in the incident activity formatter |

- HTML typed into a journal is escaped by default. Only text inside `[code][/code]` is rendered, and `<script>` is sanitized. When you export `value`, expect literal `[code]` tags and HTML.
- Display limits are UI-only. The stored rows are complete.

## Reading journal entries via API

- **GlideRecord / GlideElement:** `gr.work_notes.getJournalEntry(-1)` returns all entries as one string, newest first, separated by blank lines (`"\n\n"`). `getJournalEntry(1)` returns the latest entry. Each entry starts with a header line holding date/time, user and field label (newest-first order and header format: general platform knowledge — verify on instance).
- Writing: `setValue()` is not supported on journal fields. Assign `gr.work_notes = "text"` and call `update()`, or use `GlideElement.setJournalEntry()`.
- **SOAP (documented):** query `sys_journal_field` with `element_id=<record sys_id>` and `element=comments`.
- **REST Table API** (same idea):

```
GET /api/now/table/sys_journal_field
  ?sysparm_query=element_id=<task_sys_id>^elementINwork_notes,comments^ORDERBYsys_created_on
  &sysparm_fields=sys_created_on,sys_created_by,element,value
```

- Splitting the `getJournalEntry(-1)` string on `"\n\n"` (as the docs do) breaks entries that contain blank lines. For analytics, read `sys_journal_field` rows instead.

## Activity stream sources

The record activity stream (activity formatter) combines several sources:

| Shown in stream | Comes from |
|---|---|
| Work notes, additional comments | `sys_journal_field` |
| Field changes (state, assigned_to, priority…) | audit history (`sys_audit`, via the history set) for fields chosen in the formatter (`glide.ui.<table>_activity.fields`) |
| Emails sent/received | email records (`sys_email`; general platform knowledge — verify on instance) |
| Attachments added | `sys_attachment` |
| @mentions | **not** stored in the journal. A `live_notification` row is created per mention |

Workflow "Activity History" (`wf_history`, ActivityHistoryRecord API) is **workflow engine** history, not the record activity stream.

## Audit and history tables

`sys_audit`: one row per changed field value per update, for audited tables. Columns (general platform knowledge — verify on instance, except where marked):

| Column | Meaning |
|---|---|
| `tablename`, `documentkey` | table and sys_id of the changed record |
| `fieldname`, `oldvalue`, `newvalue` | field and raw values (reference = sys_id, choice = value) |
| `user`, `sys_created_on` | who (user name) and when |
| `record_checkpoint` | update count; loosely tracks `sys_mod_count` (documented) |
| `internal_checkpoint` | timestamp-based checkpoint, chronological (documented) |
| `reason` | optional reason text |

- `glide.sys.audit_inserts` (base: false): no "update 0" audit rows with initial values on insert (documented).
- Dictionary attribute `no_audit` excludes a field. `no_audit_delete` prevents `sys_audit_delete` rows when records are deleted.
- `glide.sys.audit_currency_value` controls whether currency audits store the session-currency number (false, default) or the entered value with code.

`sys_history_set` / `sys_history_line`: a per-record history cache. It is generated **from `sys_audit` on demand** (e.g. when the history is viewed or HistoryWalker runs with HISTORY). `sys_history_set` points to the record (`id` = sys_id, `table`; names inferred). `sys_history_line` has one row per field change: `set` → `sys_history_set`, `field`, `old`, `new`, `user`, `update_time`, `update` (documented: loosely matches `sys_mod_count`), `internal_checkpoint` (documented). Other column names are general platform knowledge — verify on instance.

- History sets can be purged and rebuilt, so treat them as derived. For warehouse analytics, read `sys_audit` (plus `sys_journal_field` for notes).
- `sys_mod_count` updates are not synchronized, so the count is unreliable as an ordering key (documented). Order by `sys_created_on` / `internal_checkpoint`.

## HistoryWalker (reconstruct a record at update N)

`new sn_hw.HistoryWalker(table, sysId, walker)` with `walker` = `AUDIT` | `HISTORY` | `CHECKPOINT` | `OFFLINE`. The default comes from `com.snc.walker.default` (new instances: CHECKPOINT; upgrades: HISTORY). CHECKPOINT uses history sets unless `sys_mod_count` > `com.glide.history_walker.max_history_count` (default 1000), and then reads `sys_audit`. `setWithJournalFields(true)` includes journal fields (default false). `walkTo(n)`, `walkForward()`, `walkBackward()`, `getWalkedRecord()`.

## Attachments (sys_attachment)

- Files attached to any record are rows in `sys_attachment` (`table_name`, `table_sys_id`, `file_name`, `content_type`, `size_bytes`). Content is in `sys_attachment_doc` chunks (column names: general platform knowledge — verify on instance). Join `sys_attachment.table_sys_id = task.sys_id`.
- Images pasted into journal fields become attachments that are referenced inline. Uploaded files are virus-scanned, and infected files can't be viewed.
- Text in attachments is searchable only if the table has the `attachment_index` attribute (default: Knowledge only). See text-search.md.

## Sources

- Journal field type — https://www.servicenow.com/docs/r/platform-administration/c_JournalFields.html
- Journal fields — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_JournalFields.html
- Important Task table fields — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_ImportantTaskTableFields.html
- Journal field display limits — https://www.servicenow.com/docs/r/platform-administration/c_JournalFieldDisplayLimits.html
- Render journal field entries as HTML — https://www.servicenow.com/docs/r/platform-administration/render-journal-field-entries-as-html.html
- Restrict the CODE tag in journal fields — https://www.servicenow.com/docs/r/platform-administration/t_RestrictTheCODETagInJrnalFlds.html
- Work notes — https://www.servicenow.com/docs/r/servicenow-platform/c_WorkNotes.html
- Work notes in state flows — https://www.servicenow.com/docs/r/service-management-for-the-enterprise/c_WorkNotesInStateFlows.html
- Retrieving journal entries — https://www.servicenow.com/docs/r/api-reference/web-services/retrieving-journal-entries.html
- Limit the number of activity stream entries — https://www.servicenow.com/docs/r/platform-administration/limit-activity-stream-entries.html
- Activity streams — https://www.servicenow.com/docs/r/platform-user-interface/c_activity-streams.html
- Default currency fields in audit records — https://www.servicenow.com/docs/r/platform-administration/currency-administration/audit-currency-fields.html
- HistoryWalker - Scoped, Global — https://www.servicenow.com/docs/r/api-reference/server-api-reference/HistoryWalkerScopedAPI.html
- ActivityHistoryRecord - Global — https://www.servicenow.com/docs/r/api-reference/server-api-reference/c_ActivityHistoryRecordAPI.html
- GlideRecord - Global — https://www.servicenow.com/docs/r/api-reference/server-api-reference/c_GlideRecordAPI.html
- Incident Management properties — https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
- Dictionary attributes — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DictionaryAttributes.html
- Set global text search properties — https://www.servicenow.com/docs/r/platform-administration/search-administration/set-global-text-search-properties.html
