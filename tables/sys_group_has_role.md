---
table: sys_group_has_role
label: "Group Role"
extends: null
ancestors: []
group: people
display_field: role
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AssignRoleToGroup.html
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_CreateAGroup.html
---

# Group Role [`sys_group_has_role`]

**TL;DR:** Join table of roles granted to a group; members receive them as inherited rows in sys_user_has_role.

- Table name: `sys_group_has_role`  |  Label: Group Role  |  Release: Brazil
- Class chain: `sys_group_has_role`
- Display field: `role` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_group_has_role`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `group` | Group | reference | `sys_user_group` | instance | Group receiving the role. |
| `role` | Role | reference | `sys_user_role` | instance | Role granted. |
| `inherits` | Inherits | boolean |  | instance | Whether the role is passed on to members. |
| `include_members` | Include members | boolean |  | inferred, NOT on base instance (name inferred) | Whether members get the role. |
| `granted_by` | Granted by | reference | `sys_user_group` | instance |  |

## Inherited columns available on `sys_group_has_role`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_group_has_role`.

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

## Outgoing references from `sys_group_has_role` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `group` | `sys_user_group` | `group.name` |
| `role` | `sys_user_role` | `role.name` |
| `granted_by` | `sys_user_group` | `granted_by.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sys_user_group` — via this.group -> sys_user_group. Group
- `sys_user_role` — via this.role -> sys_user_role. Role

## Notes for models

- A child group inherits the roles of its parent; roles on a child do not flow up.
- No source in this reference enumerates this table; columns are inferred.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AssignRoleToGroup.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_CreateAGroup.html
