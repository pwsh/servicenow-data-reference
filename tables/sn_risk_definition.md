---
table: sn_risk_definition
label: "Risk Statement"
extends: sn_grc_content
ancestors: [sn_grc_content]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Risk Management)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/t_CreateRiskState.html
---

# Risk Statement [`sn_risk_definition`]

> **Plugin table:** created by the **[GRC: Risk Management](../plugins/grc-risk-management.md)** plugin; not on a base instance.

**TL;DR:** A risk statement: a general risk in the library, such as loss of customer data. Risks are created from it for each entity.

- Table name: `sn_risk_definition`  |  Label: Risk Statement  |  Release: Brazil
- Class chain: `sn_risk_definition` → `sn_grc_content`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_risk_definition`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `additional_information` | Additional information | string |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Extra free text. |
| `audit_entry` | Audit entry | boolean |  | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | True for records kept by internal audit and hidden from second-line users. |
| `default_inherent_aro` | Inherent ARO | decimal |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Default yearly rate before any response. |
| `default_inherent_sle` | Inherent SLE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Default loss per event before any response. |
| `default_residual_aro` | Residual ARO | decimal |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Default yearly rate after the response. |
| `default_residual_sle` | Residual SLE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Default loss per event after the response. |
| `description` | Description | string |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | What the risk is. |
| `impact` | Inherent impact | reference (choice) | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Default impact before any response. |
| `likelihood` | Inherent likelihood | reference (choice) | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Default likelihood before any response. |
| `residual_impact` | Residual impact | reference (choice) | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Default impact after the response. |
| `residual_likelihood` | Residual likelihood | reference (choice) | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Default likelihood after the response. |
| `source_risk_statement` | Audit entry source | reference | `sn_risk_definition` | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | Risk statement an internal audit copy was made from. |

## Inherited columns available on `sn_risk_definition`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_risk_definition`.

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

## Outgoing references from `sn_risk_definition` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `impact` | `sn_risk_criteria` | `impact.?` |
| `likelihood` | `sn_risk_criteria` | `likelihood.?` |
| `residual_impact` | `sn_risk_criteria` | `residual_impact.?` |
| `residual_likelihood` | `sn_risk_criteria` | `residual_likelihood.?` |
| `source_risk_statement` | `sn_risk_definition` | `source_risk_statement.name` |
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

## Incoming references (tables that point at `sn_risk_definition` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_risk_definition` | `source_risk_statement` | `sn_risk_definition` |
| `sn_risk_risk` | `statement` | `sn_risk_definition` |
| `sn_grc_content` | `current_version` | `sn_grc_content` |
| `sn_grc_content` | `parent` | `sn_grc_content` |
| `sn_grc_issue` | `content` | `sn_grc_content` |
| `sn_grc_item` | `content` | `sn_grc_content` |

## Related tables and join paths

- `sn_risk_risk` — via sn_risk_risk.statement -> sn_risk_definition. Risks created from it

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Risk Management plugin.
- The table name says risk definition but the label is Risk Statement.
- Changing key fields of a risk statement sets the risks created from it back to Draft.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/t_CreateRiskState.html
