---
table: sys_attachment
label: "Attachment"
extends: null
ancestors: []
group: journal
display_field: file_name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/set-global-text-search-properties.html
---

# Attachment [`sys_attachment`]

**TL;DR:** Metadata of a file attached to a record. File bytes are stored in chunks elsewhere (sys_attachment_doc).

- Table name: `sys_attachment`  |  Label: Attachment  |  Release: Brazil
- Class chain: `sys_attachment`
- Display field: `file_name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_attachment`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `table_name` | Table name | string |  | inferred (name inferred) | Table of the record the file is attached to. |
| `table_sys_id` | Table sys_id | GUID |  | inferred (name inferred) | sys_id of that record. |
| `file_name` | File name | string |  | inferred (name inferred) | Original name of the file. |
| `content_type` | Content type | string |  | inferred (name inferred) | MIME type. |
| `size_bytes` | Size (bytes) | integer |  | inferred (name inferred) | File size in bytes. |

## Inherited columns available on `sys_attachment`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_attachment`.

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

## Outgoing references from `sys_attachment` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `task` — via sys_attachment.table_sys_id = task.sys_id. Owning record

## Notes for models

- Linked to its record by (table_name, table_sys_id), not a reference field. Find a record's files with table_name = the table and table_sys_id = its sys_id.
- Docs only mention sys_attachment_doc in the text-search exclusion list; all columns here are inferred from platform knowledge. Content search of attachments is separate from this table.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/set-global-text-search-properties.html
