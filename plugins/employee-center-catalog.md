---
plugin: employee-center
title: "Employee Center Pro and Content Publishing"
plugin_id: "com.sn_ex_employee_center_pro"
kind: plugin
labels: ["Employee Center Pro", "Employee Center", "Employee Center Core", "Content Publishing", "Content Experiences", "Content Engagement for Employee Center Pro"]
export: instance-hr
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Employee Center Pro and Content Publishing: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [employee-center.md](employee-center.md).

## Content Engagement for Employee Center Pro

6 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_ce_app_reaction_config_m2m` | App Reaction Config | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `reaction_config`→`sn_ce_reaction_config` |  |
| `sn_ce_comment` | Comment |  | 13 | `parent_comment`→`sn_ce_comment`, `user`→[`sys_user`](../tables/sys_user.md) | Comments on a content item. |
| `sn_ce_flag` | Flag |  | 13 | `assessment_instance`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_ce_reaction` | Reaction |  | 11 | `reaction_config`→`sn_ce_reaction_config`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_ce_reaction_config` | Reaction Config | [`sys_metadata`](../tables/sys_metadata.md) | 8 |  |  |
| `sn_ce_view` | View |  | 10 | `user`→[`sys_user`](../tables/sys_user.md) | Views of a content item. |

## Content Experiences

9 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_ca_bundle_status` | Bundle Status |  | 11 | `bundle`→`sn_ca_campaign_bundle`, `campaign_user`→`sn_ca_campaign_user` |  |
| `sn_ca_campaign` | Campaign |  | 20 | `approvers`→[`sys_user`](../tables/sys_user.md), `audience`→`sn_cd_audience` | A campaign that delivers content to employees. |
| `sn_ca_campaign_bundle` | Campaign Bundle |  | 37 | `campaign`→`sn_ca_campaign`, `trigger_item`→`sn_ca_campaign_item` |  |
| `sn_ca_campaign_change_history` | Campaign Change History |  | 12 | `audience`→`sn_cd_audience`, `campaign`→`sn_ca_campaign`, `content_change_history`→`sn_cd_content_change_history` |  |
| `sn_ca_campaign_item` | Campaign Content |  | 21 | `audience`→`sn_cd_audience`, `campaign_bundle`→`sn_ca_campaign_bundle`, `content`→`sn_cd_content_base`, `mobile_app`→`sys_sg_native_client`, `screen`→`sys_sg_applet_launcher`, `sp_instance`→`sp_instance`, `sp_page`→`sp_page`, `taxonomy`→`taxonomy`, `todo_campaign_content`→`sn_ca_campaign_item`, `topic`→`topic` |  |
| `sn_ca_campaign_item_user` | Targeted Content |  | 14 | `campaign_item`→`sn_ca_campaign_item`, `campaign_user`→`sn_ca_campaign_user` |  |
| `sn_ca_campaign_user` | Campaign Target |  | 16 | `bundle_list`→`sn_ca_campaign_bundle`, `campaign`→`sn_ca_campaign`, `completed_bundles`→`sn_ca_campaign_bundle`, `end_bundle`→`sn_ca_campaign_bundle`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_ca_creation_status` | Creation Status |  | 8 | `campaign_user`→`sn_ca_campaign_user`, `sp_instance`→`sp_instance` |  |
| `sn_ca_success_criteria` | Campaign Success Goal |  | 33 | `campaign`→`sn_ca_campaign` |  |

## Content Publishing

39 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_cd_audience` | Audience | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  | A group of people content is meant for. |
| `sn_cd_audience_data` | Audience Data |  | 10 | `audience`→`sn_cd_audience`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_cd_audience_delegated_group` | Delegated group |  | 8 | `audience`→`sn_cd_audience`, `group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_cd_audience_delegated_user` | Delegated user |  | 8 | `audience`→`sn_cd_audience`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_cd_audience_template_m2m` | Audience Template |  | 8 | `audience`→`sn_cd_audience`, `content_template`→`sn_cd_content_template` |  |
| `sn_cd_block` | Block Content |  | 12 |  |  |
| `sn_cd_category_content_m2m` | Categorized Content |  | 9 | `category`→`sn_cd_content_category`, `content`→`sn_cd_content_base` |  |
| `sn_cd_category_template_m2m` | Category Template |  | 8 | `category`→`sn_cd_content_category`, `content_template`→`sn_cd_content_template` |  |
| `sn_cd_company_event` | Company event |  | 22 | `advanced_portal_navigation`→`sn_ex_sp_portal_extensible_navigation`, `article`→`sn_cd_content_news` |  |
| `sn_cd_company_event_attendee` | Event attendee |  | 10 | `attendee`→[`sys_user`](../tables/sys_user.md), `company_event`→`sn_cd_company_event` |  |
| `sn_cd_config_org_chart` | Org Chart Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 11 |  |  |
| `sn_cd_content_authoring_group` | Content authoring group |  | 12 | `block_content`→`sn_cd_block`, `content`→`sn_cd_content_base`, `group`→[`sys_user_group`](../tables/sys_user_group.md), `link_content`→`sn_cd_url_asset`, `page`→`sp_page`, `topic`→`topic` |  |
| `sn_cd_content_authoring_user` | Content authoring user |  | 12 | `block_content`→`sn_cd_block`, `content`→`sn_cd_content_base`, `link_content`→`sn_cd_url_asset`, `page`→`sp_page`, `topic`→`topic`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_cd_content_base` | Content |  | 23 | `block`→`sn_cd_block`, `categories`→`sn_cd_content_category`, `content_type`→`sn_cd_content_type`, `version`→`sn_cd_content_change_history` | Parent of all portal content. |
| `sn_cd_content_category` | Content Category |  | 10 |  |  |
| `sn_cd_content_change_history` | Content Change History |  | 15 | `base_version`→`sn_cd_content_base`, `content`→`sn_cd_content_base`, `content_authoring_groups`→[`sys_user_group`](../tables/sys_user_group.md), `content_authoring_users`→[`sys_user`](../tables/sys_user.md), `modified_by`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_cd_content_destination` | Content Destination |  | 17 | `mobile_app`→`sys_sg_native_client`, `record_section`→`sys_sg_item_section`, `screen`→`sys_sg_applet_launcher`, `sp_instance`→`sp_instance`, `sp_page`→`sp_page`, `taxonomy`→`taxonomy`, `topic`→`topic` |  |
| `sn_cd_content_destination_template_m2m` | Content Destination Template |  | 8 | `content_destination`→`sn_cd_content_destination`, `content_template`→`sn_cd_content_template` |  |
| `sn_cd_content_mobile` | Mobile Content | `sn_cd_content_base` | 7 | `url_link`→`sn_cd_url_asset`, `video_link`→`sn_cd_url_asset` |  |
| `sn_cd_content_news` | Article Content | `sn_cd_content_base` | 12 | `company_event`→`sn_cd_company_event`, `content_template`→`sn_cd_content_template` |  |
| `sn_cd_content_notification` | Notification Content | `sn_cd_content_base` | 6 | `teams_url`→`sn_cd_url_asset` |  |
| `sn_cd_content_portal` | Portal Content | `sn_cd_content_base` | 32 | `schedule`→[`cmn_schedule`](../tables/cmn_schedule.md), `url_asset`→`sn_cd_url_asset`, `video_link`→`sn_cd_url_asset` |  |
| `sn_cd_content_processor` | Content Processor | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `processor`→`sys_hub_flow`, `provider_mapping`→`sn_cd_content_provider_mapping` |  |
| `sn_cd_content_provider` | Content Provider | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_cd_content_provider_mapping` | Content Provider Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `content_type`→`sn_cd_content_type`, `provider`→`sn_cd_content_provider` |  |
| `sn_cd_content_rendering_parameter` | Content Rendering Parameter | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `provider_mapping`→`sn_cd_content_provider_mapping` |  |
| `sn_cd_content_template` | Content Template |  | 16 | `content_type`→`sn_cd_content_type`, `reusable_content`→`sn_cd_content_base` |  |
| `sn_cd_content_todo` | To-do Content | `sn_cd_content_base` | 4 | `esig_template`→`sn_esign_configuration`, `url_asset`→`sn_cd_url_asset` |  |
| `sn_cd_content_type` | Content Type | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `associated_widgets`→`sp_widget` |  |
| `sn_cd_content_type_widget_m2m` | Content Type Widget |  | 8 | `content_type`→`sn_cd_content_type`, `widget`→`sp_widget` |  |
| `sn_cd_content_visibility` | Schedule Content |  | 34 | `approvers`→[`sys_user`](../tables/sys_user.md), `audience`→`sn_cd_audience`, `content`→`sn_cd_content_base`, `content_template`→`sn_cd_content_template`, `mobile_app`→`sys_sg_native_client`, `record_section`→`sys_sg_item_section`, `screen`→`sys_sg_applet_launcher`, `sp_instance`→`sp_instance`, `sp_page`→`sp_page`, `taxonomy`→`taxonomy`, `todo_scheduled_content`→`sn_cd_content_visibility`, `topic`→`topic`, `users`→[`sys_user`](../tables/sys_user.md) | When and to whom content is shown. |
| `sn_cd_precomputed_audience` | Precomputed Audience |  | 8 | `content`→`sn_cd_content_base`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_cd_schedule_change_history` | Schedule Change History |  | 19 | `audience`→`sn_cd_audience`, `content_change_history`→`sn_cd_content_change_history`, `schedule`→`sn_cd_content_visibility`, `sp_instance`→`sp_instance`, `sp_page`→`sp_page`, `taxonomy`→`taxonomy`, `topic`→`topic` |  |
| `sn_cd_task` | Content Task | [`task`](../tables/task.md) | 4 | `campaign_item_user`→`sn_ca_campaign_item_user`, `content_todo`→`sn_cd_content_todo`, `created_from_campaign_content`→`sn_ca_campaign_item`, `created_from_scheduled_content`→`sn_cd_content_visibility` | Work on a piece of content. |
| `sn_cd_url_asset` | Link Content |  | 11 | `todo_content`→`sn_cd_content_todo` |  |
| `sn_cd_user_display_configuration` | User Display Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `audience`→`sn_cd_audience` |  |
| `sn_cd_wb_block` | Web Builder Block | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `render_group`→`sn_cd_wb_render_group` |  |
| `sn_cd_wb_block_mapping` | Web Builder Block Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `blocks_list`→`sn_cd_wb_block`, `content_type`→`sn_cd_content_type` |  |
| `sn_cd_wb_render_group` | Web Builder Render Group | [`sys_metadata`](../tables/sys_metadata.md) | 2 |  |  |

## Employee Center

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_ex_sp_pro_manager_reportees_count` | Manager Reportees |  | 9 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_ex_sp_pro_oc_eligible_user` | Eligible User | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `sys_overrides`→`sn_ex_sp_pro_oc_eligible_user` |  |
| `sn_ex_sp_pro_org_chart_card_config` | Org Chart Card Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `action_group`→`sn_ex_sp_action_group`, `sys_overrides`→`sn_ex_sp_pro_org_chart_card_config` |  |
| `sn_ex_sp_pro_org_chart_field_config` | Org Chart Field Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `org_chart_card_config`→`sn_ex_sp_pro_org_chart_card_config` |  |

## Employee Center Core

11 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_hr_sp_esc_portal_config` | ESC Portal Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `page`→`sp_page`, `portal`→`sp_portal` |  |
| `sn_hr_sp_pre_chat_survey_config` | Pre-Chat Survey Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `portal`→`sp_portal`, `pre_chat_survey`→`sys_cs_survey`, `user_criteria`→`user_criteria` |  |
| `sn_hr_sp_st_relevant_for_you` | Relevant For You (App Use) |  | 12 |  |  |
| `sn_hr_sp_todo_filter` | To-do filter | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `available_for`→`user_criteria`, `not_available_for`→`user_criteria` |  |
| `sn_hr_sp_todo_filter_category` | To-do filter category | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |
| `sn_hr_sp_todo_filter_condition` | To-dos config filter condition | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `todo_config`→`sn_hr_sp_todos_config` |  |
| `sn_hr_sp_todo_filter_m2m_category` | To-do filter category mapping | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `category`→`sn_hr_sp_todo_filter_category`, `filter`→`sn_hr_sp_todo_filter` |  |
| `sn_hr_sp_todo_filter_m2m_condition` | To-do filter condition mapping | [`sys_metadata`](../tables/sys_metadata.md) | 2 | `todo_filter`→`sn_hr_sp_todo_filter`, `todos_filter_condition`→`sn_hr_sp_todo_filter_condition` |  |
| `sn_hr_sp_todo_filter_m2m_filter` | To-do filters mapping | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `todo_child_filter`→`sn_hr_sp_todo_filter`, `todo_parent_filter`→`sn_hr_sp_todo_filter` |  |
| `sn_hr_sp_todos_config` | To-dos Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 20 |  |  |
| `sn_hr_sp_todos_widget_mapping` | To-dos Widget Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `to_dos_configuration`→`sn_hr_sp_todos_config`, `widget`→`sp_widget` |  |

## Employee Center Pro

9 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_ex_sp_pro_application_category` | Application category |  | 8 |  |  |
| `sn_ex_sp_pro_feedback_configuration` | Feedback Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 21 | `feedback_portal`→`sp_portal` |  |
| `sn_ex_sp_pro_feedback_definition` | Feedback Definition | [`asmt_metric_type`](../tables/asmt_metric_type.md) | 28 | `applicable_pages`→`sp_page`, `applicable_topics`→`topic`, `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `assignment_groups`→[`sys_user_group`](../tables/sys_user_group.md), `audience`→`user_criteria`, `email_notification`→`sysevent_email_action`, `excluded_pages`→`sp_page`, `portals`→`sp_portal`, `survey`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `survey_rating_metric`→[`asmt_metric`](../tables/asmt_metric.md) |  |
| `sn_ex_sp_pro_feedback_submission` | Feedback submission |  | 12 | `feedback_definition`→`sn_ex_sp_pro_feedback_definition`, `portal`→`sp_portal`, `portal_page`→`sp_page`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_ex_sp_pro_feedback_task` | Feedback Task | [`task`](../tables/task.md) | 4 | `assessment_response`→`asmt_assessment_instance_question`, `feedback_definition`→`sn_ex_sp_pro_feedback_definition`, `feedback_provided_by`→[`sys_user`](../tables/sys_user.md) | Follow-up on employee feedback. |
| `sn_ex_sp_pro_m2m_application_topic` | Application topic |  | 8 | `application`→`sn_ex_sp_pro_web_application`, `topic`→`topic` |  |
| `sn_ex_sp_pro_m2m_user_app_activity` | User App Activity |  | 8 | `application`→`sn_ex_sp_pro_web_application`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_ex_sp_pro_user_app_access` | User Application Access |  | 9 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_ex_sp_pro_web_application` | Web Application |  | 19 | `available_for`→`user_criteria`, `category`→`sn_ex_sp_pro_application_category`, `not_available_for`→`user_criteria` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
