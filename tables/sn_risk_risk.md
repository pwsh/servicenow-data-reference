---
table: sn_risk_risk
label: "Risk"
extends: sn_grc_item
ancestors: [sn_grc_item]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Risk Management)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/t_CreateRiskState.html
---

# Risk [`sn_risk_risk`]

> **Plugin table:** created by the **[GRC: Risk Management](../plugins/grc-risk-management.md)** plugin; not on a base instance.

**TL;DR:** A risk: one risk statement applied to one entity, with its owner, scores and chosen response.

- Table name: `sn_risk_risk`  |  Label: Risk  |  Release: Brazil
- Class chain: `sn_risk_risk` → `sn_grc_item`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_risk_risk`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `acceptance_end_date` | Acceptance end date | glide_date |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Date until which the risk is accepted. |
| `acceptance_state` | Acceptance state | string (choice) |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Result of the acceptance request. |
| `apply_reason` | Risk relevance | string |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Why the risk applies to the organisation. |
| `audit_entry` | Audit entry | boolean |  | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | True for records kept by internal audit and hidden from second-line users. |
| `avoidance_steps` | Avoidance steps | string |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Steps to avoid the risk. |
| `calculated_ale` | Calculated ALE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Calculated yearly loss. |
| `calculated_risk_factor` | Calculated risk factor | integer |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Factor used for the calculated score. |
| `calculated_score` | Calculated score | reference | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Score the application calculates from the risk factors. See the notes for the difference from score and residual_score. |
| `control_failure_factor` | Control failure factor | integer |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Part of the factor that comes from failed controls. |
| `impact` | Inherent impact | reference (choice) | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Impact before any response. |
| `indicator_failure_factor` | Indicator failure factor | integer |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Part of the factor that comes from failed indicators. |
| `inherent_ale` | Inherent ALE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Yearly loss expected before any response (single loss times yearly rate). |
| `inherent_aro` | Inherent ARO | decimal |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Times per year the event is expected before any response. |
| `inherent_sle` | Inherent SLE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Loss per event before any response. |
| `insurance_contract` | Insurance contract | reference | `ast_contract` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Insurance contract when the risk is transferred. |
| `justification` | Justification | string |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Reason for the chosen response. |
| `likelihood` | Inherent likelihood | reference (choice) | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Likelihood before any response. |
| `original_calculated_ale` | Original Calculated ALE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | calculated_ale as first recorded. |
| `original_calculated_score` | Original Calculated score | reference | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | calculated_score as first recorded. |
| `original_inherent_ale` | Original Inherent ALE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | inherent_ale as first recorded. |
| `original_inherent_aro` | Inherent ARO | decimal |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | inherent_aro as first recorded. |
| `original_inherent_sle` | Original Inherent SLE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | inherent_sle as first recorded. |
| `original_residual_ale` | Original Residual ALE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | residual_ale as first recorded. |
| `original_residual_aro` | Residual ARO | decimal |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | residual_aro as first recorded. |
| `original_residual_score` | Original residual score | reference | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | residual_score as first recorded. |
| `original_residual_sle` | Original Residual SLE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | residual_sle as first recorded. |
| `original_response` | Original Response | string (choice) |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Response as first chosen. |
| `original_score` | Original inherent score | reference | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Inherent score as first recorded. |
| `percent_fail` | Control non-compliance percentage | percent_complete |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Percentage of controls that are not compliant. |
| `percent_pass` | Control compliance percentage | percent_complete |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Percentage of controls that are compliant. |
| `plan` | Plan | string |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Plan for treating the risk. |
| `residual_ale` | Residual ALE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Yearly loss expected after the response. |
| `residual_aro` | Residual ARO | decimal |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Times per year the event is expected after the response. |
| `residual_impact` | Residual impact | reference (choice) | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Impact after the response. |
| `residual_likelihood` | Residual likelihood | reference (choice) | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Likelihood after the response. |
| `residual_score` | Residual score | reference | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Score after the response. |
| `residual_sle` | Residual SLE | currency |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Loss per event after the response. |
| `response` | Response | string (choice) |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Chosen treatment of the risk. |
| `score` | Inherent score | reference | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Inherent score, before any response. |
| `source_record` | Source record | document_id |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Record the risk was raised from; read it together with table. |
| `source_risk` | Audit entry source | reference | `sn_risk_risk` | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | Risk an internal audit copy was made from. |
| `source_type` | Source type | string (choice) |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Whether the risk came from a project risk or a risk event. |
| `statement` | Risk Statement | reference | `sn_risk_definition` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | The risk statement this risk was created from. |
| `table` | Table | table_name |  | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Table of the record in source_record. |
| `vendor` | Vendor | reference | `core_company` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Company the risk is transferred to. |

## Inherited columns available on `sn_risk_risk`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_risk_risk`.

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

### Choice values for `sn_risk_risk.acceptance_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `3` | Approved |
| `4` | Rejected |

### Choice values for `sn_risk_risk.original_response`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Accept` | Accept |
| `Avoid` | Avoid |
| `Mitigate` | Mitigate |
| `Transfer` | Transfer |

### Choice values for `sn_risk_risk.response`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Accept` | Accept |
| `Avoid` | Avoid |
| `Mitigate` | Mitigate |
| `Transfer` | Transfer |

### Choice values for `sn_risk_risk.source_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Project Risk |
| `2` | Risk Event |

## Outgoing references from `sn_risk_risk` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `calculated_score` | `sn_risk_criteria` | `calculated_score.?` |
| `impact` | `sn_risk_criteria` | `impact.?` |
| `insurance_contract` | `ast_contract` | `insurance_contract.vendor_contract` |
| `likelihood` | `sn_risk_criteria` | `likelihood.?` |
| `original_calculated_score` | `sn_risk_criteria` | `original_calculated_score.?` |
| `original_residual_score` | `sn_risk_criteria` | `original_residual_score.?` |
| `original_score` | `sn_risk_criteria` | `original_score.?` |
| `residual_impact` | `sn_risk_criteria` | `residual_impact.?` |
| `residual_likelihood` | `sn_risk_criteria` | `residual_likelihood.?` |
| `residual_score` | `sn_risk_criteria` | `residual_score.?` |
| `score` | `sn_risk_criteria` | `score.?` |
| `source_risk` | `sn_risk_risk` | `source_risk.name` |
| `statement` | `sn_risk_definition` | `statement.name` |
| `vendor` | `core_company` | `vendor.name` |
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

## Incoming references (tables that point at `sn_risk_risk` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_risk_m2m_risk_control` | `sn_risk_risk` | `sn_risk_risk` |
| `sn_risk_risk` | `source_risk` | `sn_risk_risk` |
| `asmt_assessment_instance` | `sn_grc_item` | `sn_grc_item` |
| `sn_grc_issue` | `item` | `sn_grc_item` |
| `sn_grc_m2m_issue_item` | `sn_grc_item` | `sn_grc_item` |

## Related tables and join paths

- `sn_grc_profile` — via sn_risk_risk.profile -> sn_grc_profile. Entity, and through it the CI
- `sn_risk_definition` — via sn_risk_risk.statement -> sn_risk_definition. Risk statement
- `sn_compliance_control` — via sn_risk_m2m_risk_control.sn_risk_risk -> sn_risk_risk, .sn_compliance_control -> sn_compliance_control. Controls linked to the risk
- `sn_risk_criteria` — via sn_risk_risk.score / residual_score / calculated_score / impact / likelihood -> sn_risk_criteria. Labels of the scores (not curated; display_value)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Risk Management plugin.
- State values (sn_grc_item.state on this table): draft, assess, review, respond, monitor, retired. Exclude retired for current risks.
- Three scores, all references to sn_risk_criteria: score (inherent, before any response), residual_score (after the response) and calculated_score (worked out by the application, with factors for failed controls and indicators). Show the label of the criteria record, not the sys_id.
- Money view: SLE is the loss per event, ARO the events per year, and ALE the loss per year (SLE times ARO).
- Not the same as change_request.risk, the risk table of project management, or a vulnerability risk score.
- The Advanced Risk application keeps its assessments in other tables; it was not installed on the checked instance.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/t_CreateRiskState.html
