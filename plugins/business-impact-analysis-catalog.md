---
plugin: business-impact-analysis
title: "GRC: Business Impact Analysis"
plugin_id: "sn_bia"
kind: store_app
labels: ["GRC: Business Impact Analysis", "GRC: Business Continuity Management - Core", "Document Templates", "GRC: Approver Configurator", "GRC: Common Workspace Elements", "GRC: Risk Shared Common Components"]
export: instance-bia
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# GRC: Business Impact Analysis: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [business-impact-analysis.md](business-impact-analysis.md).

## Document Templates

13 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_doc_html_template` | HTML Template | `sn_doc_template` | 18 | `custom_font`→`sys_pdf_generation_font_family`, `page_number_config`→`doc_page_number_config`, `toc_config`→`doc_toc_config` | HTML-based document template (extends sn_doc_template) with font, page number and table-of-contents settings; built from template blocks (sn_doc_template_block, sn_doc_m2m_html_template_to_block). |
| `sn_doc_m2m_html_template_to_block` | HTML Template to Document Block | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `html_template`→`sn_doc_html_template`, `template_block`→`sn_doc_template_block` |  |
| `sn_doc_participant` | Participant | [`sys_metadata`](../tables/sys_metadata.md) | 19 | `doc_task_template`→`sys_template`, `document_template`→`sn_doc_template` | Application file: a participant step of a document template: who (user field, name and email fields or script), action fill, review or sign, order, due-date offset and signature size. |
| `sn_doc_pdf_template` | PDF Template | `sn_doc_template` | 4 | `document_revision`→`dms_document_revision` |  |
| `sn_doc_pdf_template_mapping` | Template Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 30 | `document`→`sn_doc_template`, `format`→`question_regex`, `participant`→`sn_doc_participant` |  |
| [`sn_doc_task`](../tables/sn_doc_task.md) | Document Task | [`task`](../tables/task.md) | 15 | `checked_notes`→`sn_doc_task_note`, `document_task_execution`→`sn_doc_task_execution`, `document_template`→`sn_doc_template`, `last_filled_task`→[`sn_doc_task`](../tables/sn_doc_task.md), `participant`→`sn_doc_participant`, `pdf_document`→[`sys_attachment`](../tables/sys_attachment.md), `previous_task`→[`sn_doc_task`](../tables/sn_doc_task.md), `task_retriggered_by`→[`sn_doc_task`](../tables/sn_doc_task.md) | A task asking one participant to fill in, review or sign a document generated from a Document Templates template (for example a BIA or plan report). |
| `sn_doc_task_execution` | Document Task Execution |  | 10 | `document_template`→`sn_doc_template`, `flow_context`→`sys_flow_context`, `task`→[`task`](../tables/task.md) | One run of a document template on a record: task -> the business record (for example a BIA), flow context, status initiated/in progress/closed. |
| `sn_doc_task_note` | Document Task Note |  | 13 | `accepted_document_task`→[`sn_doc_task`](../tables/sn_doc_task.md), `field`→`sn_doc_pdf_template_mapping`, `participant`→`sn_doc_participant`, `revised_note`→`sn_doc_task_note`, `source_document_task`→[`sn_doc_task`](../tables/sn_doc_task.md) | Review note on a document task, on a page or a mapped field; state new/submitted/accepted/revised/closed by revision. |
| `sn_doc_template` | Document Template | [`sys_metadata`](../tables/sys_metadata.md) | 16 | `category`→`sn_doc_template_category`, `source_template`→`sn_doc_template`, `user_criteria`→`user_criteria` | Document Templates: a document template for a table (state draft/editing/published, signing type, storage destination attachment or DMS, user criteria). sn_doc_html_template and sn_doc_pdf_template extend it. |
| `sn_doc_template_block` | Document Template Block | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `sn_doc_template_block_content` | Document Template Block Content | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `applies_to`→`user_criteria`, `block`→`sn_doc_template_block`, `source_content`→`sn_doc_template_block_content` |  |
| `sn_doc_template_category` | Document Template Category | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_doc_template_script` | Document Template Script | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |

## GRC: Approver Configurator

5 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_appr_approval` | Approval |  | 13 | `groups`→[`sys_user_group`](../tables/sys_user_group.md), `users`→[`sys_user`](../tables/sys_user.md) | Approver Configurator: runtime approval level of one document (level, users, groups, state not yet requested/requested/approved/rejected/no longer required). Extended per app, for example sn_bia_approval. |
| `sn_grc_appr_approval_configuration` | Approval Configuration |  | 12 |  | Approver Configurator: approval setup for a table (applies_to, filter, priority; higher priority wins). |
| `sn_grc_appr_approval_level` | Approval Level |  | 10 | `approval_configuration`→`sn_grc_appr_approval_configuration` | Approver Configurator: a numbered level (1-10) of an approval configuration. |
| `sn_grc_appr_approval_rule` | Approval Rule |  | 25 | `approval_level`→`sn_grc_appr_approval_level`, `group`→[`sys_user_group`](../tables/sys_user_group.md), `users`→[`sys_user`](../tables/sys_user.md) | Approver Configurator: who approves at a level (specific users or groups, approvers from a source table, dynamic or scripted) and whether one or all must approve. |
| `sn_grc_appr_assignment_configuration` | Assignment configuration |  | 22 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `user`→[`sys_user`](../tables/sys_user.md) | Approver Configurator: assignment defaults (user or group) used when routing GRC work (inferred). |

## GRC: Business Continuity Management - Core

32 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_bcm_choice` | BCM Choice |  | 11 |  | Admin-defined choice values for BCM, currently recovery task tags. |
| `sn_bcm_dependency_snapshot` | Dependency delta snapshot |  | 14 | `config_used`→`sn_bcm_dependency_update_config`, `user_list`→[`sys_user`](../tables/sys_user.md) | One dependency refresh run (number, state new/queued/in progress/completed/canceled, notification status, users to notify). Extended per app (sn_bia_dependency_snapshot). |
| `sn_bcm_dependency_update` | Dependency update |  | 17 | `snapshot`→`sn_bcm_dependency_snapshot` | One change found by a refresh: parent record, asset, state added/updated/deleted and source (CMDB or upstream/downstream BIA). |
| `sn_bcm_dependency_update_config` | Dependency update configuration | [`sys_metadata`](../tables/sys_metadata.md) | 13 | `sources`→`sn_grc_rel_config_main_node_config` | Application file: which table's dependencies to refresh, from which relationship sources (Data Relationships Framework main node configurations), with condition, notification and auto-update options. |
| `sn_bcm_document` | Documentation Section | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  | Application file: a documentation section used in plan templates. |
| `sn_bcm_element_definition` | Element Definition | [`sys_metadata`](../tables/sys_metadata.md) | 8 |  | Application file: a kind of element that can be analysed or depended on (source_table plus filter and the fields shown), for example business applications, business processes, locations or a server class. Definitions should not overlap. requires_data_backup decides whether RPO and CIA apply. 13 rows shipped. |
| `sn_bcm_element_variable` | Element variable | `var_dictionary` | 4 | `model`→`sn_bcm_element_definition` | Extends var_dictionary: extra questions for an element definition (model), stored in sn_bia_dependency.additional_details. |
| `sn_bcm_grid_category` | Grid category |  | 10 |  |  |
| `sn_bcm_grid_column_configuration` | Grid column configuration |  | 15 | `grid_configuration`→`sn_bcm_grid_configuration` |  |
| `sn_bcm_grid_configuration` | Grid configuration |  | 11 | `element_definition`→`sn_bcm_element_definition`, `grid_category`→`sn_bcm_grid_category` | Layout of an assessment grid (for example the dependency grid) per element definition; columns in sn_bcm_grid_column_configuration. |
| `sn_bcm_impact_analysis_question` | Impact analysis question | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `impact_category`→`sn_bcm_impact_category` | Application file: a question asked for an impact category, in order. |
| `sn_bcm_impact_category` | Impact Category | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `applicable_timeframes`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `max_rto_value`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Application file: an impact category (revenue, legal, reputation, regulatory, workforce ...). contributes_to says whether it drives RTO or RPO; applicable_timeframes lists the disruption durations rated; max_rto_value is the fallback when every rating is tolerable. |
| `sn_bcm_impact_rating` | Impact Rating | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `impact_analysis_question`→`sn_bcm_impact_analysis_question`, `impact_category`→`sn_bcm_impact_category` | Application file: one rating level of an impact category, with numeric value, tolerable flag, description and the question text shown in the assessment. |
| `sn_bcm_loss_scenario` | Loss Scenario | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `elements_impacted`→`sn_bcm_element_definition` | Application file: a loss scenario (for example loss of site) and the element definition it affects. |
| `sn_bcm_m2m_loss_scenario_recovery_strategy` | Loss Scenario and recovery strategy relationship |  | 9 | `loss_scenario`→`sn_bcm_loss_scenario`, `recovery_strategy`→`sn_bcm_recovery_strategy` |  |
| `sn_bcm_m2m_loss_scenario_recovery_task` | Loss scenario recovery task relationship |  | 9 | `loss_scenario`→`sn_bcm_loss_scenario`, `recovery_task`→`sn_bcm_recovery_task` |  |
| `sn_bcm_m2m_loss_scenario_recovery_task_group` | Loss scenario recovery task group relationship |  | 9 | `loss_scenario`→`sn_bcm_loss_scenario`, `recovery_task_group`→`sn_bcm_recovery_task_group` |  |
| `sn_bcm_m2m_recovery_strategy_recovery_task` | Recovery strategy recovery task relationship |  | 9 | `recovery_strategy`→`sn_bcm_recovery_strategy`, `recovery_task`→`sn_bcm_recovery_task` |  |
| `sn_bcm_m2m_recovery_strategy_recovery_task_group` | Recovery strategy recovery task group relationship |  | 9 | `recovery_strategy`→`sn_bcm_recovery_strategy`, `recovery_task_group`→`sn_bcm_recovery_task_group` |  |
| `sn_bcm_m2m_recovery_team_group` | Recovery team group |  | 9 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `recovery_team`→`sn_bcm_recovery_team` |  |
| `sn_bcm_m2m_recovery_team_recovery_team` | Recovery team hierarchy |  | 9 | `child`→`sn_bcm_recovery_team`, `parent`→`sn_bcm_recovery_team` |  |
| `sn_bcm_m2m_recovery_team_user` | Recovery team user |  | 9 | `recovery_team`→`sn_bcm_recovery_team`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_bcm_phase` | Phase |  | 10 |  | Recovery phases used to order recovery tasks; 6 rows shipped. |
| `sn_bcm_progress_tracker` | Progress tracker | `sn_irm_shared_cmn_progress_tracker` | 0 |  |  |
| `sn_bcm_recovery_strategy` | Recovery strategy |  | 13 | `duration_of_use`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `time_to_implement`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Recovery strategy with time to implement and duration of use (timeframes) and share of operations it restores; linked to loss scenarios and task templates through sn_bcm_m2m_* tables. |
| `sn_bcm_recovery_task` | Task template |  | 32 | `additional_assignees`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `automated_flow`→`sys_hub_flow`, `completion_deadline`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md), `dependencies`→`sn_bcm_recovery_task`, `documentation`→`sn_bcm_document`, `element_definitions`→`sn_bcm_element_definition`, `flow_variables`→`sys_hub_flow_input`, `owner`→[`sys_user`](../tables/sys_user.md), `phase`→`sn_bcm_phase`, `recovery_task_group`→`sn_bcm_recovery_task_group`, `tag`→`sn_bcm_choice` | Recovery task template (label 'Task template') for plans and events: phase, assignment group, owner, CI, completion deadline (timeframe), dependencies, optional automation flow. |
| `sn_bcm_recovery_task_group` | Task template group |  | 12 | `element_definitions`→`sn_bcm_element_definition` | Group of recovery task templates, applicable to all or specific element definitions. |
| `sn_bcm_recovery_tasks_dependency_graph` | Recovery tasks dependency graph |  | 10 | `recovery_task_group`→`sn_bcm_recovery_task_group` |  |
| `sn_bcm_recovery_team` | Recovery team |  | 11 | `location`→[`cmn_location`](../tables/cmn_location.md) | Reusable recovery team with members (sn_bcm_m2m_recovery_team_user), groups (sn_bcm_m2m_recovery_team_group) and sub-teams (sn_bcm_m2m_recovery_team_recovery_team). |
| [`sn_bcm_recovery_tier`](../tables/sn_bcm_recovery_tier.md) | Recovery Tier | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `recovery_time_objectives`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | A recovery tier (criticality class such as Mission Critical, Business Critical, Essential, Non-essential) defined by the set of RTO timeframes that fall into it. |
| [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Recovery Timeframe | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  | A named recovery timeframe (for example Immediately, 4 Hours, 1 Week) with the duration at which it starts. |
| `sn_bcm_unique_user_usage` | Unique User Usage |  | 9 | `user`→[`sys_user`](../tables/sys_user.md) | Records which users used BCM, for licence counting (inferred). |

## GRC: Business Impact Analysis

14 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`sn_bia_analysis`](../tables/sn_bia_analysis.md) | Impact analysis | [`task`](../tables/task.md) | 25 | `adjusted_rpo`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `adjusted_rto`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `bcm_lead`→[`sys_user`](../tables/sys_user.md), `business_unit`→[`business_unit`](../tables/business_unit.md), `department`→[`cmn_department`](../tables/cmn_department.md), `finalized_rpo`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `finalized_rto`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `maximum_tolerable_period_of_disruption`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `owner_group`→[`sys_user_group`](../tables/sys_user_group.md), `recovery_point_objective`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `recovery_tier`→[`sn_bcm_recovery_tier`](../tables/sn_bcm_recovery_tier.md), `recovery_time_objective`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `template`→[`sn_bia_template`](../tables/sn_bia_template.md) | One business impact analysis (BIA): an assessment of how badly a disruption of one business process, business application, location or other element would hurt the organisation, and how fast it must be recovered (RTO, RPO, MTPD, recovery tier). |
| `sn_bia_approval` | Approval levels | `sn_grc_appr_approval` | 1 | `impact_analysis`→[`sn_bia_analysis`](../tables/sn_bia_analysis.md) | Extends sn_grc_appr_approval: one approval level row for a BIA (impact_analysis -> sn_bia_analysis). |
| `sn_bia_category_result` | Impact category result |  | 16 | `impact_analysis`→[`sn_bia_analysis`](../tables/sn_bia_analysis.md), `impact_category`→`sn_bcm_impact_category`, `tolerable_downtime`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | One impact category of one BIA (impact_analysis, impact_category): category_score, tolerable_downtime (timeframe at which the impact becomes intolerable), result_type (rating or question based), order and state (pending/complete). Parent of sn_bia_result and sn_bia_impact_analysis_response rows. |
| [`sn_bia_dependency`](../tables/sn_bia_dependency.md) | Dependency |  | 26 | `additional_details`→`sn_bcm_element_variable`, `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md), `dependency_group`→`sn_bia_dependency_group`, `element_definition`→`sn_bcm_element_definition`, `impact_analysis`→[`sn_bia_analysis`](../tables/sn_bia_analysis.md), `recovery_point_objective`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `recovery_tier`→[`sn_bcm_recovery_tier`](../tables/sn_bcm_recovery_tier.md), `recovery_time_objective`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `related_item_bia`→[`sn_bia_analysis`](../tables/sn_bia_analysis.md), `required_data_backup`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `required_recovery_timeframe`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | One dependency of a business impact analysis: an item (usually a CI, location or other element) that the analysed process or application needs, with the recovery time and data backup it requires from that item and, when the item has its own BIA, that BIA's RTO, RPO and tier. |
| `sn_bia_dependency_group` | Impact dependency group |  | 12 | `element_definition`→`sn_bcm_element_definition`, `impact_analysis`→[`sn_bia_analysis`](../tables/sn_bia_analysis.md) | One dependency assessment section of a BIA, one per element definition listed in the template's dependency_assessments. State not_started / pending / complete; requires_data_backup copied from the element definition. Parent of sn_bia_dependency rows. |
| `sn_bia_dependency_report_source` | Dependency report source |  | 9 | `dependency`→[`sn_bia_dependency`](../tables/sn_bia_dependency.md), `impact_analysis`→[`sn_bia_analysis`](../tables/sn_bia_analysis.md) | Helper rows linking a BIA and a dependency for ad-hoc dependency reports. |
| `sn_bia_dependency_snapshot` | Impact analysis dependency delta snapshot | `sn_bcm_dependency_snapshot` | 1 | `impact_analysis`→[`sn_bia_analysis`](../tables/sn_bia_analysis.md) | BIA flavour of sn_bcm_dependency_snapshot: a dependency refresh run for one BIA (impact_analysis). |
| `sn_bia_dependency_update` | Impact analysis dependency update | `sn_bcm_dependency_update` | 0 |  | BIA flavour of sn_bcm_dependency_update: one added, updated or deleted dependency found by a refresh. |
| `sn_bia_dependency_update_config` | Impact analysis dependency update configuration | `sn_bcm_dependency_update_config` | 0 |  | BIA flavour of sn_bcm_dependency_update_config; one row shipped. |
| `sn_bia_impact_analysis_response` | Impact analysis response |  | 12 | `category_result`→`sn_bia_category_result`, `impact_analysis`→[`sn_bia_analysis`](../tables/sn_bia_analysis.md), `question`→`sn_bcm_impact_analysis_question`, `response`→`sn_bcm_impact_rating` | Answer to one impact analysis question (sn_bcm_impact_analysis_question) for a category result; response references the chosen sn_bcm_impact_rating. |
| `sn_bia_m2m_asmt_template_field` | Assessment template BIA fields |  | 7 | `assessment_template`→`sn_smart_asmt_template` | Maps fields of a Smart Assessment template to BIA fields, so answers fill RTO, RPO, MTPD or CIA (inferred from columns). |
| [`sn_bia_result`](../tables/sn_bia_result.md) | Result |  | 12 | `category_result`→`sn_bia_category_result`, `disruption_duration`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md), `impact_analysis`→[`sn_bia_analysis`](../tables/sn_bia_analysis.md), `impact_rating`→`sn_bcm_impact_rating` | One cell of a BIA's impact grid: for one impact category of one analysis and one disruption duration, the impact rating chosen (for example 'after 24 hours the revenue impact is High'). |
| `sn_bia_score_timeframe_mapping` | Score timeframe mapping | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `template`→[`sn_bia_template`](../tables/sn_bia_template.md), `timeframe`→[`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Application file per template: a score band (lower/upper threshold) mapped to a timeframe; used to turn the highest RPO category score into the calculated RPO. |
| [`sn_bia_template`](../tables/sn_bia_template.md) | BIA template | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `dependency_assessments`→`sn_bcm_element_definition`, `impact_assessment_template`→`sn_smart_asmt_template`, `impact_categories`→`sn_bcm_impact_category`, `primary_element_assessed`→`sn_bcm_element_definition` | Configuration record that defines a kind of business impact analysis: which element type is analysed, which impact categories are rated, which dependency assessments are asked, whether CIA is included and how long a BIA stays valid. |

## GRC: Common Workspace Elements

31 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_issue_page_configuration` | Issue page configuration | [`sys_metadata`](../tables/sys_metadata.md) | 13 |  |  |
| `sn_grc_notification_workspace_config` | Notification redirection metadata | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `workspace`→`sys_ux_page_registry` |  |
| `sn_grc_workspace_applicable_table` | Applicable table | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `tab_config`→`sn_grc_workspace_tab_config` |  |
| `sn_grc_workspace_assessment_section` | Assessment section |  | 12 | `section`→`sn_grc_workspace_assessment_template_configuration_section` |  |
| `sn_grc_workspace_assessment_template_configuration` | Assessment template configuration | [`sys_metadata`](../tables/sys_metadata.md) | 13 | `assessment_template`→`sn_smart_asmt_template`, `functional_domain`→`sn_grc_functional_domain`, `information_object_categories`→`sn_grc_workspace_data_element_category`, `state_model`→`sn_grc_workspace_state_model` |  |
| `sn_grc_workspace_assessment_template_configuration_section` | Assessment template configuration section | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `configuration`→`sn_grc_workspace_assessment_template_configuration`, `parent`→`sn_grc_workspace_assessment_template_configuration_section`, `source`→`sn_grc_workspace_unified_assessment_section` |  |
| `sn_grc_workspace_cloud_file_configuration` | Cloud file configuration | [`sys_metadata`](../tables/sys_metadata.md) | 12 | `provider`→`mp_provider_detail` |  |
| `sn_grc_workspace_cloud_folder_path` | Cloud folder path |  | 10 |  |  |
| `sn_grc_workspace_data_element_category` | Information object category |  | 14 | `functional_domain`→`sn_grc_functional_domain`, `parent`→`sn_grc_workspace_data_element_category` |  |
| `sn_grc_workspace_file_access_permission` | File access permission | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `cloud_file_config`→`sn_grc_workspace_cloud_file_configuration` |  |
| `sn_grc_workspace_filter_template` | State Template | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `filter_type`→`sn_grc_workspace_filter_type` |  |
| `sn_grc_workspace_filter_type` | Filter Types | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_grc_workspace_m2m_data_element_category_information_object` | Information object category to Information object |  | 7 | `information_object`→[`cmdb_ci_information_object`](../tables/cmdb_ci_information_object.md), `information_object_category`→`sn_grc_workspace_data_element_category` |  |
| `sn_grc_workspace_m2m_tab_config_filter_type` | Tab configuration to filter type | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `filter_type`→`sn_grc_workspace_filter_type`, `tab_configuration`→`sn_grc_workspace_tab_config` |  |
| `sn_grc_workspace_mp_dms_doc_link` | Multi Provider DMS Document link |  | 15 | `ds_document`→`ds_document`, `mp_document`→`mp_document` |  |
| `sn_grc_workspace_record_view_config` | Record view configuration | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_grc_workspace_record_view_group` | Group configuration | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `table_configuration`→`sn_grc_workspace_record_view_table` |  |
| `sn_grc_workspace_record_view_group_entry` | Group entry | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `group_configuration`→`sn_grc_workspace_record_view_group`, `page_route`→`sys_ux_app_route`, `ux_screen`→`sys_ux_screen` |  |
| `sn_grc_workspace_record_view_table` | Table configuration | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `record_view_configuration`→`sn_grc_workspace_record_view_config`, `view`→`sys_ui_view` |  |
| `sn_grc_workspace_risk_page_configuration` | Workspace Page Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `left_side_fields`→`sys_aw_form_header_secondary_values`, `record_type_icon`→`st_sys_design_system_icon` |  |
| `sn_grc_workspace_state_model` | GRC state model | `sttrm_model` | 2 |  |  |
| `sn_grc_workspace_state_transition_condition` | GRC model state transition condition | `sttrm_transition_condition` | 1 |  |  |
| `sn_grc_workspace_tab_config` | Tab Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `task_config`→`sn_grc_workspace_task_config` |  |
| `sn_grc_workspace_table_filter` | Map State | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `applicable_table`→`sn_grc_workspace_applicable_table`, `filter_type`→`sn_grc_workspace_filter_type` |  |
| `sn_grc_workspace_task_actions` | Task action |  | 16 | `smart_assessment_instance`→`sn_smart_asmt_instance`, `task`→[`task`](../tables/task.md) |  |
| `sn_grc_workspace_task_config` | Tasks Page Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `sn_grc_workspace_unified_assessment_section` | Unified assessment section | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `dependencies`→`sn_grc_workspace_unified_assessment_section`, `parent`→`sn_grc_workspace_unified_assessment_section` |  |
| `sn_grc_workspace_user_file_action` | User file action |  | 13 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_workspace_workflow_state` | GRC workflow state | `sttrm_state` | 4 | `parent_model_state`→`sn_grc_workspace_workflow_state` |  |
| `sn_grc_workspace_wq_cache_data` | Work queue cache data |  | 13 | `filter_type`→`sn_grc_workspace_filter_type`, `tab_constant`→`sn_grc_workspace_tab_config`, `wq_refresh_status`→`sn_grc_workspace_wq_refresh_status` |  |
| `sn_grc_workspace_wq_refresh_status` | Work queue refresh status |  | 11 | `task_config`→`sn_grc_workspace_task_config`, `user`→[`sys_user`](../tables/sys_user.md) |  |

## GRC: Risk Shared Common Components

21 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_grc_choice` | Sn Grc Choice |  | 7 |  | GRC: Risk Shared Common Components: generic choice store for GRC apps (inferred). |
| `sn_irm_shared_cmn_aggregated_usage_count` | Aggregated Usage Count |  | 10 | `licensable_application_family`→`sn_irm_shared_cmn_licensable_application_family` |  |
| `sn_irm_shared_cmn_app_family_map_related_app_family` | Application Family To Related Application Family |  | 10 | `application_family`→`sn_irm_shared_cmn_licensable_application_family`, `related_application_family`→`sn_irm_shared_cmn_licensable_application_family` |  |
| `sn_irm_shared_cmn_document_access` | Document access |  | 13 | `role`→`sn_grc_choice`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_irm_shared_cmn_document_version` | GRC document version |  | 21 | `approvers`→[`sys_user`](../tables/sys_user.md), `attachment`→[`sys_attachment`](../tables/sys_attachment.md), `contributors`→[`sys_user`](../tables/sys_user.md), `document`→`mp_document`, `kb_article`→[`kb_knowledge`](../tables/kb_knowledge.md), `owner`→[`sys_user`](../tables/sys_user.md), `reviewers`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_irm_shared_cmn_emp_user_usage` | GRC Employee User Usage |  | 12 | `licensable_application_family`→`sn_irm_shared_cmn_licensable_application_family` |  |
| `sn_irm_shared_cmn_exclusion_roles_per_app_family` | Exclusion roles per application family |  | 8 | `licensable_application_family`→`sn_irm_shared_cmn_licensable_application_family`, `role`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `sn_irm_shared_cmn_inherited_roles_of_exclusion_roles` | Inherited roles of exclusion roles |  | 7 | `exclusion_role_per_app_family`→`sn_irm_shared_cmn_exclusion_roles_per_app_family`, `role`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `sn_irm_shared_cmn_licensable_application_family` | Licensable application family |  | 10 |  |  |
| `sn_irm_shared_cmn_license_usage_snapshot` | License usage snapshot |  | 11 | `applicable_roles`→[`sys_user_role`](../tables/sys_user_role.md), `licensable_application_family`→`sn_irm_shared_cmn_licensable_application_family`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_irm_shared_cmn_licensing_application` | Licensing Application |  | 7 | `application_name`→`sys_scope` |  |
| `sn_irm_shared_cmn_licensing_role_type` | Role Type |  | 11 | `licensable_application_family`→`sn_irm_shared_cmn_licensable_application_family`, `role`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `sn_irm_shared_cmn_m2m_application_family_application` | Application to Application Family |  | 7 | `application_for_licensing`→`sn_irm_shared_cmn_licensing_application`, `licensable_application_family`→`sn_irm_shared_cmn_licensable_application_family` |  |
| `sn_irm_shared_cmn_progress_tracker` | Progress tracker |  | 27 | `parent`→`sn_irm_shared_cmn_progress_tracker` |  |
| `sn_irm_shared_cmn_projected_usage_count` | Projected Usage Count |  | 9 | `licensable_application_family`→`sn_irm_shared_cmn_licensable_application_family` |  |
| `sn_irm_shared_cmn_roletype_to_projected_role` | Projected role type |  | 9 | `role`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `sn_irm_shared_cmn_st_import_log` | Import log |  | 4 | `transform_history`→`sys_import_set_run` |  |
| `sn_irm_shared_cmn_st_transform_history` | Import transform history |  | 7 |  |  |
| `sn_irm_shared_cmn_unique_user_usage` | Unique User Usage |  | 13 | `applicable_roles`→[`sys_user_role`](../tables/sys_user_role.md), `licensable_application_family`→`sn_irm_shared_cmn_licensable_application_family`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_irm_shared_cmn_word_template` | Word template |  | 15 | `category`→`sn_irm_shared_cmn_word_template_category` |  |
| `sn_irm_shared_cmn_word_template_category` | Word template category |  | 9 |  |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
