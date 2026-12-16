---
table: sn_vdr_risk_asmt_assessment
label: "External assessment"
extends: planned_task
ancestors: [planned_task, task]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (Third-party Risk Management)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/tprm-external-assessment-lifecycle.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/tprm-data-model.html
---

# External assessment [`sn_vdr_risk_asmt_assessment`]

> **Plugin table:** created by the **[Third-party Risk Management](../plugins/third-party-risk-management.md)** plugin; not on a base instance.

**TL;DR:** An external assessment of a third party (supplier): questionnaires and document requests are sent, answered and reviewed, and a risk rating results.

- Table name: `sn_vdr_risk_asmt_assessment`  |  Label: External assessment  |  Release: Brazil
- Class chain: `sn_vdr_risk_asmt_assessment` → `planned_task` → `task`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vdr_risk_asmt_assessment`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `applies_to` | Applies to | string (choice) |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Whether the third party itself or one engagement with it is assessed. |
| `ara_risk_assessment` | ARA risk assessment | reference | `sn_risk_advanced_risk_assessment_instance` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Related assessment in Advanced Risk. |
| `assessment_duration` | Planned duration (days) | integer |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Planned length of the assessment in days. |
| `assessment_engine` | Assessment engine | string (choice) |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Questionnaire engine in use. |
| `assessment_template` | Assessment template | reference | `sn_vdr_risk_asmt_template` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Template that defines questionnaires and document requests. |
| `computed_risk_rating` | Computed risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating calculated by the application. |
| `engagement` | Engagement | reference | `sn_vdr_risk_asmt_vendor_engagement` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | The engagement being assessed, when applies_to is engagement. |
| `is_rule_generated` | Is rule generated | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | True if a rule created the assessment. |
| `issue_risk_rating` | Issue risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating that reflects how issues were resolved. |
| `justification` | Justification | string |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Reason entered for the rating. |
| `name` | Name | string |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Name of the assessment. |
| `original_risk_rating` | Original risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating before later changes. |
| `overridden_risk_rating` | Overridden risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating set by hand. |
| `override_risk_rating` | Override risk rating | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | True if the rating was set by hand. |
| `questionnaire_completion_date` | Completion date | glide_date_time |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | When the third party finished the questionnaires. |
| `questionnaire_due_date` | Due date | glide_date_time |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Deadline for the third party. |
| `questionnaire_duration` | Planned duration (days) | integer |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Days the third party has to answer. |
| `questionnaire_response_expected_by` | Responses expected by | glide_date_time |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Date the third party expects feedback. |
| `questionnaire_review_duration` | Review duration (days) | integer |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Days planned for the internal review. |
| `repeating_assessment` | Repeating assessment | reference | `sn_vdr_risk_asmt_repeating_assessment` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Schedule that created the assessment. |
| `resubmit` | Resubmit | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | True if questionnaires were sent back. |
| `resubmitted_to_vendor` | Resubmitted to third party | glide_date_time |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | When questionnaires were sent again. |
| `risk_rating` | Risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Risk rating of the assessment. |
| `risk_rating_valid_to` | Risk rating valid to | glide_date_time |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Date until which the rating is valid. |
| `state_history` | State history | integer (choice) |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Questionnaire step reached. This is not the workflow state; that is task.state. |
| `submitted_to_vendor` | Submitted to third party | glide_date_time |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | When questionnaires were sent. |
| `triggered_by_vdr_tier` | Trigger by third-party tier | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | True if the third party's tier triggered the assessment. |
| `vendor` | Third party | reference | `core_company` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | The third party being assessed. |

## Inherited columns available on `sn_vdr_risk_asmt_assessment`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vdr_risk_asmt_assessment`.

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

### Choice values for `sn_vdr_risk_asmt_assessment.applies_to`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `vendor` | Third party |
| `engagement` | Engagement |

### Choice values for `sn_vdr_risk_asmt_assessment.assessment_engine`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `classic` | Classic |
| `smart` | Smart |

### Choice values for `sn_vdr_risk_asmt_assessment.state_history`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Draft |
| `2` | Questionnaire sent |
| `3` | Questionnaire submitted |
| `4` | Questionnaire received |
| `5` | Questionnaire re-sent |
| `6` | Questionnaire re-submitted |

## Outgoing references from `sn_vdr_risk_asmt_assessment` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `ara_risk_assessment` | `sn_risk_advanced_risk_assessment_instance` | `ara_risk_assessment.?` |
| `assessment_template` | `sn_vdr_risk_asmt_template` | `assessment_template.?` |
| `computed_risk_rating` | `sn_grc_choice` | `computed_risk_rating.?` |
| `engagement` | `sn_vdr_risk_asmt_vendor_engagement` | `engagement.?` |
| `issue_risk_rating` | `sn_grc_choice` | `issue_risk_rating.?` |
| `original_risk_rating` | `sn_grc_choice` | `original_risk_rating.?` |
| `overridden_risk_rating` | `sn_grc_choice` | `overridden_risk_rating.?` |
| `repeating_assessment` | `sn_vdr_risk_asmt_repeating_assessment` | `repeating_assessment.?` |
| `risk_rating` | `sn_grc_choice` | `risk_rating.?` |
| `vendor` | `core_company` | `vendor.name` |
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

## Incoming references (tables that point at `sn_vdr_risk_asmt_assessment` or its parents)

| From table | Column | Points at |
|---|---|---|
| `asmt_assessment_instance` | `sn_vdr_risk_asmt_assessment` | `sn_vdr_risk_asmt_assessment` |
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

- `core_company` — via sn_vdr_risk_asmt_assessment.vendor -> core_company. The third party
- `sn_vdr_risk_asmt_vendor_engagement` — via sn_vdr_risk_asmt_assessment.engagement -> sn_vdr_risk_asmt_vendor_engagement. Engagement with the third party (not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Third-party Risk Management plugin.
- State values (task.state on this table): 1 Draft, 2 Submitted to third party, 8 Responses received, 5 Generating observations, 9 Finalizing with third party, 3 Closed, 7 Canceled, 30 Recalled.
- The third party is a core_company record. The overall rating of the supplier is on core_company.risk_rating; risk_rating here belongs to this assessment.
- Rating columns are references to sn_grc_choice. Show its label, not the sys_id.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/tprm-external-assessment-lifecycle.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/tprm-data-model.html
