---
table: sys_db_object
label: "Table"
extends: sys_metadata
ancestors: [sys_metadata]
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
- Class chain: `sys_db_object` → `sys_metadata`
- Display field: `label` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_db_object`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Internal table name, e.g. cmdb_ci_server. Join target for sys_class_name. |
| `label` | Label | documentation_field |  | instance | Human-readable table/class label (translated per language). |
| `super_class` | Extends table | reference | `sys_db_object` | instance | The parent table; follow repeatedly to reach the root. |
| `is_extendable` | Extensible | boolean |  | instance | Whether other tables can extend this one. |
| `access` | Accessible from | string (choice) |  | instance |  |
| `actions_access` | Allow UI actions | boolean |  | instance |  |
| `alter_access` | Allow new fields | boolean |  | instance |  |
| `caller_access` | Caller Access | string (choice) |  | instance |  |
| `client_scripts_access` | Allow client scripts | boolean |  | instance |  |
| `configuration_access` | Allow configuration | boolean |  | instance |  |
| `create_access` | Can create | boolean |  | instance |  |
| `create_access_controls` | Create access controls | boolean |  | instance |  |
| `delete_access` | Can delete | boolean |  | instance |  |
| `extension_model` | Extension model | string (choice) |  | instance |  |
| `filter_extension` | Filter extension | string |  | instance |  |
| `is_data_interface` | Is Data Interface | boolean |  | instance |  |
| `is_df_table` | DataFabric Table | boolean |  | instance |  |
| `live_feed_enabled` | Live feed | boolean |  | instance |  |
| `number_ref` | Auto number | reference | `sys_number` | instance |  |
| `provider_class` | Provider class | string |  | instance |  |
| `read_access` | Can read | boolean |  | instance |  |
| `scriptable_table` | Remote Table | boolean |  | instance |  |
| `sys_class_code` | Sys class code | sys_class_code |  | instance |  |
| `update_access` | Can update | boolean |  | instance |  |
| `user_role` | User role | reference | `sys_user_role` | instance |  |
| `ws_access` | Allow access to this table via web services | boolean |  | instance |  |

## Inherited columns available on `sys_db_object`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_db_object`.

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

### Choice values for `sys_db_object.access`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `public` | All application scopes |
| `package_private` | This application scope only |

### Choice values for `sys_db_object.caller_access`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Caller Tracking |
| `2` | Caller Restriction |

### Choice values for `sys_db_object.extension_model`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `class` | Table per class |
| `hierarchy` | Table per hierarchy |
| `partition` | Table per partition |

## Outgoing references from `sys_db_object` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `super_class` | `sys_db_object` | `super_class.label` |
| `number_ref` | `sys_number` | `number_ref.?` |
| `user_role` | `sys_user_role` | `user_role.name` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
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

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DataDictionaryTables.html
