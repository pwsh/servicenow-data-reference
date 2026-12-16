---
table: sn_vul_app_vulnerable_item
label: "Application Vulnerable Item"
extends: null
ancestors: []
group: security
display_field: number
release: brazil
kind: table
availability: plugin (Vulnerability Response)
sources:
  - https://www.servicenow.com/docs/r/security-management/application-vulnerability-response/avm-states.html
---

# Application Vulnerable Item [`sn_vul_app_vulnerable_item`]

> **Plugin table:** created by the **[Vulnerability Response](../plugins/vulnerability-response.md)** plugin; not on a base instance.

**TL;DR:** An application vulnerable item (AVI): one flaw found in one application by a code scan, a web scan, a software composition scan or a penetration test. It is the counterpart of sn_vul_vulnerable_item, which covers hosts.

- Table name: `sn_vul_app_vulnerable_item`  |  Label: Application Vulnerable Item  |  Release: Brazil
- Class chain: `sn_vul_app_vulnerable_item`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vul_app_vulnerable_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `access_to_internal_data` | Access to internal data | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether the flaw gives access to internal data. |
| `active` | Active | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True while the application vulnerable item is open. Use it for open versus closed filters. |
| `affected_functionality` | Affected functionalities | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Functions of the application that are affected. |
| `affected_parameter` | Affected parameters | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Parameters that are affected. |
| `affected_url` | Affected URLs | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | URLs that are affected. |
| `age_closed` | Age closed | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Age of the application vulnerable item when it was last closed. |
| `age_duration` | Age | glide_duration |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How long the application vulnerable item has been open. |
| `app_vul_scan_summary` | Scan summary | reference | `sn_vul_app_vul_scan_summary` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Scan that reported the item. |
| `application_module` | Application module | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Module or package where the flaw is. |
| `application_release` | Discovered Item (Application) | reference | `sn_vul_app_release` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Scanned application (discovered item) the flaw was found in. |
| `assessment_request` | Assessment request | reference | `sn_vul_pen_test_assessment_request` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Penetration test request behind the item. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Person who remediates the application vulnerable item. |
| `assignment_group` | Assignment group | reference | `sys_user_group` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Group that remediates the item. |
| `assignment_rule` | Assignment rule | reference | `sn_sec_wf_assign_rule` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Assignment rule (sn_sec_wf_assign_rule) that set assignment_group, when assignment_type is Rule. |
| `assignment_type` | Assignment type | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How assignment_group was set: by rule, by hand or not at all. |
| `auto_exception_rule` | Auto exception rule | reference | `sn_sec_exception_rule` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Exception rule (sn_sec_exception_rule) that deferred or excepted this application vulnerable item automatically. |
| `backup_state` | Backup state | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Saved earlier state, so the app can restore it. Internal. |
| `backup_substate` | Backup substate | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Saved earlier substate. Internal. |
| `business_application` | Business application | reference | `cmdb_ci_business_app` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Business application the flaw belongs to. Use it to reach the application owner. |
| `business_criticality` | Business impact | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Business impact: 1 Critical, 2 High, 3 Non-critical. |
| `category_name` | Category name | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Category name. |
| `change_approval` | Change approval | reference | `sn_sec_exception_change_approval` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Pending or past exception request (deferral, false positive, risk acceptance) for this application vulnerable item and its approval trail (sn_sec_exception_change_approval). |
| `close_notes` | Close notes | multi_two_lines |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Free text written when the application vulnerable item is closed. |
| `closed_at` | Closed | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the application vulnerable item was closed. |
| `closed_by` | Closed by | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | User who closed the application vulnerable item. |
| `cmdb_ci` | Configuration item | reference | `cmdb_ci` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CI of the item, when one is set. Application findings are normally tied to business_application and application_release instead. |
| `compliance_program_impacted` | List of compliance programs impacted | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Compliance programs affected, as text. |
| `complies_with_policy` | Complies with policy | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether the item meets the scanner's policy. |
| `cwe` | CWE | reference | `sn_vul_cwe` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Weakness type (CWE). |
| `defer_count` | Deferral count | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How many times the application vulnerable item has been deferred. |
| `defer_extend_count` | Extension count | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How many times a deferral on this application vulnerable item was extended. |
| `dependency_type` | Dependency Type | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Kind of dependency, for flaws in software components. |
| `description` | Description | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Longer description. |
| `effort` | Remediation effort | reference | `sn_vul_remediation_effort` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Remediation effort (sn_vul_remediation_effort) that includes this application vulnerable item. |
| `evidence` | Evidence | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Evidence for the resolution. |
| `exploit_example` | Exploit example | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Example of an exploit. |
| `field_change_history` | Field change history | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Text record of the last tracked field change: field name with old and new value. Internal bookkeeping. |
| `field_change_time` | Field change time | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the change in field_change_history happened. |
| `first_found` | First found | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the scanner first found it (date only; see first_found_dt_tm). |
| `first_found_dt_tm` | First found | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the scanner first found it. |
| `fixable` | Fixable | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether a fix is available. |
| `has_vulnerable_methods` | Has Vulnerable methods | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True if vulnerable methods were found. |
| `ignore_date` | Deferral date | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the application vulnerable item was deferred. |
| `ignore_expiration` | Until | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the deferral ends (date only; see ignore_expiration_dt_tm). |
| `ignore_expiration_dt_tm` | Until | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the deferral ends. |
| `ignore_expiration_for_risk_reduction` | Until date for Risk change | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date until which a risk reduction from compensating controls applies (date only). |
| `ignore_expiration_for_risk_reduction_dt_tm` | Until date for Risk change | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time until which a risk reduction from compensating controls applies; shown only when original_risk_score is set. |
| `ignore_reason` | Deferral notes | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Justification entered when the application vulnerable item was deferred. |
| `ignored_by` | Deferred by | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | User who deferred the application vulnerable item. |
| `impact` | Impact | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Impact of the flaw as text. |
| `impacts_compliance_program` | Impacts any compliance program? | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether a compliance program is affected. |
| `in_effort` | In remediation effort | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | yes / no: whether the application vulnerable item belongs to a remediation effort. |
| `integration` | Integration | reference | `sn_sec_int_integration` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Third-party integration definition (sn_sec_int_integration, for example a Qualys, Tenable or Rapid7 connector) that produced the application vulnerable item. |
| `integration_fw_run` | Integration fw run | reference | `sn_vul_int_fw_integration_run` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Run of the newer Vulnerability Response Integration Framework that last wrote this application vulnerable item. |
| `integration_instance` | Integration instance | reference | `sn_sec_int_impl` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Configured instance of the integration (sn_sec_int_impl) that produced the application vulnerable item. |
| `integration_run` | Integration run | reference | `sn_vul_integration_run` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Classic integration run (sn_vul_integration_run) that last wrote this application vulnerable item. |
| `is_ignored` | Is ignored | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Text flag (true or false) that the item is ignored. |
| `is_in_group` | In remediation task | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True if the item is in a remediation task (sn_vul_app_vulnerability), linked through sn_vul_app_m2m_vul_group_item. |
| `last_found` | Last found | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the scanner last found it (date only; see last_found_dt_tm). |
| `last_found_dt_tm` | Last found | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the scanner last found it. |
| `last_opened` | Last opened | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the application vulnerable item was last opened or reopened (date only). |
| `last_opened_dt_tm` | Last opened | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the application vulnerable item was last opened or reopened; the age is counted from here. |
| `last_seen_scan_app_version` | Last seen scan app version | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Application version in the latest scan that showed the flaw. |
| `last_seen_scan_lifecycle_stage` | Last seen scan lifecycle stage | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Life cycle stage in the latest scan that showed the flaw. |
| `last_state_changed_on` | State updated on | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time state last changed. |
| `line_number` | Line number | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Line in the source file. |
| `location` | Location | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | URL or file path of the flaw. |
| `login_required` | Login required | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether a login is required. |
| `number` | Number | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Record number, the display value. |
| `opened_at` | Opened | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the application vulnerable item record was opened. |
| `opened_by` | Opened by | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | User who created the application vulnerable item (for imports, the user the integration runs as). |
| `original_risk_score` | Original risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Risk score before compensating controls lowered it; empty when no risk reduction applies. |
| `originating_scan_app_version` | Originating scan app version | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Application version in the first scan that showed the flaw. |
| `originating_scan_lifecycle_stage` | Originating scan lifecycle stage | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Life cycle stage in the first scan that showed the flaw. |
| `package_id` | Package | reference | `sn_vul_app_package` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Software package that has the flaw. |
| `planned_version` | Planned release/fix version | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Release planned to contain the fix. |
| `priority` | Priority | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Priority of the application vulnerable item. |
| `product_model` | Product model | reference | `cmdb_model` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Product model of the application. |
| `project_branch` | Project Branch | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Source code branch. |
| `project_name` | Project Name | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Project name. |
| `recommendation` | Recommendation | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Suggested fix. |
| `remediation_commitment_date` | Remediation commitment date | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date promised for the fix, without time. |
| `remediation_commitment_dt_tm` | Remediation commitment date | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the remediation owner committed to fix the application vulnerable item by. |
| `remediation_plan` |  Remediation Plan | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Text describing how the owner plans to remediate. |
| `reopened` | Reopened | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True if the application vulnerable item was reopened after being closed. |
| `reopened_count` | Reopened Count | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How many times the application vulnerable item went from Closed back to active. |
| `resolution_date` | Resolution date | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the application vulnerable item was resolved (date only). |
| `resolution_dt_tm` | Resolution date | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the application vulnerable item was resolved. |
| `resolution_reason` | Resolution notes | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Resolution notes entered when the application vulnerable item was resolved. |
| `resolved_by` | Resolved by | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | User who resolved the application vulnerable item. |
| `risk_rating` | Risk rating | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Risk bucket from risk_score: 1 Critical, 2 High, 3 Medium, 4 Low, 5 None. |
| `risk_score` | Risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Calculated risk of the application vulnerable item. Sort work by it. |
| `root_cause` | Root cause | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Cause of the flaw. |
| `scan_type` | Scan type | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Kind of scan that found the item. |
| `security_team_contact` | Security team contact | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Contact in the security team. |
| `short_description` | Short description | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | One-line summary. |
| `source` | Source | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Name of the scanner or source that reported the application vulnerable item; read-only. |
| `source_additional_info` | Source additional info | simple_name_values |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Extra data from the scanner. |
| `source_additional_info_string` | Source additional info | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Extra data from the scanner, as text. |
| `source_avit_id` | Source AVIT ID | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Identifier of the item in the scanner. |
| `source_exploit` | Source exploitability | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Exploitability in the scanner. |
| `source_finding_status` | Source finding status | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Finding status in the scanner. |
| `source_link` | Source link | url |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Link to the finding in the scanner. |
| `source_mitigation_status` | Source mitigation status | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Mitigation status in the scanner. |
| `source_notes` | Source notes | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Notes from the scanner. |
| `source_original_scan_id` | Source original scan ID | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Scan identifier in the scanner. |
| `source_recommendation` | Recommendation | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Fix suggested by the scanner. |
| `source_references` | References | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | References from the scanner. |
| `source_remediation_status` | Source remediation status | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Remediation status in the scanner. |
| `source_request` | Source request | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Request data from the scanner. |
| `source_resolved_date` | Source resolved date | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Resolved date sent by the scanner. |
| `source_response` | Source response | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Response data from the scanner. |
| `source_risk_score` | Source risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Risk score supplied by the scanner. |
| `source_sdlc_status` | SDLC status | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Development life cycle status in the scanner. |
| `source_severity` | Source severity | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Severity in the scanner. |
| `source_target_fix_date` | Source target fix date | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Target date in the scanner. |
| `source_vulnerability_explanation` | Vulnerability explanation | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Explanation from the scanner. |
| `source_vulnerability_summary` | Vulnerability summary | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Summary from the scanner. |
| `state` | State | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | State: 1 Open, 2 Under Investigation, 10 Awaiting Implementation, 11 In Review, 12 Deferred, 101 Resolved, 3 Closed. |
| `state_inheritance_count` | State inherited | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Internal counter of how often the state was set from a remediation task. |
| `status` | Source status | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Status of the finding as the source reports it (free text, for example Active or Fixed). |
| `steps_to_reproduce` | Steps to reproduce | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How to reproduce the flaw. |
| `substate` | Reason | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Reason that goes with the state. |
| `technical_details` | Technical details | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Technical details. |
| `times_found` | Times found | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How many times the scanner has found it. |
| `ttr_applied_rule` | Remediation target rule | reference | `sn_sec_wf_ttr_rule` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Remediation target rule (sn_sec_wf_ttr_rule) that set ttr_target_date. |
| `ttr_calculated` | Remediation flag | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Internal flag for the target date calculation. |
| `ttr_status` | Remediation status | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Status against the remediation target: no_target, in_flight, approaching, target_met, past_due (label 'Target Missed'). |
| `ttr_target_date` | Remediation target | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time by which the application vulnerable item should be remediated, set by the remediation target rule. |
| `use_ttr` | Use remediation target rules | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | If true, remediation target rules apply. |
| `vulnerability` | Vulnerability | reference | `sn_vul_entry` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | The vulnerability this item is an instance of (sn_vul_entry or its child sn_vul_app_vul_entry). |
| `vulnerable_links` | Vulnerable links | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Links that are vulnerable. |
| `vulnerable_method_info` | Vulnerable method info | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Details of the vulnerable methods. |
| `work_notes` | Work notes | journal_input |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Internal work notes journal; stored in sys_journal_field. |

## Inherited columns available on `sn_vul_app_vulnerable_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vul_app_vulnerable_item`.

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

### Choice values for `sn_vul_app_vulnerable_item.access_to_internal_data`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `sn_vul_app_vulnerable_item.assignment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Rule |
| `2` | Manual |
| `3` | Recommendation |
| `4` | Unassigned |

### Choice values for `sn_vul_app_vulnerable_item.backup_state`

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

### Choice values for `sn_vul_app_vulnerable_item.business_criticality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Non-critical |

### Choice values for `sn_vul_app_vulnerable_item.complies_with_policy`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |
| `not_applicable` | Not Applicable |

### Choice values for `sn_vul_app_vulnerable_item.impacts_compliance_program`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Yes |
| `2` | No |

### Choice values for `sn_vul_app_vulnerable_item.in_effort`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `sn_vul_app_vulnerable_item.is_ignored`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `true` | True |
| `false` | False |

### Choice values for `sn_vul_app_vulnerable_item.login_required`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `sn_vul_app_vulnerable_item.priority`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Moderate |
| `4` | 4 - Low |
| `5` | 5 - Planning |

### Choice values for `sn_vul_app_vulnerable_item.risk_rating`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vul_app_vulnerable_item.scan_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `dynamic` | Dynamic |
| `static` | Static |
| `manual` | Manual |
| `sca` | SCA |
| `api_security` | API Security |
| `interactive` | Interactive |
| `secret` | Secret |
| `generic_secret` | Generic Secret |

### Choice values for `sn_vul_app_vulnerable_item.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Open |
| `2` | Under Investigation |
| `3` | Closed |
| `10` | Awaiting Implementation |
| `11` | In Review |
| `12` | Deferred |
| `101` | Resolved |

### Choice values for `sn_vul_app_vulnerable_item.substate`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `6` | Stale |

### Choice values for `sn_vul_app_vulnerable_item.ttr_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_target` | No Target |
| `in_flight` | In-flight |
| `approaching` | Approaching Target |
| `past_due` | Target Missed |
| `target_met` | Target Met |

## Outgoing references from `sn_vul_app_vulnerable_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `app_vul_scan_summary` | `sn_vul_app_vul_scan_summary` | `app_vul_scan_summary.?` |
| `application_release` | `sn_vul_app_release` | `application_release.?` |
| `assessment_request` | `sn_vul_pen_test_assessment_request` | `assessment_request.?` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `assignment_rule` | `sn_sec_wf_assign_rule` | `assignment_rule.?` |
| `auto_exception_rule` | `sn_sec_exception_rule` | `auto_exception_rule.?` |
| `business_application` | `cmdb_ci_business_app` | `business_application.name` |
| `change_approval` | `sn_sec_exception_change_approval` | `change_approval.?` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `cwe` | `sn_vul_cwe` | `cwe.?` |
| `effort` | `sn_vul_remediation_effort` | `effort.?` |
| `ignored_by` | `sys_user` | `ignored_by.name` |
| `integration` | `sn_sec_int_integration` | `integration.?` |
| `integration_fw_run` | `sn_vul_int_fw_integration_run` | `integration_fw_run.?` |
| `integration_instance` | `sn_sec_int_impl` | `integration_instance.?` |
| `integration_run` | `sn_vul_integration_run` | `integration_run.?` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `package_id` | `sn_vul_app_package` | `package_id.?` |
| `product_model` | `cmdb_model` | `product_model.display_name` |
| `resolved_by` | `sys_user` | `resolved_by.name` |
| `security_team_contact` | `sys_user` | `security_team_contact.name` |
| `ttr_applied_rule` | `sn_sec_wf_ttr_rule` | `ttr_applied_rule.?` |
| `vulnerability` | `sn_vul_entry` | `vulnerability.classification` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_business_app` — via sn_vul_app_vulnerable_item.business_application -> cmdb_ci_business_app. Application and its owners
- `sn_vul_entry` — via sn_vul_app_vulnerable_item.vulnerability -> sn_vul_entry. The vulnerability
- `sn_vul_app_release` — via sn_vul_app_vulnerable_item.application_release -> sn_vul_app_release. Scanned application (not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Vulnerability Response plugin.
- Not a task and not a child of sn_vul_vulnerable_item. Query both tables for all vulnerabilities.
- Ownership comes from the application: business_application -> cmdb_ci_business_app. application_release is the scanned application (sn_vul_app_release, not curated).
- Remediation tasks for AVIs are in sn_vul_app_vulnerability, linked through sn_vul_app_m2m_vul_group_item (neither curated).
- The scanner drives the state, and the column is read-only on the form.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/application-vulnerability-response/avm-states.html
