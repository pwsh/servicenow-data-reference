---
plugin: contracts-core
title: "Contracts Core"
plugin_id: "sn_cm_core"
kind: store_app
labels: ["Contracts Core", "Legal and Contracts Common Utilities"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Contracts Core: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [contracts-core.md](contracts-core.md).

## Contracts Core

29 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_cm_core_amendment_history` | Amendment history |  | 13 | `amendment_request`→[`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md), `contract`→[`ast_contract`](../tables/ast_contract.md) | Old and new values of contract fields changed by an amendment. |
| `sn_cm_core_clause` | Clause | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `contract_type`→`sn_cm_core_contract_type` | Standard clauses for use in contracts. |
| `sn_cm_core_clause_variation` | Clause Variation | [`sys_metadata`](../tables/sys_metadata.md) | 20 | `applies_to`→`user_criteria`, `clause`→`sn_cm_core_clause`, `parent_clause_variation`→`sn_cm_core_clause_variation`, `source_content`→`sn_cm_core_clause_variation` | Alternative wording of a clause. |
| `sn_cm_core_clause_variation_field` | Clause Variation Field | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `clause_variation`→`sn_cm_core_clause_variation` |  |
| `sn_cm_core_contract_configuration` | Contract Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `template`→`sn_doc_word_template` | Setup that says which template and contract table a request uses. |
| `sn_cm_core_contract_execution` | Contract Execution |  | 19 | `contract`→[`ast_contract`](../tables/ast_contract.md), `contract_configuration`→`sn_cm_core_contract_configuration`, `contract_type`→`sn_cm_core_contract_type`, `contracts`→[`ast_contract`](../tables/ast_contract.md), `request`→[`task`](../tables/task.md), `template_rule`→`sn_cm_core_contract_template_rule` | The process that builds and signs a contract. Links a request (any task) to ast_contract. |
| `sn_cm_core_contract_repository_mapping` | Contract Repository Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `contract_configuration`→`sn_cm_core_contract_configuration`, `record_producer`→[`sc_cat_item_producer`](../tables/sc_cat_item_producer.md), `template_mapping`→`sn_doc_pdf_template_mapping`, `variable`→`item_option_new` | Says which request fields are copied to the contract record. |
| [`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md) | Contract Request | [`task`](../tables/task.md) | 36 | `contract_configuration`→`sn_cm_core_contract_configuration`, `contract_type`→`sn_cm_core_contract_type`, `parent_contract`→[`ast_contract`](../tables/ast_contract.md), `parent_contract_request`→[`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md), `previous_contract`→[`ast_contract`](../tables/ast_contract.md), `requested_for`→[`sys_user`](../tables/sys_user.md), `scope_application`→`sys_scope`, `signer_rule`→`sn_cm_core_signer_rule`, `template`→`sn_doc_word_template`, `template_rule`→`sn_cm_core_contract_template_rule` | A request to create, amend or renew a contract, followed from draft to signature. |
| `sn_cm_core_contract_request_m2m_contract_repository` | Contract Request Repository |  | 12 | `contract_repository`→[`ast_contract`](../tables/ast_contract.md), `contract_request`→[`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md), `contract_type`→`sn_cm_core_contract_type` | Joins a request to its record in ast_contract. |
| `sn_cm_core_contract_template_rule` | Contract Template Rule | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `category`→`sn_doc_template_category`, `template`→`sn_doc_word_template` | Rules that choose a template. |
| `sn_cm_core_contract_type` | Contract Type | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  | List of contract types. 10 rows on the checked instance. |
| `sn_cm_core_contract_type_m2m_contract_model` | Contract Type - Contract Model Mapping |  | 8 | `contract_model`→`cmdb_contract_product_model`, `contract_type`→`sn_cm_core_contract_type` | Maps contract types to contract models, which ast_contract uses. |
| `sn_cm_core_document` | Contract Document | `ds_document` | 9 | `contract_type`→`sn_cm_core_contract_type` | A contract document. |
| `sn_cm_core_document_reference` | Contract Document References | `ds_document_references` | 1 | `contract_request`→[`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md) |  |
| `sn_cm_core_document_revision` | Contract Document Revision | `ds_document_version` | 13 |  | One version of a contract document, with approval and review status. |
| `sn_cm_core_external_storage_comparisons` | External Storage Comparisons |  | 15 | `additional_watchlist`→[`sys_user`](../tables/sys_user.md), `generated_compared_doc`→[`sys_attachment`](../tables/sys_attachment.md), `source_attachment_id`→[`sys_attachment`](../tables/sys_attachment.md), `source_document_revision`→`sn_cm_core_document_revision`, `target_attachment_id`→[`sys_attachment`](../tables/sys_attachment.md), `target_document_revision`→`sn_cm_core_document_revision`, `triggered_by`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_cm_core_external_storage_permission` | External Storage Permission |  | 18 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_cm_core_imported_clause` | Imported Clause | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `clause`→`sn_cm_core_clause`, `word_template`→`sn_doc_word_template` |  |
| `sn_cm_core_integration_core` | Contract Integration |  | 15 |  |  |
| `sn_cm_core_integration_esignature` | Electronic Signature | `sn_cm_core_integration_core` | 0 |  | Setup of an electronic signature service. |
| `sn_cm_core_integration_external_storage` | External Storage | `sn_cm_core_integration_core` | 1 |  | Setup of an outside document store. |
| `sn_cm_core_m2m_clause_word_template` | Clause mapping | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `clause`→`sn_cm_core_clause`, `word_template`→`sn_doc_word_template` |  |
| `sn_cm_core_m2m_contract_type_template` | Contract Type Association | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `contract_type`→`sn_cm_core_contract_type`, `template`→`sn_doc_word_template` |  |
| `sn_cm_core_parent_child_mapping` | Parent Child Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `child_contract_type`→`sn_cm_core_contract_type`, `parent_contract_type`→`sn_cm_core_contract_type` | Fields that a child contract takes over from its parent. |
| `sn_cm_core_review_task` | Review Task | [`task`](../tables/task.md) | 7 | `contract_type`→`sn_cm_core_contract_type`, `document_revision`→`sn_cm_core_document_revision` | Task for a colleague to review a document. |
| `sn_cm_core_signer_m2m_participant_mapping` | Signers Mapping |  | 10 | `participant`→`sn_doc_participant`, `signer`→[`sys_user`](../tables/sys_user.md), `signer_rule`→`sn_cm_core_signer_rule` |  |
| `sn_cm_core_signer_rule` | Internal Signatory Rule |  | 12 | `template`→`sn_doc_word_template` | Rules that choose who signs for our company. |
| `sn_cm_core_signer_task` | Signatory | [`sn_doc_task`](../tables/sn_doc_task.md) | 9 | `internal_signer`→[`sys_user`](../tables/sys_user.md), `signer`→`sn_cm_core_signer` | One person's signature. signature_date_time shows when it was given. |
| `sn_cm_core_supporting_file` | Supporting File | `sn_cm_core_document_revision` | 0 |  |  |

## Legal and Contracts Common Utilities

7 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_lco_cmn_application_property` | LCO Application Property |  | 9 |  |  |
| `sn_lco_cmn_legal_contract_analysis_playbook` | Legal and Contract Analysis Playbook | [`sys_metadata`](../tables/sys_metadata.md) | 10 |  |  |
| `sn_lco_overall_risk_assessment_score` | Overall risk assessment score |  | 13 | `record`→[`task`](../tables/task.md), `risk_assessment`→`sn_lco_risk_assessment` | Total risk score and level for one task. |
| `sn_lco_risk_assessment` | Risk assessment | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `report_template`→`sn_doc_template`, `risk_score_configuration`→`sys_decision` | Setup of a risk assessment for a table. |
| `sn_lco_risk_factor` | Risk factor | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `risk_assessment`→`sn_lco_risk_assessment`, `subflow`→`sys_hub_flow` | One thing that is looked at when scoring risk, with its weight. |
| `sn_lco_risk_factor_conditions` | Risk factor conditions | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `risk_factor`→`sn_lco_risk_factor` |  |
| `sn_lco_risk_response` | Risk response |  | 13 | `overall_assessment`→`sn_lco_overall_risk_assessment_score`, `record`→[`task`](../tables/task.md), `risk_factor`→`sn_lco_risk_factor` | Score and reasoning for one risk factor. |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
