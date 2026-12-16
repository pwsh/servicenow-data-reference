---
plugin: features-active-by-default
title: "Features that were already active"
plugin_id: "several"
kind: plugin
labels: ["Assessment", "Glide Conversation Server", "Service Portal Surveys", "Contract Management", "Contract Management - Form Layouts and Behavior", "Service Level Management - Contract Management Integration", "Service Portal - Service Status", "Outage Numbering", "Task-Outage Relationship", "Advanced Schedules Support", "Agent Chat", "Conversational Custom Chat Integration", "Knowledge Management Artifacts", "CI Identification", "Delegation Plugin", "Tree map"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Features that were already active: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [features-active-by-default.md](features-active-by-default.md).

## Advanced Schedules Support

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`cmn_schedule`](../tables/cmn_schedule.md) | Schedule | [`business_calendar`](../tables/business_calendar.md) | 5 |  | A schedule: working hours, holidays, maintenance windows, or the duty calendar of one on-call member. |
| `cmn_schedule_page` | Schedule Page | [`sys_metadata`](../tables/sys_metadata.md) | 8 |  |  |
| [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | Schedule Entry | [`business_calendar_span`](../tables/business_calendar_span.md) | 21 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `parent`→[`cmn_schedule_span`](../tables/cmn_schedule_span.md), `schedule`→[`cmn_schedule`](../tables/cmn_schedule.md), `user`→[`sys_user`](../tables/sys_user.md) | One entry in a schedule: a working time block, a holiday, an on-call turn or time off. |

## Assessment

28 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `asmt_assessable_record` | Assessable Record |  | 15 | `live_feed_group`→`live_group_profile`, `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `metric_type_group`→`asmt_metric_type_group` |  |
| `asmt_assessment` | Assessment Group |  | 9 | `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md) |  |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | Assessment Instance |  | 67 | `assessment_group`→`asmt_assessment`, `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `notification_flow_context_id`→`sys_flow_context`, `original_risk_rating`→`sn_grc_choice`, `partition`→`sn_spm_ewd_partition`, `risk_rating`→`sn_grc_choice`, `signature`→`asmt_signature`, `sn_ex_sp_pro_portal`→`sp_portal`, `sn_ex_sp_pro_portal_page`→`sp_page`, `sn_grc_item`→[`sn_grc_item`](../tables/sn_grc_item.md), `sn_grc_parent`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `sn_grc_profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md), `sn_vdr_risk_asmt_additional_assignees`→[`vm_vdr_contact`](../tables/vm_vdr_contact.md), `sn_vdr_risk_asmt_assessment`→[`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md), `sn_vdr_risk_asmt_reviewer_signature`→`sn_grc_esignature`, `sn_vdr_risk_asmt_vendor_signature`→`sn_grc_esignature`, `task_id`→[`task`](../tables/task.md), `trigger_condition`→`asmt_condition`, `user`→[`sys_user`](../tables/sys_user.md), `vdr_tiering_assessment`→[`sn_vdr_risk_asmt_vdr_tiering_assessment`](../tables/sn_vdr_risk_asmt_vdr_tiering_assessment.md) | One survey or assessment sent to one person. |
| `asmt_assessment_instance_question` | Assessment Instance Question |  | 27 | `category`→`asmt_metric_category`, `instance`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `metric`→[`asmt_metric`](../tables/asmt_metric.md), `metric_definition`→`asmt_metric_definition`, `metric_type_group`→`asmt_metric_type_group` |  |
| `asmt_assessment_stat` | Assessment Stat |  | 11 | `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `recent_completed`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `recent_sent`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `asmt_bubble_chart` | Bubble Chart | [`sys_metadata`](../tables/sys_metadata.md) | 20 | `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `metric_x_category`→`asmt_metric_category`, `metric_y_category`→`asmt_metric_category`, `metric_z_category`→`asmt_metric_category` |  |
| `asmt_category_result` | Assessment Category Result |  | 17 | `assessment_group`→`asmt_assessment`, `category`→`asmt_metric_category`, `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `original_risk_rating`→`sn_grc_choice`, `partition`→`sn_spm_ewd_partition`, `risk_rating`→`sn_grc_choice` |  |
| `asmt_condition` | Trigger Condition | [`sys_metadata`](../tables/sys_metadata.md) | 19 | `assessment`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `assessment_record`→`asmt_assessable_record`, `business_rule`→`sys_script`, `sys_overrides`→`asmt_condition` |  |
| `asmt_custom_metric` | Custom Metric | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `macro`→`sys_ui_macro`, `widget`→`sp_widget` |  |
| `asmt_decision_matrix` | Decision Matrix | [`sys_metadata`](../tables/sys_metadata.md) | 18 | `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md) |  |
| `asmt_m2m_category_assessment` | Category Assessable Records |  | 9 | `assessment_record`→`asmt_assessable_record`, `category`→`asmt_metric_category` |  |
| `asmt_m2m_category_user` | Assessment Category User |  | 10 | `metric_category`→`asmt_metric_category`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `asmt_m2m_recipientslist_survey` | Survey Recipients Lists |  | 10 | `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `recipients_list`→`sn_publications_recipients_list` |  |
| `asmt_m2m_stakeholder` | Assessment Stakeholders |  | 9 | `assessment_record`→`asmt_assessable_record`, `category_user`→`asmt_m2m_category_user` |  |
| `asmt_m2m_xcategory_matrix` | Assessment X Category Matrix | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `decision_matrix`→`asmt_decision_matrix`, `metric_category`→`asmt_metric_category` |  |
| `asmt_m2m_ycategory_matrix` | Assessment Y Category Matrix | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `decision_matrix`→`asmt_decision_matrix`, `metric_category`→`asmt_metric_category` |  |
| [`asmt_metric`](../tables/asmt_metric.md) | Assessment Metric | [`sys_metadata`](../tables/sys_metadata.md) | 54 | `category`→`asmt_metric_category`, `context`→`sys_cs_virtual_agent_context`, `correct_answer_choice`→`asmt_metric_definition`, `correct_answer_template`→`asmt_template_definition`, `custom_metric`→`asmt_custom_metric`, `depends_on`→[`asmt_metric`](../tables/asmt_metric.md), `displayed_when`→`asmt_metric_definition`, `displayed_when_template`→`asmt_template_definition`, `field_validation`→`sys_cs_field_script_validator`, `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `template`→`asmt_template` | One question of a survey or assessment, with its answer type, range and weight. |
| `asmt_metric_category` | Metric Category | [`sys_metadata`](../tables/sys_metadata.md) | 15 | `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md) |  |
| `asmt_metric_definition` | Assessment Metric Definition | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `metric`→[`asmt_metric`](../tables/asmt_metric.md) |  |
| [`asmt_metric_result`](../tables/asmt_metric_result.md) | Metric Result |  | 33 | `assessment_group`→`asmt_assessment`, `instance`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `instance_question`→`asmt_assessment_instance_question`, `metric`→[`asmt_metric`](../tables/asmt_metric.md), `metric_definition`→`asmt_metric_definition`, `sn_ex_sp_pro_topic`→`topic`, `template_definition`→`asmt_template_definition`, `user`→[`sys_user`](../tables/sys_user.md) | One answer to one question of a survey or assessment. |
| [`asmt_metric_type`](../tables/asmt_metric_type.md) | Assessment Metric Type | [`sys_metadata`](../tables/sys_metadata.md) | 53 | `business_rule`→`sys_script`, `delete_business_rule`→`sys_script`, `disable_ui_action`→`sys_ui_action`, `enable_ui_action`→`sys_ui_action`, `grc_classification`→`sn_grc_choice`, `job`→`sys_trigger`, `overdue_notify_user`→[`sys_user`](../tables/sys_user.md), `risk_area_definition`→`sn_vdr_risk_asmt_risk_area_definition`, `sample_metric`→[`asmt_metric`](../tables/asmt_metric.md), `signature`→`asmt_signature`, `survey_owners`→[`sys_user`](../tables/sys_user.md), `user_field_business_rule`→`sys_script` | Definition of a survey, quiz or assessment. |
| `asmt_metric_type_group` | Assessment Metric Type Group |  | 10 | `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md) |  |
| `asmt_nps_definition` | Assessment NPS Definition | `asmt_template_definition` | 1 |  |  |
| `asmt_nps_result` | Assessment Net Promoter Score |  | 17 | `metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `nps_metric`→[`asmt_metric`](../tables/asmt_metric.md) |  |
| `asmt_nps_template` | Assessment NPS Template | `asmt_template` | 0 |  |  |
| `asmt_signature` | Signature | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `asmt_template` | Assessment Metric Template | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `asmt_template_definition` | Assessment Template Definition | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `template`→`asmt_template` |  |

## Contract Management

22 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`ast_contract`](../tables/ast_contract.md) | Contract |  | 96 | `account`→[`customer_account`](../tables/customer_account.md), `application_model`→[`cmdb_application_product_model`](../tables/cmdb_application_product_model.md), `approver`→[`sys_user`](../tables/sys_user.md), `business_owner`→[`sys_user`](../tables/sys_user.md), `cmn_flow_context`→`sys_flow_context`, `consumer`→`csm_consumer`, `contract_administrator`→[`sys_user`](../tables/sys_user.md), `contract_model`→[`cmdb_model`](../tables/cmdb_model.md), `contract_notification_participants`→[`sys_user`](../tables/sys_user.md), `cost_center`→[`cmn_cost_center`](../tables/cmn_cost_center.md), `customer`→[`core_company`](../tables/core_company.md), `expiration`→`clm_condition_checker`, `life_cycle_stage`→`life_cycle_stage`, `life_cycle_stage_status`→`life_cycle_stage_status`, `location`→[`cmn_location`](../tables/cmn_location.md), `parent_contract`→[`ast_contract`](../tables/ast_contract.md), `renewal_contact`→[`sys_user`](../tables/sys_user.md), `vendor`→[`core_company`](../tables/core_company.md) | One contract with a vendor or customer: term, renewal, owners and cost. |
| `ast_contract_instance` | Lease Instance |  | 11 | `ast_contract`→[`ast_contract`](../tables/ast_contract.md), `ci_item`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `ast_lease` | Lease | [`ast_contract`](../tables/ast_contract.md) | 1 |  |  |
| `ast_license_adobe` | Adobe Software License | `ast_license_base` | 2 |  |  |
| `ast_license_base` | Software License |  | 33 | `compliance_level`→`cmn_condition_checker`, `department`→[`cmn_department`](../tables/cmn_department.md), `location`→[`cmn_location`](../tables/cmn_location.md), `parent`→`ast_software_license`, `upgraded_from`→`ast_license_base`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `ast_license_generic` | Generic Software License | `ast_license_base` | 1 | `manufacturer`→[`core_company`](../tables/core_company.md) |  |
| `ast_license_msft` | Microsoft Software License | `ast_license_base` | 5 |  |  |
| `ast_license_package_instance` | Software License Instance |  | 9 | `ast_license`→`ast_license_base`, `ci_item`→[`cmdb_ci_spkg`](../tables/cmdb_ci_spkg.md) |  |
| `ast_license_software_instance` | Software License Instance |  | 9 | `ast_license`→`ast_license_base`, `ci_item`→[`cmdb_ci_computer`](../tables/cmdb_ci_computer.md) |  |
| `ast_license_symantec` | Symantec Software License | `ast_license_base` | 1 |  |  |
| `ast_service` | Service Contract | [`ast_contract`](../tables/ast_contract.md) | 0 |  |  |
| `ast_software_license` | Software License |  | 11 | `manufacturer`→[`core_company`](../tables/core_company.md) |  |
| `ast_usage` | Software Usage |  | 11 | `used_spkg`→[`cmdb_ci_spkg`](../tables/cmdb_ci_spkg.md), `using_computer`→[`cmdb_ci_computer`](../tables/cmdb_ci_computer.md) |  |
| `ast_warranty` | Warranty | [`ast_contract`](../tables/ast_contract.md) | 0 |  |  |
| `clm_condition_check` | Condition Checks | [`sys_metadata`](../tables/sys_metadata.md) | 7 |  |  |
| `clm_condition_checker` | Condition | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `condition_check`→`clm_condition_check` |  |
| `clm_contract_history` | Contract History |  | 15 | `contract_id`→[`ast_contract`](../tables/ast_contract.md), `previous_contract_id`→[`ast_contract`](../tables/ast_contract.md) |  |
| `clm_m2m_contract_and_terms` | Terms and Conditions |  | 10 | `contract`→[`ast_contract`](../tables/ast_contract.md), `terms_and_conditions`→`clm_terms_and_conditions` |  |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | Asset Covered |  | 29 | `asset`→[`alm_asset`](../tables/alm_asset.md), `cmn_flow_context`→`sys_flow_context`, `cmn_lease_extension_contract`→[`ast_contract`](../tables/ast_contract.md), `cmn_like_kind_returned_asset`→[`alm_asset`](../tables/alm_asset.md), `contract`→[`ast_contract`](../tables/ast_contract.md), `current_task`→[`asset_task`](../tables/asset_task.md) | Links a contract to an asset it covers, with the dates on which the asset was added and removed. |
| `clm_m2m_contract_user` | Users Covered |  | 11 | `contract`→[`ast_contract`](../tables/ast_contract.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `clm_m2m_rate_card_asset` | Asset Covered |  | 11 | `asset`→[`alm_asset`](../tables/alm_asset.md), `rate_card`→`fm_rate_card` |  |
| `clm_terms_and_conditions` | Terms and Conditions |  | 12 | `contract`→[`ast_contract`](../tables/ast_contract.md) |  |

## Service Level Management - Contract Management Integration

5 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`contract_rel_ci`](../tables/contract_rel_ci.md) | Contract CI |  | 7 | `ci_item`→[`cmdb_ci`](../tables/cmdb_ci.md), `contract`→[`ast_contract`](../tables/ast_contract.md) | Links a contract to a CI that it covers. |
| `contract_rel_contract_sla` | Contract SLA |  | 9 | `contract`→[`ast_contract`](../tables/ast_contract.md), `contract_sla`→[`contract_sla`](../tables/contract_sla.md), `schedule`→[`cmn_schedule`](../tables/cmn_schedule.md) |  |
| `contract_rel_group` | Contract group |  | 7 | `contract`→[`ast_contract`](../tables/ast_contract.md), `group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `contract_rel_location` | Contract Location |  | 7 | `contract`→[`ast_contract`](../tables/ast_contract.md), `location`→[`cmn_location`](../tables/cmn_location.md) |  |
| `contract_rel_user` | Contract User |  | 7 | `contract`→[`ast_contract`](../tables/ast_contract.md), `user`→[`sys_user`](../tables/sys_user.md) |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
