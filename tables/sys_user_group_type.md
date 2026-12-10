---
table: sys_user_group_type
label: "Group Type"
extends: null
ancestors: []
group: people
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/c_ConfigGroupTypesForAssignGroups.html
---

# Group Type [`sys_user_group_type`]

**TL;DR:** Lookup of categories assignable to groups (base values include catalog, itil, survey); used by reference qualifiers to filter assignment groups.

- Table name: `sys_user_group_type`  |  Label: Group Type  |  Release: Brazil
- Class chain: `sys_user_group_type`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_user_group_type`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Type name, for example itil. |
| `description` | Description | string |  | instance | What the type is for. |

## Inherited columns available on `sys_user_group_type`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_user_group_type`.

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

## Outgoing references from `sys_user_group_type` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_user_group_type` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sys_user_group` | `type` | `sys_user_group_type` |

## Related tables and join paths

- `sys_user_group` — via sys_user_group.type -> this. Groups using the type

## Notes for models

- The docs pages here do not print the table name; sys_user_group_type is the target of sys_user_group.type per the task brief and platform behaviour (inferred).
- task.assignment_group filters on type equals itil by default.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/c_ConfigGroupTypesForAssignGroups.html
