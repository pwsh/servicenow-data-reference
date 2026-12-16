---
table: sn_hr_core_task
label: "HR Task"
extends: task
ancestors: [task]
group: hr
display_field: number
release: brazil
kind: table
availability: plugin (Human Resources: Core)
sources:
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/t_ViewAnHRTask.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/ViewHRTaskInformation.html
---

# HR Task [`sn_hr_core_task`]

> **Plugin table:** created by the **[Human Resources: Core](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** A piece of work inside an HR case, done by HR or by the employee, for example signing a document or uploading a file.

- Table name: `sn_hr_core_task`  |  Label: HR Task  |  Release: Brazil
- Class chain: `sn_hr_core_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_core_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `acknowledgment_text` | Acknowledgment text | translated_text |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Text the employee has to confirm. |
| `attendees` | Attendees | glide_list | `sys_user` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | People invited to the meeting. |
| `awa_queue` | AWA Queue | reference | `awa_queue` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Work queue that offers the task to agents. |
| `cloned_from` | Cloned from | reference | `sn_hr_core_task` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Task this one was copied from. |
| `date_offset_quantity` | Date offset quantity | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Number of units used to calculate the due date. |
| `date_offset_type` | Date offset type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Whether the due date is before, on or after the reference date. |
| `date_offset_units` | Date offset units | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Unit of the offset: hours, days, weeks or months. |
| `days_due_before_start` | Days due before start | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Days before the start date on which the task is due. |
| `depends_on` | Depends on | reference | `task` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Task that has to be finished first. |
| `display_order` | Display order | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Position in the list of tasks. |
| `email_template` | Reminder template | reference | `sn_hr_core_email_content` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Text of the reminder email. |
| `employee_form` | Employee form | reference | `sn_hr_core_employee_form` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Form the employee fills in. |
| `end_date` | End date | glide_date_time |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | End of the scheduled meeting or activity. |
| `external_attendees` | External attendees | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if people outside the company are invited. |
| `external_attendees_list` | External invite email | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Email addresses of outside attendees. |
| `generated_id` | Generated id | document_id |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Record the task created. Read it with generated_table. |
| `generated_table` | Generated table | table_name |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Table of the record the task created. |
| `groups` | Groups | glide_list | `sys_user_group` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Groups that support the task. |
| `hr_service` | HR Service | reference | `sn_hr_core_service` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | HR service that fulfils the task. The service of the case is on the parent case. |
| `hr_task_document` | Acknowledgement document | reference | `dms_document` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Managed document the employee has to confirm. |
| `hr_task_type` | HR task type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | How the task is completed, for example checklist, e-signature, upload or catalog request. |
| `integrating_system` | Integrating system | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Outside system used for the task. |
| `interval` | Interval (days) | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Days between two reminders. |
| `meeting_details` | Meeting details | html |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Text of the meeting invitation. |
| `meeting_subject` | Meeting subject | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Subject of the meeting invitation. |
| `optional` | Optional | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if the task does not have to be done. |
| `order_guide` | Order Guide | reference | `sc_cat_item_guide` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Order guide that fulfils the task. |
| `parent_case_users` | Parent case users | glide_list | `sn_hr_core_service_approval_option` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | User fields of the parent case from which people are taken. |
| `request_suspension_reason` | Request suspension reason | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Who the task is waiting for: user, company, group or other. |
| `rich_description` | Description | html |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Formatted description. |
| `sc_cat_item` | Catalog Item | reference | `sc_cat_item` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Catalog item that fulfils the task. |
| `schedule_method` | Scheduling method | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | How the meeting is scheduled. |
| `set_reminder` | Set reminder | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if reminders are sent. |
| `stage` | Stage | reference | `sn_hr_le_activity_set` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Activity set of the lifecycle event the task belongs to. |
| `start_date` | Start date | glide_date_time |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Start of the scheduled meeting or activity. |
| `survey` | Survey | reference | `asmt_metric_type` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Survey the employee takes. |
| `survey_instance` | Survey instance | reference | `asmt_assessment_instance` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | The employee's copy of the survey, with the answers. |
| `suspend_request` | Suspend request | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if the case should wait for this task. |
| `task_support_team` | Task support team | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Whether the support team is taken from the workspace or from users and groups. |
| `template` | Template | reference | `sn_hr_core_template` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Task template that filled the form. |
| `template_invoked` | Template invoked | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True once the template was applied. |
| `url` | External URL | url |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Outside page the employee has to open. |
| `use_assignment_date` | Use assignment date | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if dates are calculated from the assignment date. |
| `when_to_send` | When to send (days) | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Days before the due date on which the first reminder goes out. |

## Inherited columns available on `sn_hr_core_task`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_core_task`.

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

### Choice values for `sn_hr_core_task.date_offset_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `before` | Before |
| `on` | On |
| `after` | After |

### Choice values for `sn_hr_core_task.date_offset_units`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `hours` | Hours |
| `days` | Days |
| `weeks` | Weeks |
| `months` | Months |

### Choice values for `sn_hr_core_task.hr_task_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `hr_service` | HR Service |
| `collect_Information` | Collect Employee Input |
| `checklist` | Checklist |
| `e_sign` | E-signature |
| `meeting` | Schedule a meeting |
| `mark_when_complete` | Mark When Complete |
| `take_survey` | Take Survey |
| `upload_documents` | Upload Documents |
| `url` | URL |
| `view_video` | View Video |
| `action_url` | Auto-close integration task |

### Choice values for `sn_hr_core_task.integrating_system`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `cicplus` | CICPlus |

### Choice values for `sn_hr_core_task.request_suspension_reason`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `other` | Other |

### Choice values for `sn_hr_core_task.schedule_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `manual` | Manual entry |

### Choice values for `sn_hr_core_task.task_support_team`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `users_and_groups` | Users and groups |
| `agent_workspace` | Agent Workspace |

## Outgoing references from `sn_hr_core_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `attendees` | `sys_user` | comma-separated sys_ids; split then join |
| `awa_queue` | `awa_queue` | `awa_queue.?` |
| `cloned_from` | `sn_hr_core_task` | `cloned_from.number` |
| `depends_on` | `task` | `depends_on.number` |
| `email_template` | `sn_hr_core_email_content` | `email_template.?` |
| `employee_form` | `sn_hr_core_employee_form` | `employee_form.?` |
| `groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `hr_service` | `sn_hr_core_service` | `hr_service.?` |
| `hr_task_document` | `dms_document` | `hr_task_document.?` |
| `order_guide` | `sc_cat_item_guide` | `order_guide.name` |
| `parent_case_users` | `sn_hr_core_service_approval_option` | comma-separated sys_ids; split then join |
| `sc_cat_item` | `sc_cat_item` | `sc_cat_item.name` |
| `stage` | `sn_hr_le_activity_set` | `stage.?` |
| `survey` | `asmt_metric_type` | `survey.name` |
| `survey_instance` | `asmt_assessment_instance` | `survey_instance.number` |
| `template` | `sn_hr_core_template` | `template.?` |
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

## Incoming references (tables that point at `sn_hr_core_task` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_core_task` | `cloned_from` | `sn_hr_core_task` |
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

- `sn_hr_core_case` — via sn_hr_core_task.parent -> sn_hr_core_case. The case
- `task` — via extends task. State, assignment, due date

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Core plugin.
- State values (task.state on this table): 1 Draft, 10 Ready, 18 Work in Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Cancelled, 9 Skipped. 16 and 17 exist but are inactive.
- The case is task.parent. There is no separate case column.
- The checked instance has no HR tasks, even with demo data.
- HR data is confidential. According to the docs, even a system administrator without an HR role sees only part of it, so an export can lack rows or values. Check who may see a report before you build it.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/t_ViewAnHRTask.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/ViewHRTaskInformation.html
