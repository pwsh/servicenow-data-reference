---
table: sn_vulc_result_group
label: "Remediation Task"
extends: task
ancestors: [task]
group: security
display_field: number
release: brazil
kind: table
availability: plugin (Configuration Compliance)
sources:
  - https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-correlation.html
---

# Remediation Task [`sn_vulc_result_group`]

> **Plugin table:** created by the **[Configuration Compliance](../plugins/configuration-compliance.md)** plugin; not on a base instance.

**TL;DR:** A remediation task of Configuration Compliance: a group of test results that one team fixes together. It is a task, so it has an assignee and a change link.

- Table name: `sn_vulc_result_group`  |  Label: Remediation Task  |  Release: Brazil
- Class chain: `sn_vulc_result_group` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vulc_result_group`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active_nd_test_results` | Open test results | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Open results in the task, not counting deferred ones. |
| `active_test_results` | Open test results | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Open results in the task. |
| `assignment_type` | Assignment type | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How assignment_group was set: by rule, by hand or not at all. |
| `backup_state` | Backup state | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Saved earlier state, so the app can restore it. Internal. |
| `change_approval` | Change approval | reference | `sn_sec_exception_change_approval` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Pending or past exception request (deferral, false positive, risk acceptance) for this remediation task and its approval trail (sn_sec_exception_change_approval). |
| `change_request` | Change request | reference | `change_request` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Change linked to the task. A direct reference, unlike host vulnerability tasks, which use a link table. |
| `condition` | Test result condition | conditions |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Filter that picks the results of the task. |
| `control` | Test | reference | `sn_vulc_test` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | The test the task is about. |
| `defer_count` | Deferral count | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How many times the remediation task has been deferred. |
| `defer_extend_count` | Extension count | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How many times a deferral on this remediation task was extended. |
| `defer_reason` | Deferral notes | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Explanation of the deferral. |
| `effort` | Remediation effort | reference | `sn_vul_remediation_effort` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Remediation effort (sn_vul_remediation_effort) that includes this remediation task. |
| `group_key` | Group key | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Internal key used to group results. |
| `historical_risk_score` | Historical risk score | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Risk across all results in the task, calculated only when it closes. |
| `ignore_date` | Deferral date | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the remediation task was deferred. |
| `ignore_expiration` | Until | glide_date |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date the deferral ends (date only; see ignore_expiration_dt_tm). |
| `ignore_expiration_dt_tm` | Until | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the deferral ends. |
| `ignore_expiration_for_risk_reduction` | Until date for Risk change | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date until which a risk reduction from compensating controls applies (date only). |
| `ignore_expiration_for_risk_reduction_dt_tm` | Until date for Risk change | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time until which a risk reduction from compensating controls applies; shown only when original_risk_score is set. |
| `ignored_by` | Deferred by | reference | `sys_user` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | User who deferred the remediation task. |
| `manually_modified` | Manually modified | boolean |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | True if the task was modified by hand. |
| `method` | Grouping method | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How the results were grouped. |
| `percent_nd_tr_complete` | % Test results remediated | percent_complete |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Percentage of results remediated, not counting deferred ones. |
| `percent_tr_complete` | % Test results remediated | percent_complete |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Percentage of results remediated. |
| `remediation_commitment_dt_tm` | Remediation commitment date | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the remediation owner committed to fix the remediation task by. |
| `remediation_plan` |  Remediation plan | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Text describing how the owner plans to remediate. |
| `resolution_date` | Resolution date | glide_date |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date the remediation task was resolved (date only). |
| `resolution_reason` | Resolution notes | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Resolution notes entered when the remediation task was resolved. |
| `resolved_by` | Resolved by | reference | `sys_user` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | User who resolved the remediation task. |
| `risk_rating` | Risk rating | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Risk bucket from risk_score: 1 Critical, 2 High, 3 Medium, 4 Low, 5 None. |
| `risk_score` | Risk score | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Risk that remains in the open results of the task. Sort work by it. |
| `status_updated_on` | Status updated on | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | When the counts were last recalculated. |
| `substate` | Reason | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Reason that goes with the state. |
| `table` | Table | table_name |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Table of the grouped records. |
| `total_cis` | Total CIs | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Number of CIs in the task. |
| `total_nd_test_results` | Total test results | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | All results in the task, not counting deferred ones. |
| `total_test_results` | Total test results | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | All results in the task. |
| `total_tests` | Total Tests | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Number of tests in the task. |
| `ttr_status` | Remediation status | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Status of that earliest target date: no_target, in_flight, approaching, past_due or target_met. |
| `ttr_target_date` | Remediation target | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Earliest target date of the open, not deferred results in the task. |
| `vulc_group_rule` | Remediation Task Rule | reference | `sn_sec_rem_task_rule` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Rule that created the task. |

## Inherited columns available on `sn_vulc_result_group`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vulc_result_group`.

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

### Choice values for `sn_vulc_result_group.assignment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Rule |
| `2` | Manual |
| `4` | Unassigned |

### Choice values for `sn_vulc_result_group.backup_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | New |
| `1` | Open |
| `2` | Under Investigation |
| `3` | Closed |
| `10` | Awaiting Implementation |
| `11` | In Review |
| `12` | Deferred |
| `101` | Resolved |

### Choice values for `sn_vulc_result_group.method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `manual` | Manual |
| `filter_group` | Filter |
| `created_by_tgr` | Remediation Task Rule |
| `created_by_aer` | Auto Exception Rule |
| `effort_task` | Remediation effort task |

### Choice values for `sn_vulc_result_group.risk_rating`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vulc_result_group.substate`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `6` | Stale |
| `7` | Invalid CI |
| `8` | CI Decommissioned |

### Choice values for `sn_vulc_result_group.ttr_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_target` | No Target |
| `in_flight` | In-flight |
| `approaching` | Approaching Target |
| `past_due` | Target Missed |
| `target_met` | Target Met |

## Outgoing references from `sn_vulc_result_group` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `change_approval` | `sn_sec_exception_change_approval` | `change_approval.?` |
| `change_request` | `change_request` | `change_request.number` |
| `control` | `sn_vulc_test` | `control.short_description` |
| `effort` | `sn_vul_remediation_effort` | `effort.?` |
| `ignored_by` | `sys_user` | `ignored_by.name` |
| `resolved_by` | `sys_user` | `resolved_by.name` |
| `vulc_group_rule` | `sn_sec_rem_task_rule` | `vulc_group_rule.?` |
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

## Incoming references (tables that point at `sn_vulc_result_group` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_vulc_m2m_result_result_group` | `group` | `sn_vulc_result_group` |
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

- `sn_vulc_m2m_result_result_group` — via sn_vulc_m2m_result_result_group.group -> sn_vulc_result_group. Results in the task
- `change_request` — via sn_vulc_result_group.change_request -> change_request. Change linked to the task

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Configuration Compliance plugin.
- The table name says result group; the label is Remediation Task since version 14.9. Host vulnerabilities use a different table for the same idea (sn_vul_vulnerability).
- State values (task.state on this table): 1 Open, 2 Under Investigation, 10 Awaiting Implementation, 11 In Review, 12 Deferred, 101 Resolved, 3 Closed.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-correlation.html
