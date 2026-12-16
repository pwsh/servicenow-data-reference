---
table: sn_vul_entry
label: "Vulnerability Entry"
extends: null
ancestors: []
group: security
display_field: classification
release: brazil
kind: table
availability: plugin (Central Vulnerability Database)
sources:
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/c_NVDAndCWEDataImport.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/nvd-vuln-integration.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerable-item-fields.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/installed-with-vr.html
---

# Vulnerability Entry [`sn_vul_entry`]

> **Plugin table:** created by the **[Central Vulnerability Database](../plugins/vulnerability-response.md)** plugin; not on a base instance.

**TL;DR:** The vulnerability catalogue: one row per known vulnerability (a CVE from NVD, a scanner-specific ID such as a Qualys QID or Tenable plugin, or an application vulnerability), with severity, CVSS v2/v3/v4 scores and exploit data. Vulnerable items point here. Query the base table to get every kind of vulnerability; sys_class_name tells which subclass a row is.

- Table name: `sn_vul_entry`  |  Label: Vulnerability Entry  |  Release: Brazil
- Class chain: `sn_vul_entry`
- Display field: `classification` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_vul_nvd_entry`, `sn_vul_third_party_entry`

## Columns defined on `sn_vul_entry`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `access_complexity` | Access complexity (v2) | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 base metric: access complexity (how hard the attack is). Filled from NVD or the scanner. |
| `access_vector` | Access vector (v2) | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 base metric: access vector (network, adjacent network or local). Filled from NVD or the scanner. |
| `active` | Active | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Whether the vulnerability record is active in the catalogue. |
| `active_exploit` | Active exploit | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Whether the vulnerability is exploited in the wild: 1 Yes, 2 No, 3 Unknown (default). |
| `active_nd_vis` | Active findings | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Active findings with this vulnerability, not counting deferred ones (stored roll-up). |
| `authentication` | Authentication (v2) | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 base metric: authentication (how often an attacker must authenticate). Filled from NVD or the scanner. |
| `automatable` | Automatable | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | SSVC decision value: can exploitation be automated at scale (yes / no). |
| `availability_impact` | Availability impact (v2) | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 base metric: availability impact. Filled from NVD or the scanner. |
| `business_application` | Business application | reference | `cmdb_ci_business_app` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Primary business application associated with the vulnerability (set by classification or manually). |
| `business_applications` | Business applications | glide_list | `cmdb_ci_business_app` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | All business applications associated with the vulnerability (list). |
| `cisa_exists` | CISA KEV (BOD 22-01) | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | True when the vulnerability is in the CISA Known Exploited Vulnerabilities catalogue (BOD 22-01). |
| `classification` | Classification | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Classification value set by a classification rule. Flagged as a display field in sys_dictionary (see notes). |
| `classification_rule` | Classification rule | reference | `sn_sec_wf_classification_rule` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Classification rule (sn_sec_wf_classification_rule) that set classification. |
| `classification_type` | Classification type | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Classification type set by a classification rule. Also flagged as display field. |
| `collateral_damage_potential` | Collateral damage potential | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 environmental metric: potential for collateral damage. |
| `confidentiality_impact` | Confidentiality impact (v2) | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 base metric: confidentiality impact. Filled from NVD or the scanner. |
| `count_active_vi` | Vulnerable items | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Active VIs with this vulnerability, deferred included (stored roll-up). |
| `cwe_id` | CWE entry | reference | `sn_vul_cwe` | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CWE weakness (sn_vul_cwe) that classifies the root cause. |
| `date_published` | Date published | glide_date |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Date the vulnerability was published by its source. |
| `due_date` | CISA due date | glide_date |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Remediation due date set by CISA for KEV entries. |
| `easily_exploitable` | Easily exploitable | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | True when a public exploit makes the vulnerability easy to use. |
| `epss_last_date_modified` | EPSS Last Modified | glide_date |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | When the EPSS values were last updated. |
| `epss_percentile` | EPSS Percentile | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | EPSS percentile: how the exploit probability ranks against all scored CVEs. |
| `epss_score` | EPSS Score | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | EPSS score: estimated probability of exploitation in the next 30 days. |
| `exploit` | Exploit exists | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Whether at least one exploit is published on a public exploit source: 1 Yes, 2 No (default). |
| `exploit_attack_vector` | Exploit attack vector | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Most dangerous attack vector among known exploits: 1 Remote, 2 Local. |
| `exploit_skill_level` | Exploit skill level | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Lowest skill needed to use a known exploit: 1 Novice, 2 Intermediate, 3 Expert. |
| `exploitability` | Exploitability (v2) | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 temporal metric: exploitability (unproven to high). |
| `exploitation` | Exploitation | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | SSVC decision value: evidence of exploitation (none, public proof of concept, active). |
| `id` | ID | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Vulnerability identifier from the source, for example a CVE ID, a Qualys QID or a Tenable plugin ID. Flagged as a display field; the value users normally see. |
| `integration_fw_run` | Integration run | reference | `sn_vul_int_fw_integration_run` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Integration framework run that last updated the record. |
| `integration_run` | Integration run | reference | `sn_vul_integration_run` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Classic integration run that last updated the record. |
| `integrity_impact` | Integrity impact (v2) | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 base metric: integrity impact. Filled from NVD or the scanner. |
| `is_severity_recasted` | Recasted severity | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | True when someone adjusted the severity manually (recast). |
| `justification_notes` | Justification notes | journal_input |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Journal of reasons given for manual changes such as a severity recast. |
| `last_modified` | Last modified | glide_date |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Date the source last modified the vulnerability. |
| `malware_kit` | Malware Kit exists | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Whether a malware kit exists for the vulnerability: 1 Yes, 2 No (default). |
| `max_risk_score` | Highest VI risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Highest risk score among the active VIs with this vulnerability. |
| `name` | Name | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Name or title of the vulnerability. |
| `normalized_severity` | Modified severity | integer (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Severity VR works with (label 'Modified severity'): 1 Critical, 2 High, 3 Medium, 4 Low, 5 None. Equals the source severity unless recast. |
| `percent_nd_vi_complete` | % findings remediated | percent_complete |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Share of non-deferred findings with this vulnerability already remediated. |
| `percent_vi_complete` | % findings remediated | percent_complete |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Share of all findings with this vulnerability already remediated. |
| `preferred_solution` | Preferred solution | reference | `sn_vul_solution` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Best solution (sn_vul_solution), the one highest in the supersedence chain. |
| `public_exploit` | Public exploit | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Whether a public exploit exists: 1 Yes, 2 No, 3 Unknown (default). |
| `ransomware` | Known ransomware | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | True when the vulnerability is known to be used in ransomware campaigns. |
| `recalculate_flag` | Run vulnerability calculator | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Set when the vulnerability changed enough that all its VIs need a new risk score. |
| `remediation_level` | Remediation level (v2) | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 temporal metric: remediation level (official fix, temporary fix, workaround, unavailable). |
| `remediation_type` | Remediation type | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | How the vulnerability is fixed: 1 Patch, 2 Configuration change, 3 Patch and configuration change, 4 Countermeasure. |
| `report_confidence` | Report confidence (v2) | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 temporal metric: confidence in the report. |
| `risk_rating` | Risk rating | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Risk bucket from risk_score: 1 Critical .. 5 None. |
| `risk_reduction` | Risk reduction | boolean (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether risk reduction (compensating controls lowering VI risk) is enabled for this vulnerability. |
| `risk_score` | Risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Roll-up of the risk scores of the active VIs with this vulnerability. |
| `score` | Vulnerability score (v2) | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v2 base score. |
| `score_generated` | Score generated (v2) | glide_date |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Date the CVSS v2 score was generated. |
| `security_requirements_ar` | Security requirements - availability requirement | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 environmental metric: availability requirement. |
| `security_requirements_cr` | Security requirements - confidentiality requirement | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 environmental metric: confidentiality requirement. |
| `security_requirements_ir` | Security requirements - integrity requirement | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 environmental metric: integrity requirement. |
| `service` | Service | reference | `cmdb_ci_service` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Primary service associated with the vulnerability. |
| `services` | Services | glide_list | `cmdb_ci_service` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | All services associated with the vulnerability (list). |
| `software_raw` | Softwares | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Affected software as CPE strings from the source. |
| `solution` | Remediation notes | html |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Remediation notes for the vulnerability (HTML, label 'Remediation notes'); not the solution reference. |
| `solution_type` | Solution type | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Kind of preferred solution: 1 Preferred, 2 Latest, 3 Manual. |
| `source` | Source | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Vulnerability database or scanner the record came from (for example NVD). |
| `source_instance` | Source instance | reference | `sn_sec_int_impl` | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Integration instance (sn_sec_int_impl) the record was imported through. |
| `source_normalized_severity` | Source severity | integer (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Source severity mapped to the 1 Critical .. 5 None scale. |
| `source_pci` | PCI | boolean |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | True when the source flags PCI implications. |
| `source_pci_severity` | PCI severity | integer |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | PCI severity from the source, when source_pci is true. |
| `source_risk_rating` | Source risk rating | integer (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Risk bucket (1 Critical .. 5 None) from source_risk_score. |
| `source_risk_score` | Source risk score | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Source-specific risk score, for example a Tenable VPR or a Rapid7 risk score. |
| `source_severity` | Source Severity | integer |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Raw severity value from the source. |
| `status_updated_on` | Status updated on | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the roll-up counts were last recalculated. |
| `stig_severity` | STIG severity | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | DISA STIG category: I, II or III. |
| `summary` | Summary | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Short description of the vulnerability. |
| `target_distribution` | Target distribution | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CVSS v2 environmental metric: target distribution. |
| `technical_impact` | Technical impact | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | SSVC decision value: control an attacker gains (partial or total). |
| `temporal_score` | Temporal score (v2) | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v2 temporal score. |
| `threat` | Threat | html |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Description of the threat (HTML). |
| `total_nd_vis` | Total findings | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | All findings with this vulnerability without deferred ones. |
| `total_vis` | Total findings | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | All findings with this vulnerability. |
| `v2_base_severity` | Vulnerability severity (v2) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v2 severity label (none, low, medium, high, critical). |
| `v2_exploitability_subscore` | Exploitability subscore (v2) | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v2 exploitability subscore. |
| `v2_impact_subscore` | Impact subscore (v2) | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v2 impact subscore. |
| `v2_vector_string` | Vector string (v2) | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v2 vector string. |
| `v3_attack_complexity` | Attack complexity (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: attack complexity. |
| `v3_attack_vector` | Attack vector (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: attack vector. |
| `v3_availability_impact` | Availability impact (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: availability impact. |
| `v3_base_score` | Vulnerability score (v3) | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 base score; the score most reports use. |
| `v3_base_severity` | Vulnerability severity (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 severity label (none, low, medium, high, critical). |
| `v3_confidentiality_impact` | Confidentiality impact (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: confidentiality impact. |
| `v3_exploit_code_maturity` | Exploit code maturity (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: exploit code maturity (temporal). |
| `v3_exploitability_subscore` | Exploitability subscore (v3) | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 exploitability subscore. |
| `v3_impact_subscore` | Impact subscore (v3) | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 impact subscore. |
| `v3_integrity_impact` | Integrity impact (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: integrity impact. |
| `v3_privileges_required` | Privileges required (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: privileges required. |
| `v3_remediation_level` | Remediation level (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: remediation level (temporal). |
| `v3_report_confidence` | Report confidence (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: report confidence (temporal). |
| `v3_scope_change` | Scope change (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: scope (unchanged or changed). |
| `v3_temporal_score` | Temporal score (v3) | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 temporal score. |
| `v3_user_interaction` | User interaction (v3) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 metric: user interaction. |
| `v3_vector_string` | Vector string (v3) | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v3 vector string. |
| `v4_attack_complexity` | Attack complexity (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: attack complexity. |
| `v4_attack_requirements` | Attack requirements (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: attack requirements. |
| `v4_attack_vector` | Attack vector (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: attack vector. |
| `v4_automatable` | Automatable (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 supplemental metric: automatable. |
| `v4_base_score` | Vulnerability score (v4) | decimal |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base score. |
| `v4_base_severity` | Vulnerability severity (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 severity label. |
| `v4_env_attack_complexity` | Modified attack complexity (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: attack complexity; overrides the base value for your environment. |
| `v4_env_attack_requirements` | Modified attack requirements (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: attack requirements; overrides the base value for your environment. |
| `v4_env_attack_vector` | Modified attack vector (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: attack vector; overrides the base value for your environment. |
| `v4_env_availability_requirement` | Availability requirements | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental metric: availability requirement. |
| `v4_env_confidentiality_requirement` | Confidentiality requirements | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental metric: confidentiality requirement. |
| `v4_env_integrity_requirement` | Integrity requirements | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental metric: integrity requirement. |
| `v4_env_privileges_required` | Modified privileges required (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: privileges required; overrides the base value for your environment. |
| `v4_env_user_interaction` | Modified user interaction (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: user interaction; overrides the base value for your environment. |
| `v4_env_vul_sub_sys_availability_impact` | Modified subsequent system availability (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: subsequent system availability impact; overrides the base value for your environment. |
| `v4_env_vul_sub_sys_confidentiality_impact` | Modified subsequent system confidentiality (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: subsequent system confidentiality impact; overrides the base value for your environment. |
| `v4_env_vul_sub_sys_integrity_impact` | Modified subsequent system integrity (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: subsequent system integrity impact; overrides the base value for your environment. |
| `v4_env_vul_sys_availability_impact` | Modified vulnerable system availability (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: vulnerable system availability impact; overrides the base value for your environment. |
| `v4_env_vul_sys_confidentiality_impact` | Modified vulnerable system confidentiality (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: vulnerable system confidentiality impact; overrides the base value for your environment. |
| `v4_env_vul_sys_integrity_impact` | Modified vulnerable system integrity (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 environmental (modified) metric: vulnerable system integrity impact; overrides the base value for your environment. |
| `v4_exploit_maturity` | Exploit Maturity (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 threat metric: exploit maturity. |
| `v4_privileges_required` | Privileges required (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: privileges required. |
| `v4_provider_urgency` | Provider urgency (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 supplemental metric: provider urgency. |
| `v4_recovery` | Recovery (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 supplemental metric: recovery. |
| `v4_safety` | Safety (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 supplemental metric: safety. |
| `v4_user_interaction` | User interaction (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: user interaction. |
| `v4_value_density` | Value density (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 supplemental metric: value density. |
| `v4_vector_string` | Vector string (v4) | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 vector string. |
| `v4_vul_response_effort` | Vulnerability response effort (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 supplemental metric: vulnerability response effort. |
| `v4_vul_sub_sys_availability_impact` | Subsequent system availability (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: subsequent system availability impact. |
| `v4_vul_sub_sys_confidentiality_impact` | Subsequent system confidentiality (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: subsequent system confidentiality impact. |
| `v4_vul_sub_sys_integrity_impact` | Subsequent system integrity (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: subsequent system integrity impact. |
| `v4_vul_sys_availability_impact` | Vulnerable system availability (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: vulnerable system availability impact. |
| `v4_vul_sys_confidentiality_impact` | Vulnerable system confidentiality (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: vulnerable system confidentiality impact. |
| `v4_vul_sys_integrity_impact` | Vulnerable system integrity (v4) | string (choice) |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | CVSS v4 base metric: vulnerable system integrity impact. |
| `vulnerability_status` | Vulnerability status | string |  | instance, plugin: [Central Vulnerability Database](../plugins/vulnerability-response.md) | Status of the vulnerability as given by the source (free text). |
| `queue_patch_rollup` | Queue patch rollup | boolean |  | instance, plugin: [Vulnerability Response Patch Orchestration](../plugins/vulnerability-patch-orchestration.md) | Internal flag for recalculating patch counts. |

## Inherited columns available on `sn_vul_entry`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vul_entry`.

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

### Choice values for `sn_vul_entry.access_complexity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `LOW` | Low |
| `MEDIUM` | Medium |
| `HIGH` | High |

### Choice values for `sn_vul_entry.access_vector`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `ADJACENT_NETWORK` | Adjacent network |
| `NETWORK` | Network |
| `LOCAL` | Local |

### Choice values for `sn_vul_entry.active_exploit`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Yes |
| `2` | No |
| `3` | Unknown |

### Choice values for `sn_vul_entry.authentication`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `SINGLE_INSTANCE` | Single instance |
| `MULTIPLE_INSTANCES` | Multiple instances |
| `NONE` | None |

### Choice values for `sn_vul_entry.automatable`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no` | No |
| `yes` | Yes |

### Choice values for `sn_vul_entry.availability_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `PARTIAL` | Partial |
| `COMPLETE` | Complete |
| `NONE` | None |

### Choice values for `sn_vul_entry.confidentiality_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `PARTIAL` | Partial |
| `COMPLETE` | Complete |
| `NONE` | None |

### Choice values for `sn_vul_entry.exploit`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Yes |
| `2` | No |

### Choice values for `sn_vul_entry.exploit_attack_vector`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Remote |
| `2` | Local |

### Choice values for `sn_vul_entry.exploit_skill_level`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Novice |
| `2` | Intermediate |
| `3` | Expert |

### Choice values for `sn_vul_entry.exploitability`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `UNPROVEN` | Unproven |
| `PROOF_OF_CONCEPT` | Proof-of-concept |
| `FUNCTIONAL` | Functional |
| `HIGH` | High |
| `NOT_DEFINED` | Not defined |

### Choice values for `sn_vul_entry.exploitation`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `none` | None |
| `poc` | Public PoC |
| `active` | Active |

### Choice values for `sn_vul_entry.integrity_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `PARTIAL` | Partial |
| `COMPLETE` | Complete |
| `NONE` | None |

### Choice values for `sn_vul_entry.malware_kit`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Yes |
| `2` | No |

### Choice values for `sn_vul_entry.normalized_severity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vul_entry.public_exploit`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Yes |
| `2` | No |
| `3` | Unknown |

### Choice values for `sn_vul_entry.remediation_level`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `OFFICIAL_FIX` | Official fix |
| `TEMPORARY_FIX` | Temporary Fix |
| `WORKAROUND` | Workaround |
| `UNAVAILABLE` | Unavailable |
| `NOT_DEFINED` | Not defined |

### Choice values for `sn_vul_entry.remediation_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Patch |
| `2` | Configuration change |
| `3` | Patch and Configuration change |
| `4` | Countermeasure |

### Choice values for `sn_vul_entry.report_confidence`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `UNCONFIRMED` | Unconfirmed |
| `UNCORROBORATED` | Uncorroborated |
| `CONFIRMED` | Confirmed |
| `NOT_DEFINED` | Not defined |

### Choice values for `sn_vul_entry.risk_rating`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vul_entry.risk_reduction`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `true` | Enabled |
| `false` | Disabled |

### Choice values for `sn_vul_entry.solution_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Preferred |
| `2` | Latest |
| `3` | Manual |

### Choice values for `sn_vul_entry.source_normalized_severity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vul_entry.source_risk_rating`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vul_entry.stig_severity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `I` | Category I |
| `II` | Category II |
| `III` | Category III |

### Choice values for `sn_vul_entry.technical_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `partial` | Partial |
| `total` | Total |

### Choice values for `sn_vul_entry.v2_base_severity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `MEDIUM` | Medium |
| `HIGH` | High |
| `CRITICAL` | Critical |

### Choice values for `sn_vul_entry.v3_attack_complexity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `LOW` | Low |
| `MEDIUM` | Medium |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v3_attack_vector`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NETWORK` | Network |
| `ADJACENT_NETWORK` | Adjacent network |
| `LOCAL` | Local |
| `PHYSICAL` | Physical |

### Choice values for `sn_vul_entry.v3_availability_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v3_base_severity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `MEDIUM` | Medium |
| `HIGH` | High |
| `CRITICAL` | Critical |

### Choice values for `sn_vul_entry.v3_confidentiality_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v3_exploit_code_maturity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `UNPROVEN` | Unproven |
| `PROOF_OF_CONCEPT` | Proof-of-concept |
| `FUNCTIONAL` | Functional |
| `HIGH` | High |
| `NOT_DEFINED` | Not defined |

### Choice values for `sn_vul_entry.v3_integrity_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v3_privileges_required`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v3_remediation_level`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `OFFICIAL_FIX` | Official fix |
| `TEMPORARY_FIX` | Temporary Fix |
| `WORKAROUND` | Workaround |
| `UNAVAILABLE` | Unavailable |
| `NOT_DEFINED` | Not defined |

### Choice values for `sn_vul_entry.v3_report_confidence`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `UNKNOWN` | Unknown |
| `REASONABLE` | Reasonable |
| `CONFIRMED` | Confirmed |
| `NOT_DEFINED` | Not defined |

### Choice values for `sn_vul_entry.v3_scope_change`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `UNCHANGED` | Unchanged |
| `CHANGED` | Changed |

### Choice values for `sn_vul_entry.v3_user_interaction`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `REQUIRED` | Required |

### Choice values for `sn_vul_entry.v4_attack_complexity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `HIGH` | High |
| `LOW` | Low |

### Choice values for `sn_vul_entry.v4_attack_requirements`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `PRESENT` | Present |

### Choice values for `sn_vul_entry.v4_attack_vector`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NETWORK` | Network |
| `ADJACENT` | Adjacent |
| `LOCAL` | Local |
| `PHYSICAL` | Physical |

### Choice values for `sn_vul_entry.v4_automatable`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NO` | No |
| `YES` | Yes |

### Choice values for `sn_vul_entry.v4_base_severity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `MEDIUM` | Medium |
| `HIGH` | High |
| `CRITICAL` | Critical |

### Choice values for `sn_vul_entry.v4_env_attack_complexity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `HIGH` | High |
| `LOW` | Low |

### Choice values for `sn_vul_entry.v4_env_attack_requirements`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NONE` | None |
| `PRESENT` | Present |

### Choice values for `sn_vul_entry.v4_env_attack_vector`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NETWORK` | Network |
| `ADJACENT` | Adjacent |
| `LOCAL` | Local |
| `PHYSICAL` | Physical |

### Choice values for `sn_vul_entry.v4_env_availability_requirement`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `LOW` | Low |
| `MEDIUM` | Medium |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_env_confidentiality_requirement`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `LOW` | Low |
| `MEDIUM` | Medium |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_env_integrity_requirement`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `LOW` | Low |
| `MEDIUM` | Medium |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_env_privileges_required`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_env_user_interaction`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NONE` | None |
| `PASSIVE` | Passive |
| `ACTIVE` | Active |

### Choice values for `sn_vul_entry.v4_env_vul_sub_sys_availability_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NEGLIGIBLE` | Negligible |
| `LOW` | Low |
| `SAFETY` | Safety |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_env_vul_sub_sys_confidentiality_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NEGLIGIBLE` | Negligible |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_env_vul_sub_sys_integrity_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NEGLIGIBLE` | Negligible |
| `LOW` | Low |
| `SAFETY` | Safety |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_env_vul_sys_availability_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_env_vul_sys_confidentiality_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_env_vul_sys_integrity_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_exploit_maturity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `ATTACKED` | Attacked |
| `POC` | POC |
| `UNREPORTED` | Unreported |

### Choice values for `sn_vul_entry.v4_privileges_required`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_provider_urgency`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `CLEAR` | Clear |
| `GREEN` | Green |
| `AMBER` | Amber |
| `RED` | Red |

### Choice values for `sn_vul_entry.v4_recovery`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `AUTOMATIC` | Automatic |
| `USER` | User |
| `IRRECOVERABLE` | Irrecoverable |

### Choice values for `sn_vul_entry.v4_safety`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `NEGLIGIBLE` | Negligible |
| `PRESENT` | Present |

### Choice values for `sn_vul_entry.v4_user_interaction`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `PASSIVE` | Passive |
| `ACTIVE` | Active |

### Choice values for `sn_vul_entry.v4_value_density`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `DIFFUSE` | Diffuse |
| `CONCENTRATED` | Concentrated |

### Choice values for `sn_vul_entry.v4_vul_response_effort`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NOT_DEFINED` | Not Defined |
| `LOW` | Low |
| `MODERATE` | Moderate |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_vul_sub_sys_availability_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_vul_sub_sys_confidentiality_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_vul_sub_sys_integrity_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_vul_sys_availability_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_vul_sys_confidentiality_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

### Choice values for `sn_vul_entry.v4_vul_sys_integrity_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NONE` | None |
| `LOW` | Low |
| `HIGH` | High |

## Outgoing references from `sn_vul_entry` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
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

## Incoming references (tables that point at `sn_vul_entry` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_si_incident` | `vulnerability` | `sn_vul_entry` |
| `sn_vul_app_vulnerable_item` | `vulnerability` | `sn_vul_entry` |
| `sn_vul_detection` | `vulnerability` | `sn_vul_entry` |
| `sn_vul_remediation_task` | `sn_vul_entry` | `sn_vul_entry` |
| `sn_vul_vulnerability` | `sn_vul_entry` | `sn_vul_entry` |
| `sn_vul_vulnerable_item` | `vulnerability` | `sn_vul_entry` |

## Related tables and join paths

- `sn_vul_vulnerable_item` — via sn_vul_vulnerable_item.vulnerability -> sn_vul_entry. Where this vulnerability was found (one VI per CI)
- `sn_vul_detection` — via sn_vul_detection.vulnerability -> sn_vul_entry. Raw scanner detections
- `sn_vul_vulnerability` — via sn_vul_vulnerability.sn_vul_entry -> sn_vul_entry. Remediation tasks grouped per vulnerability
- `sn_vul_solution` — via sn_vul_entry.preferred_solution -> sn_vul_solution; sn_vul_m2m_vulnerability_solution.sn_vul_entry -> sn_vul_entry. Preferred and all known solutions
- `sn_vul_nvd_entry` — via sn_vul_nvd_entry extends sn_vul_entry. NVD CVE rows
- `sn_vul_third_party_entry` — via sn_vul_third_party_entry extends sn_vul_entry. Scanner-specific vulnerability rows
- `cmdb_ci_business_app` — via sn_vul_entry.business_application -> cmdb_ci_business_app. Primary business application tagged on the vulnerability
- `cmdb_ci_service` — via sn_vul_entry.service -> cmdb_ci_service. Primary service tagged on the vulnerability

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Central Vulnerability Database plugin.
- Extendable base table (created by the Central Vulnerability Database package). Subclasses on the checked instance: sn_vul_nvd_entry (NVD CVEs), sn_vul_third_party_entry (scanner vulnerabilities such as QIDs or plugins) and sn_vul_app_vul_entry (application vulnerabilities, not curated).
- Severity vs risk: normalized_severity (label 'Modified severity') is the severity VR uses, on a 1 Critical .. 5 None scale; source_normalized_severity is the source's severity mapped to that scale; source_severity is the source's raw value; is_severity_recasted shows a manual recast. CVSS scores are in score (v2), v3_base_score and v4_base_score with the matching *_base_severity strings. risk_score / risk_rating here are roll-ups of the risk of the active VIs, not properties of the vulnerability.
- Roll-up columns (count_active_vi, active_nd_vis, total_vis, total_nd_vis, percent_*, max_risk_score, risk_score, risk_rating) are stored and refreshed by the app; *_nd_* excludes deferred findings.
- Exploit intelligence: exploit, malware_kit, public_exploit, active_exploit, easily_exploitable, exploit_attack_vector, exploit_skill_level, cisa_exists (CISA KEV) with due_date, ransomware, epss_score / epss_percentile, and the SSVC-style automatable, exploitation, technical_impact.
- A third-party entry links to the CVEs it covers through sn_vul_third_party_entry.cve_id / cves_list and the M2M table sn_vul_m2m_entry_cve.
- Display field: sys_dictionary marks THREE columns of sn_vul_entry as display = true: id (package Vulnerability Response), classification and classification_type (package Central Vulnerability Database). The merge picked classification, which is usually empty unless a classification rule ran. Which one the platform actually shows is not verified; the VI form docs describe the Vulnerability reference as showing the vulnerability ID, so id (for example CVE-2024-1234 or a scanner QID) is most likely what users see. Query and join on sys_id; show id, not the reference display value. The same three-flag pattern exists on sn_sec_cmn_src_ci (classification, classification_type, number).
- Checked instance (Brazil Patch 2 PDI): 303 rows after the Vulnerability Response demo data was loaded (2026-12-15).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/vulnerability-response/c_NVDAndCWEDataImport.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/nvd-vuln-integration.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerable-item-fields.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/installed-with-vr.html
