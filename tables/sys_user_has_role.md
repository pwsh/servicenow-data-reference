---
table: sys_user_has_role
label: "User Role"
extends: null
ancestors: []
group: people
display_field: role
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/user.html
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AssignRoleToGroup.html
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/ua-creating-roles.html
---

# User Role [`sys_user_has_role`]

**TL;DR:** Join table of effective user-to-role grants, including those arriving through groups or containing roles.

- Table name: `sys_user_has_role`  |  Label: User Role  |  Release: Brazil
- Class chain: `sys_user_has_role`
- Display field: `role` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_user_has_role`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `user` | User | reference | `sys_user` | instance | Holder of the role. |
| `role` | Role | reference | `sys_user_role` | instance | The role held. |
| `inherited` | Inherited | boolean |  | instance | True if the grant comes from a group or containing role. |
| `granted_by` | Granted by | reference | `sys_user_group` | instance | User who directly granted the role. |
| `state` | State | string (choice) |  | instance | Grant state; used for time-limited roles. |
| `included_in_role` | Included in role | reference | `sys_user_has_role` | instance |  |
| `included_in_role_instance` | Included in role instance | reference | `sys_user_role_contains` | instance |  |
| `inh_count` | Inheritance Count | integer |  | instance |  |
| `inh_map` | Inheritance Map | glide_action_list |  | instance |  |

## Inherited columns available on `sys_user_has_role`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_user_has_role`.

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

### Choice values for `sys_user_has_role.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `active` | Active |
| `pending_approval` | Pending approval |

## Outgoing references from `sys_user_has_role` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `user` | `sys_user` | `user.name` |
| `role` | `sys_user_role` | `role.name` |
| `granted_by` | `sys_user_group` | `granted_by.name` |
| `included_in_role` | `sys_user_has_role` | `included_in_role.role` |
| `included_in_role_instance` | `sys_user_role_contains` | `included_in_role_instance.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_user_has_role` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sys_user_has_role` | `included_in_role` | `sys_user_has_role` |

## Related tables and join paths

- `sys_user` — via this.user -> sys_user. User
- `sys_user_role` — via this.role -> sys_user_role. Role
- `sys_group_has_role` — via group grants produce inherited rows. Origin of inherited rows

## Notes for models

- inherited true rows are derived from group membership or contained roles and are platform-managed; direct grants have inherited false.
- The same role can appear several times via different paths.
- No source in this reference enumerates this table; every column is inferred.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/user.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AssignRoleToGroup.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/ua-creating-roles.html
