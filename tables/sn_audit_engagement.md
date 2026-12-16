---
table: sn_audit_engagement
label: "Engagement"
extends: planned_task
ancestors: [planned_task, task]
group: grc
display_field: number
release: brazil
kind: table
availability: plugin (GRC: Audit Management)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/audit-management/c_Engagements.html
---

# Engagement [`sn_audit_engagement`]

> **Plugin table:** created by the **[GRC: Audit Management](../plugins/grc-audit-management.md)** plugin; not on a base instance.

**TL;DR:** An audit engagement: one audit with its scope, auditors, dates, findings and result.

- Table name: `sn_audit_engagement`  |  Label: Engagement  |  Release: Brazil
- Class chain: `sn_audit_engagement` → `planned_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_audit_engagement`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `actual_resources` | Actual resources | glide_duration |  | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Hours actually spent. |
| `approvers` | Approvers | glide_list | `sys_user` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | People who approve the engagement. |
| `audit_end_date` | Audit period end | glide_date |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | End of the period being audited. |
| `audit_entry` | Audit entry | boolean |  | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | True for records kept by internal audit and hidden from second-line users. |
| `audit_period_end` | Engagement planned end | glide_date |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Planned end of the engagement itself. Despite the name, this is not the audited period. |
| `audit_period_start` | Engagement planned start | glide_date |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Planned start of the engagement itself. Despite the name, this is not the audited period. |
| `audit_start_date` | Audit period start | glide_date |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Start of the period being audited. |
| `auditors` | Auditors | glide_list | `sys_user` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Auditors assigned to the engagement. |
| `confidential_user_groups` | Allowed groups | glide_list | `sys_user_group` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Groups that may read a confidential engagement. |
| `confidential_users` | Allowed users | glide_list | `sys_user` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | People who may read a confidential engagement. |
| `engagement_actual_end` | Engagement actual end | glide_date_time |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Actual end of the engagement. |
| `engagement_actual_start` | Engagement actual start | glide_date_time |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Actual start of the engagement. |
| `engagement_budgeted_resources` | Budgeted resources | glide_duration |  | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Budgeted hours. |
| `engagement_ends` | Engagement ends | string (choice) |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | State change that sets the actual end date. |
| `engagement_starts` | Engagement starts | string (choice) |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | State change that sets the actual start date. |
| `engagement_type` | Type | string (choice) |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Kind of audit. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | GRC areas in whose workspaces the engagement appears. |
| `high_priority_issues` | High priority issues | integer |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Number of critical and high priority issues. |
| `is_confidential` | Confidential | boolean |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | True if access is limited to the allowed users and groups. |
| `kb_article` | Report | reference | `kb_knowledge` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Published audit report. |
| `kb_article_draft` | KB article draft | reference | `kb_knowledge` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Draft of the audit report article. |
| `kb_knowledge_base` | Report knowledge base | reference | `kb_knowledge_base` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Knowledge base the report is published to. |
| `milestones_progress` | Milestones progress | string (choice) |  | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Whether milestones are overdue or on track. |
| `name` | Name | string |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Name of the engagement. |
| `objectives` | Objectives | string |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | What the audit is meant to establish. |
| `opinion` | Opinion | string |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | The auditors' conclusion in words. |
| `planned_resources` | Planned resources | glide_duration |  | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Planned hours. |
| `project` | Project | reference | `sn_audit_advanced_engagement_project` | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Project behind the engagement when advanced planning is used. |
| `rem_expense_budget` | Remaining expense budget (%) | integer |  | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Remaining expense budget in percent. |
| `rem_resource_budget` | Remaining resource budget (%) | integer |  | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Remaining resource budget in percent. |
| `remaining_budgeted_expenses` | Remaining budgeted expenses | currency |  | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Remaining expense budget in currency. |
| `report_template` | Report template | reference | `sn_audit_report_template` | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Template for the audit report. |
| `result` | Result | string (choice) |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Overall result of the audit. |
| `task_percent_complete` | Fieldwork complete (%) | percent_complete |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Progress of the audit tasks in percent. |
| `template_type` | Template type | string (choice) |  | instance, plugin: [GRC: Audit Management](../plugins/grc-audit-management.md) | Kind of report template. |
| `timecard_approver` | Time card approvers | glide_list | `sys_user` | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | People who approve time cards booked on the engagement. |
| `top_plan` | Parent plan | reference | `sn_audit_advanced_plan` | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Audit plan the engagement belongs to. |

## Inherited columns available on `sn_audit_engagement`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_audit_engagement`.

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

### Choice values for `sn_audit_engagement.engagement_ends`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `5` | Follow Up |
| `3` | Closed |

### Choice values for `sn_audit_engagement.engagement_starts`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `-5` | Scope |
| `1` | Validate |
| `2` | Fieldwork |

### Choice values for `sn_audit_engagement.engagement_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Internal Audit |
| `2` | External Audit |
| `3` | SOX Audit |
| `4` | IT Audit |
| `5` | Financial Audit |
| `6` | Compliance Audit |
| `7` | Certification Audit |
| `8` | Regulatory Audit |
| `9` | Operational Audit |
| `10` | Continuous Audit |
| `11` | Vendor Audit |
| `12` | Customer Audit |
| `13` | Store Audit |
| `14` | Quality Audit |
| `15` | Project Audit |

### Choice values for `sn_audit_engagement.milestones_progress`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Overdue |
| `2` | On track |
| `3` | No milestones |

### Choice values for `sn_audit_engagement.result`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `satisfactory` | Satisfactory |
| `adequate` | Adequate |
| `inadequate` | Inadequate |

### Choice values for `sn_audit_engagement.template_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Classic report template |
| `2` | Word report template |

## Outgoing references from `sn_audit_engagement` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `approvers` | `sys_user` | comma-separated sys_ids; split then join |
| `auditors` | `sys_user` | comma-separated sys_ids; split then join |
| `confidential_user_groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `confidential_users` | `sys_user` | comma-separated sys_ids; split then join |
| `functional_domain` | `sn_grc_functional_domain` | comma-separated sys_ids; split then join |
| `kb_article` | `kb_knowledge` | `kb_article.display_number` |
| `kb_article_draft` | `kb_knowledge` | `kb_article_draft.display_number` |
| `kb_knowledge_base` | `kb_knowledge_base` | `kb_knowledge_base.title` |
| `project` | `sn_audit_advanced_engagement_project` | `project.?` |
| `report_template` | `sn_audit_report_template` | `report_template.?` |
| `timecard_approver` | `sys_user` | comma-separated sys_ids; split then join |
| `top_plan` | `sn_audit_advanced_plan` | `top_plan.?` |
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

## Incoming references (tables that point at `sn_audit_engagement` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_grc_issue` | `sn_audit_engagement` | `sn_audit_engagement` |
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

- `sn_grc_issue` — via sn_grc_issue.sn_audit_engagement -> sn_audit_engagement. Issues of the audit
- `sn_audit_task` — via sn_audit_task.sn_audit_engagement -> sn_audit_engagement. Audit tasks and control tests (not curated)
- `sn_grc_profile` — via sn_audit_m2m_profile_engagement.sn_audit_engagement -> this, .sn_grc_profile -> sn_grc_profile. Entities in scope (link table not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Audit Management plugin.
- State values (task.state on this table): -5 Scope, 1 Validate, 2 Fieldwork, 6 Awaiting Approval, 5 Follow Up, 3 Closed Complete, 4 Closed Incomplete.
- Two date pairs are easy to swap: audit_period_start and audit_period_end are the planned dates of the engagement; audit_start_date and audit_end_date are the period being audited.
- What is audited is stored in link tables (not curated): sn_audit_m2m_profile_engagement for entities and sn_audit_m2m_control_engagement for controls.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/audit-management/c_Engagements.html
