---
table: sysrule_assignment
label: "Assignment Rule"
extends: sysrule
ancestors: [sysrule, sys_metadata]
group: platform
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_AssignmentRulesModule.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/t_AssignmentModuleRule.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_BaselineAssignmentRulesExample.html
---

# Assignment Rule [`sysrule_assignment`]

**TL;DR:** Rules that set the assigned person and assignment group of an unassigned task record when its conditions match.

- Table name: `sysrule_assignment`  |  Label: Assignment Rule  |  Release: Brazil
- Class chain: `sysrule_assignment` → `sysrule` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sysrule_assignment`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance | Whether the rule is used. |
| `condition` | Conditions | conditions |  | instance | Conditions the record must meet, as an encoded query. |
| `group` | Group | reference | `sys_user_group` | instance | Group the record is assigned to. |
| `match_conditions` | Match conditions | string (choice) |  | instance | Whether all conditions must be met or any one of them. |
| `script` | Script | string |  | instance | Script that works out the assignment instead of fixed values. |
| `table` | Table | table_name |  | instance | Name of the table whose records the rule applies to, for example incident. |
| `user` | User | reference | `sys_user` | instance | Person the record is assigned to. |

## Inherited columns available on `sysrule_assignment`

These come from parent classes (or are platform system fields) and can be queried directly on `sysrule_assignment`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `description` | string |  | `sysrule` |
| `name` | string |  | `sysrule` |
| `order` | integer |  | `sysrule` |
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

### Choice values for `sysrule_assignment.match_conditions`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `ALL` | All |
| `ANY` | Any |

## Outgoing references from `sysrule_assignment` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `group` | `sys_user_group` | `group.name` |
| `user` | `sys_user` | `user.name` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sys_user_group` — via sysrule_assignment.group -> sys_user_group. Group that gets the work
- `sys_user` — via sysrule_assignment.user -> sys_user. Person who gets the work
- `sys_user_grmember` — via sys_user_grmember.group = sysrule_assignment.group. Members of the group

## Notes for models

- Only one rule runs for a record: the first that matches the table and conditions, and the lowest order value wins.
- A rule does not run if the record already has an assignment group or assigned person.
- group and user are what the rule assigns. They do not say that the user is a member of the group. Membership is in sys_user_grmember.
- A rule can work out the assignment in script. Then group and user can be empty, and the result cannot be read from the table.
- No table stores the primary group of a person. Query 03 derives one from membership and these rules.
- Rules made with data lookup are in other tables.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_AssignmentRulesModule.html
- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/t_AssignmentModuleRule.html
- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_BaselineAssignmentRulesExample.html
