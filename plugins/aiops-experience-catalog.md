---
plugin: aiops-experience
title: "AIOps Experience"
plugin_id: "sn_sow_aiops"
kind: store_app
labels: ["AIOps Dashboards", "Event Management Core", "ITOM AIOPS Config Center", "Service Operations Workspace Alert Automation", "Service Operations Workspace Alert Automation API", "Service Operations Workspace Alert Mngmt", "Service Operations Workspace Express List App", "Service Operations Workspace Integrations launchpad", "Service Operations Workspace Service Reliability Management (SRM) Common"]
export: instance-hr
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# AIOps Experience: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [aiops-experience.md](aiops-experience.md).

## AIOps Dashboards

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_aiops_dashboard_impacted_cmdb_ci` | Impact On Configuration items |  | 6 | `location`→[`cmn_location`](../tables/cmn_location.md), `owned_by`→[`sys_user`](../tables/sys_user.md), `support_group`→[`sys_user_group`](../tables/sys_user_group.md) | Summary of affected CIs for a dashboard. |
| `sn_aiops_dashboard_last_outage` | Last service outage |  | 6 |  | Last outage per service for a dashboard. |

## Event Management Core

7 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `em_alert_lists_auto_refresh` | Alert lists Auto Refresh |  | 11 | `my_uib_list`→`sys_ux_my_list`, `my_workspace_list`→`sys_aw_my_list`, `uib_list`→`sys_ux_list`, `workspace_list`→`sys_aw_list` |  |
| `sn_em_ai_agg_alert_queue` | Changed Alerts Queue |  | 13 | `alert`→`em_alert`, `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `parent`→`em_alert` |  |
| `sn_em_ai_alert_cis` | Alert Configuration Items |  | 10 | `alert`→`em_alert`, `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) | CIs an alert affects. |
| `sn_em_ai_alert_resolution` | Alerts resolution |  | 28 | `alert`→`em_alert`, `current_assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `first_assignment_group`→[`sys_user_group`](../tables/sys_user_group.md) | How an alert was resolved. |
| `sn_em_ai_alert_services` | Alert Services |  | 11 | `alert`→`em_alert`, `business_service`→[`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md), `reference_cmdb_cis`→[`cmdb_ci`](../tables/cmdb_ci.md) | Services an alert affects. |
| `sn_em_ai_alert_tags` | Alert Tags Map |  | 9 | `alert`→`em_alert` | Tags of an alert. |
| `sn_em_ai_changed_service` | EM Changed Service |  | 10 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `service`→[`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md) |  |

## ITOM AIOPS Config Center

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `itom_config_center_category` | Itom Config Center Category |  | 8 |  |  |
| `itom_config_center_link` | Itom Config Center Link |  | 14 | `category`→`itom_config_center_category`, `section`→`itom_config_center_section` |  |
| `itom_config_center_plugin` | Itom Config Center Plugin |  | 11 | `section`→`itom_config_center_section` |  |
| `itom_config_center_section` | Itom Config Center Section |  | 9 |  |  |

## Service Operations Workspace Alert Automation

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sow_alert_rules_escalate_notify_rule` | SOW Alert escalate and notify automation |  | 11 | `alert_management_rule`→`em_alert_management_rule`, `assignment_team`→[`sys_user_group`](../tables/sys_user_group.md), `sys_overrides`→`em_alert_management_rule` |  |
| `sn_sow_alert_rules_escalate_notify_rule_action_config` | SOW Alert escalate and notify automation action configuration |  | 10 | `em_alert_management_action`→`em_alert_management_action`, `sow_alert_escalate_notify_rule`→`sn_sow_alert_rules_escalate_notify_rule` |  |
| `sn_sow_alert_rules_group_rule` | SOW Alert group automation |  | 10 | `assignment_team`→[`sys_user_group`](../tables/sys_user_group.md), `sys_overrides`→`sn_em_tbac_alert_clustering_definitions`, `tag_based_rule`→`sn_em_tbac_alert_clustering_definitions` |  |

## Service Operations Workspace Alert Automation API

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sow_alert_auto_track` | SOW Alert rules track table |  | 13 | `enrich_sysid`→`em_match_rule`, `group_sysid`→`sn_sow_alert_rules_group_rule`, `original_group_sysid`→`sn_em_tbac_alert_clustering_definitions`, `original_respond_sysid`→`em_alert_management_rule`, `respond_sysid`→`sn_sow_alert_rules_escalate_notify_rule` |  |

## Service Operations Workspace Alert Mngmt

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sow_em_image_source_association` | Image Source Association |  | 8 | `image`→`db_image` |  |
| `sn_sow_em_service_dashboard_conf` | SOW EM Service Dashboard Configuration |  | 18 | `sys_overrides`→`sn_sow_em_service_dashboard_conf` |  |

## Service Operations Workspace Express List App

10 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_alert_map_metadata` | Alert Map Metadata |  | 14 | `avatar`→`db_image`, `icon`→`st_sys_design_system_icon` |  |
| `sn_sow_exp_app_group_has_view` | Group Has Express List View |  | 8 | `express_list_view`→`sn_sow_exp_app_view`, `group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_sow_exp_app_link_view_api_cache` | Link view API cache |  | 9 | `end_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `start_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_sow_exp_app_link_view_api_related_cis_cache` | Link view API Related CIs cache |  | 8 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_sow_exp_app_table_field` | Express List Table Field | [`sys_metadata`](../tables/sys_metadata.md) | 13 | `express_list_view`→`sn_sow_exp_app_view` |  |
| `sn_sow_exp_app_user_has_view` | User Has Express List View |  | 8 | `express_list_view`→`sn_sow_exp_app_view`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_sow_exp_app_view` | Express List View | [`sys_metadata`](../tables/sys_metadata.md) | 13 |  |  |
| `sn_sow_exp_app_view_alert_tag_filter` | Express List View Alert Tag Filter | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `express_list_view`→`sn_sow_exp_app_view` |  |
| `sn_sow_exp_app_view_field_attribute` | Express List View Field Attribute | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `express_list_view`→`sn_sow_exp_app_view` |  |
| `sn_sow_exp_app_view_user_mapping` | Express List View User Mapping |  | 8 | `express_list_view`→`sn_sow_exp_app_view`, `user`→[`sys_user`](../tables/sys_user.md) |  |

## Service Operations Workspace Integrations launchpad

5 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_em_ai_hob_definition_details` | Health on boarding definitions |  | 20 | `group`→`sn_itom_integ_app_definition_group`, `image`→`db_image` |  |
| `sn_itom_integ_app_data_input_config` | HLA Data Input Configuration |  | 10 |  |  |
| `sn_itom_integ_app_definition_group` | Health on boarding definition groups |  | 7 | `image`→`db_image` |  |
| `sn_itom_integ_app_instance_details` | Health on boarding instances |  | 19 | `default_configuration_item`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `hob_definition`→`sn_em_ai_hob_definition_details` |  |
| `sn_itom_integ_app_recommendation_tags_suggestion` | Recommendation tags suggestion |  | 9 | `connector_instance`→`sn_itom_integ_app_instance_details` |  |

## Service Operations Workspace Service Reliability Management (SRM) Common

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sow_srm_common_notification_queue` | SRM Notification Queue |  | 11 |  |  |
| `sn_sow_srm_common_service_metrics` | Service metrics |  | 14 | `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `sn_sow_srm_common_team_notification_pref` | SRM Team Notification Preference |  | 9 | `team`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_sow_srm_common_team_request` | Team Request |  | 10 | `requested_item`→[`sc_req_item`](../tables/sc_req_item.md), `team`→[`sys_user_group`](../tables/sys_user_group.md) |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
