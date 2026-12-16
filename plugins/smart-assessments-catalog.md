---
plugin: smart-assessments
title: "Smart Assessment Engine"
plugin_id: "sn_smart_asmt"
kind: store_app
labels: ["Smart Assessment Core", "Smart Assessment Collaboration", "Smart Assessment Migration tools", "Basic Scoring for Smart Assessments", "Post Assessment Actions for Smart Assessments", "Advanced Response Automation for Smart assessments", "Recommendation template"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Smart Assessment Engine: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [smart-assessments.md](smart-assessments.md).

## Advanced Response Automation for Smart assessments

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_smart_resp_auto_predicate_instance` | Response automation predicate instance | `sn_smart_asmt_predicate_instance` | 2 | `question_instance`→`sn_smart_asmt_question_instance` |  |

## Basic Scoring for Smart Assessments

9 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_smart_scoring_metric` | Metric | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `assessment_template`→`sn_smart_asmt_template`, `normalization_strategy`→`sn_smart_scoring_normalization_strategy` |  |
| `sn_smart_scoring_metric_instance` | Metric instance |  | 9 | `assessment_instance`→`sn_smart_asmt_instance`, `metric`→`sn_smart_scoring_metric` |  |
| `sn_smart_scoring_metric_mapping` | Metric mapping | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `assessment_template`→`sn_smart_asmt_template`, `metric`→`sn_smart_scoring_metric`, `section`→`sn_smart_asmt_section` |  |
| `sn_smart_scoring_normalization_strategy` | Scoring normalization strategy | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `sys_overrides`→`sn_smart_scoring_normalization_strategy` |  |
| `sn_smart_scoring_normalization_strategy_input` | Scoring normalization strategy input | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `normalization_strategy`→`sn_smart_scoring_normalization_strategy` |  |
| `sn_smart_scoring_normalization_strategy_input_choice` | Scoring normalization strategy input choice | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `normalization_strategy_input`→`sn_smart_scoring_normalization_strategy_input` |  |
| `sn_smart_scoring_normalization_strategy_input_mapping` | Scoring normalization strategy input mapping | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `assessment_template`→`sn_smart_asmt_template`, `choice_value`→`sn_smart_scoring_normalization_strategy_input_choice`, `metric`→`sn_smart_scoring_metric`, `normalization_strategy_input`→`sn_smart_scoring_normalization_strategy_input`, `question_scoring_predicate`→`sn_smart_scoring_question_scoring_predicate` |  |
| `sn_smart_scoring_pre_defined_metric` | Pre defined metric | `sn_smart_scoring_metric` | 2 |  |  |
| `sn_smart_scoring_question_scoring_predicate` | Question scoring predicate | `sn_smart_asmt_predicate` | 6 | `normalization_strategy`→`sn_smart_scoring_normalization_strategy`, `question`→`sn_smart_asmt_question` |  |

## Post Assessment Actions for Smart Assessments

7 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_smart_imp_auto_action_context` | Assessment automated action context | `sn_impact_fwk_automated_action_context` | 2 | `assessment_instance`→`sn_smart_asmt_instance`, `assessment_rule_instance`→`sn_smart_imp_auto_rule_instance` |  |
| `sn_smart_imp_auto_action_set` | Assessment action set | `sn_smart_asmt_predicate` | 1 | `automation_rule`→`sn_smart_imp_auto_rule` |  |
| `sn_smart_imp_auto_action_set_instance` | Assessment action set instance | `sn_smart_asmt_predicate_instance` | 2 | `assessment_action_set`→`sn_smart_imp_auto_action_set`, `assessment_rule_instance`→`sn_smart_imp_auto_rule_instance` |  |
| `sn_smart_imp_auto_assessment_action` | Assessment action | `sn_impact_fwk_automated_action` | 4 | `assessment_action_set`→`sn_smart_imp_auto_action_set`, `assessment_template`→`sn_smart_asmt_template`, `base_record`→`sn_smart_imp_auto_assessment_action` |  |
| `sn_smart_imp_auto_m2m_temp_cat_to_action_cat` | Template category to action category | [`sys_metadata`](../tables/sys_metadata.md) | 2 | `action_category`→`sys_hub_category`, `template_category`→`sn_smart_asmt_template_category` |  |
| `sn_smart_imp_auto_rule` | Assessment automation rule | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `assessment_template`→`sn_smart_asmt_template`, `base_record`→`sn_smart_imp_auto_rule` |  |
| `sn_smart_imp_auto_rule_instance` | Assessment rule instance |  | 7 | `assessment_instance`→`sn_smart_asmt_instance`, `automation_rule`→`sn_smart_imp_auto_rule` |  |

## Recommendation template

16 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_reco_template_change_context` | Change context | `sn_reco_template_recommendation_context_core` | 3 | `state_model`→`sn_grc_workspace_state_model` |  |
| `sn_reco_template_rationalization_approvals` | Rationalization process approval | `sn_grc_appr_approval` | 1 | `rationalization_process`→`sn_reco_template_rationalization_process` |  |
| `sn_reco_template_rationalization_context` | Rationalization context | `sn_reco_template_recommendation_context_core` | 12 | `common_object_skill`→`sn_nowassist_skill_config`, `state_model`→`sn_grc_workspace_state_model`, `view`→`sys_ui_view` |  |
| `sn_reco_template_rationalization_process` | Rationalization process |  | 15 | `owner`→[`sys_user`](../tables/sys_user.md), `state_model`→`sn_grc_workspace_state_model` |  |
| `sn_reco_template_recommendation` | Recommendation |  | 15 | `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_reco_template_recommendation_action` | Recommendation action | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `action`→`sys_declarative_action_assignment`, `template`→`sn_reco_template_recommendation_template` |  |
| `sn_reco_template_recommendation_activity` | Recommendation activity |  | 14 | `parent_activity`→`sn_reco_template_recommendation_activity`, `recommendation`→`sn_reco_template_recommendation`, `recommendation_association`→`sn_reco_template_recommendation_association`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_reco_template_recommendation_association` | Recommendation association |  | 13 | `rationalization_process`→`sn_reco_template_rationalization_process`, `recommendation`→`sn_reco_template_recommendation`, `recommendation_relationship`→`sn_reco_template_recommendation_relationship` |  |
| `sn_reco_template_recommendation_card_field` | Recommendation card field | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `template`→`sn_reco_template_recommendation_template` |  |
| `sn_reco_template_recommendation_context` | Recommendation context | `sn_reco_template_recommendation_context_core` | 0 |  |  |
| `sn_reco_template_recommendation_context_core` | Recommendation context core | [`sys_metadata`](../tables/sys_metadata.md) | 8 |  |  |
| `sn_reco_template_recommendation_details_field` | Recommendation details field | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `template`→`sn_reco_template_recommendation_template` |  |
| `sn_reco_template_recommendation_impact` | Recommendation impact |  | 11 | `recommendation_relationship`→`sn_reco_template_recommendation_relationship` |  |
| `sn_reco_template_recommendation_relationship` | Recommendation relationship | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `relationship`→`sn_data_registry_relationship`, `template`→`sn_reco_template_recommendation_template` |  |
| `sn_reco_template_recommendation_subheader_field` | Recommendation sub header field | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `template`→`sn_reco_template_recommendation_template` |  |
| `sn_reco_template_recommendation_template` | Recommendation template | [`sys_metadata`](../tables/sys_metadata.md) | 15 | `model_definition`→`ml_capability_definition_base`, `recommendation_context`→`sn_reco_template_recommendation_context_core`, `skill_configuration`→`sn_nowassist_skill_config` |  |

## Smart Assessment Collaboration

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_smart_collab_m2m_section_instance_persona` | Section instance to persona to users |  | 9 | `assessment_instance`→`sn_smart_asmt_instance`, `contributors`→[`sys_user`](../tables/sys_user.md), `persona`→`sn_smart_asmt_persona`, `section_instance`→`sn_smart_asmt_section_instance` |  |

## Smart Assessment Core

33 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_smart_asmt_assessment_group` | Assessment group |  | 8 |  |  |
| `sn_smart_asmt_assessment_template_transaction` | Assessment template transaction |  | 11 | `assessment_template`→`sn_smart_asmt_template`, `target_template`→`sn_smart_asmt_template` |  |
| `sn_smart_asmt_combined_assessment` | Smart assessment combined assessment |  | 16 | `owner`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_smart_asmt_combined_assessment_transaction` | Combined assessment transaction |  | 10 | `combined_assessment`→`sn_smart_asmt_combined_assessment`, `question_instance`→`sn_smart_asmt_question_instance` |  |
| `sn_smart_asmt_condition` | Assessment condition | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `assessment_template`→`sn_smart_asmt_template` |  |
| `sn_smart_asmt_condition_result` | Assessment condition result |  | 12 | `condition_result_set`→`sn_smart_asmt_condition_result_set` |  |
| `sn_smart_asmt_condition_result_set` | Assessment condition result set |  | 7 |  |  |
| `sn_smart_asmt_context_item` | Context item | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `assessment_template`→`sn_smart_asmt_template` |  |
| `sn_smart_asmt_descriptive_image` | Descriptive image | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `assessment_template`→`sn_smart_asmt_template`, `question`→`sn_smart_asmt_question`, `section`→`sn_smart_asmt_section` |  |
| `sn_smart_asmt_duration` | Assessment duration |  | 7 | `assessment_template`→`sn_smart_asmt_template` |  |
| `sn_smart_asmt_instance` | Smart assessment instance |  | 24 | `assessment_group`→`sn_smart_asmt_assessment_group`, `assessment_template`→`sn_smart_asmt_template`, `last_closed_by`→[`sys_user`](../tables/sys_user.md), `requestor`→[`sys_user`](../tables/sys_user.md), `state`→`sn_smart_asmt_workflow_state` |  |
| `sn_smart_asmt_instance_activity` | Smart assessment instance activity |  | 14 | `action_by`→[`sys_user`](../tables/sys_user.md), `assessment_instance`→`sn_smart_asmt_instance`, `question_instance`→`sn_smart_asmt_question_instance`, `section_instance`→`sn_smart_asmt_section_instance` |  |
| `sn_smart_asmt_m2m_instance_combined_assessment` | Assessment instance to combined assessment |  | 12 | `assessment_instance`→`sn_smart_asmt_instance`, `combined_assessment`→`sn_smart_asmt_combined_assessment` |  |
| `sn_smart_asmt_m2m_instance_persona` | Assessment instance to persona to users |  | 11 | `assessment_contributors`→[`sys_user`](../tables/sys_user.md), `assessment_instance`→`sn_smart_asmt_instance`, `persona`→`sn_smart_asmt_persona`, `primary_owner`→[`sys_user`](../tables/sys_user.md), `section_contributors`→[`sys_user`](../tables/sys_user.md), `users`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_smart_asmt_m2m_instance_scope_item` | Assessment instance to scope item |  | 7 | `assessment_instance`→`sn_smart_asmt_instance`, `scope_item`→`sn_smart_asmt_scope_item` |  |
| `sn_smart_asmt_m2m_question_condition` | Question to Assessment condition | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `assessment_template`→`sn_smart_asmt_template`, `condition`→`sn_smart_asmt_condition`, `question`→`sn_smart_asmt_question` |  |
| `sn_smart_asmt_mutex` | Assessment Mutex |  | 9 |  |  |
| `sn_smart_asmt_persona` | Assessment persona | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_smart_asmt_predicate` | Assessment predicate | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `assessment_template`→`sn_smart_asmt_template`, `base_record`→`sn_smart_asmt_predicate`, `condition`→`sn_smart_asmt_condition` |  |
| `sn_smart_asmt_predicate_instance` | Assessment predicate instance |  | 10 | `assessment_instance`→`sn_smart_asmt_instance`, `condition_result_set`→`sn_smart_asmt_condition_result_set`, `predicate`→`sn_smart_asmt_predicate` |  |
| `sn_smart_asmt_question` | Question | [`sys_metadata`](../tables/sys_metadata.md) | 37 | `assessment_template`→`sn_smart_asmt_template`, `base_record`→`sn_smart_asmt_question`, `parent_record`→`sn_smart_asmt_question`, `qb_question`→`sn_smart_asmt_question`, `question_type`→`sn_smart_asmt_question_type`, `section`→`sn_smart_asmt_section` | A question in a template. |
| `sn_smart_asmt_question_instance` | Assessment question instance |  | 37 | `assessment_instance`→`sn_smart_asmt_instance`, `assessment_question`→`sn_smart_asmt_question`, `attachment_enabled_result`→`sn_smart_asmt_condition_result_set`, `justification_enabled_result`→`sn_smart_asmt_condition_result_set`, `last_responded_by`→[`sys_user`](../tables/sys_user.md), `mandatory_result`→`sn_smart_asmt_condition_result_set`, `preferred_answer_result`→`sn_smart_asmt_condition_result_set`, `section_instance`→`sn_smart_asmt_section_instance`, `selected_response_options`→`sn_smart_asmt_response_option`, `visibility_result`→`sn_smart_asmt_condition_result_set` |  |
| `sn_smart_asmt_question_type` | Question type | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `icon`→`st_sys_design_system_icon` |  |
| `sn_smart_asmt_response_automation_predicate` | Response automation predicate | `sn_smart_asmt_predicate` | 8 | `question`→`sn_smart_asmt_question`, `selected_response_options`→`sn_smart_asmt_response_option` |  |
| `sn_smart_asmt_response_option` | Response option | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `assessment_template`→`sn_smart_asmt_template`, `base_record`→`sn_smart_asmt_response_option`, `parent_record`→`sn_smart_asmt_response_option`, `question`→`sn_smart_asmt_question` |  |
| `sn_smart_asmt_response_option_instance` | Response option instance |  | 10 | `assessment_instance`→`sn_smart_asmt_instance`, `assessment_response_option`→`sn_smart_asmt_response_option`, `question_instance`→`sn_smart_asmt_question_instance` |  |
| `sn_smart_asmt_scope_item` | Assessment scope item |  | 8 |  |  |
| `sn_smart_asmt_section` | Section | [`sys_metadata`](../tables/sys_metadata.md) | 17 | `assessment_template`→`sn_smart_asmt_template`, `base_record`→`sn_smart_asmt_section`, `parent`→`sn_smart_asmt_section`, `parent_record`→`sn_smart_asmt_section` |  |
| `sn_smart_asmt_section_instance` | Assessment section instance |  | 17 | `assessment_instance`→`sn_smart_asmt_instance`, `assessment_section`→`sn_smart_asmt_section`, `parent`→`sn_smart_asmt_section_instance` |  |
| `sn_smart_asmt_template` | Assessment template | [`sys_metadata`](../tables/sys_metadata.md) | 31 | `assessment_reader_role`→[`sys_user_role`](../tables/sys_user_role.md), `base_record`→`sn_smart_asmt_template`, `category`→`sn_smart_asmt_template_category`, `default_normalization_strategy`→`sn_smart_scoring_normalization_strategy`, `normalization_strategies`→`sn_smart_scoring_normalization_strategy`, `parent_record`→`sn_smart_asmt_template`, `purpose`→`sn_smart_asmt_template_category`, `qb_purposes`→`sn_smart_asmt_template_category`, `sys_overrides`→`sn_smart_asmt_template` | A questionnaire template. |
| `sn_smart_asmt_template_category` | Assessment template category | [`sys_metadata`](../tables/sys_metadata.md) | 18 | `category_role`→[`sys_user_role`](../tables/sys_user_role.md), `category_roles`→[`sys_user_role`](../tables/sys_user_role.md), `default_normalization_strategy`→`sn_smart_scoring_normalization_strategy`, `flag_roles`→[`sys_user_role`](../tables/sys_user_role.md), `normalization_strategies`→`sn_smart_scoring_normalization_strategy`, `qb_category_roles`→[`sys_user_role`](../tables/sys_user_role.md), `sys_overrides`→`sn_smart_asmt_template_category`, `worknotes_roles`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `sn_smart_asmt_template_contributor` | Assessment template contributor | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `assessment_template`→`sn_smart_asmt_template`, `user_criteria`→`user_criteria` |  |
| `sn_smart_asmt_workflow_state` | Assessment workflow state | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |

## Smart Assessment Migration tools

5 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_smart_asmt_mig_question_bank_migration` | Question Bank Migration |  | 18 | `purposes`→`sn_smart_asmt_template_category`, `source_metric_categories`→`asmt_metric_category`, `source_sae_template`→`sn_smart_asmt_template`, `target_question_bank`→`sn_smart_asmt_template` |  |
| `sn_smart_asmt_mig_question_migration` | Question migration |  | 11 | `metric`→[`asmt_metric`](../tables/asmt_metric.md), `question`→`sn_smart_asmt_question`, `section_migration`→`sn_smart_asmt_mig_section_migration` |  |
| `sn_smart_asmt_mig_response_option_migration` | Response option migration |  | 12 | `metric_definition`→`asmt_metric_definition`, `question_migration`→`sn_smart_asmt_mig_question_migration`, `response_option`→`sn_smart_asmt_response_option`, `template_definition`→`asmt_template_definition` |  |
| `sn_smart_asmt_mig_section_migration` | Section migration |  | 13 | `metric_category`→`asmt_metric_category`, `question_bank_migration`→`sn_smart_asmt_mig_question_bank_migration`, `section`→`sn_smart_asmt_section`, `template_migration`→`sn_smart_asmt_mig_template_migration` |  |
| `sn_smart_asmt_mig_template_migration` | Assessment template migration |  | 13 | `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `template`→`sn_smart_asmt_template`, `template_category`→`sn_smart_asmt_template_category` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
