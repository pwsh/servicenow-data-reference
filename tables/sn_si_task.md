---
table: sn_si_task
label: "Security Incident Response Task"
extends: sm_task
ancestors: [sm_task, task]
group: security
display_field: number
release: brazil
kind: table
availability: plugin (Security Incident Response)
sources:
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/create_response_task.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/c_ParentChildRelationships.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/t_CreateResponseTask.html
---

# Security Incident Response Task [`sn_si_task`]

> **Plugin table:** created by the **[Security Incident Response](../plugins/security-incident-response.md)** plugin; not on a base instance.

**TL;DR:** A security incident response task: one piece of work done for a security incident (for example isolate a host, reset a password, collect evidence), assignable to security staff or to other departments.

- Table name: `sn_si_task`  |  Label: Security Incident Response Task  |  Release: Brazil
- Class chain: `sn_si_task` → `sm_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_si_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `access_to_security_incident` | Access to security incident | boolean |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | When true, an assignee outside the security team may also read the parent security incident. |
| `affected_user` | Affected user | reference | `sys_user` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | The user this task concerns, for example whose account must be reset. |
| `flow_context_id` | Flow context id | reference | `sys_flow_context` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only: the flow run (sys_flow_context) that created or drives this task. |
| `outcome` | Outcome | string (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Answer recorded on the task: yes or no. Playbooks and workflow templates branch on it (inferred). |
| `outcome_type` | Outcome type | string (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Kind of answer the task expects; only yes_no (Yes/No) is defined. |
| `security_tags` | Security tags | glide_list | `sn_sec_cmn_security_tag` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only list of security tags (sn_sec_cmn_security_tag) applied to the task. |
| `si_state` | Security Incident State | integer (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | State of the security incident as seen from the task, using the incident's state values (10 Draft to 3 Closed); inferred to be a copy kept for filtering. |

## Inherited columns available on `sn_si_task`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_si_task`.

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

### Choice values for `sn_si_task.outcome_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes_no` | Yes/No |

### Choice values for `sn_si_task.si_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `10` | Draft |
| `16` | Analysis |
| `18` | Contain |
| `19` | Eradicate |
| `20` | Recover |
| `100` | Review |
| `3` | Closed |
| `7` | Cancelled |

## Outgoing references from `sn_si_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `affected_user` | `sys_user` | `affected_user.name` |
| `flow_context_id` | `sys_flow_context` | `flow_context_id.?` |
| `security_tags` | `sn_sec_cmn_security_tag` | comma-separated sys_ids; split then join |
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

## Incoming references (tables that point at `sn_si_task` or its parents)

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

- `sn_si_incident` — via sn_si_task.parent -> sn_si_incident. The security incident the task belongs to
- `task_ci` — via task_ci.task -> sn_si_task. Affected CIs of the task
- `sn_si_m2m_task_affected_user` — via sn_si_m2m_task_affected_user.task -> sn_si_task. Affected users of the task
- `sn_ti_m2m_task_observable` — via sn_ti_m2m_task_observable.task -> sn_si_task. Observables of the task
- `sys_flow_context` — via sn_si_task.flow_context_id -> sys_flow_context. Flow run that drives the task

## Notes for models

- Extends sm_task (Service Order Task), not task directly, so dispatch and time-window columns (dispatch_group, window_start, window_end, estimated_work_duration) exist here but are rarely used for security work.
- The security incident is the inherited parent column (task.parent -> the sn_si_incident). There is no other column pointing at the incident. Query response tasks of one incident with parent=<sn_si_incident sys_id>.
- State values on sn_si_task: 1 Draft, 10 Ready, 16 Assigned, 18 Work In Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Cancelled. si_state carries the incident-style state list (10 Draft ... 100 Review, 3 Closed, 7 Cancelled).
- Closing or cancelling a parent security incident cancels the active response tasks of its child incidents. With sn_si.rollup_task_state true (default), moving a task to Work In Progress moves the incident to Contain.
- Tasks are often created by playbooks and workflow templates (sn_si_task_template, process definitions); outcome and outcome_type record a yes/no answer that the playbook branches on.
- Affected users and observables can also be linked to a task: sn_si_m2m_task_affected_user.task and sn_ti_m2m_task_observable.task reference task, not only the incident.
- Number prefix SIT (the docs call the new record a Response Task (SIT)).
- Instance check: plugin: Not on a base instance; created by the Security Incident Response plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/security-incident-response/create_response_task.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/c_ParentChildRelationships.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/t_CreateResponseTask.html
