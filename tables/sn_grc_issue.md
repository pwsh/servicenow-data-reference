---
table: sn_grc_issue
label: "Issue"
extends: planned_task
ancestors: [planned_task, task]
group: grc
display_field: number
release: brazil
kind: table
availability: plugin (GRC: Profiles)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/audit-management/issue-form.html
---

# Issue [`sn_grc_issue`]

> **Plugin table:** created by the **[GRC: Profiles](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** A GRC issue: something is wrong with a control, a risk, a policy or a third party and must be fixed or accepted. Issues are raised by hand, by audits or by failed indicators and attestations. It is a task, so it has an assignee, due date and work notes.

- Table name: `sn_grc_issue`  |  Label: Issue  |  Release: Brazil
- Class chain: `sn_grc_issue` → `planned_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_grc_issue`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `action_plan` | Action plan | html |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Plan for fixing the issue. |
| `authority_document` | Authority document | reference | `sn_compliance_authority_document` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Regulation or standard the issue relates to. |
| `calculated_risk_rating` | Calculated Risk Rating | reference (choice) | `sn_grc_issue_rating` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Rating calculated by the application. |
| `classification` | Classification | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | GRC function that owns the issue. |
| `confidential_user_groups` | Allowed groups | glide_list | `sys_user_group` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Groups that may read a confidential issue. |
| `confidential_users` | Allowed users | glide_list | `sys_user` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | People who may read a confidential issue. |
| `confirmed_date` | Confirmed date | glide_date_time |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | When the issue moved to Analyze. |
| `content` | Control Objective/Risk Statement | reference | `sn_grc_content` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Control objective or risk statement behind the issue. |
| `created_manually` | Created manually | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if a person created the issue. |
| `document` | Document | reference | `sn_grc_document` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Policy, framework or other GRC document behind the issue. |
| `executive_owner` | Executive owner | reference | `sys_user` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Senior leader accountable for the outcome. |
| `explanation` | Explanation | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Reason for the chosen response. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | GRC areas in whose workspaces the issue appears. |
| `group_level` | Group level | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Whether the issue is standalone, a parent or a child in an issue group. |
| `is_confidential` | Confidential | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if access is limited to the allowed users and groups. |
| `is_group` | Is group | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if the issue is a group of issues. |
| `is_reparenting_group` | Is reparenting group | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Internal flag while issues move between groups. |
| `issue_group_rule` | Issue group rule | reference | `sn_grc_issue_group_rule` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Rule that grouped the issue. |
| `issue_manager` | Issue manager | reference | `sys_user` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Person who manages and reviews the issue. The person fixing it is task.assigned_to. |
| `issue_manager_group` | Issue manager group | reference | `sys_user_group` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Group that manages and reviews the issue. |
| `issue_rating` | Issue rating | reference (choice) | `sn_grc_issue_rating` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Severity rating; it also drives the due date. |
| `issue_source` | Issue source | glide_list | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | What raised the issue, for example a failed indicator, attestation or control test. |
| `issue_type` | Issue type | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Kind of failure or gap. |
| `item` | Control/Risk | reference | `sn_grc_item` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The control or risk the issue was raised on. An issue can relate to more items through sn_grc_m2m_issue_item. |
| `management_method` | Management method | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | For groups: whether the parent or each child is worked on. |
| `parent_issue` | Parent issue | reference | `sn_grc_issue` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Parent issue in a group. |
| `policy` | Policy | reference | `sn_compliance_policy` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Policy the issue relates to. |
| `profile` | Entity | reference | `sn_grc_profile` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Entity the issue was raised on; follow it to sn_grc_profile.cmdb_ci to reach the CI. |
| `recommendation` | Recommendation | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Suggested fix. |
| `response` | Response | integer (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Decision to fix the issue or accept it. |
| `sn_audit_engagement` | Engagement | reference | `sn_audit_engagement` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Audit engagement the issue belongs to. |
| `substate` | Substate | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Detail of the state, for an information request between manager and assignee. |
| `user_hierarchy_1` | User hierarchy 1 | reference | `sn_grc_user_hierarchy` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Internal link used for access through the user hierarchy. |
| `user_hierarchy_2` | User hierarchy 2 | reference | `sn_grc_user_hierarchy` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Internal link used for access through the user hierarchy. |
| `user_hierarchy_status` | User hierarchy status | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Processing status of the user hierarchy links. |

## Inherited columns available on `sn_grc_issue`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_grc_issue`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `actual_benefits` | currency |  | `planned_task` |
| `allow_dates_outside_schedule` | boolean |  | `planned_task` |
| `benefits` | currency |  | `planned_task` |
| `budget_cost` | currency |  | `planned_task` |
| `calculation_type` | string |  | `planned_task` |
| `capex_cost` | currency |  | `planned_task` |
| `constraint_date` | glide_date_time |  | `planned_task` |
| `cost` | currency |  | `planned_task` |
| `critical_path` | boolean |  | `planned_task` |
| `dependency` | decoration |  | `planned_task` |
| `duration` | glide_duration |  | `planned_task` |
| `effort` | glide_duration |  | `planned_task` |
| `end` | glide_date |  | `planned_task` |
| `end_date` | glide_date_time |  | `planned_task` |
| `end_date_derived_from` | reference | `planned_task` | `planned_task` |
| `has_conflict` | boolean |  | `planned_task` |
| `html_description` | html |  | `planned_task` |
| `key_milestone` | boolean |  | `planned_task` |
| `level` | integer |  | `planned_task` |
| `milestone` | boolean |  | `planned_task` |
| `model_id` | reference | `cmdb_model` | `planned_task` |
| `mpp_task_id` | integer |  | `planned_task` |
| `opex_cost` | currency |  | `planned_task` |
| `orig_sys_id` | reference | `planned_task` | `planned_task` |
| `orig_top_task_id` | reference | `planned_task` | `planned_task` |
| `override_status` | boolean |  | `planned_task` |
| `percent_complete` | percent_complete |  | `planned_task` |
| `phase_type` | string |  | `planned_task` |
| `relation_applied` | reference | `planned_task_rel_planned_task` | `planned_task` |
| `remaining_duration` | glide_duration |  | `planned_task` |
| `remaining_effort` | glide_duration |  | `planned_task` |
| `resource_allocated_cost` | currency |  | `planned_task` |
| `resource_planned_cost` | currency |  | `planned_task` |
| `rollup` | boolean |  | `planned_task` |
| `run_calc_brs` | boolean |  | `planned_task` |
| `schedule_end_date` | glide_date_time |  | `planned_task` |
| `schedule_start_date` | glide_date_time |  | `planned_task` |
| `shadow` | boolean |  | `planned_task` |
| `software_model` | reference | `cmdb_software_product_model` | `planned_task` |
| `start` | glide_date |  | `planned_task` |
| `start_date` | glide_date_time |  | `planned_task` |
| `start_date_derived_from` | reference | `planned_task` | `planned_task` |
| `status` | string |  | `planned_task` |
| `sub_tree_root` | reference | `planned_task` | `planned_task` |
| `task` | composite_field |  | `planned_task` |
| `time_card_at_top_task` | boolean |  | `planned_task` |
| `time_constraint` | string |  | `planned_task` |
| `time_zone` | string |  | `planned_task` |
| `top_portfolio` | reference | `pm_portfolio` | `planned_task` |
| `top_program` | reference | `pm_program` | `planned_task` |
| `top_task` | reference | `planned_task` | `planned_task` |
| `version` | integer |  | `planned_task` |
| `wbs` | string |  | `planned_task` |
| `wbs_order` | integer |  | `planned_task` |
| `work_cost` | currency |  | `planned_task` |
| `work_duration` | glide_duration |  | `planned_task` |
| `work_effort` | glide_duration |  | `planned_task` |
| `number` | string |  | `task` |
| `short_description` | string |  | `task` |
| `description` | string |  | `task` |
| `state` | integer |  | `task` |
| `active` | boolean |  | `task` |
| `priority` | integer |  | `task` |
| `impact` | integer |  | `task` |
| `urgency` | integer |  | `task` |
| `assignment_group` | reference | `sys_user_group` | `task` |
| `assigned_to` | reference | `sys_user` | `task` |
| `opened_by` | reference | `sys_user` | `task` |
| `opened_at` | glide_date_time |  | `task` |
| `closed_by` | reference | `sys_user` | `task` |
| `closed_at` | glide_date_time |  | `task` |
| `close_notes` | string |  | `task` |
| `cmdb_ci` | reference | `cmdb_ci` | `task` |
| `business_service` | reference | `cmdb_ci_service` | `task` |
| `service_offering` | reference | `service_offering` | `task` |
| `company` | reference | `core_company` | `task` |
| `location` | reference | `cmn_location` | `task` |
| `parent` | reference | `task` | `task` |
| `work_notes` | journal_input |  | `task` |
| `comments` | journal_input |  | `task` |
| `work_notes_list` | glide_list | `sys_user` | `task` |
| `watch_list` | glide_list | `sys_user` | `task` |
| `comments_and_work_notes` | journal_list |  | `task` |
| `approval_history` | journal |  | `task` |
| `approval` | string |  | `task` |
| `due_date` | glide_date_time |  | `task` |
| `expected_start` | glide_date_time |  | `task` |
| `work_start` | glide_date_time |  | `task` |
| `work_end` | glide_date_time |  | `task` |
| `follow_up` | glide_date_time |  | `task` |
| `sla_due` | due_date |  | `task` |
| `made_sla` | boolean |  | `task` |
| `escalation` | integer |  | `task` |
| `time_worked` | timer |  | `task` |
| `contact_type` | string |  | `task` |
| `correlation_id` | string |  | `task` |
| `correlation_display` | string |  | `task` |
| `upon_approval` | string |  | `task` |
| `upon_reject` | string |  | `task` |
| `knowledge` | boolean |  | `task` |
| `reassignment_count` | integer |  | `task` |
| `group_list` | glide_list | `sys_user_group` | `task` |
| `additional_assignee_list` | glide_list | `sys_user` | `task` |
| `business_duration` | glide_duration |  | `task` |
| `calendar_duration` | glide_duration |  | `task` |
| `order` | integer |  | `task` |
| `delivery_plan` | reference | `sc_cat_item_delivery_plan` | `task` |
| `delivery_task` | reference | `sc_cat_item_delivery_task` | `task` |
| `activity_due` | due_date |  | `task` |
| `approval_set` | glide_date_time |  | `task` |
| `user_input` | user_input |  | `task` |
| `wf_activity` | reference | `wf_activity` | `task` |
| `rejection_goto` | reference | `task` | `task` |
| `route_reason` | integer |  | `task` |
| `contract` | reference | `ast_contract` | `task` |
| `task_effective_number` | string |  | `task` |
| `universal_request` | reference | `task` | `task` |
| `skills` | glide_list | `cmn_skill` | `task` |
| `sn_esign_document` | reference | `sys_attachment` | `task` |
| `sn_esign_esignature_configuration` | reference | `sn_esign_configuration` | `task` |
| `sn_hr_le_activity` | reference | `sn_hr_le_activity_base` | `task` |
| `cmdb_ci_business_app` | reference | `cmdb_ci_business_app` | `task` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_grc_issue.classification`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Compliance |
| `2` | Risk |
| `3` | Audit |
| `4` | Vendor Risk |
| `40` | Business continuity management |

### Choice values for `sn_grc_issue.group_level`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `10` | Standalone issue |
| `20` | Parent issue |
| `30` | Child issue |

### Choice values for `sn_grc_issue.issue_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `7` | Control design effectiveness failure |
| `8` | Control operative effectiveness failure |
| `11` | Control does not meet requirement |
| `9` | Control does not exist |
| `2` | Non-compliance to a regulation |
| `3` | Non-compliance to a policy |
| `4` | Improvement or suggestion to an existing policy |
| `5` | Recommendation for a new policy |
| `6` | Process optimization or improvement |
| `12` | Observation |
| `13` | Data Breach |
| `15` | Fraud |
| `16` | Misstatement |
| `17` | Training |
| `14` | Documentation |
| `1` | Risk issue |
| `10` | Other |
| `18` | Metrics threshold breach |

### Choice values for `sn_grc_issue.management_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `10` | Manage parent |
| `20` | Manage child |

### Choice values for `sn_grc_issue.response`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Remediate |
| `2` | Accept |

### Choice values for `sn_grc_issue.substate`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Information requested |
| `2` | Information provided |

### Choice values for `sn_grc_issue.user_hierarchy_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Processed |
| `2` | Awaiting processing |

## Outgoing references from `sn_grc_issue` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `authority_document` | `sn_compliance_authority_document` | `authority_document.name` |
| `calculated_risk_rating` | `sn_grc_issue_rating` | `calculated_risk_rating.?` |
| `confidential_user_groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `confidential_users` | `sys_user` | comma-separated sys_ids; split then join |
| `content` | `sn_grc_content` | `content.name` |
| `document` | `sn_grc_document` | `document.name` |
| `executive_owner` | `sys_user` | `executive_owner.name` |
| `functional_domain` | `sn_grc_functional_domain` | comma-separated sys_ids; split then join |
| `issue_group_rule` | `sn_grc_issue_group_rule` | `issue_group_rule.?` |
| `issue_manager` | `sys_user` | `issue_manager.name` |
| `issue_manager_group` | `sys_user_group` | `issue_manager_group.name` |
| `issue_rating` | `sn_grc_issue_rating` | `issue_rating.?` |
| `issue_source` | `sn_grc_choice` | comma-separated sys_ids; split then join |
| `item` | `sn_grc_item` | `item.name` |
| `parent_issue` | `sn_grc_issue` | `parent_issue.number` |
| `policy` | `sn_compliance_policy` | `policy.name` |
| `profile` | `sn_grc_profile` | `profile.name` |
| `sn_audit_engagement` | `sn_audit_engagement` | `sn_audit_engagement.number` |
| `user_hierarchy_1` | `sn_grc_user_hierarchy` | `user_hierarchy_1.?` |
| `user_hierarchy_2` | `sn_grc_user_hierarchy` | `user_hierarchy_2.?` |
| `end_date_derived_from` | `planned_task` | `end_date_derived_from.number` |
| `model_id` | `cmdb_model` | `model_id.display_name` |
| `orig_sys_id` | `planned_task` | `orig_sys_id.number` |
| `orig_top_task_id` | `planned_task` | `orig_top_task_id.number` |
| `relation_applied` | `planned_task_rel_planned_task` | `relation_applied.?` |
| `software_model` | `cmdb_software_product_model` | `software_model.display_name` |
| `start_date_derived_from` | `planned_task` | `start_date_derived_from.number` |
| `sub_tree_root` | `planned_task` | `sub_tree_root.number` |
| `top_portfolio` | `pm_portfolio` | `top_portfolio.name` |
| `top_program` | `pm_program` | `top_program.?` |
| `top_task` | `planned_task` | `top_task.number` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `business_service` | `cmdb_ci_service` | `business_service.name` |
| `service_offering` | `service_offering` | `service_offering.name` |
| `company` | `core_company` | `company.name` |
| `location` | `cmn_location` | `location.name` |
| `parent` | `task` | `parent.number` |
| `work_notes_list` | `sys_user` | comma-separated sys_ids; split then join |
| `watch_list` | `sys_user` | comma-separated sys_ids; split then join |
| `group_list` | `sys_user_group` | comma-separated sys_ids; split then join |
| `additional_assignee_list` | `sys_user` | comma-separated sys_ids; split then join |
| `delivery_plan` | `sc_cat_item_delivery_plan` | `delivery_plan.?` |
| `delivery_task` | `sc_cat_item_delivery_task` | `delivery_task.?` |
| `wf_activity` | `wf_activity` | `wf_activity.?` |
| `rejection_goto` | `task` | `rejection_goto.number` |
| `contract` | `ast_contract` | `contract.vendor_contract` |
| `universal_request` | `task` | `universal_request.number` |
| `skills` | `cmn_skill` | comma-separated sys_ids; split then join |
| `sn_esign_document` | `sys_attachment` | `sn_esign_document.file_name` |
| `sn_esign_esignature_configuration` | `sn_esign_configuration` | `sn_esign_esignature_configuration.?` |
| `sn_hr_le_activity` | `sn_hr_le_activity_base` | `sn_hr_le_activity.?` |
| `cmdb_ci_business_app` | `cmdb_ci_business_app` | `cmdb_ci_business_app.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_grc_issue` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_grc_issue` | `parent_issue` | `sn_grc_issue` |
| `sn_grc_m2m_issue_base` | `sn_grc_issue` | `sn_grc_issue` |
| `planned_task` | `end_date_derived_from` | `planned_task` |
| `planned_task` | `orig_sys_id` | `planned_task` |
| `planned_task` | `orig_top_task_id` | `planned_task` |
| `planned_task` | `start_date_derived_from` | `planned_task` |
| `planned_task` | `sub_tree_root` | `planned_task` |
| `planned_task` | `top_task` | `planned_task` |
| `resource_plan` | `top_task` | `planned_task` |
| `time_card` | `top_task` | `planned_task` |
| `asmt_assessment_instance` | `task_id` | `task` |
| `cmdb_ci_outage` | `task_number` | `task` |
| `cmdb_health_result` | `additional_tasks` | `task` |
| `cmdb_health_result` | `task` | `task` |
| `comm_plan` | `source` | `task` |
| `dmn_demand` | `related_records` | `task` |
| `fm_expense_line` | `task` | `task` |
| `kb_knowledge` | `source` | `task` |
| `problem` | `first_reported_by_task` | `task` |
| `resource_plan` | `task` | `task` |
| `sm_order` | `initiated_from` | `task` |
| `sm_task` | `initiated_from` | `task` |
| `sn_grc_profile` | `task` | `task` |
| `sn_hr_core_case` | `initiated_from` | `task` |
| `sn_hr_core_case` | `transferred_to` | `task` |
| `sn_hr_core_task` | `depends_on` | `task` |
| `sn_si_m2m_task_affected_user` | `task` | `task` |
| `sn_ti_m2m_task_observable` | `task` | `task` |
| `sysapproval_approver` | `sysapproval` | `task` |
| `task` | `parent` | `task` |
| `task` | `rejection_goto` | `task` |
| `task` | `universal_request` | `task` |
| `task_ci` | `task` | `task` |
| `task_cmdb_ci_business_app` | `task` | `task` |
| `task_cmdb_ci_service` | `task` | `task` |
| `task_outage` | `task` | `task` |
| `task_service_offering` | `task` | `task` |
| `task_sla` | `task` | `task` |
| `time_card` | `task` | `task` |

## Related tables and join paths

- `sn_grc_profile` — via sn_grc_issue.profile -> sn_grc_profile. Entity, and through it the CI
- `sn_grc_item` — via sn_grc_issue.item -> sn_grc_item. Control or risk the issue was raised on
- `sn_grc_m2m_issue_item` — via sn_grc_m2m_issue_item.sn_grc_issue -> sn_grc_issue. All related controls and risks
- `sn_audit_engagement` — via sn_grc_issue.sn_audit_engagement -> sn_audit_engagement. Audit the issue belongs to
- `sn_grc_task` — via sn_grc_task.issue -> sn_grc_issue. Remediation tasks (not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Profiles plugin.
- State values (task.state on this table): 1 New, 2 Analyze, 5 Respond, 0 Review, 3 Closed Complete, 4 Cancelled. Review is 0, so do not treat 0 as empty. Use active = true for open issues.
- Two sets of owners: issue_manager and issue_manager_group oversee the issue; assigned_to and assignment_group (from task) fix it.
- Not an incident or problem. There is no reference from sn_grc_issue to incident or problem.
- The issue holds one item, one entity and one policy directly. Further items are linked through sn_grc_m2m_issue_item.
- Remediation work is tracked in sn_grc_task (reference issue; not curated).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/audit-management/issue-form.html
