---
table: sm_task
label: "Service Order Task"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Service Management Core)
sources:
  - https://www.servicenow.com/docs/r/service-management-for-the-enterprise/c_ServiceManagement.html
  - https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestTaskStates.html
  - https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_TaskWindows.html
---

# Service Order Task [`sm_task`]

> **Plugin table:** created by the **[Service Management Core](../plugins/security-incident-response-dependencies.md)** plugin; not on a base instance.

**TL;DR:** A service order task: one unit of work by one person, with dispatch, time-window and travel columns. Base class from Service Management Core; Security Incident Response tasks (sn_si_task) extend it.

- Table name: `sm_task`  |  Label: Service Order Task  |  Release: Brazil
- Class chain: `sm_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_si_task`, `wm_task`

## Columns defined on `sm_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `acknowledged_on` | Acknowledged on | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Time the assigned agent accepted the task. |
| `actual_travel_duration` | Actual travel duration | glide_duration |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | How long the agent actually travelled to the job. |
| `actual_travel_start` | Actual travel start | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Time the agent started travelling. |
| `appointment` | Appointment | reference | `sn_apptmnt_booking_appointment_booking` | instance, plugin: [Appointment Booking](../plugins/security-incident-response-dependencies.md) | The Appointment Booking record (sn_apptmnt_booking_appointment_booking) for this task. Added by Appointment Booking. |
| `asset` | Asset | reference | `alm_asset` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Asset (alm_asset) the work is about, for example the machine to be repaired. |
| `assigned_vendor` | Assigned vendor | reference | `core_company` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Outside vendor (core_company) that has been given the work. |
| `cloned_from` | Cloned from | reference | `sm_task` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The task this one was cloned from. |
| `dispatch_group` | Dispatch group | reference | `sys_user_group` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Dispatch group that schedules this task and picks the agent. |
| `dispatched_on` | Dispatched on | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Time the task was dispatched to an agent. |
| `estimated_end` | Estimated end | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Estimated end time, calculated from the start and the estimated duration. |
| `estimated_travel_duration` | Estimated travel duration | glide_duration |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Estimated travel time to the job. |
| `estimated_work_duration` | Estimated work duration | glide_duration |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Estimated time to do the work on site. |
| `expected_travel_start` | Scheduled travel start | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Scheduled time the agent should leave for the job. |
| `has_appointment` | Has appointment | boolean |  | instance, plugin: [Appointment Booking](../plugins/security-incident-response-dependencies.md) | True when an appointment has been booked for this record. Added by Appointment Booking. |
| `has_follow_on` | Has follow on | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | True when more work is needed after this task, so a follow-on task is expected (inferred). |
| `initiated_from` | Initiated from | reference | `task` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The task record (for example an incident or request) that led to this record being created. |
| `is_fixed_window` | Is fixed window | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | True when the time window cannot be moved. Auto-dispatch and routing then either keep it or leave the task unscheduled. |
| `opened_for` | Opened for | reference | `sys_user` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The person the work is being done for. A sys_user reference. |
| `previous_agent` | Previous agent | reference | `sys_user` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The agent who held the work before it was reassigned. Kept by the system on reassignment (inferred). |
| `routing_in_progress` | Routing in progress | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | True while the route optimiser is working on this task (inferred). Do not edit. |
| `secure_notes` | Secure notes | glide_encrypted |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Encrypted notes, readable only by users with access to the encryption context. Use for sensitive details such as access codes. |
| `substate` | Substate | integer (choice) |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Finer-grained status shown beside State, as an integer. Meaning is configured per application (inferred). |
| `template` | Template | reference | `cmdb_model` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The service model (cmdb_model) this record was created from. |
| `under_warranty` | Under warranty | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | True when the asset or work is covered by warranty. |
| `vendor_reference` | Vendor reference | string |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The vendor's own reference number for the work. |
| `window_end` | Window end | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | End of the time window in which the task is to be done. |
| `window_start` | Window start | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Start of the time window in which the task is to be done. |

## Inherited columns available on `sm_task`

These come from parent classes (or are platform system fields) and can be queried directly on `sm_task`.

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

## Outgoing references from `sm_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `appointment` | `sn_apptmnt_booking_appointment_booking` | `appointment.?` |
| `asset` | `alm_asset` | `asset.display_name` |
| `assigned_vendor` | `core_company` | `assigned_vendor.name` |
| `cloned_from` | `sm_task` | `cloned_from.number` |
| `dispatch_group` | `sys_user_group` | `dispatch_group.name` |
| `initiated_from` | `task` | `initiated_from.number` |
| `opened_for` | `sys_user` | `opened_for.name` |
| `previous_agent` | `sys_user` | `previous_agent.name` |
| `template` | `cmdb_model` | `template.display_name` |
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

## Incoming references (tables that point at `sm_task` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sm_task` | `cloned_from` | `sm_task` |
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

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Service Management Core plugin.
- Subclasses in this reference: sn_si_task (Security Incident Response Task). Field service and facilities tasks extend it on instances with those apps.
- sm_task has no own column pointing at its order: the order (or security incident) is the inherited task.parent.
- State choices on sm_task (1 Draft, 10 Pending Assignment, 16 Assigned, 17 Accepted, 18 Work In Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Cancelled) differ from sn_si_task's own list (no 17 Accepted; 10 is Ready).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/c_ServiceManagement.html
- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestTaskStates.html
- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_TaskWindows.html
