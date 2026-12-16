---
plugin: grc-policy-and-compliance
title: "GRC: Policy and Compliance Management"
plugin_id: "sn_compliance"
kind: store_app
labels: ["GRC: Policy and Compliance Management", "GRC: Profiles", "GRC: Compliance Assessment", "GRC: Advanced Core", "GRC: Metrics", "GRC: taxonomy management", "GRC Change Management Core", "GRC Feature roles", "Business domain", "Unified Content Management"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# GRC: Policy and Compliance Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [grc-policy-and-compliance.md](grc-policy-and-compliance.md).

## Business domain

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_business_domain` | Business domain | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_grc_business_domain_role_mapping` | Role mapping | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `business_domain`→`sn_grc_business_domain` |  |

## GRC Change Management Core

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_change_mgmt_change_task` | Change Task | [`task`](../tables/task.md) | 3 |  |  |

## GRC Feature roles

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_ftr_role_feature_role_allowed_roles` | Allowed App Roles For Feature Roles |  | 9 | `allowed_role`→[`sys_user_role`](../tables/sys_user_role.md), `feature_role`→[`sys_user_role`](../tables/sys_user_role.md) |  |

## GRC: Advanced Core

6 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_advanced_evidence_collection_details` | Evidence collection detail |  | 17 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `evidence_request`→`sn_grc_advanced_evidence_request` |  |
| `sn_grc_advanced_evidence_request` | Evidence request | [`task`](../tables/task.md) | 11 | `functional_domain`→`sn_grc_functional_domain`, `opened_on_behalf_of`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_advanced_evidence_response` | Evidence | [`task`](../tables/task.md) | 22 | `approvers`→[`sys_user`](../tables/sys_user.md), `confidential_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_users`→[`sys_user`](../tables/sys_user.md), `evidence_collection_details`→`sn_grc_advanced_evidence_collection_details`, `evidence_request`→`sn_grc_advanced_evidence_request`, `functional_domain`→`sn_grc_functional_domain`, `opened_on_behalf_of`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_advanced_issue_triage` | Issue triage | `sn_grc_advanced_triage` | 0 |  |  |
| `sn_grc_advanced_m2m_evidence_for_evidence_response` | Linked evidence |  | 10 | `existing_evidence`→`sn_grc_advanced_evidence_response` |  |
| `sn_grc_advanced_triage` | Triage | [`task`](../tables/task.md) | 35 | `authority_document`→[`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md), `compliance_indicator`→`sn_grc_indicator`, `confirmed_issue`→[`sn_grc_issue`](../tables/sn_grc_issue.md), `content`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `functional_domain`→`sn_grc_functional_domain`, `issue_manager`→[`sys_user`](../tables/sys_user.md), `issue_manager_group`→[`sys_user_group`](../tables/sys_user_group.md), `issue_owner`→[`sys_user`](../tables/sys_user.md), `issue_owning_group`→[`sys_user_group`](../tables/sys_user_group.md), `issue_rating`→`sn_grc_issue_rating`, `item`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `policy`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md), `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `requesting_user`→[`sys_user`](../tables/sys_user.md), `reviewer`→[`sys_user`](../tables/sys_user.md), `reviewer_group`→[`sys_user_group`](../tables/sys_user_group.md), `risk`→[`sn_risk_risk`](../tables/sn_risk_risk.md), `risk_statement`→[`sn_risk_definition`](../tables/sn_risk_definition.md) |  |

## GRC: Compliance Assessment

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_comp_asmt_allowed_evaluation_method` | Allowed Evaluation Method |  | 8 |  |  |
| `sn_comp_asmt_doc_assessment` | Compliance Assessment |  | 11 | `authority_document`→[`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md), `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md) |  |
| `sn_comp_asmt_m2m_information_object_metric_definition` | Information Object to Assessment Metric Definition |  | 9 | `information_object`→[`cmdb_ci_information_object`](../tables/cmdb_ci_information_object.md), `metric_definition`→`asmt_metric_definition` |  |

## GRC: Metrics

55 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_metric_base_definition` | Base Metric Definition |  | 51 | `approver`→[`sys_user`](../tables/sys_user.md), `approver_group`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_users`→[`sys_user`](../tables/sys_user.md), `data_owner`→[`sys_user`](../tables/sys_user.md), `data_owner_group`→[`sys_user_group`](../tables/sys_user_group.md), `enterprise_owner`→[`sys_user`](../tables/sys_user.md), `enterprise_owner_group`→[`sys_user_group`](../tables/sys_user_group.md), `group`→`sn_grc_choice`, `label`→`sn_grc_choice`, `subgroup`→`sn_grc_choice`, `unit`→`sn_grc_metric_unit` |  |
| `sn_grc_metric_calendar` | Metric calendar | [`business_calendar`](../tables/business_calendar.md) | 2 | `sys_overrides`→`sn_grc_metric_calendar` |  |
| `sn_grc_metric_calendar_configuration` | Metric calendar configuration | `business_calendar_group` | 5 | `sys_overrides`→`sn_grc_metric_calendar_configuration` |  |
| `sn_grc_metric_calendar_entry` | Metric calendar entry | [`business_calendar_span`](../tables/business_calendar_span.md) | 1 |  |  |
| `sn_grc_metric_calendar_entry_mapping` | Metric calendar entry mapping |  | 9 | `source_calendar`→`sn_grc_metric_calendar_configuration`, `source_calendar_entry`→`sn_grc_metric_calendar_entry`, `target_calendar`→`sn_grc_metric_calendar_configuration`, `target_calendar_entry`→`sn_grc_metric_calendar_entry` |  |
| `sn_grc_metric_campaign` | Campaign |  | 23 | `data_owner`→[`sys_user`](../tables/sys_user.md), `data_owner_group`→[`sys_user_group`](../tables/sys_user_group.md), `group`→`sn_grc_choice` |  |
| `sn_grc_metric_campaign_cycle` | Campaign cycle | [`task`](../tables/task.md) | 4 | `campaign`→`sn_grc_metric_campaign` |  |
| `sn_grc_metric_collector_data` | Metric definition data | `sn_grc_metric_parent_data` | 3 | `base_metric_definition`→`sn_grc_metric_base_definition`, `calculated_metric_definition`→`sn_grc_metric_composite_definition`, `collector_definition`→`sn_grc_metric_definition` |  |
| `sn_grc_metric_composite_data` | Calculated Metric Data | `sn_grc_metric_parent_data` | 2 | `composite_definition`→`sn_grc_metric_composite_definition` |  |
| `sn_grc_metric_composite_definition` | Calculated Metric Definition | `sn_grc_metric_base_definition` | 4 |  |  |
| `sn_grc_metric_data_by_entity` | Metric data by entity |  | 18 | `base_metric_definition`→`sn_grc_metric_base_definition`, `campaign`→`sn_grc_metric_campaign`, `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `time_dimension`→`sn_grc_metric_time_dimension` |  |
| `sn_grc_metric_data_import` | Metric data import | `sys_import_set_row` | 14 |  |  |
| `sn_grc_metric_data_mapping` | Data Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 14 | `default_owner`→[`sys_user`](../tables/sys_user.md), `metric_integration`→`sn_grc_metric_integration`, `unit`→`sn_grc_metric_unit` |  |
| `sn_grc_metric_data_process_queue` | Metric data process queue |  | 14 | `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `metric_calendar_entry`→`sn_grc_metric_calendar_entry`, `metric_definition`→`sn_grc_metric_base_definition` |  |
| `sn_grc_metric_data_required_record` | Required Record | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `data_mapping`→`sn_grc_metric_data_mapping` |  |
| `sn_grc_metric_data_task` | Metric Data Task | [`task`](../tables/task.md) | 28 | `campaign_cycle`→`sn_grc_metric_campaign_cycle`, `data`→`sn_grc_metric_metric_data`, `metric`→`sn_grc_metric_metric`, `metric_definition`→`sn_grc_metric_base_definition`, `unit`→`sn_grc_metric_unit` |  |
| `sn_grc_metric_data_task_approval` | Approval level | `sn_grc_appr_approval` | 1 | `metric_data_task`→`sn_grc_metric_data_task` |  |
| `sn_grc_metric_data_task_url` | Related Document |  | 8 | `task`→`sn_grc_metric_data_task` |  |
| `sn_grc_metric_definition` | Metric Definition | `sn_grc_metric_base_definition` | 15 |  |  |
| `sn_grc_metric_definition_mapping` | Metric Definition Mapping | `sn_grc_metric_record_mapping` | 2 |  |  |
| `sn_grc_metric_definition_setting` | Metric definition setting |  | 18 | `one_for_null_record`→`sn_grc_choice`, `skip_null_record`→`sn_grc_choice`, `zero_for_null_record`→`sn_grc_choice` |  |
| `sn_grc_metric_entity_mapping` | Entity Mapping | `sn_grc_metric_record_mapping` | 0 |  |  |
| `sn_grc_metric_entity_type_mapping` | Entity Type Mapping | `sn_grc_metric_record_mapping` | 0 |  |  |
| `sn_grc_metric_formula_version` | Formula version |  | 13 | `metric_definition`→`sn_grc_metric_base_definition` |  |
| `sn_grc_metric_import_job` | Metric import job |  | 12 | `sys_import_set_run`→`sys_import_set_run` |  |
| `sn_grc_metric_import_template` | Import template |  | 10 |  |  |
| `sn_grc_metric_integration` | Metric Integration | [`sys_metadata`](../tables/sys_metadata.md) | 11 |  |  |
| `sn_grc_metric_m2m_calendar_config` | Metric calendar configuration mapping |  | 10 | `source_calendar`→`sn_grc_metric_calendar_configuration`, `sys_overrides`→`sn_grc_metric_m2m_calendar_config`, `target_calendar`→`sn_grc_metric_calendar_configuration` |  |
| `sn_grc_metric_m2m_campaign_entity` | Campaign to Entity |  | 9 | `campaign`→`sn_grc_metric_campaign`, `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_grc_metric_m2m_campaign_metric` | Campaign to Metric |  | 9 | `campaign`→`sn_grc_metric_campaign`, `metric`→`sn_grc_metric_metric` |  |
| `sn_grc_metric_m2m_configuration_calendar` | Metric calendar configuration relationship | `m2m_business_calendar_group_business_calendars` | 3 | `metric_calendar`→`sn_grc_metric_calendar`, `metric_calendar_configuration`→`sn_grc_metric_calendar_configuration`, `sys_overrides`→`sn_grc_metric_m2m_configuration_calendar` |  |
| `sn_grc_metric_m2m_definition_control` | Control to Metric Definition |  | 9 | `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `metric_definition`→`sn_grc_metric_definition` |  |
| `sn_grc_metric_m2m_definition_control_objective` | Control objective to Metric Definition |  | 9 | `control_objective`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `metric_definition`→`sn_grc_metric_definition` |  |
| `sn_grc_metric_m2m_definition_profile` | Entity to Metric Definition |  | 9 | `metric_definition`→`sn_grc_metric_base_definition`, `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_grc_metric_m2m_definition_profile_type` | Entity type to Metric Definition |  | 9 | `metric_definition`→`sn_grc_metric_base_definition`, `profile_type`→`sn_grc_profile_type` |  |
| `sn_grc_metric_m2m_metric_composite_definition` | Metric to Calculated Metric Definition |  | 10 | `composite_metric_definition`→`sn_grc_metric_composite_definition`, `formula_version`→`sn_grc_metric_formula_version`, `metric`→`sn_grc_metric_metric` |  |
| `sn_grc_metric_m2m_metric_definition` | Child Metric Definition |  | 10 | `child_metric_definition`→`sn_grc_metric_base_definition`, `composite_definition`→`sn_grc_metric_composite_definition`, `formula_version`→`sn_grc_metric_formula_version` |  |
| `sn_grc_metric_m2m_profile_calendar` | Entity to calendar |  | 9 | `calendar`→`sn_grc_metric_calendar_configuration`, `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_grc_metric_md_import` | Metric definition import | `sys_import_set_row` | 0 |  |  |
| `sn_grc_metric_metric` | Metric |  | 39 | `approver`→[`sys_user`](../tables/sys_user.md), `approver_group`→[`sys_user_group`](../tables/sys_user_group.md), `base_metric_definition`→`sn_grc_metric_base_definition`, `calculated_metric_definition`→`sn_grc_metric_composite_definition`, `confidential_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_users`→[`sys_user`](../tables/sys_user.md), `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `data_owner`→[`sys_user`](../tables/sys_user.md), `data_owner_group`→[`sys_user_group`](../tables/sys_user_group.md), `label`→`sn_grc_choice`, `metric_definition`→`sn_grc_metric_definition`, `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_grc_metric_metric_data` | Metric Data | `sn_grc_metric_parent_data` | 1 | `metric`→`sn_grc_metric_metric` |  |
| `sn_grc_metric_metric_definition_threshold` | Metric Definition Threshold | `sn_grc_metric_threshold` | 1 | `metric_definition`→`sn_grc_metric_base_definition` |  |
| `sn_grc_metric_metric_threshold` | Metric Threshold | `sn_grc_metric_threshold` | 1 | `metric`→`sn_grc_metric_metric` |  |
| `sn_grc_metric_parent_data` | Parent Data |  | 23 | `formula_version`→`sn_grc_metric_formula_version`, `last_period_data`→`sn_grc_metric_parent_data`, `metric_calendar_entry`→`sn_grc_metric_calendar_entry` |  |
| `sn_grc_metric_record_mapping` | Record Mapping |  | 14 |  |  |
| `sn_grc_metric_st_import_log` | Metric import log |  | 4 | `metric_import_set_row`→`sn_grc_metric_data_import`, `transform_history`→`sys_import_set_run` |  |
| `sn_grc_metric_st_transform_history` | Metric transform history |  | 7 |  |  |
| `sn_grc_metric_supporting_data` | Metric supporting data |  | 10 | `metric_data`→`sn_grc_metric_metric_data`, `metric_data_task`→`sn_grc_metric_data_task` |  |
| `sn_grc_metric_threshold` | Threshold |  | 20 | `actions`→`sn_grc_choice` |  |
| `sn_grc_metric_time_dimension` | Time dimension |  | 14 | `calendar`→`sn_grc_metric_calendar_configuration` |  |
| `sn_grc_metric_unit` | Unit |  | 10 | `unit_family`→`sn_grc_metric_unit_family` |  |
| `sn_grc_metric_unit_conversion` | Unit conversion |  | 11 | `from_unit`→`sn_grc_metric_unit`, `to_unit`→`sn_grc_metric_unit` |  |
| `sn_grc_metric_unit_family` | Unit family |  | 9 |  |  |
| `sn_grc_metric_unit_mapping` | Metric Unit Mapping | `sn_grc_metric_record_mapping` | 0 |  |  |
| `sn_grc_metric_value_formula` | Value Formula | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `required_record`→`sn_grc_metric_data_required_record` |  |

## GRC: Policy and Compliance Management

43 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_comp_asmt_m2m_policy_statement_metric_definition` | Control Objective to Assessment Metric Definition |  | 9 | `metric_definition`→`asmt_metric_definition`, `policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) |  |
| `sn_comp_asmt_m2m_statement_metric` | Control Objective to Assessment Metric |  | 10 | `metric`→[`asmt_metric`](../tables/asmt_metric.md), `sn_compliance_policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) |  |
| `sn_compliance_approvals_of_policy_exception` | Approvals for Policy Exception |  | 10 | `approvals`→[`sysapproval_approver`](../tables/sysapproval_approver.md), `policy_exception`→`sn_compliance_policy_exception` |  |
| `sn_compliance_approver_level` | Approver Level |  | 14 | `approval_configuration`→`sn_compliance_policy_exception_approval_config`, `group`→[`sys_user_group`](../tables/sys_user_group.md), `users`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_compliance_article_template` | Article Template |  | 13 |  |  |
| [`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md) | Authority document | [`sn_grc_document`](../tables/sn_grc_document.md) | 4 |  | An external law, regulation or standard the organisation must follow, such as ISO 27001 or PCI DSS. |
| `sn_compliance_choice_list` | Reason Choice List |  | 12 |  |  |
| [`sn_compliance_citation`](../tables/sn_compliance_citation.md) | Citation | [`sn_grc_content`](../tables/sn_grc_content.md) | 9 | `series`→`sn_grc_choice`, `standard`→`sn_grc_choice` | One requirement in a law, regulation or standard, such as a numbered paragraph. |
| `sn_compliance_compliance_score` | Compliance score |  | 8 |  |  |
| [`sn_compliance_control`](../tables/sn_compliance_control.md) | Control | [`sn_grc_item`](../tables/sn_grc_item.md) | 18 | `source_control`→[`sn_compliance_control`](../tables/sn_compliance_control.md) | A control: one control objective applied to one entity, with its owner and its compliance status. |
| `sn_compliance_control_objective_approvals` | Control objective approvals | `sn_grc_appr_approval` | 1 | `control_objective`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) |  |
| `sn_compliance_control_objective_item` | Control objective to item |  | 11 | `control_objective`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) |  |
| `sn_compliance_control_objective_item_registry` | Compliance data source registry |  | 22 |  |  |
| `sn_compliance_control_requirement` | Control requirement | [`sn_grc_item`](../tables/sn_grc_item.md) | 3 | `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `policy_statement_requirement`→`sn_compliance_policy_stmt_requirement` |  |
| `sn_compliance_documents_reports` | Policy/regulation compliance status |  | 12 | `document`→[`sn_grc_document`](../tables/sn_grc_document.md) |  |
| `sn_compliance_dynamic_policy_exception_approvals` | Dynamic policy exception approvals | `sn_grc_appr_approval` | 2 | `policy_exception`→`sn_compliance_policy_exception` |  |
| `sn_compliance_entities_reports` | Entity compliance status |  | 12 | `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_compliance_hybrid_selection` | Inherited requirement |  | 11 | `control_requirement`→`sn_compliance_control_requirement`, `policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_compliance_m2m_authority_document_taxonomy` | Authority document to taxonomy |  | 11 | `authority_document`→[`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md), `internal_taxonomy`→`sn_grc_taxonomy_internal_taxonomy`, `type`→`sn_grc_taxonomy_taxonomy_class` |  |
| `sn_compliance_m2m_citation_control` | Citation to Control |  | 8 | `citation`→[`sn_compliance_citation`](../tables/sn_compliance_citation.md), `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md) |  |
| `sn_compliance_m2m_citation_taxonomy` | Citation to taxonomy |  | 11 | `citation`→[`sn_compliance_citation`](../tables/sn_compliance_citation.md), `internal_taxonomy`→`sn_grc_taxonomy_internal_taxonomy`, `type`→`sn_grc_taxonomy_taxonomy_class` |  |
| `sn_compliance_m2m_control_control_requirement` | Control to Control requirement |  | 11 | `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `control_requirement`→`sn_compliance_control_requirement` |  |
| `sn_compliance_m2m_control_entity` | Control to entity | `sn_grc_m2m_item_entity` | 1 | `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md) | Further entities of a common control. |
| `sn_compliance_m2m_policy_exception_control` | Policy Exception to Control |  | 7 | `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `policy_exception`→`sn_compliance_policy_exception` |  |
| `sn_compliance_m2m_policy_exception_registry_choice` | Reason Choices |  | 9 | `integration_registry`→`sn_compliance_policy_exception_registry`, `reason_choice`→`sn_compliance_choice_list` |  |
| `sn_compliance_m2m_policy_policy_statement` | Policy to Control Objective | `sn_grc_m2m_document_content` | 3 | `content`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `document`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md) | Which control objectives a policy contains. |
| `sn_compliance_m2m_policy_profile_type` | Policy to Entity Type | `sn_grc_m2m_document_profile_type` | 2 | `sn_compliance_policy`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md), `sn_grc_profile_type`→`sn_grc_profile_type` |  |
| `sn_compliance_m2m_policy_statement_configuration_control` | Control Objective to Configuration Control |  | 9 | `configuration_control`→[`sn_vulc_test`](../tables/sn_vulc_test.md), `policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | Configuration tests mapped to a control objective. |
| `sn_compliance_m2m_policy_stmt_policy_stmt` | Control Objective to Control Objective |  | 7 | `policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `policy_statements`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) |  |
| `sn_compliance_m2m_policy_stmt_policy_stmt_rqmt` | Control objective to Control objective requirement |  | 10 | `policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `policy_statement_requirement`→`sn_compliance_policy_stmt_requirement` |  |
| [`sn_compliance_m2m_statement_citation`](../tables/sn_compliance_m2m_statement_citation.md) | Control Objective to Citation |  | 10 | `sn_compliance_citation`→[`sn_compliance_citation`](../tables/sn_compliance_citation.md), `sn_compliance_policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | Link between a control objective and a citation. |
| `sn_compliance_m2m_statement_profile_type` | Control Objective to Entity Type | `sn_grc_m2m_content_profile_type` | 3 | `sn_compliance_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `sn_grc_profile_type`→`sn_grc_profile_type` |  |
| [`sn_compliance_policy`](../tables/sn_compliance_policy.md) | Policy | [`sn_grc_document`](../tables/sn_grc_document.md) | 26 | `approval_rule`→`sn_grc_appr_approval_configuration`, `article_template`→`sn_compliance_article_template`, `audience`→`sn_grc_audience`, `contributors`→[`sys_user`](../tables/sys_user.md), `kb_article`→[`kb_knowledge`](../tables/kb_knowledge.md), `kb_knowledge_base`→[`kb_knowledge_base`](../tables/kb_knowledge_base.md), `parent`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md), `policy_category`→`sn_compliance_policy_category` | An internal policy, standard or procedure, with its owner, approval, validity and publication. |
| `sn_compliance_policy_acknowledgement` | Acknowledgement Campaign | [`task`](../tables/task.md) | 23 | `audience`→`sn_grc_audience`, `functional_domain`→`sn_grc_functional_domain`, `kb_article`→[`kb_knowledge`](../tables/kb_knowledge.md), `policy`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md) | Confirmation by a user that they read a policy. |
| `sn_compliance_policy_acknowledgement_instance` | Acknowledgement |  | 14 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `policy_acknowledgement`→`sn_compliance_policy_acknowledgement` |  |
| `sn_compliance_policy_approvals` | Policy approvals | `sn_grc_appr_approval` | 1 | `policy`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md) |  |
| `sn_compliance_policy_category` | Policy Category |  | 10 |  |  |
| `sn_compliance_policy_exception` | Policy exception | [`planned_task`](../tables/planned_task.md) | 40 | `confidential_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_users`→[`sys_user`](../tables/sys_user.md), `extension_reason`→`sn_compliance_choice_list`, `functional_domain`→`sn_grc_functional_domain`, `impacted_controls_list`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `issue`→[`sn_grc_issue`](../tables/sn_grc_issue.md), `policy`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md), `policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `questionnaire_instance`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `reason`→`sn_compliance_choice_list`, `registry`→`sn_compliance_policy_exception_registry`, `residual_impact`→`sn_risk_criteria`, `residual_likelihood`→`sn_risk_criteria`, `residual_score`→`sn_risk_criteria` | Request to deviate from a policy or control for a limited time. |
| `sn_compliance_policy_exception_approval_config` | Approval Configuration |  | 17 | `policy`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md), `policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `registry`→`sn_compliance_policy_exception_registry` |  |
| `sn_compliance_policy_exception_registry` | Policy Exception Integration Registry |  | 26 | `compliance_registry`→`sn_compliance_control_objective_item_registry`, `metric_type_reference`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `policy_category`→`sn_compliance_policy_category` |  |
| `sn_compliance_policy_exception_related_records` | Policy Exception Related Records |  | 10 | `policy_exception`→`sn_compliance_policy_exception` |  |
| [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | Control objective | [`sn_grc_content`](../tables/sn_grc_content.md) | 16 | `owners`→[`sys_user`](../tables/sys_user.md), `owning_groups`→[`sys_user_group`](../tables/sys_user_group.md), `source_control_objective`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | A control objective: one requirement the organisation sets itself, such as a maximum password age. |
| `sn_compliance_policy_stmt_requirement` | Control objective requirement | [`sn_grc_content`](../tables/sn_grc_content.md) | 2 |  |  |

## GRC: Profiles

112 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_asmt_group_options` | Assessment Grouping Criteria |  | 11 |  |  |
| `sn_grc_audience` | Audience |  | 9 |  |  |
| `sn_grc_audience_filter` | Audience Filter |  | 10 |  |  |
| `sn_grc_base_indicator` | Base Indicator |  | 38 | `content`→[`sn_grc_content`](../tables/sn_grc_content.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `issue_source`→`sn_grc_choice`, `pa_threshold`→`pa_thresholds` |  |
| `sn_grc_confidentiality_configuration` | Confidentiality configuration | [`sys_metadata`](../tables/sys_metadata.md) | 10 |  |  |
| `sn_grc_confidentiality_inheritance_configuration` | Confidentiality inheritance configuration | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `inheriting_table`→`sn_grc_confidentiality_configuration`, `main_table`→`sn_grc_confidentiality_configuration` |  |
| `sn_grc_confidentiality_inheritance_status` | Confidentiality inheritance status |  | 12 |  |  |
| [`sn_grc_content`](../tables/sn_grc_content.md) | Content |  | 33 | `attestation`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `category`→`sn_grc_choice`, `classification`→`sn_grc_choice`, `content_provider`→`sn_grc_provider`, `current_version`→[`sn_grc_content`](../tables/sn_grc_content.md), `document`→[`sn_grc_document`](../tables/sn_grc_document.md), `functional_domain`→`sn_grc_functional_domain`, `issue_group_rule`→`sn_grc_issue_group_rule`, `parent`→[`sn_grc_content`](../tables/sn_grc_content.md), `smart_assessment`→`sn_smart_asmt_template`, `type`→`sn_grc_choice` | Parent class of the GRC library: control objectives, citations and risk statements. |
| `sn_grc_content_reference` | Content Reference |  | 10 |  |  |
| `sn_grc_content_reports` | GRC Content Status |  | 12 | `name`→[`sn_grc_content`](../tables/sn_grc_content.md) |  |
| `sn_grc_context_definition` | GRC context definitions |  | 10 |  |  |
| `sn_grc_control_monitoring` | Control monitoring |  | 14 | `content`→[`sn_grc_content`](../tables/sn_grc_content.md), `item`→[`sn_grc_item`](../tables/sn_grc_item.md) |  |
| `sn_grc_data_subject` | Data subject type | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `functional_domain`→`sn_grc_functional_domain` |  |
| [`sn_grc_document`](../tables/sn_grc_document.md) | Document |  | 31 | `approvers`→[`sys_user`](../tables/sys_user.md), `category`→`sn_grc_choice`, `classification`→`sn_grc_choice`, `content_provider`→`sn_grc_provider`, `functional_domain`→`sn_grc_functional_domain`, `owner`→[`sys_user`](../tables/sys_user.md), `owning_group`→[`sys_user_group`](../tables/sys_user_group.md), `reviewers`→[`sys_user`](../tables/sys_user.md), `type`→`sn_grc_choice` | Parent class of GRC documents: policies, authority documents (laws and standards) and risk frameworks. |
| `sn_grc_enrichment_query` | Entity Filter |  | 24 | `default_owner`→[`sys_user`](../tables/sys_user.md), `final_query`→`qb_saved_query`, `information_objects`→[`cmdb_ci_information_object`](../tables/cmdb_ci_information_object.md), `profile_class`→`sn_grc_profile_class`, `profile_type`→`sn_grc_profile_type`, `query`→`qb_saved_query` |  |
| `sn_grc_entity_change_management_configuration` | Entity change management configuration |  | 10 |  |  |
| `sn_grc_entity_stakeholder` | Entity stakeholder |  | 13 | `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `group`→[`sys_user_group`](../tables/sys_user_group.md), `persona`→`sn_grc_choice`, `user_list`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_esignature` | GRC E-signature |  | 19 | `signature_image`→[`sys_attachment`](../tables/sys_attachment.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_exception` | Exception |  | 16 | `application`→`sys_scope`, `exception_category`→`sn_grc_exception_category` |  |
| `sn_grc_exception_category` | Exception category |  | 11 |  |  |
| `sn_grc_frequency` | Frequency |  | 13 |  |  |
| `sn_grc_functional_domain` | Functional domain | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |
| `sn_grc_functional_domain_config_m2m_relationship_registry` | Functional domain configuration m2m relationship registry | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `configuration`→`sn_grc_functional_domain_configuration`, `data_registry_relationship`→`sn_data_registry_relationship` |  |
| `sn_grc_functional_domain_configuration` | Functional domain configuration | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `functional_domain`→`sn_grc_functional_domain` |  |
| `sn_grc_functional_domain_metrics` | Functional domain metrics |  | 10 | `functional_domain`→`sn_grc_functional_domain` |  |
| `sn_grc_functional_domain_user_action` | GRC functional domain user action |  | 11 | `functional_domain`→`sn_grc_functional_domain` |  |
| `sn_grc_hierarchy` | Hierarchy |  | 11 | `parent`→`sn_grc_hierarchy`, `root`→`sn_grc_hierarchy` |  |
| `sn_grc_indicator` | Indicator | `sn_grc_base_indicator` | 16 | `config_control`→[`sn_vulc_test`](../tables/sn_vulc_test.md), `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `functional_domain`→`sn_grc_functional_domain`, `item`→[`sn_grc_item`](../tables/sn_grc_item.md), `technology`→`sn_vulc_technology`, `template`→`sn_grc_indicator_template` | Automated check of a control or risk. |
| `sn_grc_indicator_batch` | Indicator Batch |  | 6 | `indicators`→`sn_grc_indicator` |  |
| `sn_grc_indicator_result` | Indicator Result |  | 22 | `indicator`→`sn_grc_indicator`, `indicator_task`→`sn_grc_indicator_task`, `issue`→[`sn_grc_issue`](../tables/sn_grc_issue.md), `owner`→[`sys_user`](../tables/sys_user.md), `owning_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_grc_indicator_supporting_data` | Supporting Data |  | 17 | `result`→`sn_grc_indicator_result`, `task`→[`task`](../tables/task.md) |  |
| `sn_grc_indicator_supporting_data_statistics` | Indicator supporting data statistics |  | 15 | `indicator`→`sn_grc_indicator`, `result_id`→`sn_grc_indicator_result`, `task_id`→[`task`](../tables/task.md) |  |
| `sn_grc_indicator_task` | Indicator Task | [`task`](../tables/task.md) | 5 | `indicator`→`sn_grc_indicator` | Manual task for an indicator. |
| `sn_grc_indicator_template` | Indicator Template | `sn_grc_base_indicator` | 5 | `functional_domain`→`sn_grc_functional_domain` |  |
| [`sn_grc_issue`](../tables/sn_grc_issue.md) | Issue | [`planned_task`](../tables/planned_task.md) | 35 | `authority_document`→[`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md), `calculated_risk_rating`→`sn_grc_issue_rating`, `confidential_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_users`→[`sys_user`](../tables/sys_user.md), `content`→[`sn_grc_content`](../tables/sn_grc_content.md), `document`→[`sn_grc_document`](../tables/sn_grc_document.md), `executive_owner`→[`sys_user`](../tables/sys_user.md), `functional_domain`→`sn_grc_functional_domain`, `issue_group_rule`→`sn_grc_issue_group_rule`, `issue_manager`→[`sys_user`](../tables/sys_user.md), `issue_manager_group`→[`sys_user_group`](../tables/sys_user_group.md), `issue_rating`→`sn_grc_issue_rating`, `issue_source`→`sn_grc_choice`, `item`→[`sn_grc_item`](../tables/sn_grc_item.md), `parent_issue`→[`sn_grc_issue`](../tables/sn_grc_issue.md), `policy`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md), `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `sn_audit_engagement`→[`sn_audit_engagement`](../tables/sn_audit_engagement.md), `user_hierarchy_1`→`sn_grc_user_hierarchy`, `user_hierarchy_2`→`sn_grc_user_hierarchy` | A GRC issue: something is wrong with a control, a risk, a policy or a third party and must be fixed or accepted. |
| `sn_grc_issue_group_rule` | Issue Group Rule | [`sys_metadata`](../tables/sys_metadata.md) | 9 |  |  |
| `sn_grc_issue_objects_dependency_configuration` | Issue relationship configuration | [`sys_metadata`](../tables/sys_metadata.md) | 7 |  |  |
| `sn_grc_issue_rating` | Issue Rating |  | 10 |  | Issue ratings with their remediation time. |
| `sn_grc_issue_source` | Issue Source |  | 9 | `issue`→[`sn_grc_issue`](../tables/sn_grc_issue.md) |  |
| [`sn_grc_item`](../tables/sn_grc_item.md) | Item |  | 35 | `attestation`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `category`→`sn_grc_choice`, `classification`→`sn_grc_choice`, `content`→[`sn_grc_content`](../tables/sn_grc_content.md), `functional_domain`→`sn_grc_functional_domain`, `owner`→[`sys_user`](../tables/sys_user.md), `owning_group`→[`sys_user_group`](../tables/sys_user_group.md), `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `profile_type`→`sn_grc_profile_type`, `respondents`→[`sys_user`](../tables/sys_user.md), `smart_assessment`→`sn_smart_asmt_template`, `source_list`→`sn_grc_profile_type`, `type`→`sn_grc_choice` | Parent class of controls and risks: one library record applied to one entity. |
| `sn_grc_item_generation` | Item generation |  | 12 | `content`→[`sn_grc_content`](../tables/sn_grc_content.md), `document`→[`sn_grc_document`](../tables/sn_grc_document.md), `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `profile_type`→`sn_grc_profile_type` |  |
| `sn_grc_item_generation_action_event_queue` | Item generation action event queue |  | 22 |  |  |
| `sn_grc_item_link_generation` | Item link generation |  | 9 | `sn_compliance_policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `sn_risk_definition`→[`sn_risk_definition`](../tables/sn_risk_definition.md) |  |
| `sn_grc_licensable_application_family` | Licensable application family |  | 10 |  |  |
| `sn_grc_licensing_application` | Licensing Application |  | 9 | `application_name`→`sys_scope` |  |
| `sn_grc_light_user_audit` | Lite User Audit |  | 14 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_m2m_audience_filter` | Audience to Audience Filters |  | 9 | `audience`→`sn_grc_audience`, `audience_filter`→`sn_grc_audience_filter` |  |
| `sn_grc_m2m_audience_user` | Audience to User |  | 9 | `audience`→`sn_grc_audience`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_m2m_audience_user_group` | Audience to User Groups |  | 9 | `audience`→`sn_grc_audience`, `group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_grc_m2m_cont_ref_art_temp` | Content Reference to Article Template |  | 9 | `article_template`→`sn_compliance_article_template`, `content_reference`→`sn_grc_content_reference` |  |
| `sn_grc_m2m_cont_ref_auth_doc` | Content Reference to Authority Document |  | 9 | `auth_document`→[`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md), `content_reference`→`sn_grc_content_reference` |  |
| `sn_grc_m2m_cont_ref_citation` | Content Reference to Citation |  | 9 | `citation`→[`sn_compliance_citation`](../tables/sn_compliance_citation.md), `content_reference`→`sn_grc_content_reference` |  |
| `sn_grc_m2m_cont_ref_control` | Content Reference to Control |  | 9 | `content_reference`→`sn_grc_content_reference`, `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md) |  |
| `sn_grc_m2m_cont_ref_engagement` | Content Reference to Engagement |  | 9 | `content_reference`→`sn_grc_content_reference`, `engagement`→[`sn_audit_engagement`](../tables/sn_audit_engagement.md) |  |
| `sn_grc_m2m_cont_ref_ind_temp` | Content Reference to Indicator Template |  | 9 | `content_reference`→`sn_grc_content_reference`, `indicator_template`→`sn_grc_indicator_template` |  |
| `sn_grc_m2m_cont_ref_indicator` | Content Reference to Indicator |  | 9 | `content_reference`→`sn_grc_content_reference`, `indicator`→`sn_grc_indicator` |  |
| `sn_grc_m2m_cont_ref_metric` | Content Reference to Metric |  | 9 | `content_reference`→`sn_grc_content_reference`, `metric`→[`asmt_metric`](../tables/asmt_metric.md) |  |
| `sn_grc_m2m_cont_ref_metric_cat` | Content Reference to Metric Category |  | 9 | `content_reference`→`sn_grc_content_reference`, `metric_category`→`asmt_metric_category` |  |
| `sn_grc_m2m_cont_ref_metric_type` | Content Reference to Metric Type |  | 9 | `content_reference`→`sn_grc_content_reference`, `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md) |  |
| `sn_grc_m2m_cont_ref_pa_dash` | Content Reference to PA Dashboard |  | 9 | `content_reference`→`sn_grc_content_reference`, `pa_dashboard`→`pa_dashboards` |  |
| `sn_grc_m2m_cont_ref_policy` | Content Reference to Policy |  | 9 | `content_reference`→`sn_grc_content_reference`, `policy`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md) |  |
| `sn_grc_m2m_cont_ref_profile` | Content Reference to Entity |  | 9 | `content_reference`→`sn_grc_content_reference`, `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_grc_m2m_cont_ref_profile_type` | Content Reference to Entity Type |  | 9 | `content_reference`→`sn_grc_content_reference`, `profile_type`→`sn_grc_profile_type` |  |
| `sn_grc_m2m_cont_ref_ps` | Content Reference to Control Objective |  | 9 | `content_reference`→`sn_grc_content_reference`, `policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) |  |
| `sn_grc_m2m_cont_ref_ps_excep` | Content Reference to Policy Exception |  | 9 | `content_reference`→`sn_grc_content_reference`, `policy_exception`→`sn_compliance_policy_exception` |  |
| `sn_grc_m2m_cont_ref_rep_temp` | Content Reference to Report Template |  | 9 | `content_reference`→`sn_grc_content_reference`, `report_template`→`sn_audit_report_template` |  |
| `sn_grc_m2m_cont_ref_report` | Content Reference to Report |  | 9 | `content_reference`→`sn_grc_content_reference`, `report`→`sys_report` |  |
| `sn_grc_m2m_cont_ref_risk` | Content Reference to Risk |  | 9 | `content_reference`→`sn_grc_content_reference`, `risk`→[`sn_risk_risk`](../tables/sn_risk_risk.md) |  |
| `sn_grc_m2m_cont_ref_risk_def` | Content Reference to Risk Statement |  | 9 | `content_reference`→`sn_grc_content_reference`, `risk_definition`→[`sn_risk_definition`](../tables/sn_risk_definition.md) |  |
| `sn_grc_m2m_cont_ref_risk_framework` | Content Reference to Risk Framework |  | 9 | `content_reference`→`sn_grc_content_reference`, `risk_framework`→`sn_risk_framework` |  |
| `sn_grc_m2m_cont_ref_task` | Content Reference to Task |  | 9 | `content_reference`→`sn_grc_content_reference`, `task`→`sn_audit_task` |  |
| `sn_grc_m2m_cont_ref_test_plan` | Content Reference to Test Plan |  | 9 | `content_reference`→`sn_grc_content_reference`, `test_plan`→`sn_audit_test_plan` |  |
| `sn_grc_m2m_cont_ref_test_temp` | Content Reference to Test Template |  | 9 | `content_reference`→`sn_grc_content_reference`, `test_template`→`sn_audit_test_template` |  |
| `sn_grc_m2m_content_information_object` | Content To Information Object |  | 10 | `information_object`→[`cmdb_ci_information_object`](../tables/cmdb_ci_information_object.md), `sn_grc_content`→[`sn_grc_content`](../tables/sn_grc_content.md) |  |
| `sn_grc_m2m_content_profile` | Content to Entity |  | 12 | `sn_grc_content`→[`sn_grc_content`](../tables/sn_grc_content.md), `sn_grc_profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_grc_m2m_content_profile_type` | Content to Entity Type |  | 10 | `sn_grc_content`→[`sn_grc_content`](../tables/sn_grc_content.md) |  |
| `sn_grc_m2m_document_content` | Document to Content |  | 7 |  |  |
| `sn_grc_m2m_document_information_object` | Document To Information Object |  | 10 | `information_object`→[`cmdb_ci_information_object`](../tables/cmdb_ci_information_object.md), `sn_grc_document`→[`sn_grc_document`](../tables/sn_grc_document.md) |  |
| `sn_grc_m2m_document_profile_type` | Document to Entity Type |  | 8 | `sn_grc_document`→[`sn_grc_document`](../tables/sn_grc_document.md) |  |
| `sn_grc_m2m_enrichment_query_cmdb_group` | Entity filter To Cmdb Group |  | 9 | `cmdb_group`→`cmdb_group`, `entity_filter`→`sn_grc_enrichment_query` |  |
| `sn_grc_m2m_family_application` | Application to Application Family |  | 9 | `application_for_licensing`→`sn_grc_licensing_application`, `licensable_application_family`→`sn_grc_licensable_application_family` |  |
| `sn_grc_m2m_frequency_base` | Frequency to base object |  | 8 | `frequency`→`sn_grc_frequency` |  |
| `sn_grc_m2m_ind_temp_cont` | Indicator Template Reference to Content |  | 9 | `content`→[`sn_grc_content`](../tables/sn_grc_content.md), `indicator_template`→`sn_grc_indicator_template` |  |
| [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | Issue to base object |  | 12 | `sn_grc_issue`→[`sn_grc_issue`](../tables/sn_grc_issue.md), `source`→[`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | Parent class for links between a GRC issue and other GRC records. |
| `sn_grc_m2m_issue_content` | Issue to Content | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | 1 | `sn_grc_content`→[`sn_grc_content`](../tables/sn_grc_content.md) |  |
| `sn_grc_m2m_issue_document` | Issue to Document | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | 1 | `sn_grc_document`→[`sn_grc_document`](../tables/sn_grc_document.md) |  |
| [`sn_grc_m2m_issue_item`](../tables/sn_grc_m2m_issue_item.md) | Issue to Item | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | 1 | `sn_grc_item`→[`sn_grc_item`](../tables/sn_grc_item.md) | Link between a GRC issue and a control or risk. |
| `sn_grc_m2m_issue_to_entity` | Issue to Entity | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | 1 | `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_grc_m2m_item_assessment` | Item Assessment |  | 10 | `assessment`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `item`→[`sn_grc_item`](../tables/sn_grc_item.md) |  |
| `sn_grc_m2m_item_entity` | Item to entity |  | 13 | `entity`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `item`→[`sn_grc_item`](../tables/sn_grc_item.md), `source_entity_types`→`sn_grc_profile_type` | Further entities of common controls and risks. |
| `sn_grc_m2m_item_entity_type` | Item to entity type |  | 9 | `entity_type`→`sn_grc_profile_type`, `item`→[`sn_grc_item`](../tables/sn_grc_item.md) |  |
| `sn_grc_m2m_profile_information_object` | Entity To Information Object |  | 9 | `information_object`→[`cmdb_ci_information_object`](../tables/cmdb_ci_information_object.md), `sn_grc_profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_grc_m2m_profile_profile` | Entity hierarchy |  | 10 | `downstream_profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `upstream_profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md) | Entity hierarchy: upstream and downstream entity. |
| `sn_grc_m2m_profile_profile_type` | Entity to Entity Type |  | 13 | `entity_filters`→`sn_grc_enrichment_query`, `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `profile_type`→`sn_grc_profile_type` | Which entity types an entity belongs to. |
| `sn_grc_m2m_profile_staging` | Staged entity relationship |  | 10 | `downstream`→`sn_grc_profile_staging`, `upstream`→`sn_grc_profile_staging` |  |
| `sn_grc_message_configuration` | Message Configuration |  | 8 |  |  |
| [`sn_grc_profile`](../tables/sn_grc_profile.md) | Entity |  | 39 | `alm_asset`→[`alm_asset`](../tables/alm_asset.md), `ast_contract`→[`ast_contract`](../tables/ast_contract.md), `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `cmn_department`→[`cmn_department`](../tables/cmn_department.md), `cmn_location`→[`cmn_location`](../tables/cmn_location.md), `core_company`→[`core_company`](../tables/core_company.md), `framework`→`sn_grc_choice`, `functional_domain`→`sn_grc_functional_domain`, `owned_by`→[`sys_user`](../tables/sys_user.md), `profile_class`→`sn_grc_profile_class`, `sn_risk_calculated_score`→`sn_risk_criteria`, `sn_risk_residual_score`→`sn_risk_criteria`, `sn_risk_score`→`sn_risk_criteria`, `task`→[`task`](../tables/task.md) | An entity: anything the organisation wants to manage risk and compliance for, such as a server, a business application, a process, a department or a supplier. |
| `sn_grc_profile_class` | Entity class |  | 14 | `category`→`sn_grc_profile_tier`, `functional_domain`→`sn_grc_functional_domain`, `roll_up_to`→`sn_grc_profile_class` | Class of an entity, used for the hierarchy. |
| `sn_grc_profile_class_rule_filter` | Entity class rule filter |  | 12 | `profile_class_rules`→`sn_grc_profile_class_rules`, `sub_class`→`sn_grc_profile_class` |  |
| `sn_grc_profile_class_rules` | Entity Class Rule | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `profile_class`→`sn_grc_profile_class` |  |
| `sn_grc_profile_staging` | Staged Entity |  | 13 | `owned_by`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_profile_tier` | Entity Tier | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `sn_grc_profile_type` | Entity Type |  | 21 | `framework`→`sn_grc_choice`, `functional_domain`→`sn_grc_functional_domain` | Group of entities, normally defined by a filter. |
| `sn_grc_profile_type_processing_element` | Entity Type Processing Element |  | 9 | `profile_type`→`sn_grc_profile_type` |  |
| `sn_grc_provider` | Provider |  | 9 |  |  |
| `sn_grc_role_functional_domain_mapping` | Role domain mapping |  | 10 | `domain`→`sn_grc_functional_domain`, `role`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `sn_grc_target` | Target |  | 17 | `assessment_respondents`→[`sys_user`](../tables/sys_user.md), `assessments`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `framework`→`sn_grc_choice`, `owned_by`→[`sys_user`](../tables/sys_user.md), `profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md) |  |
| `sn_grc_task` | Remediation task | [`planned_task`](../tables/planned_task.md) | 7 | `confidential_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_users`→[`sys_user`](../tables/sys_user.md), `issue`→[`sn_grc_issue`](../tables/sn_grc_issue.md), `user_hierarchy_1`→`sn_grc_user_hierarchy`, `user_hierarchy_2`→`sn_grc_user_hierarchy` | Remediation task of an issue. |
| `sn_grc_unique_user_usage` | Unique User Usage |  | 10 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_user_hierarchy` | User Hierarchy |  | 10 | `hierarchy`→[`sys_user`](../tables/sys_user.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_user_hierarchy_configuration` | User Hierarchy Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `triggered_event`→`sysevent_register` |  |
| `sn_grc_user_hierarchy_configuration_status` | User Hierarchy Configuration Status |  | 10 | `user_hierarchy_configuration`→`sn_grc_user_hierarchy_configuration` |  |

## GRC: taxonomy management

6 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_taxonomy_external_taxonomy` | External taxonomy |  | 15 | `internal_taxonomy`→`sn_grc_taxonomy_internal_taxonomy`, `parent`→`sn_grc_taxonomy_external_taxonomy` |  |
| `sn_grc_taxonomy_internal_taxonomy` | Internal taxonomy |  | 11 | `parent`→`sn_grc_taxonomy_internal_taxonomy`, `taxonomy_class`→`sn_grc_taxonomy_taxonomy_class` |  |
| `sn_grc_taxonomy_provider_taxonomy_config` | Provider taxonomy configuration |  | 18 | `data_source`→`sys_data_source`, `scheduled_data_import`→`scheduled_import_set`, `taxonomy`→`sn_grc_taxonomy_internal_taxonomy` |  |
| `sn_grc_taxonomy_taxonomy_class` | Taxonomy class |  | 8 |  |  |
| `sn_grc_taxonomy_taxonomy_class_mapping` | Taxonomy class mapping |  | 11 | `taxonomy_class`→`sn_grc_taxonomy_taxonomy_class` |  |
| `sn_grc_taxonomy_taxonomy_import_log` | Taxonomy import log |  | 12 | `provider_taxonomy_configuration`→`sn_grc_taxonomy_provider_taxonomy_config`, `taxonomy_file`→[`sys_attachment`](../tables/sys_attachment.md) |  |

## Unified Content Management

31 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_compliance_unified_ad` | Unified authority document | `sn_esg_content_parent_staging` | 20 | `approvers`→[`sys_user`](../tables/sys_user.md), `category`→`sn_grc_choice`, `classification`→`sn_grc_choice`, `content_provider`→`sn_grc_provider`, `functional_domain`→`sn_grc_functional_domain`, `owner`→[`sys_user`](../tables/sys_user.md), `owning_group`→[`sys_user_group`](../tables/sys_user_group.md), `reviewers`→[`sys_user`](../tables/sys_user.md), `type`→`sn_grc_choice` |  |
| `sn_compliance_unified_citation` | Unified citation | `sn_esg_content_parent_staging` | 19 | `attestation`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `category`→`sn_grc_choice`, `classification`→`sn_grc_choice`, `content_provider`→`sn_grc_provider`, `document`→`sn_compliance_unified_ad`, `functional_domain`→`sn_grc_functional_domain`, `issue_group_rule`→`sn_grc_issue_group_rule`, `type`→`sn_grc_choice` |  |
| `sn_compliance_unified_co_citation` | Unified control objective citation | `sn_esg_content_parent_staging` | 27 | `attestation`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `category`→`sn_grc_choice`, `citation`→`sn_compliance_unified_citation`, `classification`→`sn_grc_choice`, `content_provider`→`sn_grc_provider`, `functional_domain`→`sn_grc_functional_domain`, `issue_group_rule`→`sn_grc_issue_group_rule`, `smart_assessment`→`sn_smart_asmt_template`, `type`→`sn_grc_choice` |  |
| `sn_esg_content_authority_document` | Authority document |  | 14 | `standard_version`→[`sys_choice`](../tables/sys_choice.md) |  |
| `sn_esg_content_base_citation` | Citation |  | 16 | `authority_document`→`sn_esg_content_authority_document` |  |
| `sn_esg_content_chunk` | Content chunk |  | 10 | `parent`→`sn_esg_content_parent_staging` |  |
| `sn_esg_content_csdd_citation` | CSDD citation | `sn_esg_content_base_citation` | 0 |  |  |
| `sn_esg_content_emission_activity` | Emission activity |  | 11 | `emission_source`→`sn_esg_content_emission_activity_source` |  |
| `sn_esg_content_emission_activity_location` | Emission activity location |  | 10 | `emission_activity`→`sn_esg_content_emission_activity`, `map_existing_location`→[`cmn_location`](../tables/cmn_location.md) |  |
| `sn_esg_content_emission_activity_source` | Emission activity source |  | 13 |  |  |
| `sn_esg_content_emission_factor_location` | Emission factor location |  | 15 | `emission_activity`→`sn_esg_content_emission_activity`, `from_unit`→`sn_esg_content_unit`, `to_unit`→`sn_esg_content_unit` |  |
| `sn_esg_content_esrs_citation` | ESRS citation | `sn_esg_content_base_citation` | 0 |  |  |
| `sn_esg_content_framework_status` | Framework status |  | 10 | `authority_document`→`sn_esg_content_authority_document` |  |
| `sn_esg_content_gri_citation` | GRI citation | `sn_esg_content_base_citation` | 3 |  |  |
| `sn_esg_content_issb_citation` | ISSB citation | `sn_esg_content_base_citation` | 0 |  |  |
| `sn_esg_content_metric_definition` | Metric definition |  | 13 | `citation`→`sn_esg_content_base_citation` |  |
| `sn_esg_content_parent_staging` | Parent staging | `sys_import_set_row` | 18 | `content_domain`→`sn_grc_business_domain`, `parent`→`sn_esg_content_parent_staging`, `ui_config`→`sn_esg_content_ui_config` |  |
| `sn_esg_content_path` | Content path | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `parent`→`sn_esg_content_path`, `relationship`→`sn_data_registry_relationship`, `ui_config`→`sn_esg_content_ui_config` |  |
| `sn_esg_content_sasb_citation` | SASB citation | `sn_esg_content_base_citation` | 4 |  |  |
| `sn_esg_content_sustainable_it_citation` | Sustainable IT citation | `sn_esg_content_base_citation` | 0 |  |  |
| `sn_esg_content_tcfd_citation` | TCFD citation | `sn_esg_content_base_citation` | 2 |  |  |
| `sn_esg_content_type` | Content type | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `content_domain`→`sn_grc_business_domain` |  |
| `sn_esg_content_ui_config` | Content UI configuration | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `content_domain`→`sn_grc_business_domain` |  |
| `sn_esg_content_un_sdg_citation` | UN SDG citation | `sn_esg_content_base_citation` | 0 |  |  |
| `sn_esg_content_unit` | Emission unit |  | 11 |  |  |
| `sn_grc_metric_unified_metric_definition` | Metric definition | `sn_esg_content_parent_staging` | 5 | `citation`→`sn_compliance_unified_citation` |  |
| `sn_risk_unified_definition` | Risk Statement | `sn_esg_content_parent_staging` | 14 | `category`→`sn_risk_unified_risk_category`, `choice_category`→`sn_grc_choice`, `control_objective`→`sn_compliance_unified_co_citation`, `functional_domain`→`sn_grc_functional_domain`, `impact`→`sn_risk_criteria`, `issue_group_rule`→`sn_grc_issue_group_rule`, `likelihood`→`sn_risk_criteria`, `residual_impact`→`sn_risk_criteria`, `residual_likelihood`→`sn_risk_criteria` |  |
| `sn_risk_unified_risk_category` | Unified risk advanced category | `sn_esg_content_parent_staging` | 0 |  |  |
| `sn_ucm_assessment_template` | Unified assessment template | `sn_esg_content_parent_staging` | 1 |  |  |
| `sn_ucm_assessment_template_section` | Unified assessment template section | `sn_esg_content_parent_staging` | 2 | `template`→`sn_ucm_assessment_template` |  |
| `sn_ucm_cds_client_pre_staging` | Ucm cds client pre staging |  | 9 |  |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
