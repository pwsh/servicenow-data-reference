---
table: wm_task
label: "Work Order Task"
extends: sm_task
ancestors: [sm_task, task]
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Field Service Management)
sources:
  - https://www.servicenow.com/docs/r/field-service-management/work-order-management/work-order-states.html
---

# Work Order Task [`wm_task`]

> **Plugin table:** created by the **[Field Service Management](../plugins/field-service-management.md)** plugin; not on a base instance.

**TL;DR:** A work order task: one visit or job that a technician does for a work order.

- Table name: `wm_task`  |  Label: Work Order Task  |  Release: Brazil
- Class chain: `wm_task` → `sm_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `wm_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `acceptance_due_date` | Acceptance due date | glide_date_time |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Time by which the technician must accept or reject the task. |
| `acceptance_duration` | Acceptance duration | glide_duration |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Time the technician has to accept or reject the task. |
| `actual_onsite_arrival` | Actual onsite arrival | glide_date_time |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | When the technician arrived on site. |
| `actual_onsite_arrival_buffer_duration` | Actual onsite arrival buffer duration | glide_duration |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Time on site before the work started. |
| `actual_work_duration` | Actual work duration | glide_duration |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Time actually worked. |
| `allow_assignment_override` | Allow assignment override | boolean |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | If true, the assignment may be overridden. |
| `allow_work_overtime` | Allow overtime | boolean |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | If true, the task may be scheduled as overtime. |
| `check_in_status` | Check-In status | integer (choice) |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Result of the location check at check-in. |
| `display_travel_start` | Display travel start (internal) | glide_date_time |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Internal value for showing the start of travel. |
| `display_work_end` | Display work end (internal) | glide_date_time |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Internal value for showing the end of work. |
| `estimated_onsite_arrival_buffer_duration` | Estimated onsite arrival buffer duration | glide_duration |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Planned time on site before the work starts. |
| `home_travel_duration` | Estimated travel home time | glide_duration |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Estimated time to travel home. |
| `ignore_travel` | Ignore travel | boolean |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | If true, travel is ignored. |
| `offline_device_timestamp` | Offline Device Timestamp | glide_date_time |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Time on the mobile device when working offline. |
| `onsite_arrival_geofence_radius` | Onsite arrival geofence radius | decimal |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Radius around the site that counts as arrived. |
| `onsite_arrivl_geofence_distance_unit` | Onsite arrival geofence distance unit | string (choice) |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Unit of the radius. The column name really is spelled this way. |
| `schedule_lock` | Schedule lock | boolean |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | If true, the schedule of the task is locked. |
| `scheduling_method` | Scheduling method | string (choice) |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | How the task was scheduled. |
| `scheduling_preference` | Scheduling preference | string (choice) |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | What scheduling should favour. |
| `work_order` | Work order | reference | `wm_order` | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | The work order this task belongs to. |
| `work_type` | Work type | reference | `wm_work_type` | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Type of work. |

## Inherited columns available on `wm_task`

These come from parent classes (or are platform system fields) and can be queried directly on `wm_task`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `acknowledged_on` | glide_date_time |  | `sm_task` |
| `actual_travel_duration` | glide_duration |  | `sm_task` |
| `actual_travel_start` | glide_date_time |  | `sm_task` |
| `appointment` | reference | `sn_apptmnt_booking_appointment_booking` | `sm_task` |
| `asset` | reference | `alm_asset` | `sm_task` |
| `assigned_vendor` | reference | `core_company` | `sm_task` |
| `cloned_from` | reference | `sm_task` | `sm_task` |
| `dispatch_group` | reference | `sys_user_group` | `sm_task` |
| `dispatched_on` | glide_date_time |  | `sm_task` |
| `estimated_end` | glide_date_time |  | `sm_task` |
| `estimated_travel_duration` | glide_duration |  | `sm_task` |
| `estimated_work_duration` | glide_duration |  | `sm_task` |
| `expected_travel_start` | glide_date_time |  | `sm_task` |
| `has_appointment` | boolean |  | `sm_task` |
| `has_follow_on` | boolean |  | `sm_task` |
| `initiated_from` | reference | `task` | `sm_task` |
| `is_fixed_window` | boolean |  | `sm_task` |
| `opened_for` | reference | `sys_user` | `sm_task` |
| `previous_agent` | reference | `sys_user` | `sm_task` |
| `routing_in_progress` | boolean |  | `sm_task` |
| `secure_notes` | glide_encrypted |  | `sm_task` |
| `substate` | integer |  | `sm_task` |
| `template` | reference | `cmdb_model` | `sm_task` |
| `under_warranty` | boolean |  | `sm_task` |
| `vendor_reference` | string |  | `sm_task` |
| `window_end` | glide_date_time |  | `sm_task` |
| `window_start` | glide_date_time |  | `sm_task` |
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

### Choice values for `wm_task.check_in_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Geofence validation successful |
| `1` | Geofence validation failed |
| `2` | Check-in skipped.Geofence validation failed |
| `3` | Check-in skipped.Geofence validation successful |
| `4` | Offline. Geofence validation failed |
| `5` | Offline. Check-in skipped,geofence validation failed |
| `6` | Platform. Geofence validation skipped' |

### Choice values for `wm_task.onsite_arrivl_geofence_distance_unit`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `miles` | Miles |
| `kilometers` | Kilometers |

### Choice values for `wm_task.scheduling_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `manual` | Manual |
| `dynamic_schedule` | Dynamic scheduling |
| `optimization` | Optimization |
| `intelligent_task_recommendation` | Intelligent task recommendation |
| `route_optimization` | Route optimization |

### Choice values for `wm_task.scheduling_preference`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `prioritize_rating` | Prioritize Rating |
| `prioritize_eta` | Prioritize ETA |
| `prioritize_nearest` | Prioritize Nearest |

## Outgoing references from `wm_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `work_order` | `wm_order` | `work_order.number` |
| `work_type` | `wm_work_type` | `work_type.?` |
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

## Incoming references (tables that point at `wm_task` or its parents)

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

## Related tables and join paths

- `wm_order` — via wm_task.work_order -> wm_order. The work order
- `sm_task` — via extends sm_task. Shared task columns such as dispatch group and travel times

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Field Service Management plugin.
- State values (task.state on this table): 1 Draft, 10 Pending Dispatch, 16 Assigned, 17 Accepted, 12 Scheduled, 18 Work In Progress, 20 Pushed to marketplace, 3 Closed Complete, 4 Closed Incomplete, 7 Cancelled.
- The technician is task.assigned_to and the dispatch group is sm_task.dispatch_group.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/field-service-management/work-order-management/work-order-states.html
