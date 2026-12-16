---
table: sn_compliance_policy_statement
label: "Control objective"
extends: sn_grc_content
ancestors: [sn_grc_content]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Policy and Compliance Management)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/policy-and-compliance-management/c_GRCControls.html
---

# Control objective [`sn_compliance_policy_statement`]

> **Plugin table:** created by the **[GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** A control objective: one requirement the organisation sets itself, such as a maximum password age. Controls are created from it for each entity.

- Table name: `sn_compliance_policy_statement`  |  Label: Control objective  |  Release: Brazil
- Class chain: `sn_compliance_policy_statement` → `sn_grc_content`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_compliance_policy_statement`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `assessment_method` | Attestation method | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Whether controls are attested with a classic questionnaire or a Smart Assessment. |
| `audit_entry` | Audit entry | boolean |  | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | True for records kept by internal audit and hidden from second-line users. |
| `authority_section` | Authority section | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Section of the source document. |
| `auto_control_create` | Creates controls automatically | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | If true, controls are generated for the mapped entities. |
| `compliance_score` | Compliance score (%) | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Compliance score of the control objective, in percent. |
| `create_control_requirements` | Create control requirements | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | If true, control requirements are generated. |
| `description` | Description | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | What must be achieved. |
| `discussion` | Discussion | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Background text. |
| `family` | Family | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Control family name. |
| `family_id` | Family ID | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Short identifier of the control family. |
| `has_downstream_controls` | Has downstream controls | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if controls exist. |
| `owners` | Owner(s) | glide_list | `sys_user` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | People responsible for the control objective. |
| `owning_groups` | Owning group(s) | glide_list | `sys_user_group` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Groups responsible for the control objective. |
| `related_references` | Related references | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | References to other standards. |
| `source_control_objective` | Audit entry source | reference | `sn_compliance_policy_statement` | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | Control objective an internal audit copy was made from. |
| `supplemental_guidance` | Supplemental guidance | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Extra guidance. |

## Inherited columns available on `sn_compliance_policy_statement`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_compliance_policy_statement`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `active` | boolean |  | `sn_grc_content` |
| `attestation` | reference | `asmt_metric_type` | `sn_grc_content` |
| `category` | reference | `sn_grc_choice` | `sn_grc_content` |
| `classification` | reference | `sn_grc_choice` | `sn_grc_content` |
| `comments` | journal_input |  | `sn_grc_content` |
| `content_provider` | reference | `sn_grc_provider` | `sn_grc_content` |
| `current_version` | reference | `sn_grc_content` | `sn_grc_content` |
| `document` | reference | `sn_grc_document` | `sn_grc_content` |
| `effective_date` | glide_date |  | `sn_grc_content` |
| `functional_domain` | glide_list | `sn_grc_functional_domain` | `sn_grc_content` |
| `has_imported` | boolean |  | `sn_grc_content` |
| `issue_group_rule` | reference | `sn_grc_issue_group_rule` | `sn_grc_content` |
| `name` | string |  | `sn_grc_content` |
| `order` | integer |  | `sn_grc_content` |
| `parent` | reference | `sn_grc_content` | `sn_grc_content` |
| `record_status` | string |  | `sn_grc_content` |
| `reference` | string |  | `sn_grc_content` |
| `revision_type` | string |  | `sn_grc_content` |
| `smart_assessment` | reference | `sn_smart_asmt_template` | `sn_grc_content` |
| `source` | string |  | `sn_grc_content` |
| `source_id` | string |  | `sn_grc_content` |
| `source_last_modified` | glide_date |  | `sn_grc_content` |
| `source_release_version` | string |  | `sn_grc_content` |
| `state` | string |  | `sn_grc_content` |
| `type` | reference | `sn_grc_choice` | `sn_grc_content` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_compliance_policy_statement.assessment_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `classic_assessment` | Classic attestation |
| `smart_assessment` | Attestation |

## Outgoing references from `sn_compliance_policy_statement` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `owners` | `sys_user` | comma-separated sys_ids; split then join |
| `owning_groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `source_control_objective` | `sn_compliance_policy_statement` | `source_control_objective.name` |
| `attestation` | `asmt_metric_type` | `attestation.name` |
| `category` | `sn_grc_choice` | `category.?` |
| `classification` | `sn_grc_choice` | `classification.?` |
| `content_provider` | `sn_grc_provider` | `content_provider.?` |
| `current_version` | `sn_grc_content` | `current_version.name` |
| `document` | `sn_grc_document` | `document.name` |
| `functional_domain` | `sn_grc_functional_domain` | comma-separated sys_ids; split then join |
| `issue_group_rule` | `sn_grc_issue_group_rule` | `issue_group_rule.?` |
| `parent` | `sn_grc_content` | `parent.name` |
| `smart_assessment` | `sn_smart_asmt_template` | `smart_assessment.?` |
| `type` | `sn_grc_choice` | `type.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_compliance_policy_statement` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_compliance_m2m_statement_citation` | `sn_compliance_policy_statement` | `sn_compliance_policy_statement` |
| `sn_compliance_policy_statement` | `source_control_objective` | `sn_compliance_policy_statement` |
| `sn_grc_content` | `current_version` | `sn_grc_content` |
| `sn_grc_content` | `parent` | `sn_grc_content` |
| `sn_grc_issue` | `content` | `sn_grc_content` |
| `sn_grc_item` | `content` | `sn_grc_content` |

## Related tables and join paths

- `sn_compliance_control` — via sn_compliance_control.content -> sn_compliance_policy_statement. Controls created from it
- `sn_compliance_citation` — via sn_compliance_m2m_statement_citation.sn_compliance_policy_statement -> this, .sn_compliance_citation -> sn_compliance_citation. Requirements it covers
- `sn_vulc_test` — via sn_compliance_m2m_policy_statement_configuration_control.configuration_control -> sn_vulc_test. Configuration tests mapped to it (link table not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Policy and Compliance Management plugin.
- The table name says policy statement but the label is Control objective.
- State values (sn_grc_content.state on this table): draft, review, approved, published, retired.
- One control objective can cover several citations, so meeting it once counts for several regulations (sn_compliance_m2m_statement_citation).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/policy-and-compliance-management/c_GRCControls.html
