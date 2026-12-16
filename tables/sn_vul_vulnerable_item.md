---
table: sn_vul_vulnerable_item
label: "Vulnerable Item"
extends: null
ancestors: []
group: security
display_field: number
release: brazil
kind: table
availability: plugin (Vulnerability Response)
sources:
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerable-item-fields.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerabillity-states.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr-detections-rt-vi-states.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr-rt-state-for-multi-grp-vi.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr_host_detections.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerability-groups.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/cj-discovered-items.html
---

# Vulnerable Item [`sn_vul_vulnerable_item`]

> **Plugin table:** created by the **[Vulnerability Response](../plugins/vulnerability-response.md)** plugin; not on a base instance.

**TL;DR:** A vulnerable item (VI, number prefix shown as VIT in the docs): one vulnerability found on one configuration item. Scanner integrations create and update VIs from detections; the VI carries the IT-facing work data (state, assignment group, risk score, remediation target). Query it to list open vulnerabilities per CI, per owning group or per vulnerability.

- Table name: `sn_vul_vulnerable_item`  |  Label: Vulnerable Item  |  Release: Brazil
- Class chain: `sn_vul_vulnerable_item`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vul_vulnerable_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True while the VI is open; false once it is Closed. Use it for open vs closed filters. |
| `age_closed` | Age closed | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Age of the VI at the moment it was last closed; reset to zero if the VI reopens. |
| `age_duration` | Age | glide_duration |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How long the VI has been open since it was last opened; zero while closed. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Person who remediates this VI, normally a member of assignment_group. |
| `assignment_group` | Assignment group | reference | `sys_user_group` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Group that owns remediation of this VI (usually an IT group chosen by an assignment rule, for example from the CI's support group). Not the CI's support_group itself. |
| `assignment_rule` | Assignment rule | reference | `sn_sec_wf_assign_rule` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Assignment rule (sn_sec_wf_assign_rule) that set assignment_group, when assignment_type is Rule. |
| `assignment_type` | Assignment type | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How assignment_group was set: 1 Rule, 2 Manual, 3 Recommendation (machine-learning suggestion), 4 Unassigned. |
| `auto_exception_rule` | Auto exception rule | reference | `sn_sec_exception_rule` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Exception rule (sn_sec_exception_rule) that deferred or excepted this VI automatically. |
| `backup_state` | Backup state | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Saved earlier state value, kept so the app can restore it (for example when a deferral ends). Internal; same values as state plus 0 New. |
| `backup_substate` | Backup substate | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Saved earlier substate value that goes with backup_state. Internal. |
| `business_criticality` | Business impact | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Business impact of the VI: 1 Critical, 2 High, 3 Non-critical (default). An input to the risk score; most likely derived from the CI or its services. |
| `change_approval` | Change approval | reference | `sn_sec_exception_change_approval` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Pending or past exception request (deferral, false positive, risk acceptance) for this VI and its approval trail (sn_sec_exception_change_approval). |
| `close_notes` | Close notes | multi_two_lines |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Free text written when the VI is closed. |
| `closed_at` | Closed | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the VI was closed. |
| `closed_by` | Closed by | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | User who closed the VI (often the VR system user when a scan closes it). |
| `cmdb_ci` | Configuration item | reference | `cmdb_ci` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CMDB configuration item the vulnerability was found on, after the scanner host was matched by CI lookup rules or IRE. The key for joins to cmdb_ci (owner, support group, class). |
| `comments` | Additional comments | journal_input |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Additional comments journal (customer-visible notes); stored in sys_journal_field. |
| `defer_count` | Deferral count | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How many times the VI has been deferred; filled by a daily job. |
| `defer_extend_count` | Extension count | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How many times a deferral on this VI was extended. |
| `description` | Description | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Longer description, usually taken from the vulnerability. |
| `dns` | DNS name | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | DNS name of the host as the scanner reported it; used to look up a CI when the source sends none. |
| `effort` | Remediation effort | reference | `sn_vul_remediation_effort` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Remediation effort (sn_vul_remediation_effort) that includes this VI. |
| `external_id` | External ID | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Identifier of this finding in the source system (most likely the scanner's own key). |
| `field_change_history` | Field change history | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Text record of the last tracked field change: field name with old and new value. Internal bookkeeping. |
| `field_change_time` | Field change time | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the change in field_change_history happened. |
| `first_found` | First found | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the source first detected this vulnerability on the CI (date only; see first_found_dt_tm). |
| `first_found_dt_tm` | First found | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the source first detected this vulnerability on the CI. |
| `has_impacted_services` | Has impacted services | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether impacted business services were calculated for this VI: pending, true (has services), false (none). |
| `ignore_date` | Deferral date | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the VI was deferred. |
| `ignore_expiration` | Until | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the deferral ends (date only; see ignore_expiration_dt_tm). |
| `ignore_expiration_dt_tm` | Until | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the deferral ends; the VI returns to its earlier state afterwards. |
| `ignore_expiration_for_risk_reduction` | Until date for Risk change | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date until which a risk reduction from compensating controls applies (date only). |
| `ignore_expiration_for_risk_reduction_dt_tm` | Until date for Risk change | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time until which a risk reduction from compensating controls applies; shown only when original_risk_score is set. |
| `ignore_reason` | Deferral notes | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Justification entered when the VI was deferred. |
| `ignored_by` | Deferred by | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | User who deferred the VI. |
| `in_effort` | In remediation effort | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | yes / no: whether the VI belongs to a remediation effort. |
| `installation` | Installation | reference | `cmdb_sam_sw_install` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Software installation record (cmdb_sam_sw_install) that makes the CI vulnerable, for VIs created from software matching. |
| `integration` | Integration | reference | `sn_sec_int_integration` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Third-party integration definition (sn_sec_int_integration, for example a Qualys, Tenable or Rapid7 connector) that produced the VI. |
| `integration_fw_run` | Integration fw run | reference | `sn_vul_int_fw_integration_run` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Run of the newer Vulnerability Response Integration Framework that last wrote this VI. |
| `integration_instance` | Integration instance | reference | `sn_sec_int_impl` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Configured instance of the integration (sn_sec_int_impl) that produced the VI. |
| `integration_run` | Integration run | reference | `sn_vul_integration_run` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Classic integration run (sn_vul_integration_run) that last wrote this VI. |
| `ip_address` | IP address | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | IP address of the host as reported by the scanner (plain string); used for CI lookup when no CI is sent. |
| `is_in_group` | In remediation task | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True when the VI belongs to an active remediation task (sn_vul_vulnerability) through sn_vul_m2m_vul_group_item. |
| `last_found` | Last found | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the source last detected this vulnerability (date only; see last_found_dt_tm). |
| `last_found_dt_tm` | Last found | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the source last detected this vulnerability. |
| `last_opened` | Last opened | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the VI was last opened or reopened (date only). |
| `last_opened_dt_tm` | Last opened | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the VI was last opened or reopened; the age is counted from here. |
| `last_state_changed_on` | State updated on | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time state last changed. |
| `last_updated_by_source` | Last updated by source | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Deprecated: last update time from the source. |
| `managed_by_vul` | Updated by group | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True when the VI's state was last set by its remediation task rather than on the VI itself. |
| `netbios` | NetBIOS name | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | NetBIOS name of the host as the scanner reported it; used for CI lookup when no CI is sent. |
| `number` | Number | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | VI number, the display value (docs call these VITs). |
| `opened_at` | Opened | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the VI record was opened. |
| `opened_by` | Opened by | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | User who created the VI (for imports, the integration's run-as user). |
| `original_risk_score` | Original risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Risk score before compensating controls lowered it; empty when no risk reduction applies. |
| `port` | Port | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Port the vulnerability was found on, from the first or last open detection. |
| `preferred_solution` | Preferred solution | reference | `sn_vul_solution` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Best available solution (sn_vul_solution), the one highest in the supersedence chain. Manual edits stay on the VI and are not overwritten by later imports. |
| `priority` | Priority | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Priority 1 Critical to 5 Planning, on the task-style scale. |
| `protocol` | Protocol | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Network protocol of the detection (for example tcp). |
| `remediation_commitment_dt_tm` | Remediation Commitment Date | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the remediation owner committed to fix the VI by. |
| `remediation_plan` |  Remediation Plan | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Text describing how the owner plans to remediate. |
| `reopened` | Reopened | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True if the VI was reopened after being closed. |
| `reopened_count` | Reopened Count | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How many times the VI went from Closed back to active. |
| `resolution_date` | Resolution date | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the VI was resolved (date only). |
| `resolution_dt_tm` | Resolution date | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time the VI was resolved. |
| `resolution_reason` | Resolution notes | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Resolution notes entered when the VI was resolved. |
| `resolved_by` | Resolved by | reference | `sys_user` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | User who resolved the VI. |
| `risk_rating` | Risk rating | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Risk bucket from risk_score: 1 Critical, 2 High, 3 Medium, 4 Low, 5 None. |
| `risk_score` | Risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Per-VI risk number computed by the risk calculators (severity, exploit data, asset and business criticality). Not the same as the vulnerability's severity or the solution's risk score. |
| `security_tags` | Security tags | glide_list | `sn_sec_cmn_security_tag` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Security tags (sn_sec_cmn_security_tag) applied to this VI, used for metadata and restricted access. |
| `short_description` | Short description | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | One-line summary, usually the vulnerability name. |
| `source` | Source | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Name of the scanner or source that reported the VI; read-only. |
| `source_risk_score` | Source risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Highest scanner-supplied score among the VI's detections. |
| `src_ci` | Discovered item (Infra) | reference | `sn_sec_cmn_src_ci` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | First discovered item (sn_sec_cmn_src_ci) linked to the VI: the scanner's host record, which may be matched or unmatched to the CMDB. |
| `ssl` | SSL | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether the detection was over SSL/TLS. |
| `state` | State | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | VI state: 1 Open, 2 Under Investigation, 10 Awaiting Implementation, 11 In Review, 12 Deferred, 101 Resolved, 3 Closed. |
| `state_inheritance_count` | State inherited | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Internal counter of how often the state was set from a remediation task. |
| `status` | Source status | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Status of the finding as the source reports it (free text, for example Active or Fixed). |
| `substate` | Reason | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Reason that goes with the state, mainly for Closed and Deferred (Fixed, False Positive, Risk Accepted, Stale, CI Decommissioned ...). See notes for the full list; only state-independent values are inlined. |
| `sw_vulnerability` | Vulnerable software | reference | `sn_vul_software` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Vulnerable software (CPE) record, sn_vul_software, matched for this VI. |
| `times_found` | Times found | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How many times the source has detected this vulnerability on the CI. |
| `ttr_applied_rule` | Remediation target rule | reference | `sn_sec_wf_ttr_rule` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Remediation target rule (sn_sec_wf_ttr_rule) that set ttr_target_date. |
| `ttr_status` | Remediation status | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Status against the remediation target: no_target, in_flight, approaching, target_met, past_due (label 'Target Missed'). |
| `ttr_target_date` | Remediation target | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date and time by which the VI should be remediated, from the remediation target rule (the VR 'SLA'). |
| `vulnerability` | Vulnerability | reference | `sn_vul_entry` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | The vulnerability (sn_vul_entry or a subclass such as sn_vul_nvd_entry or sn_vul_third_party_entry) this VI is an instance of. |
| `work_notes` | Work notes | journal_input |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Internal work notes journal; stored in sys_journal_field. |
| `deployment_scheduled` | Patch scheduled date | glide_date_time |  | instance, plugin: [Vulnerability Response Patch Orchestration](../plugins/vulnerability-patch-orchestration.md) | When the patch is scheduled for this item. |
| `preferred_patch_update` | Preferred patch | reference | `sn_patch_dm_update` | instance, plugin: [Vulnerability Response Patch Orchestration](../plugins/vulnerability-patch-orchestration.md) | Preferred patch for this item. |

## Inherited columns available on `sn_vul_vulnerable_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vul_vulnerable_item`.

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

### Choice values for `sn_vul_vulnerable_item.assignment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Rule |
| `2` | Manual |
| `3` | Recommendation |
| `4` | Unassigned |

### Choice values for `sn_vul_vulnerable_item.backup_state`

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

### Choice values for `sn_vul_vulnerable_item.business_criticality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Non-critical |

### Choice values for `sn_vul_vulnerable_item.has_impacted_services`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `pending` | Pending |
| `true` | Has services |
| `false` | Does not have services |

### Choice values for `sn_vul_vulnerable_item.in_effort`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `sn_vul_vulnerable_item.priority`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Moderate |
| `4` | 4 - Low |
| `5` | 5 - Planning |

### Choice values for `sn_vul_vulnerable_item.risk_rating`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vul_vulnerable_item.state`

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

### Choice values for `sn_vul_vulnerable_item.substate`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `6` | Stale |
| `7` | Invalid |
| `8` | CI Decommissioned |
| `41` | Excluded |

### Choice values for `sn_vul_vulnerable_item.ttr_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_target` | No Target |
| `in_flight` | In-flight |
| `approaching` | Approaching Target |
| `target_met` | Target Met |
| `past_due` | Target Missed |

## Outgoing references from `sn_vul_vulnerable_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `assignment_rule` | `sn_sec_wf_assign_rule` | `assignment_rule.?` |
| `auto_exception_rule` | `sn_sec_exception_rule` | `auto_exception_rule.?` |
| `change_approval` | `sn_sec_exception_change_approval` | `change_approval.?` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `effort` | `sn_vul_remediation_effort` | `effort.?` |
| `ignored_by` | `sys_user` | `ignored_by.name` |
| `installation` | `cmdb_sam_sw_install` | `installation.display_name` |
| `integration` | `sn_sec_int_integration` | `integration.?` |
| `integration_fw_run` | `sn_vul_int_fw_integration_run` | `integration_fw_run.?` |
| `integration_instance` | `sn_sec_int_impl` | `integration_instance.?` |
| `integration_run` | `sn_vul_integration_run` | `integration_run.?` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `preferred_solution` | `sn_vul_solution` | `preferred_solution.number` |
| `resolved_by` | `sys_user` | `resolved_by.name` |
| `security_tags` | `sn_sec_cmn_security_tag` | comma-separated sys_ids; split then join |
| `src_ci` | `sn_sec_cmn_src_ci` | `src_ci.?` |
| `sw_vulnerability` | `sn_vul_software` | `sw_vulnerability.?` |
| `ttr_applied_rule` | `sn_sec_wf_ttr_rule` | `ttr_applied_rule.?` |
| `vulnerability` | `sn_vul_entry` | `vulnerability.classification` |
| `preferred_patch_update` | `sn_patch_dm_update` | `preferred_patch_update.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_vul_vulnerable_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_vul_detection` | `vulnerable_item` | `sn_vul_vulnerable_item` |
| `sn_vul_m2m_vul_group_item` | `sn_vul_vulnerable_item` | `sn_vul_vulnerable_item` |

## Related tables and join paths

- `sn_vul_entry` — via sn_vul_vulnerable_item.vulnerability -> sn_vul_entry. The vulnerability (CVE, scanner QID/plugin); severity and CVSS live here. Subclasses sn_vul_nvd_entry and sn_vul_third_party_entry.
- `cmdb_ci` — via sn_vul_vulnerable_item.cmdb_ci -> cmdb_ci. Affected CI: class, owner, support group, business criticality
- `sn_vul_detection` — via sn_vul_detection.vulnerable_item -> sn_vul_vulnerable_item. Raw scanner detections behind the VI (port, proof, first/last found)
- `sn_vul_vulnerability` — via sn_vul_m2m_vul_group_item.sn_vul_vulnerable_item -> sn_vul_vulnerable_item and sn_vul_m2m_vul_group_item.sn_vul_vulnerability -> sn_vul_vulnerability. Remediation task(s) the VI is grouped into; no direct column on the VI
- `sys_user_group` — via sn_vul_vulnerable_item.assignment_group -> sys_user_group. Remediation owner group
- `sys_user` — via sn_vul_vulnerable_item.assigned_to -> sys_user. Remediation owner; also opened_by, closed_by, resolved_by, ignored_by
- `sn_vul_solution` — via sn_vul_vulnerable_item.preferred_solution -> sn_vul_solution. Best known fix (patch, workaround)
- `sn_sec_cmn_src_ci` — via sn_vul_vulnerable_item.src_ci -> sn_sec_cmn_src_ci. Discovered item: the scanner's host record and its CI match state (not curated)
- `cmdb_sam_sw_install` — via sn_vul_vulnerable_item.installation -> cmdb_sam_sw_install. Software installation that is vulnerable (software-based VIs)
- `change_request` — via sn_vul_m2m_vg_change_request.sn_vul_vulnerability -> sn_vul_vulnerability, .change_request -> change_request. Changes raised for the VI's remediation task (not curated M2M)
- `sn_vul_remediation_effort` — via sn_vul_vulnerable_item.effort -> sn_vul_remediation_effort. Remediation effort (campaign) the VI belongs to (not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Vulnerability Response plugin.
- Not a task: on Brazil with VR 30.10.4 sn_vul_vulnerable_item extends nothing (sys_db_object super_class empty), yet it has its own number, state, assignment_group, assigned_to, work_notes, comments and a sys_class_name column (label 'SecOps task type'). It does not appear in task, task_ci or task_sla queries.
- Data model chain: sn_vul_entry (the vulnerability, e.g. a CVE or a scanner QID/plugin) <- sn_vul_vulnerable_item.vulnerability; sn_vul_detection.vulnerable_item -> VI (one VI collects one or more scanner detections, deduplicated by detection key); remediation tasks (sn_vul_vulnerability, extends task) group VIs through the M2M table sn_vul_m2m_vul_group_item (columns sn_vul_vulnerability, sn_vul_vulnerable_item). The VI has NO reference column to its remediation task; is_in_group only says whether one exists. A VI can sit in several remediation tasks; the docs describe a precedence rule that sets the VI state from the most advanced task state.
- cmdb_ci vs src_ci: cmdb_ci is the CMDB configuration item the finding is on after CI lookup rules or IRE matched the scanner host; join it to cmdb_ci for owner, support group and class. src_ci points at the discovered item (sn_sec_cmn_src_ci), the scanner's own host record with source ID, IP, DNS and the match state (matched, unmatched, reclassified, CI decommissioned). When a host is not matched, VR can create a placeholder CI in sn_sec_cmn_unmatched_ci (extends cmdb_ci_hardware), so cmdb_ci may point at an 'Unmatched CI' rather than a real server (most likely; table found on the instance, behaviour per docs on unmatched discovered items).
- Ownership: the VI has its own assignment_group / assigned_to (the remediation owner, normally an IT group set by assignment rules, assignment_type says how). That is not the same as the CI's support_group / owned_by / managed_by; read both. The remediation task carries its own assignment_group (inherited from task).
- State values (integer): 1 Open, 2 Under Investigation, 10 Awaiting Implementation, 11 In Review, 12 Deferred, 101 Resolved, 3 Closed. Open = active = true: every state except Closed, judging by dictionary hints that define active as non-closed (Deferred and Resolved included; not checked in data). Use active for open vs closed. Detections drive closure: when all detections of a VI are closed by the scanner the VI goes to Closed with substate Fixed, and a closed VI (substate Fixed, Stale or CI Decommissioned) reopens when a new matching detection arrives (reopened, reopened_count).
- Deferral and exceptions: Deferred (12) is the exception state. ignore_date, ignore_expiration(_dt_tm), ignore_reason, ignored_by record the deferral; change_approval points at the approval request (sn_sec_exception_change_approval) and auto_exception_rule at an exception rule that deferred it automatically. Substate explains why (Risk Accepted, False Positive, Mitigating Control in Place ...).
- Full list in sys_choice (name sn_vul_vulnerable_item, element substate; most entries depend on state, so only the four state-independent ones are inlined here): 1 Result Invalid, 4 Fixed, 5 Cancelled, 16 Fixed with Exceptions (state 3 Closed); 2 Risk Accepted, 21 Awaiting Maintenance Window, 23 Fix Unavailable, 25 Mitigating Control in Place, 26 Other (state 12 Deferred); 22 False Positive (Deferred or Closed); 31 Patch Scheduled, 32 Patch Not Scheduled, 33 Patch Scheduled (Missing Target Date) (state 10 Awaiting Implementation); 6 Stale, 7 Invalid, 8 CI Decommissioned, 41 Excluded (no state dependency).
- Risk vs severity: severity is a property of the vulnerability (sn_vul_entry.normalized_severity, CVSS scores, source severity) and is the same on every CI. risk_score / risk_rating are per VI, computed by the risk calculators from severity plus asset and exploit factors (business_criticality, exploit flags); source_risk_score is the scanner's own score. Sort work by risk_score, report on severity through vulnerability.
- Date pairs: first_found / last_found / last_opened / ignore_expiration / resolution_date exist as date-only columns and as *_dt_tm date-time columns. The date-time variants are the newer ones (most likely the ones the app maintains now); check both on an older instance.
- Number prefix: the docs call VIs 'VITs'; the prefix itself was not read from the instance (sys_number not exported).
- Checked instance (Brazil Patch 2 PDI): 10,015 rows after the Vulnerability Response demo data was loaded (2026-12-15).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerable-item-fields.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerabillity-states.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr-detections-rt-vi-states.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr-rt-state-for-multi-grp-vi.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr_host_detections.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerability-groups.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/cj-discovered-items.html
