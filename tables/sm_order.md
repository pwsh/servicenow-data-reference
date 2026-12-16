---
table: sm_order
label: "Service Order"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Service Management Core)
sources:
  - https://www.servicenow.com/docs/r/service-management-for-the-enterprise/c_ServiceManagement.html
  - https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestStates.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
---

# Service Order [`sm_order`]

> **Plugin table:** created by the **[Service Management Core](../plugins/security-incident-response-dependencies.md)** plugin; not on a base instance.

**TL;DR:** A service order: requested work that is qualified, approved, assigned and done through one or more service order tasks. Base class from Service Management Core for the Service Management apps and for Security Incident Response, whose sn_si_incident extends it.

- Table name: `sm_order`  |  Label: Service Order  |  Release: Brazil
- Class chain: `sm_order` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_si_incident`, `wm_order`

## Columns defined on `sm_order`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `asset` | Asset | reference | `alm_asset` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Asset (alm_asset) the work is about, for example the machine to be repaired. |
| `assigned_vendor` | Assigned vendor | reference | `core_company` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Outside vendor (core_company) that has been given the work. |
| `billable` | Billable | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Whether the work is billable. |
| `caller` | Caller | reference | `sys_user` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The person who asked for the work. A sys_user reference. |
| `category` | Category | string (choice) |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Free-text category (up to 100 characters); request_category is the structured value. |
| `estimated_end` | Estimated end | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Estimated end time, calculated from the start and the estimated duration. |
| `expected_end` | Expected end | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Time by which the order is expected to be finished, as entered or promised. |
| `has_appointment` | Has appointment | boolean |  | instance, plugin: [Appointment Booking](../plugins/security-incident-response-dependencies.md) | True when an appointment has been booked for this record. Added by Appointment Booking. |
| `initiated_from` | Initiated from | reference | `task` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The task record (for example an incident or request) that led to this record being created. |
| `is_catalog` | Is catalog | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | True when the order came from a service catalog request (inferred). |
| `opened_for` | Opened for | reference | `sys_user` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The person the work is being done for. A sys_user reference. |
| `previous_agent` | Previous agent | reference | `sys_user` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The agent who held the work before it was reassigned. Kept by the system on reassignment (inferred). |
| `qualification_group` | Qualification group | reference | `sys_user_group` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Group that qualifies the order, adding the technical detail before dispatch. |
| `request_category` | Category | reference (choice) | `sm_category` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Structured category (sm_category) of the order. |
| `request_type` | Request type | string (choice) |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Corrective (fix something broken) or preventative (planned upkeep). |
| `requested_due_by` | Requested due by | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Date the requester wants the work finished by. |
| `secure_notes` | Secure notes | glide_encrypted |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Encrypted notes, readable only by users with access to the encryption context. Use for sensitive details such as access codes. |
| `sla_suspended` | Suspended | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | True while the order's SLA clock is paused. |
| `sla_suspended_for` | Suspended for | string |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Name of the party the SLA was paused for (inferred from the label). |
| `sla_suspended_on` | Suspended on | glide_date_time |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Time the SLA clock was paused. |
| `sla_suspended_reason` | Suspended reason | string (choice) |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Why the SLA clock is paused: company, group, user or other. |
| `spam` | Spam | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Marks an order created by mistake or abuse, such as a bad inbound email (inferred). |
| `subcategory` | Subcategory | string (choice) |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Free-text subcategory (up to 100 characters). |
| `substate` | Substate | integer (choice) |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Finer-grained status shown beside State, as an integer. Meaning is configured per application (inferred). |
| `task_created` | Task created | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | True once the order's tasks have been generated, so they are not created twice (inferred). |
| `template` | Template | reference | `cmdb_model` | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The service model (cmdb_model) this record was created from. |
| `template_workflow_invoked` | Template Workflow Invoked | boolean |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | True once the workflow of the service model has been started for this order (inferred). |
| `vendor_reference` | Vendor reference | string |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | The vendor's own reference number for the work. |

## Inherited columns available on `sm_order`

These come from parent classes (or are platform system fields) and can be queried directly on `sm_order`.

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

### Choice values for `sm_order.request_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `preventative` | Preventative |
| `corrective` | Corrective |

### Choice values for `sm_order.sla_suspended_reason`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `other` | Other |

## Outgoing references from `sm_order` (resolve these to display values)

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

## Incoming references (tables that point at `sm_order` or its parents)

| From table | Column | Points at |
|---|---|---|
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
- Subclasses in this reference: sn_si_incident (Security Incident). Field service and facilities orders extend it on instances with those apps.
- State choices on sm_order (1 Draft, 10 Ready, 11 Awaiting Approval, 13 Approved, 15 Awaiting Qualification, 16 Assigned, 18 Work In Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Cancelled) are not the security incident states: sn_si_incident defines its own (10 Draft, 16 Analysis, 18 Contain, 19 Eradicate, 20 Recover, 100 Review, 3 Closed, 7 Cancelled). Always read choices for the concrete class.
- Columns inherited by security incidents from here: caller and opened_for (requester), category and subcategory (SIR defines its own choices on sn_si_incident), substate, is_catalog, template, initiated_from, spam and the SLA suspension columns.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/c_ServiceManagement.html
- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestStates.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
