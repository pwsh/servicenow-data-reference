---
table: sys_journal_field
label: "Journal Entry"
extends: null
ancestors: []
group: journal
display_field: element
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/api-reference/web-services/retrieving-journal-entries.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_JournalFields.html
  - https://www.servicenow.com/docs/r/platform-administration/c_JournalFields.html
  - https://www.servicenow.com/docs/r/platform-administration/set-global-text-search-properties.html
---

# Journal Entry [`sys_journal_field`]

**TL;DR:** One journal entry (a single work note or additional comment) for a record. Journal text lives here, not on the parent row.

- Table name: `sys_journal_field`  |  Label: Journal Entry  |  Release: Brazil
- Class chain: `sys_journal_field`
- Display field: `element` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_journal_field`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | short_table_name |  | instance | Name of the table of the record the entry belongs to (e.g. incident). |
| `element_id` | Element ID | char |  | instance | sys_id of the record the entry belongs to. A plain string key, not a reference field. |
| `element` | Element | short_field_name |  | instance | Journal column the entry belongs to, e.g. work_notes or comments. |
| `value` | Value | string |  | instance | The entry text. |

## Inherited columns available on `sys_journal_field`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_journal_field`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `sys_journal_field` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `task` — via sys_journal_field.element_id = task.sys_id and name = task.sys_class_name. Parent record
- `sys_audit` — via same documentkey/element_id. Field change history

## Notes for models

- Rows link to their record by (name, element_id), NOT a reference column. Join element_id = task.sys_id AND name = the concrete table name (task.sys_class_name, e.g. 'incident'). Docs: query the record for its sys_id, then use it as element_id; element holds the journal column such as 'comments'.
- Journal values are not stored on the task row; work_notes and comments on task are input/write-oriented journal fields. Read history through this table (or getJournalEntry in scripts, entries delimited by blank lines).
- Author and time are the system fields sys_created_by and sys_created_on (added by the build).
- sys_journal_field is huge. Always filter by name/element_id or a date range first. LIKE searches on value are expensive; use text search / indexed search concepts instead. The table is excluded from default text-search groups per global text search properties.
- Journal field types: journal, journal_input, journal_list (journal_list stores nothing, only displays other journals). Entries show in the activity stream.
- Only element and element_id are shown in docs; name and value are inferred from general platform knowledge.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/api-reference/web-services/retrieving-journal-entries.html
- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_JournalFields.html
- https://www.servicenow.com/docs/r/platform-administration/c_JournalFields.html
- https://www.servicenow.com/docs/r/platform-administration/set-global-text-search-properties.html
