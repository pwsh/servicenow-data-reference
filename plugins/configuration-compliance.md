---
plugin: configuration-compliance
title: "Configuration Compliance"
plugin_id: "sn_vulc"
kind: store_app
labels: ["Configuration Compliance"]
export: instance-modules
release: brazil
doc_type: plugin
---

# Configuration Compliance

Imports configuration scan results from tools such as Qualys and Tenable, matches them to CIs, and groups failed results into remediation tasks.

## What it adds

- Tests, test groups, technologies and the standards behind them.
- One result per test and system, with risk score, owner and target date.
- Remediation tasks that can be linked to a change.

## Install and dependencies

- Name: Configuration Compliance (`sn_vulc`)
- Kind: store_app, version 30.8.1
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): Configuration Compliance
- Requires:
  - Vulnerability Response (sn_vul)

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- Demo data was loaded: 5,058 test results and 2,133 remediation tasks.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_vulc_test`](../tables/sn_vulc_test.md) | One configuration check. | Scanner import. |
| [`sn_vulc_result`](../tables/sn_vulc_result.md) | Outcome of one test on one CI. | Scanner import; assignment, risk and target date rules add to it. |
| [`sn_vulc_result_group`](../tables/sn_vulc_result_group.md) | One remediation task for several results. | Remediation task rules or users. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_vulc_m2m_result_result_group`](../tables/sn_vulc_m2m_result_result_group.md) | Remediation Tasks |  | yes | Link between a configuration test result and a remediation task. |
| [`sn_vulc_result`](../tables/sn_vulc_result.md) | Test Result |  | yes | The result of one configuration test on one CI, imported from a scanner such as Qualys or Tenable. |
| [`sn_vulc_result_group`](../tables/sn_vulc_result_group.md) | Remediation Task | [`task`](../tables/task.md) | yes | A remediation task of Configuration Compliance: a group of test results that one team fixes together. |
| [`sn_vulc_test`](../tables/sn_vulc_test.md) | Configuration Test |  | yes | A configuration test: one check of how a system should be set up, with its criticality and the number of open results. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [configuration-compliance-catalog.md](configuration-compliance-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Configuration Compliance | 25 | 446 | [`sn_vulc_m2m_result_result_group`](../tables/sn_vulc_m2m_result_result_group.md), [`sn_vulc_result`](../tables/sn_vulc_result.md), [`sn_vulc_result_group`](../tables/sn_vulc_result_group.md), [`sn_vulc_test`](../tables/sn_vulc_test.md) |

## Columns added to existing tables

_None found._

## Choices added

### `sn_vulc_result.business_criticality`

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Non-critical |

### `sn_vulc_result.has_impacted_services`

| Value | Label |
|---|---|
| `false` | Does not have services |
| `pending` | Pending |
| `true` | Has services |

### `sn_vulc_result.in_effort`

| Value | Label |
|---|---|
| `no` | No |
| `yes` | Yes |

### `sn_vulc_result.is_result_ignored`

| Value | Label |
|---|---|
| `false` | False |
| `true` | True |

### `sn_vulc_result.result`

| Value | Label |
|---|---|
| `error` | Error |
| `failed` | Failed |
| `passed` | Passed |
| `unknown` | Unknown |

### `sn_vulc_result.result_type`

| Value | Label |
|---|---|
| `finding` | Configuration finding |
| `host_misconfiguration` | Host misconfiguration |
| `issue` | Issue |

### `sn_vulc_result.risk_rating`

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### `sn_vulc_result.ttr_status`

| Value | Label |
|---|---|
| `approaching` | Approaching Target |
| `in_flight` | In-flight |
| `no_target` | No Target |
| `past_due` | Target Missed |
| `target_met` | Target Met |

### `sn_vulc_result_group.assignment_type`

| Value | Label |
|---|---|
| `1` | Rule |
| `2` | Manual |
| `4` | Unassigned |

### `sn_vulc_result_group.backup_state`

| Value | Label |
|---|---|
| `0` | New |
| `1` | Open |
| `10` | Awaiting Implementation |
| `101` | Resolved |
| `11` | In Review |
| `12` | Deferred |
| `2` | Under Investigation |
| `3` | Closed |

### `sn_vulc_result_group.method`

| Value | Label |
|---|---|
| `created_by_aer` | Auto Exception Rule |
| `created_by_tgr` | Remediation Task Rule |
| `effort_task` | Remediation effort task |
| `filter_group` | Filter |
| `manual` | Manual |

### `sn_vulc_result_group.priority`

| Value | Label |
|---|---|
| `1` | Minor |
| `2` | Low |
| `3` | Moderate |
| `4` | High |
| `5` | Critical |

### `sn_vulc_result_group.risk_rating`

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### `sn_vulc_result_group.state`

| Value | Label |
|---|---|
| `1` | Open |
| `10` | Awaiting Implementation |
| `101` | Resolved |
| `11` | In Review |
| `12` | Deferred |
| `2` | Under Investigation |
| `3` | Closed |

### `sn_vulc_result_group.substate`

| Value | Label |
|---|---|
| `1` | Result Invalid |
| `2` | Risk Accepted |
| `21` | Awaiting Maintenance Window |
| `22` | False Positive |
| `23` | Fix Unavailable |
| `25` | Mitigating Control in Place |
| `26` | Other |
| `4` | Fixed |
| `5` | Cancelled |
| `6` | Stale |
| `7` | Invalid CI |
| `8` | CI Decommissioned |

### `sn_vulc_result_group.ttr_status`

| Value | Label |
|---|---|
| `approaching` | Approaching Target |
| `in_flight` | In-flight |
| `no_target` | No Target |
| `past_due` | Target Missed |
| `target_met` | Target Met |

### `sn_vulc_test.criticality`

| Value | Label |
|---|---|
| `1` | Minor |
| `2` | Low |
| `3` | Moderate |
| `4` | High |
| `5` | Critical |
| `6` | None |

### `sn_vulc_test.risk_rating`

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

## Columns of the new tables

### [`sn_vulc_m2m_result_result_group`](../tables/sn_vulc_m2m_result_result_group.md) Remediation Tasks

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `assess_state` | Assess State | boolean |  | Internal flag for assessing the state. |
| `group` | Group | reference | [`sn_vulc_result_group`](../tables/sn_vulc_result_group.md) | The remediation task. |
| `override_remediation_fields` | Override remediation fields | boolean |  | If true, remediation fields are overridden. |
| `result` | Result | reference | [`sn_vulc_result`](../tables/sn_vulc_result.md) | The test result. |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |

### [`sn_vulc_result`](../tables/sn_vulc_result.md) Test Result

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True while the test result is open. Use it for open versus closed filters. |
| `actual_values` | Actual values | string |  | Values the scanner found on the system. |
| `age_closed` | Age closed | glide_duration |  | Age of the test result when it was last closed. |
| `age_duration` | Age | glide_duration |  | How long the test result has been open. |
| `assigned_to` | Assigned to | reference | [`sys_user`](../tables/sys_user.md) | Person who remediates the test result. |
| `assignment_group` | Assignment group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that remediates the test result. Not the CI's support_group; read both. |
| `assignment_rule` | Assignment rule | reference | `sn_sec_wf_assign_rule` | Assignment rule (sn_sec_wf_assign_rule) that set assignment_group, when assignment_type is Rule. |
| `assignment_type` | Assignment type | integer |  | How assignment_group was set: by rule, by hand or not at all. |
| `auto_exception_rule` | Auto exception rule | reference | `sn_sec_exception_rule` | Exception rule (sn_sec_exception_rule) that deferred or excepted this test result automatically. |
| `backup_state` | Backup state | integer |  | Saved earlier state, so the app can restore it. Internal. |
| `backup_substate` | Backup substate | integer |  | Saved earlier substate. Internal. |
| `business_criticality` | Business impact | integer |  | Business impact: 1 Critical, 2 High, 3 Non-critical. |
| `close_notes` | Close notes | multi_two_lines |  | Free text written when the test result is closed. |
| `closed_at` | Closed | glide_date_time |  | Date and time the test result was closed. |
| `closed_by` | Closed by | reference | [`sys_user`](../tables/sys_user.md) | User who closed the test result. |
| `cmdb_ci` | Configuration item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | The tested CI after matching the scanner host to the CMDB. Join it to cmdb_ci for owner and support group. |
| `comments` | Additional comments | journal_input |  | Additional comments journal (customer-visible notes); stored in sys_journal_field. |
| `control` | Test | reference | [`sn_vulc_test`](../tables/sn_vulc_test.md) | The configuration test that was run. |
| `defer_count` | Deferral count | integer |  | How many times the test result has been deferred. |
| `description` | Description | string |  | Longer description. |
| `display` | Display | string |  | Text shown for the record. |
| `effort` | Remediation effort | reference | `sn_vul_remediation_effort` | Remediation effort (sn_vul_remediation_effort) that includes this test result. |
| `expected_values` | Expected values | string |  | Values that would be compliant. |
| `field_change_history` | Field change history | string |  | Text record of the last tracked field change: field name with old and new value. Internal bookkeeping. |
| `field_change_time` | Field change time | glide_date_time |  | When the change in field_change_history happened. |
| `first_found_dt_tm` | First found | glide_date_time |  | Date and time the scanner first found it. |
| `first_seen` | First seen | glide_date_time |  | When the result was first seen. |
| `has_impacted_services` | Has impacted services | string |  | Whether impacted business services were calculated for this test result: pending, true (has services), false (none). |
| `ignore_date` | Deferral date | glide_date_time |  | Date and time the test result was deferred. |
| `ignore_expiration` | Until | glide_date |  | Date the deferral ends (date only; see ignore_expiration_dt_tm). |
| `ignore_expiration_dt_tm` | Until | glide_date_time |  | Date and time the deferral ends. |
| `ignore_expiration_for_risk_reduction` | Until date for Risk change | glide_date |  | Date until which a risk reduction from compensating controls applies (date only). |
| `ignore_expiration_for_risk_reduction_dt_tm` | Until date for Risk change | glide_date_time |  | Date and time until which a risk reduction from compensating controls applies; shown only when original_risk_score is set. |
| `ignore_reason` | Deferral notes | string |  | Justification entered when the test result was deferred. |
| `ignored_by` | Deferred by | reference | [`sys_user`](../tables/sys_user.md) | User who deferred the test result. |
| `in_effort` | In remediation effort | string |  | yes / no: whether the test result belongs to a remediation effort. |
| `integration` | Integration | reference | `sn_sec_int_integration` | Third-party integration definition (sn_sec_int_integration, for example a Qualys, Tenable or Rapid7 connector) that produced the test result. |
| `integration_fw_run` | Integration fw run | reference | `sn_vul_int_fw_integration_run` | Run of the newer Vulnerability Response Integration Framework that last wrote this test result. |
| `integration_instance` | Integration instance | reference | `sn_sec_int_impl` | Configured instance of the integration (sn_sec_int_impl) that produced the test result. |
| `integration_run` | Integration run | reference | `sn_vul_integration_run` | Classic integration run (sn_vul_integration_run) that last wrote this test result. |
| `is_result_ignored` | Is result ignored | string |  | Text flag (true or false) that the result is ignored. |
| `last_found_dt_tm` | Last found | glide_date_time |  | Date and time the scanner last found it. |
| `last_opened_dt_tm` | Last opened | glide_date_time |  | Date and time the test result was last opened or reopened; the age is counted from here. |
| `last_pass` | Last pass | glide_date_time |  | When the test last passed. |
| `last_seen` | Last seen | glide_date_time |  | When the result was last seen. |
| `last_state_changed_on` | State updated on | glide_date_time |  | Date and time state last changed. |
| `number` | Number | string |  | Record number, the display value. |
| `opened_at` | Opened | glide_date_time |  | When the test result record was opened. |
| `opened_by` | Opened by | reference | [`sys_user`](../tables/sys_user.md) | User who created the test result (for imports, the user the integration runs as). |
| `priority` | Priority | string |  | Criticality as the source states it. |
| `remediation` | Remediation | string |  | How to fix the configuration. |
| `remediation_commitment_dt_tm` | Remediation Commitment Date | glide_date_time |  | Date and time the remediation owner committed to fix the test result by. |
| `remediation_plan` |  Remediation Plan | string |  | Text describing how the owner plans to remediate. |
| `reopened` | Reopened | boolean |  | True if the test result was reopened after being closed. |
| `reopened_count` | Reopened Count | integer |  | How many times the test result went from Closed back to active. |
| `requires_triage` | Requires triage | boolean |  | True if somebody must look at the result first. |
| `resolution_date` | Resolution date | glide_date |  | Date the test result was resolved (date only). |
| `resolution_dt_tm` | Resolution date | glide_date_time |  | Date and time the test result was resolved. |
| `resolution_reason` | Resolution notes | string |  | Resolution notes entered when the test result was resolved. |
| `resolved_by` | Resolved by | reference | [`sys_user`](../tables/sys_user.md) | User who resolved the test result. |
| `result` | Result | string |  | Outcome of the test. Filter on failed for findings. |
| `result_type` | Result type | string |  | Kind of finding. |
| `risk_rating` | Risk rating | integer |  | Risk bucket from risk_score: 1 Critical, 2 High, 3 Medium, 4 Low, 5 None. |
| `risk_score` | Risk score | integer |  | Calculated risk of the test result. Sort work by it. |
| `short_description` | Short description | string |  | One-line summary. |
| `source` | Source | string |  | Name of the scanner or source that reported the test result; read-only. |
| `source_id` | Test Result ID | string |  | Result identifier in the scanner. |
| `source_id_int` | Test Result ID number | integer |  | Result identifier in the scanner, as a number. |
| `source_risk_score` | Source risk score | integer |  | Risk score supplied by the scanner. |
| `src_ci` | Discovered item | reference | `sn_sec_cmn_src_ci` | First discovered item (sn_sec_cmn_src_ci) of the result: the scanner's own host record. |
| `state` | State | integer |  | State, taken from the remediation tasks the result is in. The instance has no choice list for this column; the numbers are most likely those of sn_vulc_result_group (1 Open, 3 Closed, 12 Deferred and so on). |
| `status` | Source status | string |  | Status of the finding as the source reports it (free text, for example Active or Fixed). |
| `substate` | Reason | integer |  | Reason that goes with the state. |
| `sys_class_name` | SecOps task type | sys_class_name |  | SecOps task type |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |
| `technology` | Technology | reference | `sn_vulc_technology` | Technology tested, such as an operating system version. |
| `times_found` | Times found | integer |  | How many times the scanner has found it. |
| `ttr_applied_rule` | Remediation target rule | reference | `sn_sec_wf_ttr_rule` | Remediation target rule (sn_sec_wf_ttr_rule) that set ttr_target_date. |
| `ttr_status` | Remediation status | string |  | Status against the remediation target: no_target, in_flight, approaching, target_met, past_due (label 'Target Missed'). |
| `ttr_target_date` | Remediation target | glide_date_time |  | Date and time by which the test result should be remediated, set by the remediation target rule. |
| `work_notes` | Work notes | journal_input |  | Internal work notes journal; stored in sys_journal_field. |

### [`sn_vulc_result_group`](../tables/sn_vulc_result_group.md) Remediation Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active_nd_test_results` | Open test results | integer |  | Open results in the task, not counting deferred ones. |
| `active_test_results` | Open test results | integer |  | Open results in the task. |
| `assignment_type` | Assignment type | integer |  | How assignment_group was set: by rule, by hand or not at all. |
| `backup_state` | Backup state | integer |  | Saved earlier state, so the app can restore it. Internal. |
| `change_approval` | Change approval | reference | `sn_sec_exception_change_approval` | Pending or past exception request (deferral, false positive, risk acceptance) for this remediation task and its approval trail (sn_sec_exception_change_approval). |
| `change_request` | Change request | reference | [`change_request`](../tables/change_request.md) | Change linked to the task. A direct reference, unlike host vulnerability tasks, which use a link table. |
| `condition` | Test result condition | conditions |  | Filter that picks the results of the task. |
| `control` | Test | reference | [`sn_vulc_test`](../tables/sn_vulc_test.md) | The test the task is about. |
| `defer_count` | Deferral count | integer |  | How many times the remediation task has been deferred. |
| `defer_extend_count` | Extension count | integer |  | How many times a deferral on this remediation task was extended. |
| `defer_reason` | Deferral notes | string |  | Explanation of the deferral. |
| `effort` | Remediation effort | reference | `sn_vul_remediation_effort` | Remediation effort (sn_vul_remediation_effort) that includes this remediation task. |
| `group_key` | Group key | string |  | Internal key used to group results. |
| `historical_risk_score` | Historical risk score | integer |  | Risk across all results in the task, calculated only when it closes. |
| `ignore_date` | Deferral date | glide_date_time |  | Date and time the remediation task was deferred. |
| `ignore_expiration` | Until | glide_date |  | Date the deferral ends (date only; see ignore_expiration_dt_tm). |
| `ignore_expiration_dt_tm` | Until | glide_date_time |  | Date and time the deferral ends. |
| `ignore_expiration_for_risk_reduction` | Until date for Risk change | glide_date_time |  | Date until which a risk reduction from compensating controls applies (date only). |
| `ignore_expiration_for_risk_reduction_dt_tm` | Until date for Risk change | glide_date_time |  | Date and time until which a risk reduction from compensating controls applies; shown only when original_risk_score is set. |
| `ignored_by` | Deferred by | reference | [`sys_user`](../tables/sys_user.md) | User who deferred the remediation task. |
| `manually_modified` | Manually modified | boolean |  | True if the task was modified by hand. |
| `method` | Grouping method | string |  | How the results were grouped. |
| `percent_nd_tr_complete` | % Test results remediated | percent_complete |  | Percentage of results remediated, not counting deferred ones. |
| `percent_tr_complete` | % Test results remediated | percent_complete |  | Percentage of results remediated. |
| `remediation_commitment_dt_tm` | Remediation commitment date | glide_date_time |  | Date and time the remediation owner committed to fix the remediation task by. |
| `remediation_plan` |  Remediation plan | string |  | Text describing how the owner plans to remediate. |
| `resolution_date` | Resolution date | glide_date |  | Date the remediation task was resolved (date only). |
| `resolution_reason` | Resolution notes | string |  | Resolution notes entered when the remediation task was resolved. |
| `resolved_by` | Resolved by | reference | [`sys_user`](../tables/sys_user.md) | User who resolved the remediation task. |
| `risk_rating` | Risk rating | integer |  | Risk bucket from risk_score: 1 Critical, 2 High, 3 Medium, 4 Low, 5 None. |
| `risk_score` | Risk score | integer |  | Risk that remains in the open results of the task. Sort work by it. |
| `status_updated_on` | Status updated on | glide_date_time |  | When the counts were last recalculated. |
| `substate` | Reason | integer |  | Reason that goes with the state. |
| `table` | Table | table_name |  | Table of the grouped records. |
| `total_cis` | Total CIs | integer |  | Number of CIs in the task. |
| `total_nd_test_results` | Total test results | integer |  | All results in the task, not counting deferred ones. |
| `total_test_results` | Total test results | integer |  | All results in the task. |
| `total_tests` | Total Tests | integer |  | Number of tests in the task. |
| `ttr_status` | Remediation status | string |  | Status of that earliest target date: no_target, in_flight, approaching, past_due or target_met. |
| `ttr_target_date` | Remediation target | glide_date_time |  | Earliest target date of the open, not deferred results in the task. |
| `vulc_group_rule` | Remediation Task Rule | reference | `sn_sec_rem_task_rule` | Rule that created the task. |

### [`sn_vulc_test`](../tables/sn_vulc_test.md) Configuration Test

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True while the test is active in the source. |
| `active_nd_test_results` | Open test results | integer |  | Open results, not counting deferred ones. |
| `active_test_results` | Open test results | integer |  | Open results. |
| `business_application` | Business application | reference | [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | Main business application of the test. |
| `business_applications` | Business applications | glide_list | [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | All business applications of the test. |
| `classification` | Classification | string |  | Classification set by a rule. |
| `classification_rule` | Classification rule | reference | `sn_sec_wf_classification_rule` | Rule that set the classification. |
| `classification_type` | Classification type | string |  | Kind of classification set by a rule. |
| `criticality` | Criticality | string |  | Criticality on the ServiceNow scale, converted from the source. |
| `description` | Description | string |  | Description of the test. |
| `number` | Number | string |  | Record number. |
| `percent_nd_tr_complete` | Test Result Compliance % | percent_complete |  | Percentage of results remediated, not counting deferred ones. |
| `percent_tr_complete` | Test Result Compliance % | percent_complete |  | Percentage of results remediated. |
| `remediation` | Remediation | string |  | How to fix the configuration. |
| `result` | Result | string |  | Overall compliance of the test. |
| `risk_rating` | Risk rating | integer |  | Rating derived from risk_score. |
| `risk_score` | Risk score | integer |  | Score that combines the open results of the test. |
| `service` | Service | reference | [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Main service of the test. |
| `services` | Services | glide_list | [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | All services of the test. |
| `short_description` | Short description | string |  | What the test checks. This is the display field. |
| `source` | Source | string |  | Scanner or integration the test came from. |
| `source_category` | Category | string |  | Category in the source. |
| `source_created` | Source created | glide_date_time |  | When the test was created in the source. |
| `source_criticality` | Source criticality | string |  | Criticality as the source states it. |
| `source_id` | Test ID | string |  | Test identifier in the source. |
| `source_id_int` | Test ID number | integer |  | Test identifier in the source, as a number. |
| `source_sub_category` | Sub-category | string |  | Sub-category in the source. |
| `source_updated` | Source updated | glide_date_time |  | When the test was last changed in the source. |
| `status_updated_on` | Status updated on | glide_date_time |  | When the counts were last recalculated. |
| `sys_class_name` | Class | sys_class_name |  | Class |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |
| `technologies` | Technologies | glide_list | `sn_vulc_technology` | Technologies the test applies to. |
| `test_group` | Test group | reference | `sn_vulc_policy` | A test group (called policy before version 14.9) the test belongs to. |
| `total_nd_test_results` | Total test results | integer |  | All results, not counting deferred ones. |
| `total_test_results` | Total test results | integer |  | All results. |

## Notes for models

- Columns named control mean a configuration test here, not a GRC control.

## Sources

- https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-policies.html
- https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-correlation.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
