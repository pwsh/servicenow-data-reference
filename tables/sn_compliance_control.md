---
table: sn_compliance_control
label: "Control"
extends: sn_grc_item
ancestors: [sn_grc_item]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Policy and Compliance Management)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/policy-and-compliance-management/c_GRCControls.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/policy-and-compliance-management/continuous-configuration-monitoring.html
---

# Control [`sn_compliance_control`]

> **Plugin table:** created by the **[GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** A control: one control objective applied to one entity, with its owner and its compliance status. This is the table for questions such as which systems are not compliant.

- Table name: `sn_compliance_control`  |  Label: Control  |  Release: Brazil
- Class chain: `sn_compliance_control` → `sn_grc_item`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_compliance_control`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `assessment_method` | Attestation method | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Whether the control is attested with a classic questionnaire or a Smart Assessment. |
| `attestation_frequency` | Attestation frequency | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | How often the control is attested. |
| `audit_entry` | Audit entry | boolean |  | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | True for records kept by internal audit and hidden from second-line users. |
| `discussion` | Discussion | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Background text. |
| `enforcement` | Enforcement | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Whether the control is mandatory. |
| `exempt` | Exempt | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if the control is exempted. |
| `failed_indicators` | Failed indicators | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Number of indicators that failed in the last run. |
| `frequency` | Frequency | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | How often the control is performed. |
| `from_configuration_check` | From configuration check | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if the control comes from a configuration check (Configuration Compliance). |
| `implementation_statement` | Implementation statement | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | How the control is implemented for this entity. |
| `key_control` | Key control | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True for a key control. |
| `open_issues` | Open Issues | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Number of open issues on the control. |
| `partial_exempt` | Partially exempt | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if exceptions cover only part of the entity. |
| `passed_indicators` | Passed indicators | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Number of indicators that passed in the last run. |
| `requirement_level_attestation` | Take attestation at requirement level | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | If true, attestation happens per requirement. |
| `source_control` | Audit entry source | reference | `sn_compliance_control` | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | Control an internal audit copy was made from. |
| `supplemental_guidance` | Supplemental guidance | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Extra guidance. |
| `weighting` | Weighting | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Weight of the control. |

## Inherited columns available on `sn_compliance_control`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_compliance_control`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `active` | boolean |  | `sn_grc_item` |
| `additional_information` | string |  | `sn_grc_item` |
| `attestation` | reference | `asmt_metric_type` | `sn_grc_item` |
| `category` | reference | `sn_grc_choice` | `sn_grc_item` |
| `classification` | reference | `sn_grc_choice` | `sn_grc_item` |
| `comments` | journal_input |  | `sn_grc_item` |
| `content` | reference | `sn_grc_content` | `sn_grc_item` |
| `created_one_off` | boolean |  | `sn_grc_item` |
| `description` | string |  | `sn_grc_item` |
| `functional_domain` | glide_list | `sn_grc_functional_domain` | `sn_grc_item` |
| `instance` | boolean |  | `sn_grc_item` |
| `item_function` | string |  | `sn_grc_item` |
| `name` | string |  | `sn_grc_item` |
| `number` | string |  | `sn_grc_item` |
| `owner` | reference | `sys_user` | `sn_grc_item` |
| `owning_group` | reference | `sys_user_group` | `sn_grc_item` |
| `profile` | reference | `sn_grc_profile` | `sn_grc_item` |
| `profile_type` | reference | `sn_grc_profile_type` | `sn_grc_item` |
| `respondents` | glide_list | `sys_user` | `sn_grc_item` |
| `retired_manually` | boolean |  | `sn_grc_item` |
| `smart_assessment` | reference | `sn_smart_asmt_template` | `sn_grc_item` |
| `source` | string |  | `sn_grc_item` |
| `source_list` | glide_list | `sn_grc_profile_type` | `sn_grc_item` |
| `state` | string |  | `sn_grc_item` |
| `status` | string |  | `sn_grc_item` |
| `sync_with_entity_owner` | boolean |  | `sn_grc_item` |
| `type` | reference | `sn_grc_choice` | `sn_grc_item` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_compliance_control.assessment_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `classic_assessment` | Classic attestation |
| `smart_assessment` | Attestation |

### Choice values for `sn_compliance_control.attestation_frequency`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `daily` | Daily |
| `weekly` | Weekly |
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `semi_annually` | Semi-Annually |
| `annually` | Annually |

### Choice values for `sn_compliance_control.enforcement`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `mandated` | Mandated |
| `voluntary` | Voluntary |

### Choice values for `sn_compliance_control.frequency`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `event` | Event Driven |
| `daily` | Daily |
| `weekly` | Weekly |
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `semi_annually` | Semi-Annually |
| `annually` | Annually |

## Outgoing references from `sn_compliance_control` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `source_control` | `sn_compliance_control` | `source_control.name` |
| `attestation` | `asmt_metric_type` | `attestation.name` |
| `category` | `sn_grc_choice` | `category.?` |
| `classification` | `sn_grc_choice` | `classification.?` |
| `content` | `sn_grc_content` | `content.name` |
| `functional_domain` | `sn_grc_functional_domain` | comma-separated sys_ids; split then join |
| `owner` | `sys_user` | `owner.name` |
| `owning_group` | `sys_user_group` | `owning_group.name` |
| `profile` | `sn_grc_profile` | `profile.name` |
| `profile_type` | `sn_grc_profile_type` | `profile_type.?` |
| `respondents` | `sys_user` | comma-separated sys_ids; split then join |
| `smart_assessment` | `sn_smart_asmt_template` | `smart_assessment.?` |
| `source_list` | `sn_grc_profile_type` | comma-separated sys_ids; split then join |
| `type` | `sn_grc_choice` | `type.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_compliance_control` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_compliance_control` | `source_control` | `sn_compliance_control` |
| `sn_risk_m2m_risk_control` | `sn_compliance_control` | `sn_compliance_control` |
| `asmt_assessment_instance` | `sn_grc_item` | `sn_grc_item` |
| `sn_grc_issue` | `item` | `sn_grc_item` |
| `sn_grc_m2m_issue_item` | `sn_grc_item` | `sn_grc_item` |

## Related tables and join paths

- `sn_grc_profile` — via sn_compliance_control.profile -> sn_grc_profile. Entity, and through it the CI
- `sn_compliance_policy_statement` — via sn_compliance_control.content -> sn_compliance_policy_statement. Control objective
- `sn_risk_risk` — via sn_risk_m2m_risk_control.sn_compliance_control -> sn_compliance_control, .sn_risk_risk -> sn_risk_risk. Risks linked to the control
- `sn_grc_issue` — via sn_grc_issue.item -> sn_compliance_control. Issues on the control

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Policy and Compliance Management plugin.
- Two columns from sn_grc_item matter most. state is the workflow: draft, attest, review, monitor, retired. status is the result: compliant, non_compliant, not_applicable. Filter on status for compliance and exclude state = retired.
- Path to the CI: profile -> sn_grc_profile.cmdb_ci -> cmdb_ci. Controls on departments, processes or suppliers have no CI.
- When Configuration Compliance is connected, failed scan results set the control to non-compliant and raise an issue, and a later pass closes it. Such controls can be recognised by from_configuration_check.
- Exempt controls have an approved policy exception. Decide whether a report counts them as compliant.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/policy-and-compliance-management/c_GRCControls.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/policy-and-compliance-management/continuous-configuration-monitoring.html
