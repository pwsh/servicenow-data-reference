---
table: sys_dictionary
label: "Dictionary Entry"
extends: sys_metadata
ancestors: [sys_metadata]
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
- Class chain: `sys_dictionary` → `sys_metadata`
- Display field: `column_label` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_dictionary`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Table | table_name |  | instance | Table that defines the column (inherited columns are defined on the ancestor). |
| `element` | Column name | string |  | instance | Internal column name; empty on the table's collection row. |
| `column_label` | Column label | documentation_field |  | instance | Default (English) label; per-language labels live in sys_documentation. |
| `internal_type` | Type | reference | `sys_glide_object` | instance | Internal field type (string, reference, glide_date_time, ...). |
| `reference` | Reference | reference | `sys_db_object` | instance | Target table for reference/glide_list columns. |
| `max_length` | Max length | integer |  | instance | Maximum stored length. |
| `display` | Display | boolean |  | instance | True on the one column used as the table's display value. |
| `mandatory` | Mandatory | boolean |  | instance | Whether the column is required. |
| `active` | Active | boolean |  | instance | Inactive entries are hidden/unused. |
| `array` | Array | boolean |  | instance |  |
| `array_denormalized` | Array denormalized | boolean |  | instance |  |
| `attributes` | Attributes | string |  | instance |  |
| `audit` | Audit | boolean |  | instance |  |
| `calculation` | Calculation | script |  | instance |  |
| `choice` | Choice | integer (choice) |  | instance |  |
| `choice_field` | Choice field | field_name |  | instance |  |
| `choice_table` | Choice table | table_name |  | instance |  |
| `comments` | Comments | string |  | instance |  |
| `create_roles` | Create roles | user_roles |  | instance |  |
| `default_value` | Default value | string |  | instance |  |
| `defaultsort` | Defaultsort | integer |  | instance |  |
| `delete_roles` | Delete roles | user_roles |  | instance |  |
| `dependent` | Dependent | string |  | instance |  |
| `dependent_on_field` | Dependent on field | field_name |  | instance |  |
| `dynamic_creation` | Dynamic creation | boolean |  | instance |  |
| `dynamic_creation_script` | Dynamic creation script | string |  | instance |  |
| `dynamic_default_value` | Dynamic default value | reference | `sys_filter_option_dynamic` | instance |  |
| `dynamic_ref_qual` | Dynamic ref qual | reference | `sys_filter_option_dynamic` | instance |  |
| `element_reference` | Element reference | boolean |  | instance |  |
| `foreign_database` | Foreign database | string |  | instance |  |
| `formula` | Formula | expression |  | instance |  |
| `function_definition` | Function definition | string |  | instance |  |
| `function_field` | Function field | boolean |  | instance |  |
| `next_element` | Next element | string |  | instance |  |
| `primary` | Primary | boolean |  | instance |  |
| `read_only` | Read only | boolean |  | instance |  |
| `read_only_option` | Read only option | string (choice) |  | instance |  |
| `read_roles` | Read roles | user_roles |  | instance |  |
| `reference_cascade_rule` | Reference cascade rule | string (choice) |  | instance |  |
| `reference_floats` | Reference floats | boolean |  | instance |  |
| `reference_key` | Reference key | string |  | instance |  |
| `reference_qual` | Reference qual | string |  | instance |  |
| `reference_qual_condition` | Reference qual condition | conditions |  | instance |  |
| `reference_type` | Reference type | string |  | instance |  |
| `sizeclass` | Sizeclass | integer |  | instance |  |
| `spell_check` | Spell check | boolean |  | instance |  |
| `staged` | Staged | boolean |  | instance |  |
| `table_reference` | Table reference | boolean |  | instance |  |
| `text_index` | Text index | boolean |  | instance |  |
| `unique` | Unique | boolean |  | instance |  |
| `use_dependent_field` | Use dependent field | boolean |  | instance |  |
| `use_dynamic_default` | Use dynamic default | boolean |  | instance |  |
| `use_reference_qualifier` | Use reference qualifier | string (choice) |  | instance |  |
| `virtual` | Calculated | boolean |  | instance |  |
| `virtual_type` | Calculation Type | string (choice) |  | instance |  |
| `widget` | Widget | string |  | instance |  |
| `write_roles` | Write roles | user_roles |  | instance |  |
| `xml_view` | XML view | boolean |  | instance |  |

## Inherited columns available on `sys_dictionary`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_dictionary`.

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

### Choice values for `sys_dictionary.choice`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `3` | Dropdown without -- None -- (must specify a default value) |
| `1` | Dropdown with -- None -- |
| `2` | Suggestion |

### Choice values for `sys_dictionary.read_only_option`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `display_read_only` | Display Read Only |
| `client_script_modifiable` | Client Script Modifiable |
| `strict_read_only` | Strict Read Only |

### Choice values for `sys_dictionary.reference_cascade_rule`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `cascade` | Cascade |
| `clear` | Clear |
| `delete` | Delete |
| `delete_no_workflow` | Delete no workflow |
| `none` | None |
| `restrict` | Restrict |

### Choice values for `sys_dictionary.use_reference_qualifier`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `simple` | Simple |
| `dynamic` | Dynamic |
| `advanced` | Advanced |

### Choice values for `sys_dictionary.virtual_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `script` | Script |
| `formula` | Formula |

## Outgoing references from `sys_dictionary` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `internal_type` | `sys_glide_object` | `internal_type.?` |
| `reference` | `sys_db_object` | `reference.label` |
| `dynamic_default_value` | `sys_filter_option_dynamic` | `dynamic_default_value.?` |
| `dynamic_ref_qual` | `sys_filter_option_dynamic` | `dynamic_ref_qual.?` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Notes for models

- To list ALL columns of a table, query sys_dictionary for the table and every ancestor (walk sys_db_object.super_class).
- This reference's schema/*.json is docs-derived; sys_dictionary on an instance is the ground truth.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DataDictionaryTables.html
- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_SystemDictionary.html
