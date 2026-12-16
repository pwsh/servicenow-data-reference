---
table: sn_hr_core_case
label: "HR Case"
extends: task
ancestors: [task]
group: hr
display_field: number
release: brazil
kind: table
availability: plugin (Human Resources: Core)
sources:
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-centers-of-excellence-coes.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/t_CreateAnHRCase.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/c_HRProfileSecurity.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/t_SuspendAndResumeAnHRCase.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/reclassify-hr-case.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/train-model-ettr.html
---

# HR Case [`sn_hr_core_case`]

> **Plugin table:** created by the **[Human Resources: Core](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** A request or question from an employee to HR, such as a payroll question, a benefits change or a letter. It is the parent of all HR case tables: each HR discipline (center of excellence, COE) has its own child table.

- Table name: `sn_hr_core_case`  |  Label: HR Case  |  Release: Brazil
- Class chain: `sn_hr_core_case` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_hr_er_case`, `sn_hr_le_case`

## Columns defined on `sn_hr_core_case`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `actual_resolution_time` | Actual resolution time | decimal |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Time from opening to closing the case, filled in for closed cases. Compare with ettr. |
| `approval_flow_params` | Approval flow params | json |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Technical input for the approval flow. |
| `auto_initiate_doc_tasks` | Automatically initiate document tasks | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if document tasks start without an agent. |
| `bulk_case_request` | Bulk case request | reference | `sn_hr_core_bulk_case_request` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Bulk request that created this case together with others. |
| `case_reassignment_count` | Case reassignment count | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | How often the case was reassigned. |
| `case_support_team` | Case support team | glide_list | `sys_user` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Extra people who support the case. |
| `collaborators` | Collaborators | glide_list | `sys_user` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | People given access to the case besides the assignee. On most HR cases this overrides the COE security policy. |
| `department` | Department | reference | `cmn_department` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Department stored on the case. Whether it follows the subject person or opened_for was not checked. |
| `details` | Details | translated_html |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Case details shown to the employee. |
| `display_order` | Display order | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Position in a list of cases and tasks. |
| `doc_tasks_initiated` | Document tasks initiated | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True once the document tasks were started. |
| `document_template` | Document template | reference | `sn_doc_template` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Document template used for the case, such as a letter. |
| `document_template_category` | Document template category | reference | `sn_doc_template_category` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Category of the document template. |
| `employee_percent_complete` | Employee percent complete | percent_complete |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Share of the employee's own to-dos that are done. |
| `ettr` | ETTR in days | decimal |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Predicted time to resolve, in days. |
| `fulfillment_instructions` | Fulfillment instructions | translated_html |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Instructions for the agent, usually taken from the HR service. |
| `generated_document` | Generated Document | reference | `sys_attachment` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Document that was generated for the case. |
| `hr_profile` | HR profile | reference | `sn_hr_core_profile` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | HR profile linked to the case. See also subject_person_hr_profile. |
| `hr_service` | HR service | reference | `sn_hr_core_service` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | What the employee asked for. It decides the case table, template and process. |
| `html_template_body_override` | HTML template body override | html_script |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Edited document text that replaces the template text. |
| `initiated_from` | Initiated from | reference | `task` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Task that this case was started from. |
| `le_progress` | Lifecycle event progress | le_progress |  | instance, plugin: [Human Resources: Lifecycle Events](../plugins/hr-service-delivery.md) | Progress of the lifecycle event, for display. |
| `max_ettr` | Max ETTR in days | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Upper end of the predicted time to resolve, in days. |
| `min_ettr` | Min ETTR in days | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Lower end of the predicted time to resolve, in days. |
| `opened_for` | Opened for | reference | `sys_user` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Employee the case is for. This is the person to report on. |
| `opened_for_todo_count` | Opened for todo count | integer |  | instance, plugin: [Human Resources: Lifecycle Events](../plugins/hr-service-delivery.md) | Number of to-dos of the opened_for person. |
| `overdue_todo_count` | Overdue todo count | integer |  | instance, plugin: [Human Resources: Lifecycle Events](../plugins/hr-service-delivery.md) | Number of overdue to-dos. |
| `payload` | Payload | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Raw request data, for example from a form. Can hold personal data. |
| `pending_approval_action` | Pending approval action | workflow (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Set while approvals are being created or requested again. |
| `predicted_hr_service` | Predicted HR service | reference | `sn_hr_core_service` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | HR service suggested by machine learning. |
| `progress_details` | Progress details | string |  | instance, plugin: [Human Resources: Lifecycle Events](../plugins/hr-service-delivery.md) | Progress data for the employee view. |
| `resolution_requires` | Resolution requires | Choice (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Triage result: urgent agent action, non-urgent agent action, or self-service content only. |
| `rich_description` | Description | html |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Formatted description. Search it together with task.description. |
| `rtbi_report_template` | RTBI report template | reference | `sn_rtbi_report_template` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Report template attached to the case. |
| `running_activity_set` | Activity set in progress | reference | `sn_hr_le_activity_set` | instance, plugin: [Human Resources: Lifecycle Events](../plugins/hr-service-delivery.md) | Activity set (stage) in progress. |
| `running_set` | Activity sets in progress | glide_list | `sn_hr_le_activity_set` | instance, plugin: [Human Resources: Lifecycle Events](../plugins/hr-service-delivery.md) | All activity sets in progress. |
| `service_activities_triggered` | Service activities triggered | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True once the activities of the HR service were started. |
| `skip_auto_assign` | Skip auto assign | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if the case must not be assigned automatically. |
| `skip_automatic_user_acceptance_state` | Skip automatic user acceptance state | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if the case must not move to Awaiting Acceptance by itself. |
| `sla` | SLA | percent_complete |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Elapsed share of the SLA. Use task_sla for exact values. |
| `sla_breached` | SLA breached | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if an SLA was missed. Use task_sla for exact values. |
| `sla_suspended` | Suspended | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True while the SLA clock is stopped. |
| `sla_suspended_for` | Suspended for | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | What the case is waiting for. |
| `sla_suspended_on` | Suspended on | glide_date_time |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | When the SLA clock was stopped. |
| `sla_suspended_reason` | Suspended reason | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Who the case is waiting for: user, company, group or other. |
| `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | instance, plugin: [Enterprise Service Management Integrations Framework](../plugins/hr-service-delivery.md) | Outside system, when the case came through the integration framework. |
| `source` | Source | reference | `sn_hr_integrations_source` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | HR integration the case came from. The contact channel is task.contact_type. |
| `stage` | Stage | reference | `sn_hr_le_activity_set` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Activity set the case belongs to inside a lifecycle event. |
| `subject_person` | Subject person | reference | `sys_user` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Employee the case is about. Often the same as opened_for, but not for example when a manager opens a case about a team member. |
| `subject_person_hr_profile` | Subject person HR profile | reference | `sn_hr_core_profile` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | HR profile of the subject person. |
| `subject_person_job` | Subject person job | reference | `sn_hr_core_job` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Job of the subject person that the case is about. |
| `submitter_can_cancel` | Submitter can cancel | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if the person who submitted it may cancel it. |
| `task_percent_complete` | Task percent complete | percent_complete |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Share of the case's tasks that are done. |
| `template` | Template | reference | `sn_hr_core_template` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Case template that filled the form. |
| `template_invoked` | Template invoked | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True once the template was applied. |
| `test_run` | Test run | boolean |  | instance, plugin: [Human Resources: Lifecycle Events](../plugins/hr-service-delivery.md) | True for a test case. Leave these out of reports. |
| `topic_category` | Topic category | reference | `sn_hr_core_topic_category` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | First level of the categorisation below the COE. |
| `topic_detail` | Topic detail | reference | `sn_hr_core_topic_detail` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Second level of the categorisation. HR services sit below it. |
| `transferred_from` | Transferred from | reference | `sn_hr_core_case` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Case this one was transferred from. |
| `transferred_to` | Transferred to | reference | `task` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Case or other task this one was transferred to. Leave such cases out to avoid counting twice. |
| `workflow` | Workflow | reference | `wf_workflow` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Workflow that handles the case. |
| `workflow_invoked` | Workflow invoked | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True once the workflow was started. |
| `workflow_type` | Workflow type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Whether workflow or flow handles the case. |

## Inherited columns available on `sn_hr_core_case`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_core_case`.

| Column | Type | References | Defined on |
|---|---|---|---|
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

### Choice values for `sn_hr_core_case.pending_approval_action`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `awaiting_reapproval` | Awaiting resubmission of approvals |
| `generating_approvals` | Generating approvals |

### Choice values for `sn_hr_core_case.resolution_requires`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `critical` | Urgent agent action |
| `noncritical` | Self-Service content only |
| `inconclusive` | Non-Urgent agent action |

### Choice values for `sn_hr_core_case.sla_suspended_reason`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `other` | Other |

### Choice values for `sn_hr_core_case.workflow_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `flow` | Flow |
| `workflow` | Workflow |

## Outgoing references from `sn_hr_core_case` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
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

## Incoming references (tables that point at `sn_hr_core_case` or its parents)

| From table | Column | Points at |
|---|---|---|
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

- `sn_hr_core_service` — via sn_hr_core_case.hr_service -> sn_hr_core_service. What was requested
- `sys_user` — via sn_hr_core_case.opened_for / subject_person -> sys_user. Employee
- `sn_hr_core_profile` — via sn_hr_core_case.subject_person_hr_profile -> sn_hr_core_profile. Employment data
- `sn_hr_core_task` — via sn_hr_core_task.parent -> sn_hr_core_case. Tasks of the case
- `task_sla` — via task_sla.task -> sn_hr_core_case. SLAs
- `task` — via extends task. Number, state, assignment, dates

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Core plugin.
- State values (task.state on this table): 1 Draft, 10 Ready, 11 Awaiting Approval, 18 Work in Progress, 20 Awaiting Acceptance, 24 Suspended, 3 Closed Complete, 4 Closed Incomplete, 7 Cancelled.
- Querying this table returns cases of every COE. sys_class_name shows which one: payroll, total rewards, operations (HRIT), workforce administration, talent management, benefits, compensation, corporate communications, global mobility, employee relations (sn_hr_er_case) or lifecycle events (sn_hr_le_case).
- The categorisation runs COE, topic_category, topic_detail, hr_service. Group reports by hr_service.name.
- opened_for is who the case is for, subject_person is who it is about, and opened_by (on task) is who entered it.
- A transfer either keeps the number (reclassify) or closes the case and opens a new one. Use transferred_to and transferred_from to avoid counting a request twice.
- HR data is confidential. According to the docs, even a system administrator without an HR role sees only part of it, so an export can lack rows or values. Check who may see a report before you build it.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-centers-of-excellence-coes.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/t_CreateAnHRCase.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/c_HRProfileSecurity.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/t_SuspendAndResumeAnHRCase.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/reclassify-hr-case.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/train-model-ettr.html
