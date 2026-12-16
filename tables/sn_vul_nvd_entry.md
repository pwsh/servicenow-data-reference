---
table: sn_vul_nvd_entry
label: "National Vulnerability Database Entry"
extends: sn_vul_entry
ancestors: [sn_vul_entry]
group: security
display_field: classification
release: brazil
kind: table
availability: plugin (Central Vulnerability Database)
sources:
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/nvd-vuln-integration.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/c_NVDAndCWEDataImport.html
---

# National Vulnerability Database Entry [`sn_vul_nvd_entry`]

> **Plugin table:** created by the **[Central Vulnerability Database](../plugins/vulnerability-response.md)** plugin; not on a base instance.

**TL;DR:** A CVE as published in the NIST National Vulnerability Database, plus CISA KEV and threat enrichment. Extends sn_vul_entry, so the CVE ID is in id and the CVSS scores, severity and exploit flags are the inherited columns. Query it for CVE lookups or to see which scanner vulnerabilities map to a CVE.

- Table name: `sn_vul_nvd_entry`  |  Label: National Vulnerability Database Entry  |  Release: Brazil
- Class chain: `sn_vul_nvd_entry` → `sn_vul_entry`
- Display field: `classification` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vul_nvd_entry`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cisa_required_action` | CISA required action | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Action CISA requires for this KEV entry. |
| `cisa_vul_name` | CISA vulnerability name | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Vulnerability name used in the CISA KEV catalogue. |
| `cna` | CNA (CVE Naming Authority) | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVE Numbering Authority that assigned the CVE. |
| `cna_score` | CNA score | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | First CVSS score given by the CNA that created the CVE. |
| `cvd_list` | CVDs | glide_list | `sn_vul_nvd_entry` | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Other CVE records in the Central Vulnerability Database merged into or linked with this one (list). |
| `dark_web_mentions` | Dark web mentions | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | True when threat feeds report dark web mentions of the CVE. |
| `date_added` | Date added | glide_date |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Date CISA added the CVE to the KEV catalogue. |
| `first_known_exploit_date` | First known exploit date | glide_date_time |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Date the first exploitation of the CVE became known. |
| `malwares` | Malwares | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Malware families associated with the CVE (text). |
| `manual_ingestion_cvd_attributes` | Manual Ingestion CVD Attributes | reference | `sn_vul_manual_ingestion_cvd_attributes` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Attributes supplied through manual ingestion (sn_vul_manual_ingestion_cvd_attributes). |
| `mitre_techniques` | MITRE Techniques | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | MITRE ATT&CK techniques associated with the CVE (text). |
| `patch_available` | Patch Available | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | True when a patch is known to exist. |
| `poc_available` | PoC available | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | True when a proof-of-concept exploit is known. |
| `product` | Product | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Product name as listed by CISA. |
| `references` | Vulnerabilty references | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Reference links for the CVE (text). |
| `remediation_status` | Remediation status | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Status of handling this CVE: 1 Open, 2 In review, 3 Mitigated/Patched, 4 Closed. |
| `sources` | Sources | glide_list | `sn_sec_int_integration` | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Integrations (sn_sec_int_integration) that supplied data for this CVE (list). |
| `threat_actors` | Threat Actors | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Threat actors associated with the CVE (text). |
| `vendor_project` | Vendor/Project | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Vendor or project name as listed by CISA. |
| `zero_day` | Is zero day | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | True when the CVE is flagged as a zero-day. |

## Inherited columns available on `sn_vul_nvd_entry`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vul_nvd_entry`.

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

### Choice values for `sn_vul_nvd_entry.remediation_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Open |
| `2` | In review |
| `3` | Mitigated/Patched |
| `4` | Closed |

## Outgoing references from `sn_vul_nvd_entry` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cvd_list` | `sn_vul_nvd_entry` | comma-separated sys_ids; split then join |
| `manual_ingestion_cvd_attributes` | `sn_vul_manual_ingestion_cvd_attributes` | `manual_ingestion_cvd_attributes.?` |
| `sources` | `sn_sec_int_integration` | comma-separated sys_ids; split then join |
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

## Incoming references (tables that point at `sn_vul_nvd_entry` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_vul_nvd_entry` | `cvd_list` | `sn_vul_nvd_entry` |
| `sn_vul_third_party_entry` | `cve_id` | `sn_vul_nvd_entry` |
| `sn_vul_third_party_entry` | `cves_list` | `sn_vul_nvd_entry` |
| `sn_si_incident` | `vulnerability` | `sn_vul_entry` |
| `sn_vul_app_vulnerable_item` | `vulnerability` | `sn_vul_entry` |
| `sn_vul_detection` | `vulnerability` | `sn_vul_entry` |
| `sn_vul_remediation_task` | `sn_vul_entry` | `sn_vul_entry` |
| `sn_vul_vulnerability` | `sn_vul_entry` | `sn_vul_entry` |
| `sn_vul_vulnerable_item` | `vulnerability` | `sn_vul_entry` |

## Related tables and join paths

- `sn_vul_entry` — via sn_vul_nvd_entry extends sn_vul_entry. Inherited severity, CVSS and exploit columns
- `sn_vul_third_party_entry` — via sn_vul_third_party_entry.cve_id -> sn_vul_nvd_entry. Scanner vulnerabilities that map to this CVE
- `sn_vul_vulnerable_item` — via sn_vul_vulnerable_item.vulnerability -> sn_vul_entry (row of class sn_vul_nvd_entry). Findings that reference the CVE directly

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Central Vulnerability Database plugin.
- Rows come from the NVD integration (per the docs a separate Vulnerability Response Integration with NVD app that runs as scheduled jobs and should run before scanner imports) and from the Central Vulnerability Database, which can merge several sources into one CVE (cvd_list, sources).
- Scanner vulnerabilities point at CVEs through sn_vul_third_party_entry.cve_id / cves_list and the M2M sn_vul_m2m_entry_cve. A VI can reference an NVD entry directly or a third-party entry that maps to one.
- Display field inherited from sn_vul_entry; see the display-field note there (id is most likely what users see).
- Checked instance (Brazil Patch 2 PDI): 242 rows after the Vulnerability Response demo data was loaded (2026-12-15).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/vulnerability-response/nvd-vuln-integration.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/c_NVDAndCWEDataImport.html
