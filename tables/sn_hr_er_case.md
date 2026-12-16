---
table: sn_hr_er_case
label: "Employee Relations Case"
extends: sn_hr_core_case
ancestors: [sn_hr_core_case, task]
group: hr
display_field: number
release: brazil
kind: table
availability: plugin (Human Resources: Employee Relations)
sources:
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-er-case-restriction.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-er-allegation-types.html
---

# Employee Relations Case [`sn_hr_er_case`]

> **Plugin table:** created by the **[Human Resources: Employee Relations](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** An employee relations case: a complaint, misconduct or performance issue that HR investigates.

- Table name: `sn_hr_er_case`  |  Label: Employee Relations Case  |  Release: Brazil
- Class chain: `sn_hr_er_case` → `sn_hr_core_case` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_er_case`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `external_opened_for` | External opened for | boolean |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | True if the case is for someone outside the system (inferred from the label). |
| `incident_date` | Incident date | glide_date |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Date on which the reported event happened. |
| `locked` | Restrict access | boolean |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | True if access is limited by a case restriction. |
| `pip_end_date` | PIP end date | glide_date |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | End of the performance improvement plan. |
| `pip_extended` | PIP extended | string (choice) |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Whether the plan was extended. |
| `pip_extension_date` | PIP extension date | glide_date |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | New end date after an extension. |
| `pip_improvement_areas` | PIP improvement areas | string |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | What the employee should improve. |
| `pip_rationale` | PIP rationale | string |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Why the plan was started. |
| `pip_start_date` | PIP start date | glide_date |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Start of the performance improvement plan. |
| `pip_successful` | PIP successful | string (choice) |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Whether the plan was completed successfully. |
| `preferred_contact_method` | Preferred contact method | string (choice) |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | How the person wants to be contacted. |
| `reported_date` | Reported date | glide_date_time |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | When the event was reported. |
| `summary_report_id` | Summary report ID | reference | `sys_attachment` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Summary report of the case, as an attachment. |

## Inherited columns available on `sn_hr_er_case`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_er_case`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `actual_resolution_time` | decimal |  | `sn_hr_core_case` |
| `approval_flow_params` | json |  | `sn_hr_core_case` |
| `auto_initiate_doc_tasks` | boolean |  | `sn_hr_core_case` |
| `bulk_case_request` | reference | `sn_hr_core_bulk_case_request` | `sn_hr_core_case` |
| `case_reassignment_count` | integer |  | `sn_hr_core_case` |
| `case_support_team` | glide_list | `sys_user` | `sn_hr_core_case` |
| `collaborators` | glide_list | `sys_user` | `sn_hr_core_case` |
| `department` | reference | `cmn_department` | `sn_hr_core_case` |
| `details` | translated_html |  | `sn_hr_core_case` |
| `display_order` | integer |  | `sn_hr_core_case` |
| `doc_tasks_initiated` | boolean |  | `sn_hr_core_case` |
| `document_template` | reference | `sn_doc_template` | `sn_hr_core_case` |
| `document_template_category` | reference | `sn_doc_template_category` | `sn_hr_core_case` |
| `employee_percent_complete` | percent_complete |  | `sn_hr_core_case` |
| `ettr` | decimal |  | `sn_hr_core_case` |
| `fulfillment_instructions` | translated_html |  | `sn_hr_core_case` |
| `generated_document` | reference | `sys_attachment` | `sn_hr_core_case` |
| `hr_profile` | reference | `sn_hr_core_profile` | `sn_hr_core_case` |
| `hr_service` | reference | `sn_hr_core_service` | `sn_hr_core_case` |
| `html_template_body_override` | html_script |  | `sn_hr_core_case` |
| `initiated_from` | reference | `task` | `sn_hr_core_case` |
| `le_progress` | le_progress |  | `sn_hr_core_case` |
| `max_ettr` | integer |  | `sn_hr_core_case` |
| `min_ettr` | integer |  | `sn_hr_core_case` |
| `opened_for` | reference | `sys_user` | `sn_hr_core_case` |
| `opened_for_todo_count` | integer |  | `sn_hr_core_case` |
| `overdue_todo_count` | integer |  | `sn_hr_core_case` |
| `payload` | string |  | `sn_hr_core_case` |
| `pending_approval_action` | workflow |  | `sn_hr_core_case` |
| `predicted_hr_service` | reference | `sn_hr_core_service` | `sn_hr_core_case` |
| `progress_details` | string |  | `sn_hr_core_case` |
| `resolution_requires` | Choice |  | `sn_hr_core_case` |
| `rich_description` | html |  | `sn_hr_core_case` |
| `rtbi_report_template` | reference | `sn_rtbi_report_template` | `sn_hr_core_case` |
| `running_activity_set` | reference | `sn_hr_le_activity_set` | `sn_hr_core_case` |
| `running_set` | glide_list | `sn_hr_le_activity_set` | `sn_hr_core_case` |
| `service_activities_triggered` | boolean |  | `sn_hr_core_case` |
| `skip_auto_assign` | boolean |  | `sn_hr_core_case` |
| `skip_automatic_user_acceptance_state` | boolean |  | `sn_hr_core_case` |
| `sla` | percent_complete |  | `sn_hr_core_case` |
| `sla_breached` | boolean |  | `sn_hr_core_case` |
| `sla_suspended` | boolean |  | `sn_hr_core_case` |
| `sla_suspended_for` | string |  | `sn_hr_core_case` |
| `sla_suspended_on` | glide_date_time |  | `sn_hr_core_case` |
| `sla_suspended_reason` | string |  | `sn_hr_core_case` |
| `sn_hr_integr_fw_source` | reference | `sn_hr_integr_fw_source` | `sn_hr_core_case` |
| `source` | reference | `sn_hr_integrations_source` | `sn_hr_core_case` |
| `stage` | reference | `sn_hr_le_activity_set` | `sn_hr_core_case` |
| `subject_person` | reference | `sys_user` | `sn_hr_core_case` |
| `subject_person_hr_profile` | reference | `sn_hr_core_profile` | `sn_hr_core_case` |
| `subject_person_job` | reference | `sn_hr_core_job` | `sn_hr_core_case` |
| `submitter_can_cancel` | boolean |  | `sn_hr_core_case` |
| `task_percent_complete` | percent_complete |  | `sn_hr_core_case` |
| `template` | reference | `sn_hr_core_template` | `sn_hr_core_case` |
| `template_invoked` | boolean |  | `sn_hr_core_case` |
| `test_run` | boolean |  | `sn_hr_core_case` |
| `topic_category` | reference | `sn_hr_core_topic_category` | `sn_hr_core_case` |
| `topic_detail` | reference | `sn_hr_core_topic_detail` | `sn_hr_core_case` |
| `transferred_from` | reference | `sn_hr_core_case` | `sn_hr_core_case` |
| `transferred_to` | reference | `task` | `sn_hr_core_case` |
| `workflow` | reference | `wf_workflow` | `sn_hr_core_case` |
| `workflow_invoked` | boolean |  | `sn_hr_core_case` |
| `workflow_type` | string |  | `sn_hr_core_case` |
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

### Choice values for `sn_hr_er_case.pip_extended`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `y` | Yes |
| `n` | No |

### Choice values for `sn_hr_er_case.pip_successful`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `y` | Yes |
| `n` | No |

### Choice values for `sn_hr_er_case.preferred_contact_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `not_specified` | Not Specified |
| `personal_phone` | Personal Phone |
| `work_phone` | Work Phone |
| `personal_email` | Personal Email |
| `work_email` | Work Email |

## Outgoing references from `sn_hr_er_case` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `summary_report_id` | `sys_attachment` | `summary_report_id.file_name` |
| `bulk_case_request` | `sn_hr_core_bulk_case_request` | `bulk_case_request.?` |
| `case_support_team` | `sys_user` | comma-separated sys_ids; split then join |
| `collaborators` | `sys_user` | comma-separated sys_ids; split then join |
| `department` | `cmn_department` | `department.name` |
| `document_template` | `sn_doc_template` | `document_template.?` |
| `document_template_category` | `sn_doc_template_category` | `document_template_category.?` |
| `generated_document` | `sys_attachment` | `generated_document.file_name` |
| `hr_profile` | `sn_hr_core_profile` | `hr_profile.user` |
| `hr_service` | `sn_hr_core_service` | `hr_service.?` |
| `initiated_from` | `task` | `initiated_from.number` |
| `opened_for` | `sys_user` | `opened_for.name` |
| `predicted_hr_service` | `sn_hr_core_service` | `predicted_hr_service.?` |
| `rtbi_report_template` | `sn_rtbi_report_template` | `rtbi_report_template.?` |
| `running_activity_set` | `sn_hr_le_activity_set` | `running_activity_set.?` |
| `running_set` | `sn_hr_le_activity_set` | comma-separated sys_ids; split then join |
| `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source.?` |
| `source` | `sn_hr_integrations_source` | `source.?` |
| `stage` | `sn_hr_le_activity_set` | `stage.?` |
| `subject_person` | `sys_user` | `subject_person.name` |
| `subject_person_hr_profile` | `sn_hr_core_profile` | `subject_person_hr_profile.user` |
| `subject_person_job` | `sn_hr_core_job` | `subject_person_job.position` |
| `template` | `sn_hr_core_template` | `template.?` |
| `topic_category` | `sn_hr_core_topic_category` | `topic_category.name` |
| `topic_detail` | `sn_hr_core_topic_detail` | `topic_detail.name` |
| `transferred_from` | `sn_hr_core_case` | `transferred_from.number` |
| `transferred_to` | `task` | `transferred_to.number` |
| `workflow` | `wf_workflow` | `workflow.?` |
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

## Incoming references (tables that point at `sn_hr_er_case` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_er_allegation` | `hr_case` | `sn_hr_er_case` |
| `sn_hr_er_corrective_action` | `hr_case` | `sn_hr_er_case` |
| `sn_hr_er_involved_party` | `hr_case` | `sn_hr_er_case` |
| `sn_hr_core_case` | `transferred_from` | `sn_hr_core_case` |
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

- `sn_hr_core_case` — via extends sn_hr_core_case. Shared HR case columns
- `sn_hr_er_allegation` — via sn_hr_er_allegation.hr_case -> sn_hr_er_case. Allegations
- `sn_hr_er_involved_party` — via sn_hr_er_involved_party.hr_case -> sn_hr_er_case. People involved
- `sn_hr_er_corrective_action` — via sn_hr_er_corrective_action.hr_case -> sn_hr_er_case. Actions taken

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Employee Relations plugin.
- Most columns come from sn_hr_core_case and task. State values are the same as on sn_hr_core_case.
- Access is stricter than on other HR cases: group members need the sn_hr_er.confidential role, and restrictions can override collaborators.
- Allegations, parties and corrective actions are separate tables that point to the case with hr_case. Joining all of them multiplies rows, so aggregate each one first.
- HR data is confidential. According to the docs, even a system administrator without an HR role sees only part of it, so an export can lack rows or values. Check who may see a report before you build it.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-er-case-restriction.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-er-allegation-types.html
