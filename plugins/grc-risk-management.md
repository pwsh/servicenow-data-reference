---
plugin: grc-risk-management
title: "GRC: Risk Management"
plugin_id: "sn_risk"
kind: store_app
labels: ["GRC: Risk Management"]
export: instance-modules
release: brazil
doc_type: plugin
---

# GRC: Risk Management

Records the risks of the organisation: a library of risk statements, and one risk per entity with its scores, response and linked controls.

## What it adds

- Risk statements and risk frameworks as a library.
- Risks per entity with inherent, residual and calculated scores, as ratings and as yearly loss.
- Links between risks and the controls that reduce them.
- Response tasks for treating a risk.

## Install and dependencies

- Name: GRC: Risk Management (`sn_risk`)
- Kind: store_app, version 23.0.3
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): GRC: Risk Management
- Requires:
  - GRC: Profiles (sn_grc)

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- Demo data could not be added through the CI/CD API after the install; it was loaded from the web interface (626 risks).

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_risk_definition`](../tables/sn_risk_definition.md) | One risk statement. | Risk managers. |
| [`sn_risk_risk`](../tables/sn_risk_risk.md) | One risk statement applied to one entity. | Generated from risk statements and entities, or entered by hand; risk owners assess it; the application calculates scores. |
| [`sn_risk_m2m_risk_control`](../tables/sn_risk_m2m_risk_control.md) | One link between a risk and a control. | Risk managers, or generated with the risk. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_risk_definition`](../tables/sn_risk_definition.md) | Risk Statement | [`sn_grc_content`](../tables/sn_grc_content.md) | yes | A risk statement: a general risk in the library, such as loss of customer data. |
| `sn_risk_framework` | Risk Framework | [`sn_grc_document`](../tables/sn_grc_document.md) | no | Risk framework; no columns of its own beyond sn_grc_document. |
| [`sn_risk_m2m_risk_control`](../tables/sn_risk_m2m_risk_control.md) | Risk to Control |  | yes | Link between a risk and a control that helps to reduce it. |
| `sn_risk_response_sub_task` | Action Item | [`task`](../tables/task.md) | no | Part of a risk response task. |
| `sn_risk_response_task` | Risk Response Task | [`task`](../tables/task.md) | no | Task for treating a risk. |
| [`sn_risk_risk`](../tables/sn_risk_risk.md) | Risk | [`sn_grc_item`](../tables/sn_grc_item.md) | yes | A risk: one risk statement applied to one entity, with its owner, scores and chosen response. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [grc-risk-management-catalog.md](grc-risk-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| GRC: Risk Management | 22 | 170 | [`sn_risk_definition`](../tables/sn_risk_definition.md), [`sn_risk_m2m_risk_control`](../tables/sn_risk_m2m_risk_control.md), [`sn_risk_risk`](../tables/sn_risk_risk.md) |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`sn_grc_profile`](../tables/sn_grc_profile.md) | `sn_risk_calculated_score` | Calculated score | reference | `sn_risk_criteria` | Calculated risk score of the entity. |
| [`sn_grc_profile`](../tables/sn_grc_profile.md) | `sn_risk_residual_score` | Residual score | reference | `sn_risk_criteria` | Risk score of the entity after responses and controls. |
| [`sn_grc_profile`](../tables/sn_grc_profile.md) | `sn_risk_score` | Inherent score | reference | `sn_risk_criteria` | Inherent risk score of the entity, before responses and controls. |

## Choices added

### `sn_risk_framework.state`

| Value | Label |
|---|---|
| `approval` | Approval |
| `draft` | Draft |
| `published` | Published |
| `retired` | Retired |
| `review` | Review |

### `sn_risk_response_sub_task.state`

| Value | Label |
|---|---|
| `10` | Draft |
| `20` | Assigned |
| `30` | Work In Progress |
| `40` | Review |
| `50` | Closed |

### `sn_risk_response_task.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `10` | Awaiting Approval |
| `2` | Work In Progress |
| `3` | Closed Complete |
| `7` | Cancelled |

### `sn_risk_risk.acceptance_state`

| Value | Label |
|---|---|
| `3` | Approved |
| `4` | Rejected |

### `sn_risk_risk.original_response`

| Value | Label |
|---|---|
| `Accept` | Accept |
| `Avoid` | Avoid |
| `Mitigate` | Mitigate |
| `Transfer` | Transfer |

### `sn_risk_risk.response`

| Value | Label |
|---|---|
| `Accept` | Accept |
| `Avoid` | Avoid |
| `Mitigate` | Mitigate |
| `Transfer` | Transfer |

### `sn_risk_risk.source_type`

| Value | Label |
|---|---|
| `1` | Project Risk |
| `2` | Risk Event |

### `sn_risk_risk.state`

| Value | Label |
|---|---|
| `assess` | Assess |
| `draft` | Draft |
| `monitor` | Monitor |
| `respond` | Respond |
| `retired` | Retired |
| `review` | Review |

### `sn_risk_risk.status`

| Value | Label |
|---|---|
| `acceptable` | Acceptable |
| `exceeds_tolerance` | Exceeds Tolerance |
| `not_accessed` | Not Assessed |
| `warning` | Warning |

## Columns of the new tables

### [`sn_risk_definition`](../tables/sn_risk_definition.md) Risk Statement

Extends [`sn_grc_content`](../tables/sn_grc_content.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `additional_information` | Additional information | string |  | Extra free text. |
| `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit and hidden from second-line users. |
| `default_inherent_aro` | Inherent ARO | decimal |  | Default yearly rate before any response. |
| `default_inherent_sle` | Inherent SLE | currency |  | Default loss per event before any response. |
| `default_residual_aro` | Residual ARO | decimal |  | Default yearly rate after the response. |
| `default_residual_sle` | Residual SLE | currency |  | Default loss per event after the response. |
| `description` | Description | string |  | What the risk is. |
| `impact` | Inherent impact | reference | `sn_risk_criteria` | Default impact before any response. |
| `likelihood` | Inherent likelihood | reference | `sn_risk_criteria` | Default likelihood before any response. |
| `residual_impact` | Residual impact | reference | `sn_risk_criteria` | Default impact after the response. |
| `residual_likelihood` | Residual likelihood | reference | `sn_risk_criteria` | Default likelihood after the response. |
| `source_risk_statement` | Audit entry source | reference | [`sn_risk_definition`](../tables/sn_risk_definition.md) | Risk statement an internal audit copy was made from. |

### `sn_risk_framework` Risk Framework

Extends [`sn_grc_document`](../tables/sn_grc_document.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### [`sn_risk_m2m_risk_control`](../tables/sn_risk_m2m_risk_control.md) Risk to Control

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `sn_compliance_control` | Control | reference | [`sn_compliance_control`](../tables/sn_compliance_control.md) | The control linked to the risk. |
| `sn_risk_risk` | Risk | reference | [`sn_risk_risk`](../tables/sn_risk_risk.md) | The risk. |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_domain_path` | Domain Path | domain_path |  | Domain Path |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |

### `sn_risk_response_sub_task` Action Item

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | Functional domain |
| `plan` | Plan of action | string |  | Plan of action |
| `risk_response_task` | Risk response task | reference | `sn_risk_response_task` | Risk response task |

### `sn_risk_response_task` Risk Response Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | Functional domain |
| `plan` | Plan | string |  | Plan |
| `risk` | Risk | reference | [`sn_risk_risk`](../tables/sn_risk_risk.md) | Risk |

### [`sn_risk_risk`](../tables/sn_risk_risk.md) Risk

Extends [`sn_grc_item`](../tables/sn_grc_item.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `acceptance_end_date` | Acceptance end date | glide_date |  | Date until which the risk is accepted. |
| `acceptance_state` | Acceptance state | string |  | Result of the acceptance request. |
| `apply_reason` | Risk relevance | string |  | Why the risk applies to the organisation. |
| `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit and hidden from second-line users. |
| `avoidance_steps` | Avoidance steps | string |  | Steps to avoid the risk. |
| `calculated_ale` | Calculated ALE | currency |  | Calculated yearly loss. |
| `calculated_risk_factor` | Calculated risk factor | integer |  | Factor used for the calculated score. |
| `calculated_score` | Calculated score | reference | `sn_risk_criteria` | Score the application calculates from the risk factors. See the notes for the difference from score and residual_score. |
| `control_failure_factor` | Control failure factor | integer |  | Part of the factor that comes from failed controls. |
| `impact` | Inherent impact | reference | `sn_risk_criteria` | Impact before any response. |
| `indicator_failure_factor` | Indicator failure factor | integer |  | Part of the factor that comes from failed indicators. |
| `inherent_ale` | Inherent ALE | currency |  | Yearly loss expected before any response (single loss times yearly rate). |
| `inherent_aro` | Inherent ARO | decimal |  | Times per year the event is expected before any response. |
| `inherent_sle` | Inherent SLE | currency |  | Loss per event before any response. |
| `insurance_contract` | Insurance contract | reference | [`ast_contract`](../tables/ast_contract.md) | Insurance contract when the risk is transferred. |
| `justification` | Justification | string |  | Reason for the chosen response. |
| `likelihood` | Inherent likelihood | reference | `sn_risk_criteria` | Likelihood before any response. |
| `original_calculated_ale` | Original Calculated ALE | currency |  | calculated_ale as first recorded. |
| `original_calculated_score` | Original Calculated score | reference | `sn_risk_criteria` | calculated_score as first recorded. |
| `original_inherent_ale` | Original Inherent ALE | currency |  | inherent_ale as first recorded. |
| `original_inherent_aro` | Inherent ARO | decimal |  | inherent_aro as first recorded. |
| `original_inherent_sle` | Original Inherent SLE | currency |  | inherent_sle as first recorded. |
| `original_residual_ale` | Original Residual ALE | currency |  | residual_ale as first recorded. |
| `original_residual_aro` | Residual ARO | decimal |  | residual_aro as first recorded. |
| `original_residual_score` | Original residual score | reference | `sn_risk_criteria` | residual_score as first recorded. |
| `original_residual_sle` | Original Residual SLE | currency |  | residual_sle as first recorded. |
| `original_response` | Original Response | string |  | Response as first chosen. |
| `original_score` | Original inherent score | reference | `sn_risk_criteria` | Inherent score as first recorded. |
| `percent_fail` | Control non-compliance percentage | percent_complete |  | Percentage of controls that are not compliant. |
| `percent_pass` | Control compliance percentage | percent_complete |  | Percentage of controls that are compliant. |
| `plan` | Plan | string |  | Plan for treating the risk. |
| `residual_ale` | Residual ALE | currency |  | Yearly loss expected after the response. |
| `residual_aro` | Residual ARO | decimal |  | Times per year the event is expected after the response. |
| `residual_impact` | Residual impact | reference | `sn_risk_criteria` | Impact after the response. |
| `residual_likelihood` | Residual likelihood | reference | `sn_risk_criteria` | Likelihood after the response. |
| `residual_score` | Residual score | reference | `sn_risk_criteria` | Score after the response. |
| `residual_sle` | Residual SLE | currency |  | Loss per event after the response. |
| `response` | Response | string |  | Chosen treatment of the risk. |
| `score` | Inherent score | reference | `sn_risk_criteria` | Inherent score, before any response. |
| `source_record` | Source record | document_id |  | Record the risk was raised from; read it together with table. |
| `source_risk` | Audit entry source | reference | [`sn_risk_risk`](../tables/sn_risk_risk.md) | Risk an internal audit copy was made from. |
| `source_type` | Source type | string |  | Whether the risk came from a project risk or a risk event. |
| `statement` | Risk Statement | reference | [`sn_risk_definition`](../tables/sn_risk_definition.md) | The risk statement this risk was created from. |
| `table` | Table | table_name |  | Table of the record in source_record. |
| `vendor` | Vendor | reference | [`core_company`](../tables/core_company.md) | Company the risk is transferred to. |

## Notes for models

- Reach the CI through sn_risk_risk.profile -> sn_grc_profile.cmdb_ci.
- Scores are references to sn_risk_criteria; read its display_value.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/t_CreateRiskState.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
