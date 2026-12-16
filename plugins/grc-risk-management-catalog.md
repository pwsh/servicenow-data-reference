---
plugin: grc-risk-management
title: "GRC: Risk Management"
plugin_id: "sn_risk"
kind: store_app
labels: ["GRC: Risk Management"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# GRC: Risk Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [grc-risk-management.md](grc-risk-management.md).

## GRC: Risk Management

22 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_comp_asmt_m2m_risk_statement_metric` | Risk statement to Assessment Metric |  | 9 | `metric`→[`asmt_metric`](../tables/asmt_metric.md), `risk_statement`→[`sn_risk_definition`](../tables/sn_risk_definition.md) |  |
| `sn_comp_asmt_m2m_risk_statement_metric_definition` | Risk statement to Assessment Metric Definition |  | 9 | `metric_definition`→`asmt_metric_definition`, `risk_statement`→[`sn_risk_definition`](../tables/sn_risk_definition.md) |  |
| `sn_risk_acceptance_task` | Risk Acceptance | `sn_risk_response_task` | 3 | `approvers`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_risk_avoidance_task` | Risk Avoidance | `sn_risk_response_task` | 1 |  |  |
| `sn_risk_color_setting` | Color Setting | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `color`→`sys_report_color`, `functional_domain`→`sn_grc_functional_domain`, `impact`→`sn_risk_criteria`, `likelihood`→`sn_risk_criteria` |  |
| `sn_risk_criteria` | Risk Criteria |  | 14 | `functional_domain`→`sn_grc_functional_domain` | Labels and limits of the score levels. |
| [`sn_risk_definition`](../tables/sn_risk_definition.md) | Risk Statement | [`sn_grc_content`](../tables/sn_grc_content.md) | 12 | `impact`→`sn_risk_criteria`, `likelihood`→`sn_risk_criteria`, `residual_impact`→`sn_risk_criteria`, `residual_likelihood`→`sn_risk_criteria`, `source_risk_statement`→[`sn_risk_definition`](../tables/sn_risk_definition.md) | A risk statement: a general risk in the library, such as loss of customer data. |
| `sn_risk_framework` | Risk Framework | [`sn_grc_document`](../tables/sn_grc_document.md) | 0 |  | Risk framework; no columns of its own beyond sn_grc_document. |
| `sn_risk_m2m_framework_profile_type` | Risk Framework to Entity Type | `sn_grc_m2m_document_profile_type` | 2 | `sn_grc_profile_type`→`sn_grc_profile_type`, `sn_risk_framework`→`sn_risk_framework` |  |
| [`sn_risk_m2m_risk_control`](../tables/sn_risk_m2m_risk_control.md) | Risk to Control |  | 9 | `sn_compliance_control`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `sn_risk_risk`→[`sn_risk_risk`](../tables/sn_risk_risk.md) | Link between a risk and a control that helps to reduce it. |
| `sn_risk_m2m_risk_definition_policy_statement` | Risk Statement to Control Objective |  | 10 | `sn_compliance_policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `sn_risk_definition`→[`sn_risk_definition`](../tables/sn_risk_definition.md) |  |
| `sn_risk_m2m_risk_definition_profile_type` | Risk Statement to Entity Type | `sn_grc_m2m_content_profile_type` | 2 | `sn_grc_profile_type`→`sn_grc_profile_type`, `statement`→[`sn_risk_definition`](../tables/sn_risk_definition.md) |  |
| `sn_risk_m2m_risk_mitigation_control` | Risk Mitigation to Control |  | 9 | `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `risk_mitigation`→`sn_risk_mitigation_task` |  |
| `sn_risk_m2m_risk_risk` | Risk Relationship |  | 9 | `downstream_risk`→[`sn_risk_risk`](../tables/sn_risk_risk.md), `upstream_risk`→[`sn_risk_risk`](../tables/sn_risk_risk.md) |  |
| `sn_risk_m2m_risk_task` | Risk Tasks |  | 9 | `risk`→[`sn_risk_risk`](../tables/sn_risk_risk.md), `task`→[`task`](../tables/task.md) |  |
| `sn_risk_mitigation_task` | Risk Mitigation | `sn_risk_response_task` | 0 |  |  |
| `sn_risk_response_sub_task` | Action Item | [`task`](../tables/task.md) | 3 | `functional_domain`→`sn_grc_functional_domain`, `risk_response_task`→`sn_risk_response_task` | Part of a risk response task. |
| `sn_risk_response_task` | Risk Response Task | [`task`](../tables/task.md) | 3 | `functional_domain`→`sn_grc_functional_domain`, `risk`→[`sn_risk_risk`](../tables/sn_risk_risk.md) | Task for treating a risk. |
| [`sn_risk_risk`](../tables/sn_risk_risk.md) | Risk | [`sn_grc_item`](../tables/sn_grc_item.md) | 45 | `calculated_score`→`sn_risk_criteria`, `impact`→`sn_risk_criteria`, `insurance_contract`→[`ast_contract`](../tables/ast_contract.md), `likelihood`→`sn_risk_criteria`, `original_calculated_score`→`sn_risk_criteria`, `original_residual_score`→`sn_risk_criteria`, `original_score`→`sn_risk_criteria`, `residual_impact`→`sn_risk_criteria`, `residual_likelihood`→`sn_risk_criteria`, `residual_score`→`sn_risk_criteria`, `score`→`sn_risk_criteria`, `source_risk`→[`sn_risk_risk`](../tables/sn_risk_risk.md), `statement`→[`sn_risk_definition`](../tables/sn_risk_definition.md), `vendor`→[`core_company`](../tables/core_company.md) | A risk: one risk statement applied to one entity, with its owner, scores and chosen response. |
| `sn_risk_risk_response_task_approval` | Risk Response Task Approval | `sn_grc_appr_approval` | 2 | `functional_domain`→`sn_grc_functional_domain`, `risk_response_task`→`sn_risk_response_task` |  |
| `sn_risk_risk_triage` | Risk triage |  | 13 | `category`→`sn_grc_choice`, `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `risk_statement`→[`sn_risk_definition`](../tables/sn_risk_definition.md) |  |
| `sn_risk_transfer_task` | Risk Transfer | `sn_risk_response_task` | 2 | `insurance_contract`→[`ast_contract`](../tables/ast_contract.md), `vendor`→[`core_company`](../tables/core_company.md) |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
