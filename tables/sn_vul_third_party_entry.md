---
table: sn_vul_third_party_entry
label: "Third-Party Vulnerability Entry"
extends: sn_vul_entry
ancestors: [sn_vul_entry]
group: security
display_field: classification
release: brazil
kind: table
availability: plugin (Vulnerability Response)
sources:
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr_host_detections.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/c_NVDAndCWEDataImport.html
---

# Third-Party Vulnerability Entry [`sn_vul_third_party_entry`]

> **Plugin table:** created by the **[Vulnerability Response](../plugins/vulnerability-response.md)** plugin; not on a base instance.

**TL;DR:** A vulnerability as defined by a scanner or other third-party source (for example a Qualys QID, Tenable plugin or Rapid7 vulnerability), with its own ID in id and links to the CVEs it covers. Extends sn_vul_entry. Scanner VIs usually reference rows of this class.

- Table name: `sn_vul_third_party_entry`  |  Label: Third-Party Vulnerability Entry  |  Release: Brazil
- Class chain: `sn_vul_third_party_entry` → `sn_vul_entry`
- Display field: `classification` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vul_third_party_entry`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `category` | Category | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Scanner's own category for the vulnerability. |
| `cve_id` | CVE entry | reference | `sn_vul_nvd_entry` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Main CVE (sn_vul_nvd_entry) this scanner vulnerability refers to. |
| `cves_list` | CVEs | glide_list | `sn_vul_nvd_entry` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | All CVEs this scanner vulnerability covers (list of sn_vul_nvd_entry). |
| `product` | Product | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Affected software product. |
| `safe_check` | Safe check | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether the scanner can test for the vulnerability safely (without disruption). |
| `vendor` | Vendor | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Vendor of the affected software. |

## Inherited columns available on `sn_vul_third_party_entry`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vul_third_party_entry`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `access_complexity` | string |  | `sn_vul_entry` |
| `access_vector` | string |  | `sn_vul_entry` |
| `active` | boolean |  | `sn_vul_entry` |
| `active_exploit` | string |  | `sn_vul_entry` |
| `active_nd_vis` | integer |  | `sn_vul_entry` |
| `authentication` | string |  | `sn_vul_entry` |
| `automatable` | string |  | `sn_vul_entry` |
| `availability_impact` | string |  | `sn_vul_entry` |
| `business_application` | reference | `cmdb_ci_business_app` | `sn_vul_entry` |
| `business_applications` | glide_list | `cmdb_ci_business_app` | `sn_vul_entry` |
| `cisa_exists` | boolean |  | `sn_vul_entry` |
| `classification` | string |  | `sn_vul_entry` |
| `classification_rule` | reference | `sn_sec_wf_classification_rule` | `sn_vul_entry` |
| `classification_type` | string |  | `sn_vul_entry` |
| `collateral_damage_potential` | string |  | `sn_vul_entry` |
| `confidentiality_impact` | string |  | `sn_vul_entry` |
| `count_active_vi` | integer |  | `sn_vul_entry` |
| `cwe_id` | reference | `sn_vul_cwe` | `sn_vul_entry` |
| `date_published` | glide_date |  | `sn_vul_entry` |
| `due_date` | glide_date |  | `sn_vul_entry` |
| `easily_exploitable` | boolean |  | `sn_vul_entry` |
| `epss_last_date_modified` | glide_date |  | `sn_vul_entry` |
| `epss_percentile` | decimal |  | `sn_vul_entry` |
| `epss_score` | decimal |  | `sn_vul_entry` |
| `exploit` | string |  | `sn_vul_entry` |
| `exploit_attack_vector` | string |  | `sn_vul_entry` |
| `exploit_skill_level` | string |  | `sn_vul_entry` |
| `exploitability` | string |  | `sn_vul_entry` |
| `exploitation` | string |  | `sn_vul_entry` |
| `id` | string |  | `sn_vul_entry` |
| `integration_fw_run` | reference | `sn_vul_int_fw_integration_run` | `sn_vul_entry` |
| `integration_run` | reference | `sn_vul_integration_run` | `sn_vul_entry` |
| `integrity_impact` | string |  | `sn_vul_entry` |
| `is_severity_recasted` | boolean |  | `sn_vul_entry` |
| `justification_notes` | journal_input |  | `sn_vul_entry` |
| `last_modified` | glide_date |  | `sn_vul_entry` |
| `malware_kit` | string |  | `sn_vul_entry` |
| `max_risk_score` | integer |  | `sn_vul_entry` |
| `name` | string |  | `sn_vul_entry` |
| `normalized_severity` | integer |  | `sn_vul_entry` |
| `percent_nd_vi_complete` | percent_complete |  | `sn_vul_entry` |
| `percent_vi_complete` | percent_complete |  | `sn_vul_entry` |
| `preferred_solution` | reference | `sn_vul_solution` | `sn_vul_entry` |
| `public_exploit` | string |  | `sn_vul_entry` |
| `ransomware` | boolean |  | `sn_vul_entry` |
| `recalculate_flag` | boolean |  | `sn_vul_entry` |
| `remediation_level` | string |  | `sn_vul_entry` |
| `remediation_type` | string |  | `sn_vul_entry` |
| `report_confidence` | string |  | `sn_vul_entry` |
| `risk_rating` | integer |  | `sn_vul_entry` |
| `risk_reduction` | boolean |  | `sn_vul_entry` |
| `risk_score` | integer |  | `sn_vul_entry` |
| `score` | decimal |  | `sn_vul_entry` |
| `score_generated` | glide_date |  | `sn_vul_entry` |
| `security_requirements_ar` | string |  | `sn_vul_entry` |
| `security_requirements_cr` | string |  | `sn_vul_entry` |
| `security_requirements_ir` | string |  | `sn_vul_entry` |
| `service` | reference | `cmdb_ci_service` | `sn_vul_entry` |
| `services` | glide_list | `cmdb_ci_service` | `sn_vul_entry` |
| `software_raw` | string |  | `sn_vul_entry` |
| `solution` | html |  | `sn_vul_entry` |
| `solution_type` | integer |  | `sn_vul_entry` |
| `source` | string |  | `sn_vul_entry` |
| `source_instance` | reference | `sn_sec_int_impl` | `sn_vul_entry` |
| `source_normalized_severity` | integer |  | `sn_vul_entry` |
| `source_pci` | boolean |  | `sn_vul_entry` |
| `source_pci_severity` | integer |  | `sn_vul_entry` |
| `source_risk_rating` | integer |  | `sn_vul_entry` |
| `source_risk_score` | decimal |  | `sn_vul_entry` |
| `source_severity` | integer |  | `sn_vul_entry` |
| `status_updated_on` | glide_date_time |  | `sn_vul_entry` |
| `stig_severity` | string |  | `sn_vul_entry` |
| `summary` | string |  | `sn_vul_entry` |
| `target_distribution` | string |  | `sn_vul_entry` |
| `technical_impact` | string |  | `sn_vul_entry` |
| `temporal_score` | decimal |  | `sn_vul_entry` |
| `threat` | html |  | `sn_vul_entry` |
| `total_nd_vis` | integer |  | `sn_vul_entry` |
| `total_vis` | integer |  | `sn_vul_entry` |
| `v2_base_severity` | string |  | `sn_vul_entry` |
| `v2_exploitability_subscore` | decimal |  | `sn_vul_entry` |
| `v2_impact_subscore` | decimal |  | `sn_vul_entry` |
| `v2_vector_string` | string |  | `sn_vul_entry` |
| `v3_attack_complexity` | string |  | `sn_vul_entry` |
| `v3_attack_vector` | string |  | `sn_vul_entry` |
| `v3_availability_impact` | string |  | `sn_vul_entry` |
| `v3_base_score` | decimal |  | `sn_vul_entry` |
| `v3_base_severity` | string |  | `sn_vul_entry` |
| `v3_confidentiality_impact` | string |  | `sn_vul_entry` |
| `v3_exploit_code_maturity` | string |  | `sn_vul_entry` |
| `v3_exploitability_subscore` | decimal |  | `sn_vul_entry` |
| `v3_impact_subscore` | decimal |  | `sn_vul_entry` |
| `v3_integrity_impact` | string |  | `sn_vul_entry` |
| `v3_privileges_required` | string |  | `sn_vul_entry` |
| `v3_remediation_level` | string |  | `sn_vul_entry` |
| `v3_report_confidence` | string |  | `sn_vul_entry` |
| `v3_scope_change` | string |  | `sn_vul_entry` |
| `v3_temporal_score` | decimal |  | `sn_vul_entry` |
| `v3_user_interaction` | string |  | `sn_vul_entry` |
| `v3_vector_string` | string |  | `sn_vul_entry` |
| `v4_attack_complexity` | string |  | `sn_vul_entry` |
| `v4_attack_requirements` | string |  | `sn_vul_entry` |
| `v4_attack_vector` | string |  | `sn_vul_entry` |
| `v4_automatable` | string |  | `sn_vul_entry` |
| `v4_base_score` | decimal |  | `sn_vul_entry` |
| `v4_base_severity` | string |  | `sn_vul_entry` |
| `v4_env_attack_complexity` | string |  | `sn_vul_entry` |
| `v4_env_attack_requirements` | string |  | `sn_vul_entry` |
| `v4_env_attack_vector` | string |  | `sn_vul_entry` |
| `v4_env_availability_requirement` | string |  | `sn_vul_entry` |
| `v4_env_confidentiality_requirement` | string |  | `sn_vul_entry` |
| `v4_env_integrity_requirement` | string |  | `sn_vul_entry` |
| `v4_env_privileges_required` | string |  | `sn_vul_entry` |
| `v4_env_user_interaction` | string |  | `sn_vul_entry` |
| `v4_env_vul_sub_sys_availability_impact` | string |  | `sn_vul_entry` |
| `v4_env_vul_sub_sys_confidentiality_impact` | string |  | `sn_vul_entry` |
| `v4_env_vul_sub_sys_integrity_impact` | string |  | `sn_vul_entry` |
| `v4_env_vul_sys_availability_impact` | string |  | `sn_vul_entry` |
| `v4_env_vul_sys_confidentiality_impact` | string |  | `sn_vul_entry` |
| `v4_env_vul_sys_integrity_impact` | string |  | `sn_vul_entry` |
| `v4_exploit_maturity` | string |  | `sn_vul_entry` |
| `v4_privileges_required` | string |  | `sn_vul_entry` |
| `v4_provider_urgency` | string |  | `sn_vul_entry` |
| `v4_recovery` | string |  | `sn_vul_entry` |
| `v4_safety` | string |  | `sn_vul_entry` |
| `v4_user_interaction` | string |  | `sn_vul_entry` |
| `v4_value_density` | string |  | `sn_vul_entry` |
| `v4_vector_string` | string |  | `sn_vul_entry` |
| `v4_vul_response_effort` | string |  | `sn_vul_entry` |
| `v4_vul_sub_sys_availability_impact` | string |  | `sn_vul_entry` |
| `v4_vul_sub_sys_confidentiality_impact` | string |  | `sn_vul_entry` |
| `v4_vul_sub_sys_integrity_impact` | string |  | `sn_vul_entry` |
| `v4_vul_sys_availability_impact` | string |  | `sn_vul_entry` |
| `v4_vul_sys_confidentiality_impact` | string |  | `sn_vul_entry` |
| `v4_vul_sys_integrity_impact` | string |  | `sn_vul_entry` |
| `vulnerability_status` | string |  | `sn_vul_entry` |
| `queue_patch_rollup` | boolean |  | `sn_vul_entry` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `sn_vul_third_party_entry` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cve_id` | `sn_vul_nvd_entry` | `cve_id.classification` |
| `cves_list` | `sn_vul_nvd_entry` | comma-separated sys_ids; split then join |
| `business_application` | `cmdb_ci_business_app` | `business_application.name` |
| `business_applications` | `cmdb_ci_business_app` | comma-separated sys_ids; split then join |
| `classification_rule` | `sn_sec_wf_classification_rule` | `classification_rule.?` |
| `cwe_id` | `sn_vul_cwe` | `cwe_id.?` |
| `integration_fw_run` | `sn_vul_int_fw_integration_run` | `integration_fw_run.?` |
| `integration_run` | `sn_vul_integration_run` | `integration_run.?` |
| `preferred_solution` | `sn_vul_solution` | `preferred_solution.number` |
| `service` | `cmdb_ci_service` | `service.name` |
| `services` | `cmdb_ci_service` | comma-separated sys_ids; split then join |
| `source_instance` | `sn_sec_int_impl` | `source_instance.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_vul_third_party_entry` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_si_incident` | `vulnerability` | `sn_vul_entry` |
| `sn_vul_app_vulnerable_item` | `vulnerability` | `sn_vul_entry` |
| `sn_vul_detection` | `vulnerability` | `sn_vul_entry` |
| `sn_vul_remediation_task` | `sn_vul_entry` | `sn_vul_entry` |
| `sn_vul_vulnerability` | `sn_vul_entry` | `sn_vul_entry` |
| `sn_vul_vulnerable_item` | `vulnerability` | `sn_vul_entry` |

## Related tables and join paths

- `sn_vul_entry` — via sn_vul_third_party_entry extends sn_vul_entry. Inherited severity, CVSS and exploit columns
- `sn_vul_nvd_entry` — via sn_vul_third_party_entry.cve_id -> sn_vul_nvd_entry. CVE this scanner vulnerability maps to
- `sn_vul_vulnerable_item` — via sn_vul_vulnerable_item.vulnerability -> sn_vul_entry (row of class sn_vul_third_party_entry). Findings for this scanner vulnerability

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Vulnerability Response plugin.
- One scanner vulnerability can cover several CVEs: cve_id holds one CVE, cves_list all of them, and sn_vul_m2m_entry_cve is the M2M form. To report by CVE, go VI -> vulnerability (third-party entry) -> CVE.
- Written by scanner integrations when they import their knowledge base; users rarely create rows.
- Display field inherited from sn_vul_entry; see the display-field note there.
- Checked instance (Brazil Patch 2 PDI): 10 rows after the Vulnerability Response demo data was loaded (2026-12-15).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vr_host_detections.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/c_NVDAndCWEDataImport.html
