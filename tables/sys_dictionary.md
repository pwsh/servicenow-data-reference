---
table: sys_dictionary
label: "Dictionary Entry"
extends: null
ancestors: []
group: platform
display_field: column_label
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DataDictionaryTables.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_SystemDictionary.html
---

# Dictionary Entry [`sys_dictionary`]

**TL;DR:** One row per column (plus one 'collection' row per table). The authoritative column list, type, reference target and length for a table.

- Table name: `sys_dictionary`  |  Label: Dictionary Entry  |  Release: Brazil
- Class chain: `sys_dictionary`
- Display field: `column_label` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_dictionary`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Table | table_name |  | inferred (name inferred) | Table that defines the column (inherited columns are defined on the ancestor). |
| `element` | Column name | string |  | inferred (name inferred) | Internal column name; empty on the table's collection row. |
| `column_label` | Column label | string |  | inferred (name inferred) | Default (English) label; per-language labels live in sys_documentation. |
| `internal_type` | Type | reference | `sys_glide_object` | inferred (name inferred) | Internal field type (string, reference, glide_date_time, ...). |
| `reference` | Reference | reference | `sys_db_object` | inferred (name inferred) | Target table for reference/glide_list columns. |
| `max_length` | Max length | integer |  | inferred (name inferred) | Maximum stored length. |
| `display` | Display | boolean |  | inferred (name inferred) | True on the one column used as the table's display value. |
| `mandatory` | Mandatory | boolean |  | inferred (name inferred) | Whether the column is required. |
| `active` | Active | boolean |  | inferred (name inferred) | Inactive entries are hidden/unused. |

## Inherited columns available on `sys_dictionary`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_dictionary`.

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

## Outgoing references from `sys_dictionary` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `internal_type` | `sys_glide_object` | `internal_type.?` |
| `reference` | `sys_db_object` | `reference.label` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Notes for models

- To list ALL columns of a table, query sys_dictionary for the table and every ancestor (walk sys_db_object.super_class).
- This reference's schema/*.json is docs-derived; sys_dictionary on an instance is the ground truth.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DataDictionaryTables.html
- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_SystemDictionary.html
