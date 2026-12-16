---
table: sn_vulc_test
label: "Configuration Test"
extends: null
ancestors: []
group: security
display_field: short_description
release: brazil
kind: table
availability: plugin (Configuration Compliance)
sources:
  - https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-policies.html
---

# Configuration Test [`sn_vulc_test`]

> **Plugin table:** created by the **[Configuration Compliance](../plugins/configuration-compliance.md)** plugin; not on a base instance.

**TL;DR:** A configuration test: one check of how a system should be set up, with its criticality and the number of open results.

- Table name: `sn_vulc_test`  |  Label: Configuration Test  |  Release: Brazil
- Class chain: `sn_vulc_test`
- Display field: `short_description` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vulc_test`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | True while the test is active in the source. |
| `active_nd_test_results` | Open test results | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Open results, not counting deferred ones. |
| `active_test_results` | Open test results | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Open results. |
| `business_application` | Business application | reference | `cmdb_ci_business_app` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Main business application of the test. |
| `business_applications` | Business applications | glide_list | `cmdb_ci_business_app` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | All business applications of the test. |
| `classification` | Classification | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Classification set by a rule. |
| `classification_rule` | Classification rule | reference | `sn_sec_wf_classification_rule` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Rule that set the classification. |
| `classification_type` | Classification type | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Kind of classification set by a rule. |
| `criticality` | Criticality | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Criticality on the ServiceNow scale, converted from the source. |
| `description` | Description | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Description of the test. |
| `number` | Number | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Record number. |
| `percent_nd_tr_complete` | Test Result Compliance % | percent_complete |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Percentage of results remediated, not counting deferred ones. |
| `percent_tr_complete` | Test Result Compliance % | percent_complete |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Percentage of results remediated. |
| `remediation` | Remediation | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | How to fix the configuration. |
| `result` | Result | string (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Overall compliance of the test. |
| `risk_rating` | Risk rating | integer (choice) |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Rating derived from risk_score. |
| `risk_score` | Risk score | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Score that combines the open results of the test. |
| `service` | Service | reference | `cmdb_ci_service` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Main service of the test. |
| `services` | Services | glide_list | `cmdb_ci_service` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | All services of the test. |
| `short_description` | Short description | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | What the test checks. This is the display field. |
| `source` | Source | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Scanner or integration the test came from. |
| `source_category` | Category | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Category in the source. |
| `source_created` | Source created | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | When the test was created in the source. |
| `source_criticality` | Source criticality | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Criticality as the source states it. |
| `source_id` | Test ID | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Test identifier in the source. |
| `source_id_int` | Test ID number | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Test identifier in the source, as a number. |
| `source_sub_category` | Sub-category | string |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Sub-category in the source. |
| `source_updated` | Source updated | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | When the test was last changed in the source. |
| `status_updated_on` | Status updated on | glide_date_time |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | When the counts were last recalculated. |
| `technologies` | Technologies | glide_list | `sn_vulc_technology` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Technologies the test applies to. |
| `test_group` | Test group | reference | `sn_vulc_policy` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | A test group (called policy before version 14.9) the test belongs to. |
| `total_nd_test_results` | Total test results | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | All results, not counting deferred ones. |
| `total_test_results` | Total test results | integer |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | All results. |

## Inherited columns available on `sn_vulc_test`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vulc_test`.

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

### Choice values for `sn_vulc_test.criticality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `5` | Critical |
| `4` | High |
| `3` | Moderate |
| `2` | Low |
| `1` | Minor |
| `6` | None |

### Choice values for `sn_vulc_test.risk_rating`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

## Outgoing references from `sn_vulc_test` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `business_application` | `cmdb_ci_business_app` | `business_application.name` |
| `business_applications` | `cmdb_ci_business_app` | comma-separated sys_ids; split then join |
| `classification_rule` | `sn_sec_wf_classification_rule` | `classification_rule.?` |
| `service` | `cmdb_ci_service` | `service.name` |
| `services` | `cmdb_ci_service` | comma-separated sys_ids; split then join |
| `technologies` | `sn_vulc_technology` | comma-separated sys_ids; split then join |
| `test_group` | `sn_vulc_policy` | `test_group.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_vulc_test` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_vul_remediation_task` | `control` | `sn_vulc_test` |
| `sn_vulc_result` | `control` | `sn_vulc_test` |
| `sn_vulc_result_group` | `control` | `sn_vulc_test` |

## Related tables and join paths

- `sn_vulc_result` — via sn_vulc_result.control -> sn_vulc_test. Results of the test
- `sn_vulc_citation` — via sn_vulc_citation.control -> sn_vulc_test. Standards the test belongs to (not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Configuration Compliance plugin.
- The scanner calls it a control. Columns named control that reference this table mean the test, not a GRC control.
- short_description is the display field. source_id is the number people know from the scanner.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/configuration-compliance/vuln-config-compl-policies.html
