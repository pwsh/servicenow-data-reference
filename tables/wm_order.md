---
table: wm_order
label: "Work Order"
extends: sm_order
ancestors: [sm_order, task]
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Field Service Management)
sources:
  - https://www.servicenow.com/docs/r/field-service-management/work-order-management/work-order-states.html
---

# Work Order [`wm_order`]

> **Plugin table:** created by the **[Field Service Management](../plugins/field-service-management.md)** plugin; not on a base instance.

**TL;DR:** A work order: field work requested at a location, such as a repair or installation. It is split into work order tasks that technicians carry out.

- Table name: `wm_order`  |  Label: Work Order  |  Release: Brazil
- Class chain: `wm_order` → `sm_order` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `wm_order`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `latest_completion_date` | Latest completion date | glide_date_time |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Latest time, including grace time, for completing the order in time. |
| `offline_device_timestamp` | Offline Device Timestamp | glide_date_time |  | instance, plugin: [Field Service Management](../plugins/field-service-management.md) | Time on the mobile device when working offline. |

## Inherited columns available on `wm_order`

These come from parent classes (or are platform system fields) and can be queried directly on `wm_order`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `asset` | reference | `alm_asset` | `sm_order` |
| `assigned_vendor` | reference | `core_company` | `sm_order` |
| `billable` | boolean |  | `sm_order` |
| `caller` | reference | `sys_user` | `sm_order` |
| `category` | string |  | `sm_order` |
| `estimated_end` | glide_date_time |  | `sm_order` |
| `expected_end` | glide_date_time |  | `sm_order` |
| `has_appointment` | boolean |  | `sm_order` |
| `initiated_from` | reference | `task` | `sm_order` |
| `is_catalog` | boolean |  | `sm_order` |
| `opened_for` | reference | `sys_user` | `sm_order` |
| `previous_agent` | reference | `sys_user` | `sm_order` |
| `qualification_group` | reference | `sys_user_group` | `sm_order` |
| `request_category` | reference | `sm_category` | `sm_order` |
| `request_type` | string |  | `sm_order` |
| `requested_due_by` | glide_date_time |  | `sm_order` |
| `secure_notes` | glide_encrypted |  | `sm_order` |
| `sla_suspended` | boolean |  | `sm_order` |
| `sla_suspended_for` | string |  | `sm_order` |
| `sla_suspended_on` | glide_date_time |  | `sm_order` |
| `sla_suspended_reason` | string |  | `sm_order` |
| `spam` | boolean |  | `sm_order` |
| `subcategory` | string |  | `sm_order` |
| `substate` | integer |  | `sm_order` |
| `task_created` | boolean |  | `sm_order` |
| `template` | reference | `cmdb_model` | `sm_order` |
| `template_workflow_invoked` | boolean |  | `sm_order` |
| `vendor_reference` | string |  | `sm_order` |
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

## Outgoing references from `wm_order` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `asset` | `alm_asset` | `asset.display_name` |
| `assigned_vendor` | `core_company` | `assigned_vendor.name` |
| `caller` | `sys_user` | `caller.name` |
| `initiated_from` | `task` | `initiated_from.number` |
| `opened_for` | `sys_user` | `opened_for.name` |
| `previous_agent` | `sys_user` | `previous_agent.name` |
| `qualification_group` | `sys_user_group` | `qualification_group.name` |
| `request_category` | `sm_category` | `request_category.?` |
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

## Incoming references (tables that point at `wm_order` or its parents)

| From table | Column | Points at |
|---|---|---|
| `wm_task` | `work_order` | `wm_order` |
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

- `wm_task` — via wm_task.work_order -> wm_order. Tasks of the order
- `sm_order` — via extends sm_order. Shared order columns

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Field Service Management plugin.
- State values (task.state on this table): 1 Draft, 15 Awaiting Qualification, 10 Qualified, 11 Awaiting Approval, 13 Approved, 12 Scheduled, 16 Assigned, 18 Work In Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Cancelled.
- Most columns come from sm_order and task. 10 means Qualified here but Ready on sm_order, so read labels per table.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/field-service-management/work-order-management/work-order-states.html
