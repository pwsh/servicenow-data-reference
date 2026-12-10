---
table: sys_user_role
label: "Role"
extends: null
ancestors: []
group: people
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/ua-creating-roles.html
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddARoleToAnExistingRole.html
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AssignRoleToGroup.html
---

# Role [`sys_user_role`]

**TL;DR:** A named permission bundle granted to users (sys_user_has_role) and groups (sys_group_has_role); roles can contain other roles.

- Table name: `sys_user_role`  |  Label: Role  |  Release: Brazil
- Class chain: `sys_user_role`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_user_role`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | inferred (name inferred) | Role name, for example itil or admin. |
| `description` | Description | string |  | inferred (name inferred) | What the role grants. |
| `includes_roles` | Contains roles | string |  | inferred (name inferred) | Comma-separated roles contained in this role. |
| `elevated_privilege` | Elevated privilege | boolean |  | inferred (name inferred) | Role needs elevation before use. |
| `assignable_by` | Assignable by | reference | `sys_user_role` | inferred (name inferred) | Role allowed to grant this role. |
| `grantable` | Can delegate | boolean |  | inferred (name inferred) | Whether holders may delegate the role. |

## Inherited columns available on `sys_user_role`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_user_role`.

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

## Outgoing references from `sys_user_role` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assignable_by` | `sys_user_role` | `assignable_by.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_user_role` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sys_group_has_role` | `role` | `sys_user_role` |
| `sys_user_has_role` | `role` | `sys_user_role` |
| `sys_user_role` | `assignable_by` | `sys_user_role` |

## Related tables and join paths

- `sys_user_has_role` — via sys_user_has_role.role -> this. Users with the role
- `sys_group_has_role` — via sys_group_has_role.role -> this. Groups with the role

## Notes for models

- A user holding a container role inherits the contained roles (Contains Roles related list).
- Docs recommend assigning roles to groups rather than users.
- Role changes are audited in sys_audit_role.
- Role form fields are not enumerated in the docs in this reference; all columns here are inferred from platform knowledge.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/ua-creating-roles.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddARoleToAnExistingRole.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AssignRoleToGroup.html
