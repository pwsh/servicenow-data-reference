---
table: sn_customerservice_escalation
label: "Escalation"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Case Management Core)
sources:
---

# Escalation [`sn_customerservice_escalation`]

> **Plugin table:** created by the **[Case Management Core](../plugins/customer-service-management.md)** plugin; not on a base instance.

**TL;DR:** An escalation of a customer service case or a customer account, with its reason, manager and approval.

- Table name: `sn_customerservice_escalation`  |  Label: Escalation  |  Release: Brazil
- Class chain: `sn_customerservice_escalation` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_customerservice_escalation`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `add_account_team_members` | Add account team members to watch list | boolean |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | If true, the account team is added to the watch list. |
| `approved_by` | Approved By | reference | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Who approved the escalation. |
| `de_escalated_by` | De-escalated By | reference | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Who ended the escalation. |
| `de_escalation_justification` | De-escalation Justification | string |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Reason for ending the escalation. |
| `declined_by` | Declined By | reference | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Who declined the escalation. |
| `escalation_justification` | Escalation Justification | string |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Reason for the escalation. |
| `escalation_manager` | Escalation Manager | reference | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Person who manages the escalation. |
| `escalation_severity` | Escalation Severity | reference | `sn_customerservice_escalation_severity` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Severity of the escalation. |
| `reason` | Reason | integer (choice) |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Reason code. |
| `request_source` | Request Source | integer (choice) |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Whether the customer or an employee asked for it. |
| `requested_by` | Request By | reference | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Who asked for it. |
| `source_record` | Source Record | document_id |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | The escalated record; read it together with source_table. |
| `source_table` | Source Table | table_name |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Table of the record in source_record. |
| `trend` | Escalation Trend | integer (choice) |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Direction the escalation is moving in. |
| `type` | Escalation Template | reference | `sn_customerservice_escalation_template` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Template that sets defaults for the escalation. |

## Inherited columns available on `sn_customerservice_escalation`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_customerservice_escalation`.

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

### Choice values for `sn_customerservice_escalation.reason`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Inactivity |
| `1` | Lack of Progress |
| `2` | Customer Imposed Deadline |

### Choice values for `sn_customerservice_escalation.request_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Customer |
| `1` | Internal |

### Choice values for `sn_customerservice_escalation.trend`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Improving |
| `1` | Same |
| `2` | Declining |

## Outgoing references from `sn_customerservice_escalation` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `approved_by` | `sys_user` | `approved_by.name` |
| `de_escalated_by` | `sys_user` | `de_escalated_by.name` |
| `declined_by` | `sys_user` | `declined_by.name` |
| `escalation_manager` | `sys_user` | `escalation_manager.name` |
| `escalation_severity` | `sn_customerservice_escalation_severity` | `escalation_severity.?` |
| `requested_by` | `sys_user` | `requested_by.name` |
| `type` | `sn_customerservice_escalation_template` | `type.?` |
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

## Incoming references (tables that point at `sn_customerservice_escalation` or its parents)

| From table | Column | Points at |
|---|---|---|
| `customer_account` | `active_escalation` | `sn_customerservice_escalation` |
| `sn_customerservice_case` | `active_account_escalation` | `sn_customerservice_escalation` |
| `sn_customerservice_case` | `active_escalation` | `sn_customerservice_escalation` |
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

- `sn_customerservice_case` — via sn_customerservice_case.active_escalation -> sn_customerservice_escalation. Case with this open escalation

## Notes for models

- State values (task.state on this table): 100 Requested, 101 Escalated, 102 Declined, 104 De-escalation Requested, 103 Closed.
- Instance check: plugin: Not on a base instance; created by the Case Management Core plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

