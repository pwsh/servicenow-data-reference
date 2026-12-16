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
- Display field: `file_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_attachment`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `table_name` | Table name | string |  | instance | Table of the record the file is attached to. |
| `table_sys_id` | Table sys ID | char |  | instance | sys_id of that record. |
| `file_name` | File name | string |  | instance | Original name of the file. |
| `content_type` | Content type | string |  | instance | MIME type. |
| `size_bytes` | Size bytes | longint |  | instance | File size in bytes. |
| `average_image_color` | Average image color | color |  | instance |  |
| `chunk_size_bytes` | Chunk size bytes | integer |  | instance |  |
| `compressed` | Compressed | boolean |  | instance |  |
| `hash` | Hash | string |  | instance |  |
| `image_height` | Image height | integer |  | instance |  |
| `image_width` | Image width | integer |  | instance |  |
| `size_compressed` | Size compressed | longint |  | instance |  |
| `state` | State | string (choice) |  | instance |  |
| `encryption_context` | Encryption context | reference | `sys_encryption_context` | instance, plugin: [Column Level Encryption](../plugins/security-incident-response-dependencies.md) | Encryption context (sys_encryption_context) that protects this attachment. Empty for ordinary, unencrypted files. When Column Level Encryption is on for the table, the file is stored encrypted under this context and only users whose roles are tied to the context can read it. Added by Column Level Encryption. |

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

### Choice values for `sys_attachment.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `pending` | Pending |
| `available` | Available |
| `not_available` | Not available |
| `available_conditionally` | Available Conditionally |

## Outgoing references from `sys_attachment` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `encryption_context` | `sys_encryption_context` | `encryption_context.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_attachment` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_doc_task` | `pdf_document` | `sys_attachment` |
| `sn_hr_core_case` | `generated_document` | `sys_attachment` |
| `sn_hr_er_case` | `summary_report_id` | `sys_attachment` |
| `task` | `sn_esign_document` | `sys_attachment` |

## Related tables and join paths

- `task` — via sys_attachment.table_sys_id = task.sys_id. Owning record

## Notes for models

- Linked to its record by (table_name, table_sys_id), not a reference field. Find a record's files with table_name = the table and table_sys_id = its sys_id.
- Docs only mention sys_attachment_doc in the text-search exclusion list; all columns here are inferred from platform knowledge. Content search of attachments is separate from this table.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/set-global-text-search-properties.html
