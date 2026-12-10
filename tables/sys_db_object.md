---
table: sys_db_object
label: "Table"
extends: null
ancestors: []
group: platform
display_field: label
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DataDictionaryTables.html
---

# Table [`sys_db_object`]

**TL;DR:** One row per table. Use it to get a table's label and its parent (super_class) to walk the class hierarchy.

- Table name: `sys_db_object`  |  Label: Table  |  Release: Brazil
- Class chain: `sys_db_object`
- Display field: `label` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_db_object`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | inferred (name inferred) | Internal table name, e.g. cmdb_ci_server. Join target for sys_class_name. |
| `label` | Label | translated_field |  | inferred (name inferred) | Human-readable table/class label (translated per language). |
| `super_class` | Extends table | reference | `sys_db_object` | inferred (name inferred) | The parent table; follow repeatedly to reach the root. |
| `is_extendable` | Extensible | boolean |  | inferred (name inferred) | Whether other tables can extend this one. |

## Inherited columns available on `sys_db_object`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_db_object`.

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

## Outgoing references from `sys_db_object` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `super_class` | `sys_db_object` | `super_class.label` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_db_object` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sys_db_object` | `super_class` | `sys_db_object` |
| `sys_dictionary` | `reference` | `sys_db_object` |

## Notes for models

- To label a CI's class: join sys_db_object.name = cmdb_ci.sys_class_name and read label.
- Labels in sys_db_object.label are translated; for a specific language read sys_documentation (element empty/collection row) — verify on instance.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DataDictionaryTables.html
