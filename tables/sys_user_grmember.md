---
table: sys_user_grmember
label: "Group Member"
extends: null
ancestors: []
group: people
display_field: user
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddAUserToAGroup.html
---

# Group Member [`sys_user_grmember`]

**TL;DR:** Join table with one row per user in a group. The only place group membership is stored.

- Table name: `sys_user_grmember`  |  Label: Group Member  |  Release: Brazil
- Class chain: `sys_user_grmember`
- Display field: `user` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_user_grmember`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `group` | Group | reference | `sys_user_group` | instance | The group. |
| `user` | User | reference | `sys_user` | instance | The member. |

## Inherited columns available on `sys_user_grmember`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_user_grmember`.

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

## Outgoing references from `sys_user_grmember` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `group` | `sys_user_group` | `group.name` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sys_user` — via this.user -> sys_user. Member
- `sys_user_group` — via this.group -> sys_user_group. Group

## Notes for models

- List a user groups by filtering user; list a group members by filtering group. Membership changes recompute inherited roles (sys_user_has_role with inherited true).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddAUserToAGroup.html
