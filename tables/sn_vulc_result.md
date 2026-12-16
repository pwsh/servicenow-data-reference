---
table: sn_vulc_result
label: "Test Result"
extends: null
ancestors: []
group: security
display_field: number
release: brazil
kind: table
availability: plugin (Configuration Compliance)
sources:
  - https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-policies.html
  - https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-correlation.html
---

# Test Result [`sn_vulc_result`]

> **Plugin table:** created by the **[Configuration Compliance](../plugins/configuration-compliance.md)** plugin; not on a base instance.

**TL;DR:** The result of one configuration test on one CI, imported from a scanner such as Qualys or Tenable. Failed results are the misconfigurations to fix.

- Table name: `sn_vulc_result`  |  Label: Test Result  |  Release: Brazil
- Class chain: `sn_vulc_result`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vulc_result`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | True while the test result is open. Use it for open versus closed filters. |
| `actual_values` | Actual values | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Values the scanner found on the system. |
| `age_closed` | Age closed | glide_duration |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Age of the test result when it was last closed. |
| `age_duration` | Age | glide_duration |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How long the test result has been open. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Person who remediates the test result. |
| `assignment_group` | Assignment group | reference | `sys_user_group` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Group that remediates the test result. Not the CI's support_group; read both. |
| `assignment_rule` | Assignment rule | reference | `sn_sec_wf_assign_rule` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Assignment rule (sn_sec_wf_assign_rule) that set assignment_group, when assignment_type is Rule. |
| `assignment_type` | Assignment type | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How assignment_group was set: by rule, by hand or not at all. |
| `auto_exception_rule` | Auto exception rule | reference | `sn_sec_exception_rule` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Exception rule (sn_sec_exception_rule) that deferred or excepted this test result automatically. |
| `backup_state` | Backup state | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Saved earlier state, so the app can restore it. Internal. |
| `backup_substate` | Backup substate | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Saved earlier substate. Internal. |
| `business_criticality` | Business impact | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Business impact: 1 Critical, 2 High, 3 Non-critical. |
| `close_notes` | Close notes | multi_two_lines |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Free text written when the test result is closed. |
| `closed_at` | Closed | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the test result was closed. |
| `closed_by` | Closed by | reference | `sys_user` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | User who closed the test result. |
| `cmdb_ci` | Configuration item | reference | `cmdb_ci` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | The tested CI after matching the scanner host to the CMDB. Join it to cmdb_ci for owner and support group. |
| `comments` | Additional comments | journal_input |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Additional comments journal (customer-visible notes); stored in sys_journal_field. |
| `control` | Test | reference | `sn_vulc_test` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | The configuration test that was run. |
| `defer_count` | Deferral count | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How many times the test result has been deferred. |
| `description` | Description | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Longer description. |
| `display` | Display | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Text shown for the record. |
| `effort` | Remediation effort | reference | `sn_vul_remediation_effort` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Remediation effort (sn_vul_remediation_effort) that includes this test result. |
| `expected_values` | Expected values | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Values that would be compliant. |
| `field_change_history` | Field change history | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Text record of the last tracked field change: field name with old and new value. Internal bookkeeping. |
| `field_change_time` | Field change time | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | When the change in field_change_history happened. |
| `first_found_dt_tm` | First found | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the scanner first found it. |
| `first_seen` | First seen | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | When the result was first seen. |
| `has_impacted_services` | Has impacted services | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Whether impacted business services were calculated for this test result: pending, true (has services), false (none). |
| `ignore_date` | Deferral date | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the test result was deferred. |
| `ignore_expiration` | Until | glide_date |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date the deferral ends (date only; see ignore_expiration_dt_tm). |
| `ignore_expiration_dt_tm` | Until | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the deferral ends. |
| `ignore_expiration_for_risk_reduction` | Until date for Risk change | glide_date |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date until which a risk reduction from compensating controls applies (date only). |
| `ignore_expiration_for_risk_reduction_dt_tm` | Until date for Risk change | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time until which a risk reduction from compensating controls applies; shown only when original_risk_score is set. |
| `ignore_reason` | Deferral notes | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Justification entered when the test result was deferred. |
| `ignored_by` | Deferred by | reference | `sys_user` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | User who deferred the test result. |
| `in_effort` | In remediation effort | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | yes / no: whether the test result belongs to a remediation effort. |
| `integration` | Integration | reference | `sn_sec_int_integration` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Third-party integration definition (sn_sec_int_integration, for example a Qualys, Tenable or Rapid7 connector) that produced the test result. |
| `integration_fw_run` | Integration fw run | reference | `sn_vul_int_fw_integration_run` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Run of the newer Vulnerability Response Integration Framework that last wrote this test result. |
| `integration_instance` | Integration instance | reference | `sn_sec_int_impl` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Configured instance of the integration (sn_sec_int_impl) that produced the test result. |
| `integration_run` | Integration run | reference | `sn_vul_integration_run` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Classic integration run (sn_vul_integration_run) that last wrote this test result. |
| `is_result_ignored` | Is result ignored | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Text flag (true or false) that the result is ignored. |
| `last_found_dt_tm` | Last found | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the scanner last found it. |
| `last_opened_dt_tm` | Last opened | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the test result was last opened or reopened; the age is counted from here. |
| `last_pass` | Last pass | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | When the test last passed. |
| `last_seen` | Last seen | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | When the result was last seen. |
| `last_state_changed_on` | State updated on | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time state last changed. |
| `number` | Number | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Record number, the display value. |
| `opened_at` | Opened | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | When the test result record was opened. |
| `opened_by` | Opened by | reference | `sys_user` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | User who created the test result (for imports, the user the integration runs as). |
| `priority` | Priority | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Criticality as the source states it. |
| `remediation` | Remediation | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How to fix the configuration. |
| `remediation_commitment_dt_tm` | Remediation Commitment Date | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the remediation owner committed to fix the test result by. |
| `remediation_plan` |  Remediation Plan | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Text describing how the owner plans to remediate. |
| `reopened` | Reopened | boolean |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | True if the test result was reopened after being closed. |
| `reopened_count` | Reopened Count | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How many times the test result went from Closed back to active. |
| `requires_triage` | Requires triage | boolean |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | True if somebody must look at the result first. |
| `resolution_date` | Resolution date | glide_date |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date the test result was resolved (date only). |
| `resolution_dt_tm` | Resolution date | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time the test result was resolved. |
| `resolution_reason` | Resolution notes | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Resolution notes entered when the test result was resolved. |
| `resolved_by` | Resolved by | reference | `sys_user` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | User who resolved the test result. |
| `result` | Result | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Outcome of the test. Filter on failed for findings. |
| `result_type` | Result type | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Kind of finding. |
| `risk_rating` | Risk rating | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Risk bucket from risk_score: 1 Critical, 2 High, 3 Medium, 4 Low, 5 None. |
| `risk_score` | Risk score | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Calculated risk of the test result. Sort work by it. |
| `short_description` | Short description | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | One-line summary. |
| `source` | Source | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Name of the scanner or source that reported the test result; read-only. |
| `source_id` | Test Result ID | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Result identifier in the scanner. |
| `source_id_int` | Test Result ID number | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Result identifier in the scanner, as a number. |
| `source_risk_score` | Source risk score | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Risk score supplied by the scanner. |
| `src_ci` | Discovered item | reference | `sn_sec_cmn_src_ci` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | First discovered item (sn_sec_cmn_src_ci) of the result: the scanner's own host record. |
| `state` | State | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | State, taken from the remediation tasks the result is in. The instance has no choice list for this column; the numbers are most likely those of sn_vulc_result_group (1 Open, 3 Closed, 12 Deferred and so on). |
| `status` | Source status | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Status of the finding as the source reports it (free text, for example Active or Fixed). |
| `substate` | Reason | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Reason that goes with the state. |
| `technology` | Technology | reference | `sn_vulc_technology` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Technology tested, such as an operating system version. |
| `times_found` | Times found | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How many times the scanner has found it. |
| `ttr_applied_rule` | Remediation target rule | reference | `sn_sec_wf_ttr_rule` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Remediation target rule (sn_sec_wf_ttr_rule) that set ttr_target_date. |
| `ttr_status` | Remediation status | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Status against the remediation target: no_target, in_flight, approaching, target_met, past_due (label 'Target Missed'). |
| `ttr_target_date` | Remediation target | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Date and time by which the test result should be remediated, set by the remediation target rule. |
| `work_notes` | Work notes | journal_input |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Internal work notes journal; stored in sys_journal_field. |

## Inherited columns available on `sn_vulc_result`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vulc_result`.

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

### Choice values for `sn_vulc_result.business_criticality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Non-critical |

### Choice values for `sn_vulc_result.has_impacted_services`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `pending` | Pending |
| `true` | Has services |
| `false` | Does not have services |

### Choice values for `sn_vulc_result.in_effort`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `sn_vulc_result.is_result_ignored`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `true` | True |
| `false` | False |

### Choice values for `sn_vulc_result.result`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `passed` | Passed |
| `failed` | Failed |
| `error` | Error |
| `unknown` | Unknown |

### Choice values for `sn_vulc_result.result_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `finding` | Configuration finding |
| `issue` | Issue |
| `host_misconfiguration` | Host misconfiguration |

### Choice values for `sn_vulc_result.risk_rating`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vulc_result.ttr_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_target` | No Target |
| `in_flight` | In-flight |
| `approaching` | Approaching Target |
| `past_due` | Target Missed |
| `target_met` | Target Met |

## Outgoing references from `sn_vulc_result` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `assignment_rule` | `sn_sec_wf_assign_rule` | `assignment_rule.?` |
| `auto_exception_rule` | `sn_sec_exception_rule` | `auto_exception_rule.?` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `control` | `sn_vulc_test` | `control.short_description` |
| `effort` | `sn_vul_remediation_effort` | `effort.?` |
| `ignored_by` | `sys_user` | `ignored_by.name` |
| `integration` | `sn_sec_int_integration` | `integration.?` |
| `integration_fw_run` | `sn_vul_int_fw_integration_run` | `integration_fw_run.?` |
| `integration_instance` | `sn_sec_int_impl` | `integration_instance.?` |
| `integration_run` | `sn_vul_integration_run` | `integration_run.?` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `resolved_by` | `sys_user` | `resolved_by.name` |
| `src_ci` | `sn_sec_cmn_src_ci` | `src_ci.?` |
| `technology` | `sn_vulc_technology` | `technology.?` |
| `ttr_applied_rule` | `sn_sec_wf_ttr_rule` | `ttr_applied_rule.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_vulc_result` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_vulc_m2m_result_result_group` | `result` | `sn_vulc_result` |

## Related tables and join paths

- `cmdb_ci` — via sn_vulc_result.cmdb_ci -> cmdb_ci. Tested CI
- `sn_vulc_test` — via sn_vulc_result.control -> sn_vulc_test. The test
- `sn_vulc_result_group` — via sn_vulc_m2m_result_result_group.result -> sn_vulc_result, .group -> sn_vulc_result_group. Remediation tasks

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Configuration Compliance plugin.
- Two different columns: result is the outcome of the test (passed, failed, error, unknown); state is the remediation workflow. Filter on result = failed and active = true for open findings.
- Not a task. It has its own assignment_group and assigned_to.
- control points to the configuration test (sn_vulc_test). It is not a GRC control.
- cmdb_ci is empty until the scanner host is matched to the CMDB. src_ci keeps the scanner's own host record.
- Results are grouped into remediation tasks (sn_vulc_result_group) through sn_vulc_m2m_result_result_group. One result can be in several tasks.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-policies.html
- https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-correlation.html
