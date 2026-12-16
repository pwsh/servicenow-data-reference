---
table: sn_vul_remediation_task
label: "Remediation Task"
extends: null
ancestors: []
group: security
display_field: null
release: brazil
kind: table
availability: plugin (Vulnerability Response)
sources:
---

# Remediation Task [`sn_vul_remediation_task`]

> **Plugin table:** created by the **[Vulnerability Response](../plugins/vulnerability-response.md)** plugin; not on a base instance.

**TL;DR:** One list of remediation tasks of every kind: host, application and container vulnerabilities, configuration tests and AI findings. Each row points to the real task in its own table.

- Table name: `sn_vul_remediation_task`  |  Label: Remediation Task  |  Release: Brazil
- Class chain: `sn_vul_remediation_task`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vul_remediation_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True while the remediation task is open. Use it for open versus closed filters. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Person who carries out the remediation task. |
| `assignment_group` | Assignment group | reference | `sys_user_group` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Group that carries out the remediation task. Not the CI's support_group; read both. |
| `business_criticality` | Business impact | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Business impact: 1 Critical, 2 High, 3 Non-critical. |
| `cmdb_ci` | Configuration Item | reference | `cmdb_ci` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CI of the task, when it has one. |
| `control` | Test | reference | `sn_vulc_test` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Configuration test behind the task. |
| `count_active_record` | Records | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Open findings in the task. |
| `description` | Description | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Longer description. |
| `ignore_expiration` | Until | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the deferral ends (date only; see ignore_expiration_dt_tm). |
| `ignore_expiration_dt_tm` | Until | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the deferral ends. |
| `percent_record_complete` | % Records remediated | percent_complete |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Percentage of findings remediated. |
| `record_type` | Record Type | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Kind of findings the task holds, given as the table name of the findings. |
| `remediation_effort` | Remediation effort | reference | `sn_vul_remediation_effort` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Remediation effort the task belongs to. |
| `risk_rating` | Risk rating | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Risk bucket from risk_score: 1 Critical, 2 High, 3 Medium, 4 Low, 5 None. |
| `risk_score` | Risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Risk of the open findings in the task. Sort work by it. |
| `short_description` | Short description | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | One-line summary. |
| `sn_vul_entry` | Vulnerability | reference | `sn_vul_entry` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Vulnerability behind the task. |
| `source_record_id` | Number | document_id |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | The remediation task this row mirrors; read it together with source_table. |
| `source_table` | Source table | table_name |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Table of the mirrored remediation task. |
| `state` | State | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | State: 1 Open, 2 Under Investigation, 10 Awaiting Implementation, 11 In Review, 12 Deferred, 101 Resolved, 3 Closed. |
| `task_number` | Remediation Task Number | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Number of the mirrored remediation task. |
| `total_records` | Total Records | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | All findings in the task. |
| `ttr_status` | Remediation status | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Status of that earliest target date: no_target, in_flight, approaching, past_due or target_met. |
| `ttr_target_date` | Remediation target | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Earliest target date of the open, not deferred findings in the task. |

## Inherited columns available on `sn_vul_remediation_task`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vul_remediation_task`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_vul_remediation_task.business_criticality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Non-critical |

### Choice values for `sn_vul_remediation_task.record_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `sn_vul_vulnerable_item` | Host Vulnerable Items |
| `sn_vul_app_vulnerable_item` | Application Vulnerable Items |
| `sn_vul_container_image_vulnerable_item` | Container Vulnerable Items |
| `sn_vulc_result` | Configuration Test Results |
| `sn_sec_ai_scan_finding` | AI Vulnerability Findings |
| `sn_sec_ai_validation_finding` | AI Validation Findings |
| `sn_sec_ai_posture_finding` | AI Posture Findings |

### Choice values for `sn_vul_remediation_task.risk_rating`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vul_remediation_task.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Open |
| `2` | Under Investigation |
| `10` | Awaiting Implementation |
| `101` | Resolved |
| `12` | Deferred |
| `3` | Closed |
| `11` | In Review |

### Choice values for `sn_vul_remediation_task.ttr_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_target` | No Target |
| `in_flight` | In-flight |
| `approaching` | Approaching Target |
| `past_due` | Target Missed |
| `target_met` | Target Met |

## Outgoing references from `sn_vul_remediation_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `control` | `sn_vulc_test` | `control.short_description` |
| `remediation_effort` | `sn_vul_remediation_effort` | `remediation_effort.?` |
| `sn_vul_entry` | `sn_vul_entry` | `sn_vul_entry.classification` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_vul_vulnerability` — via source_table = sn_vul_vulnerability, source_record_id -> sn_vul_vulnerability. Real task for host vulnerabilities
- `sn_vulc_result_group` — via source_table = sn_vulc_result_group, source_record_id -> sn_vulc_result_group. Real task for configuration tests

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Vulnerability Response plugin.
- Use this table to count or list all remediation work in one query. Use the real task table for work notes, approvals and links to findings.
- It is not a task itself (it extends nothing) and it has no display field. source_table and source_record_id identify the real task, and task_number is its number.
- That rows mirror the real tasks is inferred from the columns; how quickly they are updated was not checked.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

