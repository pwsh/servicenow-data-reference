---
plugin: third-party-risk-management
title: "Third-party Risk Management"
plugin_id: "sn_vdr_risk_asmt"
kind: store_app
labels: ["Third-party Risk Management", "Vendor Core"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Third-party Risk Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [third-party-risk-management.md](third-party-risk-management.md).

## Third-party Risk Management

63 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) | External assessment | [`planned_task`](../tables/planned_task.md) | 28 | `ara_risk_assessment`→`sn_risk_advanced_risk_assessment_instance`, `assessment_template`→`sn_vdr_risk_asmt_template`, `computed_risk_rating`→`sn_grc_choice`, `engagement`→`sn_vdr_risk_asmt_vendor_engagement`, `issue_risk_rating`→`sn_grc_choice`, `original_risk_rating`→`sn_grc_choice`, `overridden_risk_rating`→`sn_grc_choice`, `repeating_assessment`→`sn_vdr_risk_asmt_repeating_assessment`, `risk_rating`→`sn_grc_choice`, `vendor`→[`core_company`](../tables/core_company.md) | An external assessment of a third party (supplier): questionnaires and document requests are sent, answered and reviewed, and a risk rating results. |
| `sn_vdr_risk_asmt_assessment_level_rating` | Assessment level risk rating |  | 12 | `assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `internal_assessment`→`sn_vdr_risk_asmt_internal_assessment`, `risk_area`→`sn_vdr_risk_asmt_risk_area`, `risk_rating`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_bs_weight_config` | Business service rating scale | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_vdr_risk_asmt_component` | Third-party component | `sn_vdr_risk_asmt_type` | 0 |  |  |
| `sn_vdr_risk_asmt_component_criteria` | Third-party component criteria | `sn_vdr_risk_asmt_type_criteria` | 0 |  |  |
| `sn_vdr_risk_asmt_component_definition` | Third-party component definition | `sn_vdr_risk_asmt_type_definition` | 0 |  |  |
| `sn_vdr_risk_asmt_def_rating_scale` | Default risk rating scale | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `questionnaire_template`→`asmt_metric_type`, `risk_rating`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_def_tier_scale` | Default third-party tiering scale | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `vendor_tier`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_default_issue_rating_scale` | Default issue risk rating scale | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `issue_risk_rating`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_doc_assessment` | Associated questionnaire | `sn_comp_asmt_doc_assessment` | 0 |  |  |
| `sn_vdr_risk_asmt_engagement_level_rating` | Engagement level risk rating |  | 14 | `control_risk_rating`→`sn_grc_choice`, `engagement`→`sn_vdr_risk_asmt_vendor_engagement`, `inherent_risk_rating`→`sn_grc_choice`, `residual_risk_rating`→`sn_grc_choice`, `risk_area`→`sn_vdr_risk_asmt_risk_area`, `risk_rating`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_engagement_risk_scoring_rule` | Engagement risk scoring rule | `sn_vdr_risk_asmt_risk_scoring_rule` | 0 |  |  |
| `sn_vdr_risk_asmt_internal_assessment` | Internal assessment | `sn_vdr_risk_asmt_vdr_tiering_assessment` | 0 |  |  |
| `sn_vdr_risk_asmt_internal_task` | Third-party risk task | [`planned_task`](../tables/planned_task.md) | 8 | `assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `engagement`→`sn_vdr_risk_asmt_vendor_engagement`, `issue`→`sn_vdr_risk_asmt_issue`, `respondent`→[`sys_user`](../tables/sys_user.md), `response_task`→`sn_risk_response_task`, `task_type`→`sn_grc_choice`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_issue` | Third-party risk issue | [`sn_grc_issue`](../tables/sn_grc_issue.md) | 9 | `assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `engagement`→`sn_vdr_risk_asmt_vendor_engagement`, `response_task`→`sn_risk_response_task`, `smart_assessment_instance`→`sn_smart_asmt_instance`, `vendor`→[`core_company`](../tables/core_company.md), `vendor_contact`→`vm_vdr_contact` |  |
| `sn_vdr_risk_asmt_issue_generation_rule` | Issue generation rules |  | 24 | `base_record`→`sn_vdr_risk_asmt_issue_generation_rule`, `issue_template`→`sys_template`, `metric`→`asmt_metric`, `metric_type`→`asmt_metric_type`, `parent_record`→`sn_vdr_risk_asmt_issue_generation_rule`, `sae_metric`→`sn_smart_asmt_question`, `sae_metric_type`→`sn_vdr_risk_asmt_sae_questionnaire_template`, `task_templates`→`sys_template`, `vendor_risk_assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) |  |
| `sn_vdr_risk_asmt_m2m_4th_party_sae_template` | Fourth-party questionnaire | `sn_vdr_risk_asmt_m2m_sae_template_asmt` | 2 | `sae_questionnaire_template`→`sn_vdr_risk_asmt_sae_questionnaire_template`, `vendor_risk_assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) |  |
| `sn_vdr_risk_asmt_m2m_asmt_doc_request` | Document request |  | 21 | `document_request`→`asmt_metric_type`, `questionnaire_instance`→`asmt_assessment_instance`, `risk_area_definition`→`sn_vdr_risk_asmt_risk_area_definition`, `vendor_risk_assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) |  |
| `sn_vdr_risk_asmt_m2m_asmt_questionnaire_template` | Questionnaire |  | 21 | `metric_type`→`asmt_metric_type`, `questionnaire_instance`→`asmt_assessment_instance`, `risk_area_definition`→`sn_vdr_risk_asmt_risk_area_definition`, `vendor_risk_assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) |  |
| `sn_vdr_risk_asmt_m2m_asmt_template_doc_req_template` | Assesment template to Document request template | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `assessment_template`→`sn_vdr_risk_asmt_template`, `document_request`→`asmt_metric_type` |  |
| `sn_vdr_risk_asmt_m2m_asmt_template_questionnaire_template` | Assessment template to questionnaire template | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `assessment_template`→`sn_vdr_risk_asmt_template`, `questionnaire_template`→`asmt_metric_type` |  |
| `sn_vdr_risk_asmt_m2m_asmt_template_sae_doc_req_template` | Assesment template to Document request template | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `assessment_template`→`sn_vdr_risk_asmt_template`, `sae_questionnaire_template`→`sn_vdr_risk_asmt_sae_questionnaire_template` |  |
| `sn_vdr_risk_asmt_m2m_asmt_template_sae_questionnaire_template` | Assessment template to questionnaire template | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `assessment_template`→`sn_vdr_risk_asmt_template`, `sae_questionnaire_template`→`sn_vdr_risk_asmt_sae_questionnaire_template` |  |
| `sn_vdr_risk_asmt_m2m_assessment_instance` | Third-party assessment to questionnaire |  | 12 | `assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `questionnaire`→`asmt_assessment_instance` |  |
| `sn_vdr_risk_asmt_m2m_contact_vendor_engagement` | Engagement contacts |  | 10 | `vendor_contact`→`vm_vdr_contact`, `vendor_engagement`→`sn_vdr_risk_asmt_vendor_engagement` |  |
| `sn_vdr_risk_asmt_m2m_doc_sae_template` | Document request | `sn_vdr_risk_asmt_m2m_sae_template_asmt` | 3 | `copy_responses_from`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `sae_questionnaire_template`→`sn_vdr_risk_asmt_sae_questionnaire_template`, `vendor_risk_assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) |  |
| `sn_vdr_risk_asmt_m2m_engagement_vendor_service` | Business service to third-party engagement |  | 9 | `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `vendor_engagement`→`sn_vdr_risk_asmt_vendor_engagement` |  |
| `sn_vdr_risk_asmt_m2m_fourth_party_template` | Fourth-party questionnaire |  | 21 | `metric_type`→`asmt_metric_type`, `questionnaire_instance`→`asmt_assessment_instance`, `risk_area_definition`→`sn_vdr_risk_asmt_risk_area_definition`, `vendor_risk_assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) |  |
| `sn_vdr_risk_asmt_m2m_issue_to_question` | Issue to question |  | 7 | `asmt_assessment_instance_question`→`asmt_assessment_instance_question`, `sn_vdr_risk_asmt_issue`→`sn_vdr_risk_asmt_issue` |  |
| `sn_vdr_risk_asmt_m2m_issue_to_sae_question` | Issue to question |  | 9 | `issue`→`sn_vdr_risk_asmt_issue`, `question`→`sn_smart_asmt_question_instance` |  |
| `sn_vdr_risk_asmt_m2m_sae_template_asmt` | Questionnaires |  | 17 | `original_risk_rating`→`sn_grc_choice`, `risk_rating`→`sn_grc_choice`, `sae_questionnaire_instance`→`sn_smart_asmt_instance` |  |
| `sn_vdr_risk_asmt_m2m_tiering_asmt_questionnaire` | Third-party internal assessment to questionnaire |  | 9 | `metric_type`→`asmt_metric_type`, `vdr_tiering_assessment`→`sn_vdr_risk_asmt_vdr_tiering_assessment` |  |
| `sn_vdr_risk_asmt_m2m_tiering_sae_template` | Third-party internal assessment to questionnaire | `sn_vdr_risk_asmt_m2m_sae_template_asmt` | 3 | `copy_responses_from`→`sn_vdr_risk_asmt_vdr_tiering_assessment`, `sae_questionnaire_template`→`sn_vdr_risk_asmt_sae_questionnaire_template`, `vdr_tiering_assessment`→`sn_vdr_risk_asmt_vdr_tiering_assessment` |  |
| `sn_vdr_risk_asmt_m2m_tpra_sae_template` | External assessment questionnaire | `sn_vdr_risk_asmt_m2m_sae_template_asmt` | 3 | `copy_responses_from`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `sae_questionnaire_template`→`sn_vdr_risk_asmt_sae_questionnaire_template`, `vendor_risk_assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) |  |
| `sn_vdr_risk_asmt_m2m_upstream_downstream` | Downstream supplier |  | 18 | `assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `downstream`→[`core_company`](../tables/core_company.md), `questionnaire`→`asmt_assessment_instance`, `questionnaire_category`→`asmt_metric_category`, `section_instance`→`sn_smart_asmt_section_instance`, `smart_assessment_instance`→`sn_smart_asmt_instance`, `upstream`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_m2m_vendor_service` | Business service to third-party |  | 9 | `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_repeating_assessment` | Repeating assessment |  | 18 | `assessment_template`→`sn_vdr_risk_asmt_template`, `engagement`→`sn_vdr_risk_asmt_vendor_engagement`, `vendor`→[`core_company`](../tables/core_company.md) | Schedule that creates assessments. |
| `sn_vdr_risk_asmt_risk_area` | Third-party risk area | `sn_vdr_risk_asmt_type` | 0 |  |  |
| `sn_vdr_risk_asmt_risk_area_criteria` | Third-party risk area criteria | `sn_vdr_risk_asmt_type_criteria` | 0 |  |  |
| `sn_vdr_risk_asmt_risk_area_definition` | Third-party risk area definition | `sn_vdr_risk_asmt_type_definition` | 0 |  |  |
| `sn_vdr_risk_asmt_risk_area_level_rating` | Third-party risk area level rating |  | 14 | `component`→`sn_vdr_risk_asmt_component`, `control_risk_rating`→`sn_grc_choice`, `inherent_risk_rating`→`sn_grc_choice`, `residual_risk_rating`→`sn_grc_choice`, `risk_area`→`sn_vdr_risk_asmt_risk_area`, `risk_rating`→`sn_grc_choice`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_risk_scoring_rule` | Risk scoring rule | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `risk_area_criteria`→`sn_vdr_risk_asmt_risk_area_criteria` |  |
| `sn_vdr_risk_asmt_sae_questionnaire_template` | TPRM questionnaire template | `sn_smart_asmt_template` | 2 | `risk_area_definition`→`sn_vdr_risk_asmt_risk_area_definition` |  |
| `sn_vdr_risk_asmt_sae_rating_scale` | Smart assessment engine default risk rating scale |  | 13 | `purpose`→`sn_smart_asmt_template_category`, `questionnaire_template`→`sn_vdr_risk_asmt_sae_questionnaire_template`, `risk_rating`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_score_mapping` | Risk rating scale |  | 13 | `risk_rating`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_security_score` | Risk intelligence score |  | 20 | `normalized_rating`→`sn_grc_choice`, `provider`→`sn_vdr_risk_asmt_tpss_provider`, `request_type`→`sn_tprm_dd_risk_intel_request_type`, `score_provider`→`sn_vdr_risk_asmt_tpss_provider_basic`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_take_link` | Take assessment link |  | 12 | `assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `assignee`→`vm_vdr_contact`, `questionnaire_template`→`asmt_metric_type`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_task` | Third-party risk task | [`planned_task`](../tables/planned_task.md) | 9 | `assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `engagement`→`sn_vdr_risk_asmt_vendor_engagement`, `issue`→`sn_vdr_risk_asmt_issue`, `response_task`→`sn_risk_response_task`, `task_type`→`sn_grc_choice`, `vendor`→[`core_company`](../tables/core_company.md), `vendor_contact`→`vm_vdr_contact` |  |
| `sn_vdr_risk_asmt_template` | Assessment template | [`sys_metadata`](../tables/sys_metadata.md) | 9 |  | Template of an assessment. |
| `sn_vdr_risk_asmt_tiering_scale` | Third-party internal rating/tiering scale |  | 14 | `vendor_tier`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_tpss_provider` | Risk intelligence provider service |  | 30 | `copy_mapping_from`→`sn_vdr_risk_asmt_tpss_provider`, `risk_area`→`sn_vdr_risk_asmt_risk_area_definition`, `score_provider`→`sn_vdr_risk_asmt_tpss_provider_basic`, `score_type`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_tpss_provider_basic` | Risk intelligence provider |  | 13 |  |  |
| `sn_vdr_risk_asmt_tpss_rule` | Provider-based submission rule |  | 29 | `issue_template`→`sys_template`, `provider`→`sn_vdr_risk_asmt_tpss_provider`, `recipient`→[`sys_user`](../tables/sys_user.md), `risk_rating`→`sn_grc_choice`, `task_template`→`sys_template`, `template`→`sn_vdr_risk_asmt_template`, `tier`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_tpss_subfactor` | Risk intelligence subfactors |  | 12 | `provider_service`→`sn_vdr_risk_asmt_tpss_provider`, `score_provider`→`sn_vdr_risk_asmt_tpss_provider_basic`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_type` | Type | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `scoring_method`→`sn_grc_choice`, `type_criteria`→`sn_vdr_risk_asmt_type_criteria`, `type_definition`→`sn_vdr_risk_asmt_type_definition` |  |
| `sn_vdr_risk_asmt_type_criteria` | Type criteria | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `sn_vdr_risk_asmt_type_definition` | Type definition | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `default_scoring_method`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_ua_activity` | Usage analytics activity |  | 13 | `activity`→[`planned_task`](../tables/planned_task.md), `engagement`→`sn_vdr_risk_asmt_vendor_engagement`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_vdr_tiering_assessment` | Internal assessment | [`planned_task`](../tables/planned_task.md) | 8 | `ara_risk_assessment`→`sn_risk_advanced_risk_assessment_instance`, `engagement`→`sn_vdr_risk_asmt_vendor_engagement`, `tiering_assessment_assessors`→[`sys_user`](../tables/sys_user.md), `vendor`→[`core_company`](../tables/core_company.md), `vendor_tier`→`sn_grc_choice` |  |
| `sn_vdr_risk_asmt_vendor_assessment_rule` | Tier based assessment submission rules |  | 14 | `template`→`sn_vdr_risk_asmt_template`, `tier`→`sn_grc_choice`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_vendor_component_level_rating` | Third-party component level risk rating |  | 13 | `component`→`sn_vdr_risk_asmt_component`, `control_risk_rating`→`sn_grc_choice`, `inherent_risk_rating`→`sn_grc_choice`, `residual_risk_rating`→`sn_grc_choice`, `risk_rating`→`sn_grc_choice`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_vdr_risk_asmt_vendor_engagement` | Third-party engagement |  | 40 | `business_owners`→[`sys_user`](../tables/sys_user.md), `computed_risk_rating`→`sn_grc_choice`, `overridden_risk_rating`→`sn_grc_choice`, `risk_rating`→`sn_grc_choice`, `scoring_rule_ref`→`sn_vdr_risk_asmt_engagement_risk_scoring_rule`, `type`→`sn_grc_choice`, `vendor`→[`core_company`](../tables/core_company.md), `vendor_manager`→[`sys_user`](../tables/sys_user.md), `vendor_tier`→`sn_grc_choice` | One service or contract with a third party. |
| `sn_vdr_risk_asmt_vendor_risk_scoring_rule` | Third-party risk scoring rule | `sn_vdr_risk_asmt_risk_scoring_rule` | 1 | `risk_component_criteria`→`sn_vdr_risk_asmt_component_criteria` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
