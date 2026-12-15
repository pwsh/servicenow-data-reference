---
table: sn_vul_detection
label: "Vulnerable Item Detection"
extends: null
ancestors: []
group: security
display_field: number
release: brazil
kind: table
availability: plugin (Vulnerability Response)
sources:
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr_host_detections.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr-detections-rt-vi-states.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerable-item-fields.html
---

# Vulnerable Item Detection [`sn_vul_detection`]

> **Plugin table:** created by the **[Vulnerability Response](../plugins/vulnerability-response.md)** plugin; not on a base instance.

**TL;DR:** A detection: one occurrence of a vulnerability on a host exactly as a scanner reported it (port, protocol, proof, first and last found, scanner status). Detections are rolled up into vulnerable items; query this table to see the raw scanner evidence behind a VI or to audit what an import changed.

- Table name: `sn_vul_detection`  |  Label: Vulnerable Item Detection  |  Release: Brazil
- Class chain: `sn_vul_detection`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vul_detection`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cmdb_ci` | Configuration item | reference | `cmdb_ci` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CMDB configuration item the detection was matched to. |
| `confirmed` | Confirmed | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether the scanner reports the finding as confirmed rather than potential (most likely the Qualys-style confirmed/potential flag). |
| `detection_key` | Detection key | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Hashed combination of the attributes that identify this detection uniquely; used to match re-imports and pair detections with a VI. |
| `detection_method` | Detection method | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How the scanner detected the finding, as reported by the source. |
| `dns` | DNS name | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | DNS name of the scanned host. |
| `first_found` | First found | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the scanner first found this detection on the host. |
| `fixed_version` | Fixed version | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Software version that fixes the issue, when the scanner reports one. |
| `import_q_entry` | Import queue entry | reference | `sn_vul_ds_import_q_entry` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Import queue entry (classic integrations) the detection came from. |
| `import_q_entry_v2` | Import queue entry V2 | reference | `sn_vul_int_fw_ds_import_q_entry` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Import queue entry of the newer integration framework the detection came from. |
| `integration_fw_run` | Integration run | reference | `sn_vul_int_fw_integration_run` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Integration framework run that imported the detection. |
| `integration_instance` | Integration instance | reference | `sn_sec_int_impl` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Configured integration instance (sn_sec_int_impl) that imported the detection. |
| `integration_run` | Integration run | reference | `sn_vul_integration_run` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Classic integration run that imported the detection. |
| `ip_address` | IP address | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | IP address of the scanned host (plain string). |
| `is_disabled` | Is disabled | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Scanner-side flag that the detection is disabled (inferred from the name). |
| `is_ignored` | Is ignored | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Scanner-side flag that the detection is ignored (inferred from the name). |
| `last_found` | Last found | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the scanner last found this detection. |
| `last_opened` | Last opened | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When this detection was last opened or reopened. |
| `netbios` | NetBIOS name | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | NetBIOS name of the scanned host. |
| `number` | Number | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Detection number, the display value. |
| `port` | Port | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Port the finding was detected on. |
| `proof` | Proof | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Evidence text the scanner returned (HTML). |
| `protocol` | Protocol | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Network protocol of the detection. |
| `sn_vul_cmn_auto_exclusion_rule` | Exclusion rule | reference | `sn_vul_cmn_auto_exclusion_rule` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Exclusion rule (sn_vul_cmn_auto_exclusion_rule) that matched this detection, so it is excluded from normal processing. |
| `solution` | Solution | reference | `sn_vul_solution` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Solution record linked to the detection. |
| `solution_summary` | Solution summary | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Short fix text from the scanner. |
| `source` | Source | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Name of the scanner that reported the detection. |
| `source_detection_score` | Source detection score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Score the scanner assigned to this detection; the VI keeps the highest as source_risk_score. |
| `source_severity` | Source severity | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Severity as the scanner states it (scanner's own scale, string). |
| `source_status` | Source status | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Raw status from the scanner (for example active, fixed, reopened). |
| `source_type` | Source type | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Type of finding as the scanner classifies it (scanner-specific). |
| `src_ci` | Discovered item | reference | `sn_sec_cmn_src_ci` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Discovered item (sn_sec_cmn_src_ci) the detection belongs to. |
| `ssl` | SSL | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether the detection was over SSL/TLS. |
| `status` | Status | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Detection status: 0 Open, 1 Closed, 2 Stale, 3 Invalid, 4 CI Decommissioned. |
| `times_found` | Times found | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | How many scans have found this detection. |
| `validated_in_runtime` | Validated in runtime | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | yes / no: whether the finding was confirmed at runtime by the source (most likely a runtime or agent validation flag). |
| `vulnerability` | Vulnerability | reference | `sn_vul_entry` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Vulnerability (sn_vul_entry family) the detection reports. |
| `vulnerable_item` | Vulnerable item | reference | `sn_vul_vulnerable_item` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Vulnerable item this detection is paired with. |

## Inherited columns available on `sn_vul_detection`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vul_detection`.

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

### Choice values for `sn_vul_detection.status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `3` | Invalid |
| `0` | Open |
| `1` | Closed |
| `2` | Stale |
| `4` | CI Decommissioned |

### Choice values for `sn_vul_detection.validated_in_runtime`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

## Outgoing references from `sn_vul_detection` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `import_q_entry` | `sn_vul_ds_import_q_entry` | `import_q_entry.?` |
| `import_q_entry_v2` | `sn_vul_int_fw_ds_import_q_entry` | `import_q_entry_v2.?` |
| `integration_fw_run` | `sn_vul_int_fw_integration_run` | `integration_fw_run.?` |
| `integration_instance` | `sn_sec_int_impl` | `integration_instance.?` |
| `integration_run` | `sn_vul_integration_run` | `integration_run.?` |
| `sn_vul_cmn_auto_exclusion_rule` | `sn_vul_cmn_auto_exclusion_rule` | `sn_vul_cmn_auto_exclusion_rule.?` |
| `solution` | `sn_vul_solution` | `solution.number` |
| `src_ci` | `sn_sec_cmn_src_ci` | `src_ci.?` |
| `vulnerability` | `sn_vul_entry` | `vulnerability.classification` |
| `vulnerable_item` | `sn_vul_vulnerable_item` | `vulnerable_item.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_vul_vulnerable_item` — via sn_vul_detection.vulnerable_item -> sn_vul_vulnerable_item. VI the detection rolls up to
- `sn_vul_entry` — via sn_vul_detection.vulnerability -> sn_vul_entry. Vulnerability reported by the scanner
- `cmdb_ci` — via sn_vul_detection.cmdb_ci -> cmdb_ci. Matched CMDB CI
- `sn_vul_solution` — via sn_vul_detection.solution -> sn_vul_solution. Solution the scanner suggested
- `sn_sec_cmn_src_ci` — via sn_vul_detection.src_ci -> sn_sec_cmn_src_ci. Discovered item (scanner host record, not curated)
- `sn_vul_integration_run` — via sn_vul_detection.integration_run -> sn_vul_integration_run. Classic import run that wrote the row (not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Vulnerability Response plugin.
- Not a task and extends nothing. Written only by scanner integrations (Qualys, Tenable, Rapid7, Microsoft Defender and others); per the docs detections are opened and closed only by scanner data, never by users.
- Detection -> VI: vulnerable_item points at the VI the detection is paired with. Several detections (for example the same vulnerability on different ports) can collapse into one VI; detection_key is the hashed set of attributes used for that matching. If no VI matches, the import creates one.
- status is NOT the VI state scale: 0 Open, 1 Closed, 2 Stale, 3 Invalid, 4 CI Decommissioned. When every detection of a VI is closed, the VI closes as Fixed; a new open detection for a closed VI (Fixed, Stale, CI Decommissioned) reopens it.
- cmdb_ci / src_ci have the same meaning as on the VI: CMDB CI after matching, and the discovered item (scanner host record).
- Two import pipelines exist side by side: import_q_entry / integration_run belong to the classic integrations, import_q_entry_v2 / integration_fw_run to the newer Vulnerability Response Integration Framework. One of each pair is usually empty.
- Checked instance: table exists, 0 rows.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr_host_detections.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr-detections-rt-vi-states.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerable-item-fields.html
