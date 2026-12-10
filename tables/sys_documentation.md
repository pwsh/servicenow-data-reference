---
table: sys_documentation
label: "Field Label"
extends: sys_metadata
ancestors: [sys_metadata]
group: platform
display_field: label
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_FieldLabelTable.html
---

# Field Label [`sys_documentation`]

**TL;DR:** Per-language labels, plurals and hints for columns (and tables). Use it to show column labels in a non-English language.

- Table name: `sys_documentation`  |  Label: Field Label  |  Release: Brazil
- Class chain: `sys_documentation` → `sys_metadata`
- Display field: `label` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_documentation`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Table | table_name |  | instance | Table the label belongs to. |
| `element` | Element | string |  | instance | Column name (empty for the table label row). |
| `language` | Language | string |  | instance | Language code, e.g. en, de, fr, ja. |
| `label` | Label | string |  | instance | Column label in that language. |
| `plural` | Plural | string |  | instance | Plural label. |
| `hint` | Hint | string |  | instance | Tooltip/hint text. |
| `help` | Help | string |  | instance |  |
| `url` | URL | url |  | instance |  |
| `url_target` | URL target | string |  | instance |  |

## Inherited columns available on `sys_documentation`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_documentation`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_name` | string |  | `sys_metadata` |
| `sys_package` | reference | `sys_package` | `sys_metadata` |
| `sys_policy` | string |  | `sys_metadata` |
| `sys_scope` | reference | `sys_scope` | `sys_metadata` |
| `sys_update_name` | string |  | `sys_metadata` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `sys_documentation` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Notes for models

- Look up the label on the defining table first; a subclass may have its own row that overrides it.
- Example: GET /api/now/table/sys_documentation?sysparm_query=name=cmdb_ci^element=install_status^language=de&sysparm_fields=label,plural,hint

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/system-localization/r_FieldLabelTable.html
