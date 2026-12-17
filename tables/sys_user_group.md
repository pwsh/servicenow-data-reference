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
| `name` | Name | string |  | instance | Group name; display value. |
| `manager` | Manager | reference | `sys_user` | instance | Group manager or lead. |
| `parent` | Parent | reference | `sys_user_group` | instance | Parent group; the child inherits the parent roles. |
| `type` | Type | glide_list | `sys_user_group_type` | instance | Categories of the group (base values catalog, itil, survey). Multi-valued. |
| `email` | Group email | email |  | instance | Distribution list or contact address. |
| `active` | Active | boolean |  | instance | Whether the group is in use. |
| `description` | Description | string |  | instance | Free-text description. |
| `exclude_manager` | Exclude manager | boolean |  | instance | If true the manager does not receive the group email notifications. |
| `include_members` | Include members | boolean |  | instance | If true members each receive mail sent to the group email. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | instance | Cost center associated with the group. |
| `default_assignee` | Default assignee | reference | `sys_user` | instance | Person work defaults to when routed to the group. |
| `roles` | Roles | user_roles |  | instance | Denormalised list of role names; use sys_group_has_role for queries. |
| `source` | Source | string |  | instance | Origin marker such as a directory sync. |
| `parent_hp1` | Parent HP1 | record_hierarchy_path |  | instance |  |
| `vendors` | Vendors | glide_list | `core_company` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | List of vendor companies (core_company) that this group works with or can hand work to. Used by Service Management applications so a dispatch or assignment group can route service orders and tasks to an outside vendor (compare the Assigned vendor column on sm_order and sm_task). Meaning inferred from those columns; the docs page was not found. Added by Service Management Core. |
| `average_daily_fte` | Average Daily FTE Hours/Hours Per Person Day | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Working hours per day, used to convert full-time equivalents to hours in resource planning. |
| `hourly_rate` | Hourly rate | currency |  | instance, plugin: [Cost Management](../plugins/project-and-financial-management.md) | Default hourly rate for calculating the cost of the group's tasks. |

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
| `vendors` | `core_company` | comma-separated sys_ids; split then join |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_user_group` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `support_group` | `sys_user_group` |
| `cmdb_ci` | `assignment_group` | `sys_user_group` |
| `cmdb_ci` | `change_control` | `sys_user_group` |
| `cmdb_ci` | `managed_by_group` | `sys_user_group` |
| `cmdb_ci` | `support_group` | `sys_user_group` |
| `cmdb_ci_service` | `user_group` | `sys_user_group` |
| `cmn_location` | `managed_by_group` | `sys_user_group` |
| `cmn_rota` | `group` | `sys_user_group` |
| `cmn_rota_esc_step_def` | `sys_user_groups` | `sys_user_group` |
| `cmn_rota_escalation_set` | `group` | `sys_user_group` |
| `cmn_schedule_span` | `group` | `sys_user_group` |
| `comm_plan` | `assignment_group` | `sys_user_group` |
| `interaction` | `assignment_group` | `sys_user_group` |
| `kb_knowledge` | `ownership_group` | `sys_user_group` |
| `on_call_escalation` | `group` | `sys_user_group` |
| `pa_breakdowns` | `groups` | `sys_user_group` |
| `pa_indicators_definition` | `groups` | `sys_user_group` |
| `pm_project` | `group_resource_assignee` | `sys_user_group` |
| `resource_plan` | `group_resource` | `sys_user_group` |
| `sc_cat_item` | `group` | `sys_user_group` |
| `sm_order` | `qualification_group` | `sys_user_group` |
| `sm_task` | `dispatch_group` | `sys_user_group` |
| `sn_audit_engagement` | `confidential_user_groups` | `sys_user_group` |
| `sn_bia_analysis` | `owner_group` | `sys_user_group` |
| `sn_compliance_policy_statement` | `owning_groups` | `sys_user_group` |
| `sn_customerservice_case` | `contributor_groups` | `sys_user_group` |
| `sn_devops_app` | `managed_by_group` | `sys_user_group` |
| `sn_devops_plan` | `team` | `sys_user_group` |
| `sn_devops_step` | `change_approval_group` | `sys_user_group` |
| `sn_devops_tool` | `managed_by_group` | `sys_user_group` |
| `sn_disco_certmgmt_task` | `approval_group` | `sys_user_group` |
| `sn_disco_certmgmt_task` | `certificate_owner_group` | `sys_user_group` |
| `sn_disco_firewall_rule_task` | `approval_group` | `sys_user_group` |
| `sn_grc_document` | `owning_group` | `sys_user_group` |
| `sn_grc_issue` | `confidential_user_groups` | `sys_user_group` |
| `sn_grc_issue` | `issue_manager_group` | `sys_user_group` |
| `sn_grc_item` | `owning_group` | `sys_user_group` |
| `sn_hr_core_task` | `groups` | `sys_user_group` |
| `sn_si_incident` | `allowed_groups` | `sys_user_group` |
| `sn_vul_app_vulnerable_item` | `assignment_group` | `sys_user_group` |
| `sn_vul_remediation_task` | `assignment_group` | `sys_user_group` |
| `sn_vul_vulnerable_item` | `assignment_group` | `sys_user_group` |
| `sn_vulc_result` | `assignment_group` | `sys_user_group` |
| `sys_group_has_role` | `granted_by` | `sys_user_group` |
| `sys_group_has_role` | `group` | `sys_user_group` |
| `sys_user_grmember` | `group` | `sys_user_group` |
| `sys_user_group` | `parent` | `sys_user_group` |
| `sys_user_has_role` | `granted_by` | `sys_user_group` |
| `sys_user_has_skill` | `inherited_from` | `sys_user_group` |
| `sysrule_assignment` | `group` | `sys_user_group` |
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

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_CreateAGroup.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/c_ConfigGroupTypesForAssignGroups.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddAUserToAGroup.html
- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AssignRoleToGroup.html
