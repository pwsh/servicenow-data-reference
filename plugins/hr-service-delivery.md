---
plugin: hr-service-delivery
title: "HR Service Delivery"
plugin_id: "com.sn_hr_core"
kind: plugin
labels: ["Human Resources: Core", "Human Resources: Integrations", "Human Resources: Employee Relations", "Human Resources: Lifecycle Events", "HRSD Licensing", "HR Service Delivery for mobile", "Enterprise Service Management Integrations Framework", "Evidence Management", "E-Signature"]
export: instance-hr
release: brazil
doc_type: plugin
---

# HR Service Delivery

Handles questions and requests from employees to HR as cases, and keeps confidential employment data in HR profiles. Employee Relations adds complaints and investigations, and Lifecycle Events adds processes such as onboarding.

## What it adds

- HR cases (a child of task) with one child table per HR discipline, HR tasks, and HR services with a two-level categorisation.
- HR profiles with employment and personal data, jobs, positions, benefits, compensation and similar records.
- Employee relations cases with allegations, people involved, interviews and corrective actions.
- Lifecycle event cases with activity sets and activities.
- Columns on sys_user, cmn_department and cmn_location that hold the key and source of records imported from an outside HR system.

## Install and dependencies

- Name: HR Service Delivery (`com.sn_hr_core`)
- Kind: plugin, version 19.0.0
- Checked in export `instance-hr`. The installer recorded: HR Service Delivery (core, Employee Relations, Lifecycle Events), Performance Analytics Premium, CSDM Activation, AIOps Experience and Cloud Discovery Workspace.
- Installed with it: Employee Relations (com.sn_hr_employee_relations) 1.0.0; Lifecycle Events (com.sn_hr_lifecycle_events) 19.0.0
- Packages (`sys_package` names used in `plugin` tags): Human Resources: Core, Human Resources: Integrations, Human Resources: Employee Relations, Human Resources: Lifecycle Events, HRSD Licensing, HR Service Delivery for mobile, Enterprise Service Management Integrations Framework, Evidence Management, E-Signature
- Requires:
  - HR Security (com.snc.hr.scoped_security)
  - HR Integrations (com.sn_hr_integrations)
  - E-Signature (com.snc.esign)
  - Evidence Management (com.sn_evidence_management), for Employee Relations
  - Employee Center Pro (com.sn_ex_employee_center_pro), for Lifecycle Events

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- Installed with demo data: 406 HR cases (200 of them employee relations cases) and 563 HR profiles. There are no HR tasks and no lifecycle event cases.
- sn_hr_core_coe refused a row count, even to a user with the HR admin roles.

> **Inventory caveat for `instance-hr`:** Several plugins and store apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | One request or question to HR. | Employees in the portal, by email or chat, or HR agents. |
| [`sn_hr_core_profile`](../tables/sn_hr_core_profile.md) | Confidential employment data of one person. | An integration with the HR system, or HR staff. |
| [`sn_hr_core_service`](../tables/sn_hr_core_service.md) | One service HR offers. | HR administrators. |
| [`sn_hr_er_case`](../tables/sn_hr_er_case.md) | One complaint or investigation. | Employee relations staff. |
| [`sn_hr_le_case`](../tables/sn_hr_le_case.md) | One onboarding, move or similar process. | Started by a request, HR staff or an integration. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | HR Case | [`task`](../tables/task.md) | yes | A request or question from an employee to HR, such as a payroll question, a benefits change or a letter. |
| [`sn_hr_core_job`](../tables/sn_hr_core_job.md) | Job |  | yes | A job a person holds or held. |
| [`sn_hr_core_position`](../tables/sn_hr_core_position.md) | Position |  | yes | A position in the organisation, such as Payroll Specialist. |
| [`sn_hr_core_profile`](../tables/sn_hr_core_profile.md) | HR Profile |  | yes | Confidential employment record of a person: contract, position, personal contact data and end of employment. |
| [`sn_hr_core_service`](../tables/sn_hr_core_service.md) | HR Service | [`sys_metadata`](../tables/sys_metadata.md) | yes | A service HR offers, such as direct deposit setup or an employment letter. |
| [`sn_hr_core_task`](../tables/sn_hr_core_task.md) | HR Task | [`task`](../tables/task.md) | yes | A piece of work inside an HR case, done by HR or by the employee, for example signing a document or uploading a file. |
| [`sn_hr_core_topic_category`](../tables/sn_hr_core_topic_category.md) | Topic Category | [`sys_metadata`](../tables/sys_metadata.md) | yes | First level of the HR categorisation below a center of excellence (COE). |
| [`sn_hr_core_topic_detail`](../tables/sn_hr_core_topic_detail.md) | Topic Detail | [`sys_metadata`](../tables/sys_metadata.md) | yes | Second level of the HR categorisation. |
| [`sn_hr_er_allegation`](../tables/sn_hr_er_allegation.md) | Allegation |  | yes | One allegation in an employee relations case. |
| [`sn_hr_er_case`](../tables/sn_hr_er_case.md) | Employee Relations Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | yes | An employee relations case: a complaint, misconduct or performance issue that HR investigates. |
| [`sn_hr_er_corrective_action`](../tables/sn_hr_er_corrective_action.md) | Corrective Action |  | yes | A measure taken after an allegation, from a verbal warning to termination. |
| [`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md) | Involved Party |  | yes | A person in an employee relations case: complainant, subject of the allegation, witness or other. |
| [`sn_hr_le_case`](../tables/sn_hr_le_case.md) | HR Lifecycle Events Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | yes | A lifecycle event case: a larger process around an employee, such as onboarding, a move or leaving the company. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [hr-service-delivery-catalog.md](hr-service-delivery-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| E-Signature | 2 | 29 |  |
| Enterprise Service Management Integrations Framework | 15 | 184 |  |
| Evidence Management | 2 | 21 |  |
| HRSD Licensing | 1 | 10 |  |
| Human Resources: Core | 109 | 1236 | [`sn_hr_core_case`](../tables/sn_hr_core_case.md), [`sn_hr_core_job`](../tables/sn_hr_core_job.md), [`sn_hr_core_position`](../tables/sn_hr_core_position.md), [`sn_hr_core_profile`](../tables/sn_hr_core_profile.md), [`sn_hr_core_service`](../tables/sn_hr_core_service.md), [`sn_hr_core_task`](../tables/sn_hr_core_task.md), [`sn_hr_core_topic_category`](../tables/sn_hr_core_topic_category.md), [`sn_hr_core_topic_detail`](../tables/sn_hr_core_topic_detail.md) |
| Human Resources: Employee Relations | 11 | 108 | [`sn_hr_er_allegation`](../tables/sn_hr_er_allegation.md), [`sn_hr_er_case`](../tables/sn_hr_er_case.md), [`sn_hr_er_corrective_action`](../tables/sn_hr_er_corrective_action.md), [`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md) |
| Human Resources: Integrations | 27 | 325 |  |
| Human Resources: Lifecycle Events | 15 | 186 | [`sn_hr_le_case`](../tables/sn_hr_le_case.md) |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`cmn_department`](../tables/cmn_department.md) | `correlation_id` | Correlation ID | string |  | Key of the department in the outside HR system it was imported from. |
| [`cmn_department`](../tables/cmn_department.md) | `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | Integration source of the record. |
| [`cmn_department`](../tables/cmn_department.md) | `source` | Source | reference | `sn_hr_integrations_source` | HR integration that supplied the department. |
| [`cmn_location`](../tables/cmn_location.md) | `correlation_id` | Correlation ID | string |  | Key of the location in the outside HR system it was imported from. |
| [`cmn_location`](../tables/cmn_location.md) | `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | Integration source of the record. |
| [`cmn_location`](../tables/cmn_location.md) | `source` | Source | reference | `sn_hr_integrations_source` | HR integration that supplied the location. |
| [`sys_user`](../tables/sys_user.md) | `correlation_id` | Correlation ID | string |  | Key of the person in the outside HR system they were imported from. |
| [`sys_user`](../tables/sys_user.md) | `hr_integration_source` | HR Integration source | reference | `sn_hr_integrations_source` | HR integration that supplied the user. |
| [`sys_user`](../tables/sys_user.md) | `transaction_log` | Transaction log | string |  | Technical log text of the HR integration. Not useful for reporting. |
| [`task`](../tables/task.md) | `sn_esign_document` | E-signature document | reference | [`sys_attachment`](../tables/sys_attachment.md) | Attachment that has to be signed. |
| [`task`](../tables/task.md) | `sn_esign_esignature_configuration` | E-signature template | reference | `sn_esign_configuration` | E-signature template used for the task. |
| [`task`](../tables/task.md) | `sn_hr_le_activity` | Activity | reference | `sn_hr_le_activity_base` | Lifecycle event activity that created the task. |

## Choices added

### `sn_hr_core_case.approval`

| Value | Label |
|---|---|
| `approved` | Approved |
| `missing approvers` | Missing Approvers |
| `not requested` | Not Yet Requested |
| `rejected` | Rejected |
| `requested` | Requested |

### `sn_hr_core_case.contact_type`

| Value | Label |
|---|---|
| `chat` | Chat / Connect / Live Feed |
| `email` | Email |
| `in_person` | In Person |
| `other` | Other |
| `phone` | Phone |
| `self_service` | Self Service |
| `virtual_agent` | Virtual Agent |

### `sn_hr_core_case.pending_approval_action`

| Value | Label |
|---|---|
| `awaiting_reapproval` | Awaiting resubmission of approvals |
| `generating_approvals` | Generating approvals |

### `sn_hr_core_case.resolution_requires`

| Value | Label |
|---|---|
| `critical` | Urgent agent action |
| `inconclusive` | Non-Urgent agent action |
| `noncritical` | Self-Service content only |

### `sn_hr_core_case.short_description`

| Value | Label |
|---|---|
| `Benefits question` | Benefits question |
| `HR system access question` | HR system access question |
| `New employee hire` | New employee hire |
| `Payroll question` | Payroll question |

### `sn_hr_core_case.sla_suspended_reason`

| Value | Label |
|---|---|
| `company` | Company |
| `group` | Group |
| `other` | Other |
| `user` | User |

### `sn_hr_core_case.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `10` | Ready |
| `11` | Awaiting Approval |
| `18` | Work in Progress |
| `20` | Awaiting Acceptance |
| `24` | Suspended |
| `3` | Closed Complete |
| `4` | Closed Incomplete |
| `7` | Cancelled |

### `sn_hr_core_case.workflow_type`

| Value | Label |
|---|---|
| `flow` | Flow |
| `workflow` | Workflow |

### `sn_hr_core_task.date_offset_type`

| Value | Label |
|---|---|
| `after` | After |
| `before` | Before |
| `on` | On |

### `sn_hr_core_task.date_offset_units`

| Value | Label |
|---|---|
| `days` | Days |
| `hours` | Hours |
| `months` | Months |
| `weeks` | Weeks |

### `sn_hr_core_task.hr_task_type`

| Value | Label |
|---|---|
| `action_url` | Auto-close integration task |
| `checklist` | Checklist |
| `collect_Information` | Collect Employee Input |
| `credential` | Credential (inactive) |
| `e_sign` | E-signature |
| `e_signature` | E-signature (inactive) |
| `hr_service` | HR Service |
| `mark_when_complete` | Mark When Complete |
| `meeting` | Schedule a meeting |
| `sign_document` | Sign Document (inactive) |
| `take_survey` | Take Survey |
| `upload_documents` | Upload Documents |
| `url` | URL |
| `view_video` | View Video |

### `sn_hr_core_task.integrating_system`

| Value | Label |
|---|---|
| `cicplus` | CICPlus |

### `sn_hr_core_task.request_suspension_reason`

| Value | Label |
|---|---|
| `company` | Company |
| `group` | Group |
| `other` | Other |
| `user` | User |

### `sn_hr_core_task.schedule_method`

| Value | Label |
|---|---|
| `manual` | Manual entry |

### `sn_hr_core_task.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `10` | Ready |
| `16` | Assigned (inactive) |
| `17` | Accepted (inactive) |
| `18` | Work in Progress |
| `3` | Closed Complete |
| `4` | Closed Incomplete |
| `7` | Cancelled |
| `9` | Skipped |

### `sn_hr_core_task.task_support_team`

| Value | Label |
|---|---|
| `agent_workspace` | Agent Workspace |
| `users_and_groups` | Users and groups |

## Columns of the new tables

### [`sn_hr_core_case`](../tables/sn_hr_core_case.md) HR Case

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `actual_resolution_time` | Actual resolution time | decimal |  | Time from opening to closing the case, filled in for closed cases. Compare with ettr. |
| `approval_flow_params` | Approval flow params | json |  | Technical input for the approval flow. |
| `auto_initiate_doc_tasks` | Automatically initiate document tasks | boolean |  | True if document tasks start without an agent. |
| `bulk_case_request` | Bulk case request | reference | `sn_hr_core_bulk_case_request` | Bulk request that created this case together with others. |
| `case_reassignment_count` | Case reassignment count | integer |  | How often the case was reassigned. |
| `case_support_team` | Case support team | glide_list | [`sys_user`](../tables/sys_user.md) | Extra people who support the case. |
| `collaborators` | Collaborators | glide_list | [`sys_user`](../tables/sys_user.md) | People given access to the case besides the assignee. On most HR cases this overrides the COE security policy. |
| `department` | Department | reference | [`cmn_department`](../tables/cmn_department.md) | Department stored on the case. Whether it follows the subject person or opened_for was not checked. |
| `details` | Details | translated_html |  | Case details shown to the employee. |
| `display_order` | Display order | integer |  | Position in a list of cases and tasks. |
| `doc_tasks_initiated` | Document tasks initiated | boolean |  | True once the document tasks were started. |
| `document_template` | Document template | reference | `sn_doc_template` | Document template used for the case, such as a letter. |
| `document_template_category` | Document template category | reference | `sn_doc_template_category` | Category of the document template. |
| `employee_percent_complete` | Employee percent complete | percent_complete |  | Share of the employee's own to-dos that are done. |
| `ettr` | ETTR in days | decimal |  | Predicted time to resolve, in days. |
| `fulfillment_instructions` | Fulfillment instructions | translated_html |  | Instructions for the agent, usually taken from the HR service. |
| `generated_document` | Generated Document | reference | [`sys_attachment`](../tables/sys_attachment.md) | Document that was generated for the case. |
| `hr_profile` | HR profile | reference | [`sn_hr_core_profile`](../tables/sn_hr_core_profile.md) | HR profile linked to the case. See also subject_person_hr_profile. |
| `hr_service` | HR service | reference | [`sn_hr_core_service`](../tables/sn_hr_core_service.md) | What the employee asked for. It decides the case table, template and process. |
| `html_template_body_override` | HTML template body override | html_script |  | Edited document text that replaces the template text. |
| `initiated_from` | Initiated from | reference | [`task`](../tables/task.md) | Task that this case was started from. |
| `le_progress` | Lifecycle event progress | le_progress |  | Progress of the lifecycle event, for display. |
| `max_ettr` | Max ETTR in days | integer |  | Upper end of the predicted time to resolve, in days. |
| `min_ettr` | Min ETTR in days | integer |  | Lower end of the predicted time to resolve, in days. |
| `opened_for` | Opened for | reference | [`sys_user`](../tables/sys_user.md) | Employee the case is for. This is the person to report on. |
| `opened_for_todo_count` | Opened for todo count | integer |  | Number of to-dos of the opened_for person. |
| `overdue_todo_count` | Overdue todo count | integer |  | Number of overdue to-dos. |
| `payload` | Payload | string |  | Raw request data, for example from a form. Can hold personal data. |
| `pending_approval_action` | Pending approval action | workflow |  | Set while approvals are being created or requested again. |
| `predicted_hr_service` | Predicted HR service | reference | [`sn_hr_core_service`](../tables/sn_hr_core_service.md) | HR service suggested by machine learning. |
| `progress_details` | Progress details | string |  | Progress data for the employee view. |
| `resolution_requires` | Resolution requires | Choice |  | Triage result: urgent agent action, non-urgent agent action, or self-service content only. |
| `rich_description` | Description | html |  | Formatted description. Search it together with task.description. |
| `rtbi_report_template` | RTBI report template | reference | `sn_rtbi_report_template` | Report template attached to the case. |
| `running_activity_set` | Activity set in progress | reference | `sn_hr_le_activity_set` | Activity set (stage) in progress. |
| `running_set` | Activity sets in progress | glide_list | `sn_hr_le_activity_set` | All activity sets in progress. |
| `service_activities_triggered` | Service activities triggered | boolean |  | True once the activities of the HR service were started. |
| `skip_auto_assign` | Skip auto assign | boolean |  | True if the case must not be assigned automatically. |
| `skip_automatic_user_acceptance_state` | Skip automatic user acceptance state | boolean |  | True if the case must not move to Awaiting Acceptance by itself. |
| `sla` | SLA | percent_complete |  | Elapsed share of the SLA. Use task_sla for exact values. |
| `sla_breached` | SLA breached | boolean |  | True if an SLA was missed. Use task_sla for exact values. |
| `sla_suspended` | Suspended | boolean |  | True while the SLA clock is stopped. |
| `sla_suspended_for` | Suspended for | string |  | What the case is waiting for. |
| `sla_suspended_on` | Suspended on | glide_date_time |  | When the SLA clock was stopped. |
| `sla_suspended_reason` | Suspended reason | string |  | Who the case is waiting for: user, company, group or other. |
| `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | Outside system, when the case came through the integration framework. |
| `source` | Source | reference | `sn_hr_integrations_source` | HR integration the case came from. The contact channel is task.contact_type. |
| `stage` | Stage | reference | `sn_hr_le_activity_set` | Activity set the case belongs to inside a lifecycle event. |
| `subject_person` | Subject person | reference | [`sys_user`](../tables/sys_user.md) | Employee the case is about. Often the same as opened_for, but not for example when a manager opens a case about a team member. |
| `subject_person_hr_profile` | Subject person HR profile | reference | [`sn_hr_core_profile`](../tables/sn_hr_core_profile.md) | HR profile of the subject person. |
| `subject_person_job` | Subject person job | reference | [`sn_hr_core_job`](../tables/sn_hr_core_job.md) | Job of the subject person that the case is about. |
| `submitter_can_cancel` | Submitter can cancel | boolean |  | True if the person who submitted it may cancel it. |
| `task_percent_complete` | Task percent complete | percent_complete |  | Share of the case's tasks that are done. |
| `template` | Template | reference | `sn_hr_core_template` | Case template that filled the form. |
| `template_invoked` | Template invoked | boolean |  | True once the template was applied. |
| `test_run` | Test run | boolean |  | True for a test case. Leave these out of reports. |
| `topic_category` | Topic category | reference | [`sn_hr_core_topic_category`](../tables/sn_hr_core_topic_category.md) | First level of the categorisation below the COE. |
| `topic_detail` | Topic detail | reference | [`sn_hr_core_topic_detail`](../tables/sn_hr_core_topic_detail.md) | Second level of the categorisation. HR services sit below it. |
| `transferred_from` | Transferred from | reference | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | Case this one was transferred from. |
| `transferred_to` | Transferred to | reference | [`task`](../tables/task.md) | Case or other task this one was transferred to. Leave such cases out to avoid counting twice. |
| `workflow` | Workflow | reference | `wf_workflow` | Workflow that handles the case. |
| `workflow_invoked` | Workflow invoked | boolean |  | True once the workflow was started. |
| `workflow_type` | Workflow type | string |  | Whether workflow or flow handles the case. |

### [`sn_hr_core_job`](../tables/sn_hr_core_job.md) Job

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `business_title` | Business title | string |  | Job title used in the company. |
| `correlation_id` | Correlation ID | string |  | Key of the job in the outside HR system. |
| `department` | Department | reference | [`cmn_department`](../tables/cmn_department.md) | Department of the job. |
| `employment_type` | Employment type | string |  | Full time, part time, contractor, contingent or temporary. |
| `hr_profile` | HR profile | reference | [`sn_hr_core_profile`](../tables/sn_hr_core_profile.md) | HR profile of the person. |
| `job_active` | Job active | boolean |  | True while the person holds the job. |
| `job_code` | Job code | string |  | Code of the job. |
| `job_end_date` | Job end date | glide_date |  | Last day in the job. |
| `job_start_date` | Job start date | glide_date |  | First day in the job. |
| `location` | Location | reference | [`cmn_location`](../tables/cmn_location.md) | Work location. |
| `location_type` | Location type | string |  | Office based, remote or hot desk. |
| `manager` | Manager | reference | [`sys_user`](../tables/sys_user.md) | Manager for this job. Can differ from sys_user.manager when a person has several jobs. |
| `notice_period` | Notice period | string |  | Notice period for leaving. |
| `offboard_type` | Offboard type | string |  | Why the job ended. |
| `position` | Position | reference | [`sn_hr_core_position`](../tables/sn_hr_core_position.md) | Position that goes with the job. |
| `position_code` | Position code | string |  | Code of the position. |
| `primary` | Primary | boolean |  | True for the person's main job. |
| `probation_end_date` | Probation end date | glide_date |  | End of the probation period. |
| `probation_period` | Probation period | string |  | Length of the probation period. |
| `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | Outside system, when the job came through the integration framework. |
| `source` | Source | reference | `sn_hr_integrations_source` | HR integration that supplied the job. |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | The person's user record. |
| `work_email` | Work email | email |  | Work email address for this job. |
| `work_mobile` | Work mobile phone | phone_number_e164 |  | Work mobile number for this job. |
| `work_phone` | Work phone | phone_number_e164 |  | Work phone number for this job. |

### [`sn_hr_core_position`](../tables/sn_hr_core_position.md) Position

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True if the position is in use. |
| `department` | Department | reference | [`cmn_department`](../tables/cmn_department.md) | Department the position belongs to. |
| `position` | Position | translated_text |  | Name of the position. |
| `sn_hr_integr_fw_correlation_id` | Correlation ID | string |  | Key of the position in the outside HR system. |

### [`sn_hr_core_profile`](../tables/sn_hr_core_profile.md) HR Profile

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `address` | Home address | multi_two_lines |  | Home address. Personal data. |
| `city` | Home city | string |  | Home city. Personal data. |
| `contingent` | Contingent | boolean |  | True for a contingent worker. |
| `correlation_id` | Correlation ID | string |  | Key of the person in the outside HR system. |
| `country` | Home country | reference | `core_country` | Home country, not the work location. |
| `country_of_birth` | Country of birth | reference | `core_country` | Country of birth. Sensitive. |
| `date_of_birth` | Date of birth | glide_date |  | Date of birth. Sensitive. |
| `eligible_for_rehire` | Eligible for rehire | string |  | Whether the person may be hired again. |
| `employee_number` | Employee number | string |  | Employee number from HR. sys_user.employee_number exists as well. |
| `employment_end_date` | Employment end date | glide_date |  | Last day of employment. Empty for current employees. |
| `employment_start_date` | Employment start date | glide_date |  | First day of employment. |
| `employment_type` | Employment type | string |  | Full time, part time, contractor, contingent or temporary. |
| `ethnicity` | Ethnicity | string |  | Ethnicity. Sensitive. |
| `external` | External | boolean |  | False for a user of this instance, true for a user of another connected instance. |
| `home_phone` | Home phone | phone_number_e164 |  | Private phone number. |
| `im_name` | IM name | string |  | Name in the chat service. |
| `im_service` | IM service | string |  | Chat service the name belongs to. |
| `integration_user_id` | Integration user ID | string |  | User ID in the integrated HR system. |
| `leave_status` | Leave status | string |  | Whether the person is on leave. Can be sensitive. |
| `legal_first_name` | Legal first name | string |  | First name in official documents, which can differ from the name used at work. |
| `legal_hold` | Legal hold | boolean |  | True if records of this person must be kept for legal reasons. |
| `location` | Office location | reference | [`cmn_location`](../tables/cmn_location.md) | Office the person belongs to. |
| `location_type` | Location type | string |  | Office based, remote or hot desk. |
| `marital_status` | Marital status | string |  | Marital status. Sensitive. |
| `mobile_phone` | Personal mobile phone | phone_number_e164 |  | Private mobile number. |
| `national_tax_id_country` | National tax ID country | string |  | Country that issued the tax ID. |
| `national_tax_id_encrypted` | National tax ID (encrypted) | password2 |  | Encrypted tax ID. Never export it. |
| `national_tax_id_type` | National tax ID type | string |  | Kind of tax ID: ITIN, SSN or TIN. |
| `nationality` | Nationality | string |  | Nationality. Sensitive. |
| `notice_period` | Notice period | string |  | Notice period for leaving. |
| `number` | Number | string |  | Number of the profile. |
| `offboard_type` | Offboard type | string |  | Why employment ended, such as retirement or voluntary termination. |
| `office_number` | Office number | string |  | Office or room number. |
| `pay_through_date` | Pay through date | glide_date |  | Last day the person is paid for. |
| `personal_email` | Personal email | email |  | Private email address. |
| `place_of_birth` | Place of birth | string |  | Place of birth. Sensitive. |
| `position` | Position | reference | [`sn_hr_core_position`](../tables/sn_hr_core_position.md) | Position the person holds. |
| `position_code` | Position code | string |  | Code of the position. |
| `position_type` | Position type | string |  | Regular, temporary, contractor, trainee and so on. |
| `primary_job` | Primary job | reference | [`sn_hr_core_job`](../tables/sn_hr_core_job.md) | Main job, when a person has several. |
| `probation_end_date` | Probation end date | glide_date |  | End of the probation period. |
| `probation_period` | Probation period | string |  | Length of the probation period. |
| `regrettable` | Regrettable | string |  | Whether losing this person is seen as a loss. |
| `resignation_date` | Resignation date | glide_date |  | Date the person resigned. |
| `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | Outside system, when the profile came through the integration framework. |
| `source` | Source | reference | `sn_hr_integrations_source` | HR integration that supplied the profile. |
| `state` | Home state / province | string |  | Home state or province. Not a record status. |
| `termination_primary_reason` | Termination primary reason | string |  | Main reason employment ended. |
| `termination_secondary_reason` | Termination secondary reason | string |  | Second reason employment ended. |
| `time_type` | Time type | string |  | Full time or part time. |
| `transaction_log` | Transaction log | string |  | Technical log text of the HR integration. |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | The person's user record. Join on this column. |
| `work_mobile` | Work mobile phone | phone_number_e164 |  | Work mobile number. |
| `work_phone` | Work phone | phone_number_e164 |  | Work phone number. |
| `zip` | Home zip / postal code | string |  | Home postal code. |

### [`sn_hr_core_service`](../tables/sn_hr_core_service.md) HR Service

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True if the service can be used for new cases. |
| `approval_options` | Approvers | glide_list | `sn_hr_core_service_approval_option` | User fields on the case whose people have to approve. |
| `auto_close_case` | Automatically close case | boolean |  | True if the case closes by itself. |
| `auto_close_offset` | Close offset | integer |  | Delay before the case closes by itself. The unit was not checked. |
| `badge` | Badge | reference | `sn_hr_core_badge` | Label shown with the service. |
| `case_creation_service_config` | Case creation service config | reference | `sn_hr_core_config_case_creation_service` | Settings of the form for creating a case. |
| `case_options` | Case options | glide_list | `sn_hr_core_service_option` | Options switched on for cases of this service. |
| `close_when` | Close when | string |  | Whether all to-dos or only the mandatory ones must be done before the case closes. |
| `description` | Description | string |  | What the service is for. |
| `flow` | Flow | reference | `sys_hub_flow` | Flow that handles the case, when fulfillment_type is flow. |
| `fulfillment_instructions` | Fulfillment instructions | translated_html |  | Instructions copied to the case for the agent. |
| `fulfillment_type` | Fulfillment type | string |  | How cases are handled: by hand, flow, workflow, service activities, lifecycle event or advanced. |
| `header_config_opened_for` | Opened for / Approver view | reference | `sn_hr_core_config_case` | Case view for the opened_for person and approvers. |
| `header_config_subject_person` | Subject person / Task assignee view | reference | `sn_hr_core_config_case` | Case view for the subject person and task assignees. |
| `hr_criteria` | HR criteria | glide_list | `sn_hr_core_criteria` | Who can use the service. |
| `le_type` | Lifecycle event type | reference | `sn_hr_le_type` | Lifecycle event started by this service. |
| `name` | HR service name | translated_text |  | Name of the service. Use it as the label of a case type. |
| `producer` | Record producer | reference | [`sc_cat_item_producer`](../tables/sc_cat_item_producer.md) | Catalog form employees use to request the service. |
| `service_table` | Service table | table_name |  | Case table (COE) in which the case is created. |
| `service_table_fields` | Service table fields | field_list |  | Columns of the case table shown for this service. |
| `subject_person_access` | Show case to subject person | boolean |  | True if the subject person can see the case. |
| `subject_person_related_lists` | Subject person related lists | glide_list | `sys_relationship` | Lists the subject person can see. |
| `template` | Template | reference | `sn_hr_core_template` | Case template applied to new cases. |
| `topic_detail` | Topic detail | reference | [`sn_hr_core_topic_detail`](../tables/sn_hr_core_topic_detail.md) | Topic detail the service belongs to. |
| `value` | Value | string |  | Internal name of the service. It does not change with the language. |
| `workflow_detail` | Workflow | string |  | Workflow that handles the case, when fulfillment_type is workflow. |

### [`sn_hr_core_task`](../tables/sn_hr_core_task.md) HR Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `acknowledgment_text` | Acknowledgment text | translated_text |  | Text the employee has to confirm. |
| `attendees` | Attendees | glide_list | [`sys_user`](../tables/sys_user.md) | People invited to the meeting. |
| `awa_queue` | AWA Queue | reference | `awa_queue` | Work queue that offers the task to agents. |
| `cloned_from` | Cloned from | reference | [`sn_hr_core_task`](../tables/sn_hr_core_task.md) | Task this one was copied from. |
| `date_offset_quantity` | Date offset quantity | integer |  | Number of units used to calculate the due date. |
| `date_offset_type` | Date offset type | string |  | Whether the due date is before, on or after the reference date. |
| `date_offset_units` | Date offset units | string |  | Unit of the offset: hours, days, weeks or months. |
| `days_due_before_start` | Days due before start | integer |  | Days before the start date on which the task is due. |
| `depends_on` | Depends on | reference | [`task`](../tables/task.md) | Task that has to be finished first. |
| `display_order` | Display order | integer |  | Position in the list of tasks. |
| `email_template` | Reminder template | reference | `sn_hr_core_email_content` | Text of the reminder email. |
| `employee_form` | Employee form | reference | `sn_hr_core_employee_form` | Form the employee fills in. |
| `end_date` | End date | glide_date_time |  | End of the scheduled meeting or activity. |
| `external_attendees` | External attendees | boolean |  | True if people outside the company are invited. |
| `external_attendees_list` | External invite email | string |  | Email addresses of outside attendees. |
| `generated_id` | Generated id | document_id |  | Record the task created. Read it with generated_table. |
| `generated_table` | Generated table | table_name |  | Table of the record the task created. |
| `groups` | Groups | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups that support the task. |
| `hr_service` | HR Service | reference | [`sn_hr_core_service`](../tables/sn_hr_core_service.md) | HR service that fulfils the task. The service of the case is on the parent case. |
| `hr_task_document` | Acknowledgement document | reference | `dms_document` | Managed document the employee has to confirm. |
| `hr_task_type` | HR task type | string |  | How the task is completed, for example checklist, e-signature, upload or catalog request. |
| `integrating_system` | Integrating system | string |  | Outside system used for the task. |
| `interval` | Interval (days) | integer |  | Days between two reminders. |
| `meeting_details` | Meeting details | html |  | Text of the meeting invitation. |
| `meeting_subject` | Meeting subject | string |  | Subject of the meeting invitation. |
| `optional` | Optional | boolean |  | True if the task does not have to be done. |
| `order_guide` | Order Guide | reference | [`sc_cat_item_guide`](../tables/sc_cat_item_guide.md) | Order guide that fulfils the task. |
| `parent_case_users` | Parent case users | glide_list | `sn_hr_core_service_approval_option` | User fields of the parent case from which people are taken. |
| `request_suspension_reason` | Request suspension reason | string |  | Who the task is waiting for: user, company, group or other. |
| `rich_description` | Description | html |  | Formatted description. |
| `sc_cat_item` | Catalog Item | reference | [`sc_cat_item`](../tables/sc_cat_item.md) | Catalog item that fulfils the task. |
| `schedule_method` | Scheduling method | string |  | How the meeting is scheduled. |
| `set_reminder` | Set reminder | boolean |  | True if reminders are sent. |
| `stage` | Stage | reference | `sn_hr_le_activity_set` | Activity set of the lifecycle event the task belongs to. |
| `start_date` | Start date | glide_date_time |  | Start of the scheduled meeting or activity. |
| `survey` | Survey | reference | [`asmt_metric_type`](../tables/asmt_metric_type.md) | Survey the employee takes. |
| `survey_instance` | Survey instance | reference | [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | The employee's copy of the survey, with the answers. |
| `suspend_request` | Suspend request | boolean |  | True if the case should wait for this task. |
| `task_support_team` | Task support team | string |  | Whether the support team is taken from the workspace or from users and groups. |
| `template` | Template | reference | `sn_hr_core_template` | Task template that filled the form. |
| `template_invoked` | Template invoked | boolean |  | True once the template was applied. |
| `url` | External URL | url |  | Outside page the employee has to open. |
| `use_assignment_date` | Use assignment date | boolean |  | True if dates are calculated from the assignment date. |
| `when_to_send` | When to send (days) | integer |  | Days before the due date on which the first reminder goes out. |

### [`sn_hr_core_topic_category`](../tables/sn_hr_core_topic_category.md) Topic Category

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True if it can be used. |
| `coe` | COE | table_name |  | Case table of the center of excellence the category belongs to, for example sn_hr_core_case_payroll. |
| `name` | Name | translated_text |  | Name of the topic category. |

### [`sn_hr_core_topic_detail`](../tables/sn_hr_core_topic_detail.md) Topic Detail

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True if it can be used. |
| `name` | Name | translated_text |  | Name of the topic detail. |
| `topic_category` | Topic category | reference | [`sn_hr_core_topic_category`](../tables/sn_hr_core_topic_category.md) | Topic category above it. |

### [`sn_hr_er_allegation`](../tables/sn_hr_er_allegation.md) Allegation

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `allegation_subtype` | Allegation subtype | reference | `sn_hr_er_allegation_subtype` | More exact kind of allegation. |
| `allegation_type` | Allegation type | reference | `sn_hr_er_allegation_type` | General kind of allegation, such as fraud or theft. |
| `description` | Description | html |  | What is alleged. Confidential. |
| `hr_case` | HR case | reference | [`sn_hr_er_case`](../tables/sn_hr_er_case.md) | Employee relations case it belongs to. |
| `subjects_of_allegation` | Subjects of allegation | string |  | The people accused, as text. Use sn_hr_er_involved_party for a join. |

### [`sn_hr_er_case`](../tables/sn_hr_er_case.md) Employee Relations Case

Extends [`sn_hr_core_case`](../tables/sn_hr_core_case.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `external_opened_for` | External opened for | boolean |  | True if the case is for someone outside the system (inferred from the label). |
| `incident_date` | Incident date | glide_date |  | Date on which the reported event happened. |
| `locked` | Restrict access | boolean |  | True if access is limited by a case restriction. |
| `pip_end_date` | PIP end date | glide_date |  | End of the performance improvement plan. |
| `pip_extended` | PIP extended | string |  | Whether the plan was extended. |
| `pip_extension_date` | PIP extension date | glide_date |  | New end date after an extension. |
| `pip_improvement_areas` | PIP improvement areas | string |  | What the employee should improve. |
| `pip_rationale` | PIP rationale | string |  | Why the plan was started. |
| `pip_start_date` | PIP start date | glide_date |  | Start of the performance improvement plan. |
| `pip_successful` | PIP successful | string |  | Whether the plan was completed successfully. |
| `preferred_contact_method` | Preferred contact method | string |  | How the person wants to be contacted. |
| `reported_date` | Reported date | glide_date_time |  | When the event was reported. |
| `summary_report_id` | Summary report ID | reference | [`sys_attachment`](../tables/sys_attachment.md) | Summary report of the case, as an attachment. |

### [`sn_hr_er_corrective_action`](../tables/sn_hr_er_corrective_action.md) Corrective Action

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `allegation` | Allegation | reference | [`sn_hr_er_allegation`](../tables/sn_hr_er_allegation.md) | Allegation the action answers. |
| `also_present` | Also present | glide_list | [`sys_user`](../tables/sys_user.md) | Other people at the discussion. |
| `corrective_action_type` | Corrective action type | string |  | Verbal warning, written warning, suspension or termination. |
| `description` | Description | html |  | Details of the action. Confidential. |
| `discussion_date` | Discussion date | glide_date |  | Date of the discussion with the employee. |
| `discussion_held_by` | Discussion held by | reference | [`sys_user`](../tables/sys_user.md) | Person who held the discussion. |
| `due_date` | Due date | glide_date_time |  | When the action has to be done. |
| `hr_case` | HR case | reference | [`sn_hr_er_case`](../tables/sn_hr_er_case.md) | Employee relations case. |
| `involved_party` | Involved party | reference | [`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md) | Person the action applies to. |
| `number` | Number | string |  | Number of the action. |
| `status` | Status | string |  | Draft, ready, in progress or completed. |

### [`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md) Involved Party

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `correlation_id` | Correlation ID | string |  | Key of the party in an outside system. |
| `display_name` | Display name | string |  | Name shown for the party. |
| `hr_case` | HR case | reference | [`sn_hr_er_case`](../tables/sn_hr_er_case.md) | Employee relations case. |
| `name` | Name | string |  | Name, typed in for people without a user record. |
| `not_in_system` | Not in system | boolean |  | True if the person has no user record. |
| `type` | Type | string |  | Role in the case: complainant, subject of the allegation (stored as respondent), witness or other. |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | User record of the party. Empty if not_in_system is true. |

### [`sn_hr_le_case`](../tables/sn_hr_le_case.md) HR Lifecycle Events Case

Extends [`sn_hr_core_case`](../tables/sn_hr_core_case.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `needs_corporate_credit_card` | Needs corporate credit card | boolean |  | True if the employee needs a company credit card. |
| `needs_relocation_assistance` | Needs relocation assistance | boolean |  | True if the employee needs help with moving. |
| `needs_transfer_work_visa` | Needs to transfer work visa | boolean |  | True if an existing work visa has to be transferred. |
| `needs_work_visa` | Needs work visa | boolean |  | True if the employee needs a work visa. |

## Notes for models

- People, managers, departments and cost centers still come from sys_user, cmn_department and cmn_cost_center. HR adds the confidential part.
- HR rows can be hidden from an export by access rules. Compare row counts with HR before you trust a total.
- The docs recommend removing the HR administrator role from system administrators after setup, so that they cannot read HR data.

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-centers-of-excellence-coes.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/c_HRProfileRecords.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/c_HRProfileSecurity.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/c_ManageRoles.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/components-installed-with-case-and-knowledge-management.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hrsd-csdm.html
- https://www.servicenow.com/docs/r/employee-service-management/lifecycle-events/components-installed-with-enterprise-onboarding-and-transitions.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
