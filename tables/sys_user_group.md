---
table: sys_user_group
label: "Group"
extends: null
ancestors: []
group: people
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_CreateAGroup.html
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/c_ConfigGroupTypesForAssignGroups.html
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddAUserToAGroup.html
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AssignRoleToGroup.html
---

# Group [`sys_user_group`]

**TL;DR:** A set of users that share a purpose and receive work or roles together. Used for assignment groups, approval groups and role bundling.

- Table name: `sys_user_group`  |  Label: Group  |  Release: Brazil
- Class chain: `sys_user_group`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_user_group`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | documented | Group name; display value. |
| `manager` | Manager | reference | `sys_user` | documented | Group manager or lead. |
| `parent` | Parent | reference | `sys_user_group` | documented | Parent group; the child inherits the parent roles. |
| `type` | Type | glide_list | `sys_user_group_type` | documented | Categories of the group (base values catalog, itil, survey). Multi-valued. |
| `email` | Group email | email |  | documented | Distribution list or contact address. |
| `active` | Active | boolean |  | documented | Whether the group is in use. |
| `description` | Description | string |  | documented | Free-text description. |
| `exclude_manager` | Exclude manager | boolean |  | documented | If true the manager does not receive the group email notifications. |
| `include_members` | Include members | boolean |  | documented | If true members each receive mail sent to the group email. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | crosscheck | Cost center associated with the group. |
| `default_assignee` | Default assignee | reference | `sys_user` | crosscheck | Person work defaults to when routed to the group. |
| `roles` | Roles | string |  | crosscheck | Denormalised list of role names; use sys_group_has_role for queries. |
| `source` | Source | string |  | crosscheck | Origin marker such as a directory sync. |

## Inherited columns available on `sys_user_group`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_user_group`.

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

## Outgoing references from `sys_user_group` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `manager` | `sys_user` | `manager.name` |
| `parent` | `sys_user_group` | `parent.name` |
| `type` | `sys_user_group_type` | comma-separated sys_ids; split then join |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `default_assignee` | `sys_user` | `default_assignee.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_user_group` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `support_group` | `sys_user_group` |
| `cmdb_ci` | `assignment_group` | `sys_user_group` |
| `cmdb_ci` | `change_control` | `sys_user_group` |
| `cmdb_ci` | `support_group` | `sys_user_group` |
| `sc_cat_item` | `group` | `sys_user_group` |
| `sys_group_has_role` | `group` | `sys_user_group` |
| `sys_user_grmember` | `group` | `sys_user_group` |
| `sys_user_group` | `parent` | `sys_user_group` |
| `sysapproval_approver` | `group` | `sys_user_group` |
| `task` | `assignment_group` | `sys_user_group` |
| `task` | `group_list` | `sys_user_group` |

## Related tables and join paths

- `sys_user_grmember` — via sys_user_grmember.group -> this. Members
- `sys_group_has_role` — via sys_group_has_role.group -> this. Roles of the group
- `sys_user_group_type` — via this.type -> sys_user_group_type. Group categories
- `sys_user` — via this.manager / default_assignee -> sys_user. Manager and default assignee

## Notes for models

- Members are NOT stored on the group. Query sys_user_grmember where group = the group. Roles of a group are rows in sys_group_has_role.
- parent builds a hierarchy: the child inherits the parent roles, but members of a child are not members of the parent (per docs).
- type is a multi-valued list (glide_list to sys_user_group_type). The default reference qualifier on task.assignment_group filters on type equals itil, so groups with other types set can vanish from assignment pickers unless the qualifier is adjusted.
- Inactive groups still display where already referenced but are hidden from non-admins in lookups.
- A group cost_center is a financial attribute of the group; the cost center on an asset is authoritative for that asset (see alm_asset).

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_CreateAGroup.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/c_ConfigGroupTypesForAssignGroups.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddAUserToAGroup.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AssignRoleToGroup.html
