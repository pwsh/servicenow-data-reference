---
plugin: event-management
title: "Event Management"
plugin_id: "com.glideapp.itom.snac"
kind: plugin
labels: ["Event Management", "Tag Based Alert Clustering Engine", "Alert Rules Management", "Event Management Connectors", "Service Analytics"]
export: instance-itsm
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Event Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [event-management.md](event-management.md).

## Alert Rules Management

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_em_arm_additional_info` | Alert Management Rules Additional Info | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `alert_management_rule`→`em_alert_management_rule`, `dependent_on_rule`→`em_alert_management_rule` |  |
| `sn_em_arm_subflow_config` | Alert Management Rules Subflow Config | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `alert_management_rule`→`em_alert_management_rule`, `em_alert_management_action`→`em_alert_management_action` |  |

## Event Management

116 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `em_agg_group` | Alert Aggregation Group |  | 21 | `cluster`→`ml_cluster_detail`, `icon`→`db_image`, `incident`→[`task`](../tables/task.md), `main_alert_id`→`em_alert`, `primary_alert_id`→`em_alert`, `source_rule`→`em_alert_correlation_rule` |  |
| `em_agg_group_alert` | Grouped Alert |  | 16 | `alert_id`→`em_alert`, `group_id`→`em_agg_group`, `source_rule`→`em_alert_correlation_rule` |  |
| `em_agg_group_prediction` | Em Agg Group Prediction |  | 9 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `group_id`→`em_agg_group` |  |
| `em_alert` | Alert |  | 56 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `group`→`em_agg_group`, `incident`→[`task`](../tables/task.md), `kb`→[`kb_knowledge`](../tables/kb_knowledge.md), `parent`→`em_alert`, `sn_extra_data`→`em_alert_extra_data`, `type`→`em_event_type` |  |
| `em_alert_anomaly` | Alert Anomaly |  | 48 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `group`→`em_agg_group`, `incident`→[`task`](../tables/task.md), `it_alert`→`em_alert`, `kb`→[`kb_knowledge`](../tables/kb_knowledge.md), `parent`→`em_alert`, `promotion_rule`→`em_alert_promotion_rule`, `resource_id`→`ci_resource`, `type`→`em_event_type` |  |
| `em_alert_correlation_rule` | Alert Correlation Rule | [`sys_metadata`](../tables/sys_metadata.md) | 19 | `relationship`→[`cmdb_rel_type`](../tables/cmdb_rel_type.md), `sys_overrides`→`em_alert_correlation_rule` |  |
| `em_alert_count` | Alert Count |  | 9 |  |  |
| `em_alert_extra_data` | Alert extra data |  | 19 | `alert`→`em_alert`, `application_service`→[`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md), `raw_json`→`em_extra_data_json` |  |
| `em_alert_history` | Alert History |  | 52 | `alert_sys_id`→`em_alert`, `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `group`→`em_agg_group`, `incident`→[`task`](../tables/task.md), `kb`→[`kb_knowledge`](../tables/kb_knowledge.md), `parent`→`em_alert`, `type`→`em_event_type` |  |
| `em_alert_insight_container` | Alert Insight |  | 6 | `alert_sys_id`→`em_alert` |  |
| `em_alert_insight_state` | Alert Insight State |  | 8 | `alert`→`em_alert` |  |
| `em_alert_man_m2m_rule_flow` | Remediation Subflow | `em_alert_management_action` | 2 | `sub_flow`→`sys_hub_flow` |  |
| `em_alert_man_m2m_rule_workflow` | Remediation Workflow | `em_alert_management_action` | 1 | `workflow`→`wf_workflow` |  |
| `em_alert_management_action` | Alert Management Action | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `management_rule`→`em_alert_management_rule` |  |
| `em_alert_management_execution` | Alert execution |  | 16 | `alert`→`em_alert`, `management_rule`→`em_alert_management_rule`, `related_task`→[`task`](../tables/task.md), `rule_action`→`em_alert_management_action` |  |
| `em_alert_management_rule` | Alert Management Rule | [`sys_metadata`](../tables/sys_metadata.md) | 19 | `incident_template`→`em_incident_template`, `kb`→[`kb_knowledge`](../tables/kb_knowledge.md), `migrated_from`→`em_alert_rule`, `overwrite_template`→`em_alert_template`, `sys_overrides`→`em_alert_management_rule` |  |
| `em_alert_management_rule_group` | Alert Management Rule Group |  | 8 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `rule`→`em_alert_management_rule` |  |
| `em_alert_priority_category_mapping` | Alert Priority Category Mapping |  | 8 | `choice`→[`sys_choice`](../tables/sys_choice.md), `priority_category`→`em_alert_priority_category_order` |  |
| `em_alert_priority_category_order` | Alert Priority Category Order |  | 9 |  |  |
| `em_alert_priority_ci_type` | Alert Priority CI Type |  | 7 |  |  |
| `em_alert_priority_group` | Alert Priority Grouping |  | 22 |  |  |
| `em_alert_promotion_blacklist` | Alert Promotion Rules Exclusion List |  | 8 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_alert_promotion_rule` | Alert promotion rule |  | 17 | `alert`→`em_alert_anomaly`, `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_alert_related_task` | Alert to Related Task |  | 15 | `alert`→`em_alert`, `alert_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `change_request`→[`change_request`](../tables/change_request.md), `current_calculation`→`em_alert_insight_state`, `incident`→[`incident`](../tables/incident.md), `problem`→[`problem`](../tables/problem.md), `task_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_alert_rule` | Alert Action Rule | [`sys_metadata`](../tables/sys_metadata.md) | 19 | `incident_template`→`em_incident_template`, `kb`→[`kb_knowledge`](../tables/kb_knowledge.md), `overwrite_template`→`em_alert_template`, `sys_overrides`→`em_alert_rule`, `workflow`→`wf_workflow` |  |
| `em_alert_simulations` | Simulated Alerts |  | 34 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `type`→`em_event_type` |  |
| `em_alert_tags` | Alert Tags |  | 9 | `sys_overrides`→`em_alert_tags` |  |
| `em_alert_template` | Alert Template | `sys_template` | 0 |  |  |
| `em_alert_trigger_queue` | Alert Trigger Queue |  | 8 | `alert`→`em_alert` |  |
| `em_batch_map` | Batch Map |  | 7 |  |  |
| `em_binding_device_map` | Binding Device Map |  | 8 |  |  |
| `em_binding_process_map` | Process to CI Type Mapping |  | 9 | `sys_overrides`→`em_binding_process_map` |  |
| `em_ci_class_exclusion` | CI Class Exclusion | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `em_ci_class_host_map` | CI Class Host Map | [`sys_metadata`](../tables/sys_metadata.md) | 2 |  |  |
| `em_ci_graph_reuse` | CI graph re-use |  | 7 | `alert_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_ci_remediation` | CI Remediation | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `sys_overrides`→`em_ci_remediation`, `workflow`→`wf_workflow` |  |
| `em_ci_severity_task` | Event Management SLA | [`task`](../tables/task.md) | 4 | `ci`→[`cmdb_ci`](../tables/cmdb_ci.md) | Event Management SLA, extends task. Tracks the max alert severity of a CI or application service so a normal SLA definition can start and stop on it. Filled by the system. |
| `em_cmdb_connected_ci_def` | CMDB Group CI Exclusion Definition |  | 8 |  |  |
| `em_cmdb_learned_connected_cis` | Learned Connected CIs |  | 7 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_compose_field` | Event Compose Field | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `match_rule`→`em_match_rule` |  |
| `em_conn_mid_capability_m2m` | Connector Definition to MID Server Capability |  | 7 | `capability`→`ecc_agent_capability`, `connector_definition`→`em_connector_definition` |  |
| `em_connected_bs_graph` | Connected Services Graph |  | 8 | `child`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `parent`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `em_connected_services` | Connected services |  | 9 | `connected_service_id`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `endpoint_id`→`cmdb_ci_endpoint_http`, `service_id`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `em_connected_services_trigger_queue` | Connected Services Trigger Queue |  | 11 |  |  |
| `em_connector_definition` | Connector Definition |  | 14 | `alert_field_identifier`→[`sys_dictionary`](../tables/sys_dictionary.md), `groovy_script`→`ecc_agent_script_file`, `javascript_to_run`→`ecc_agent_script_include` |  |
| `em_connector_instance` | Connector Instance |  | 34 | `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `connector_definition`→`em_connector_definition`, `credential`→`discovery_credentials`, `kpi_credential`→`discovery_credentials` |  |
| `em_connector_instance_to_mid` | MID Servers for Connector |  | 7 | `connector`→`em_connector_instance`, `mid_server`→`ecc_agent` |  |
| `em_connector_instance_value` | Connector Instance Value |  | 8 | `connector_instance`→`em_connector_instance` |  |
| `em_connector_parameters` | Connector Parameters |  | 8 | `connector_definition`→`em_connector_definition` |  |
| `em_connector_update_queue` | Connector Update Queue |  | 11 | `alert`→`em_alert`, `ecc_queue_id`→`ecc_queue` |  |
| `em_ds_subflow_white_list` | Domain Separation Subflows Allow List |  | 8 | `sub_flow`→`sys_hub_flow` |  |
| `em_ep_job_allocation` | Event Processing Job Allocation |  | 14 | `job`→`sys_trigger` |  |
| `em_ep_job_allocation_archive` | Event Processing Job Allocation Archive |  | 13 |  |  |
| `em_event` | Event |  | 31 | `alert`→`em_alert`, `event_rule`→`em_match_rule`, `processing_sn_node`→`sys_cluster_state` |  |
| `em_event0000` | Event |  | 31 | `alert`→`em_alert`, `event_rule`→`em_match_rule`, `processing_sn_node`→`sys_cluster_state`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `em_event0001` | Event |  | 31 | `alert`→`em_alert`, `event_rule`→`em_match_rule`, `processing_sn_node`→`sys_cluster_state`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `em_event0002` | Event |  | 31 | `alert`→`em_alert`, `event_rule`→`em_match_rule`, `processing_sn_node`→`sys_cluster_state`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `em_event0003` | Event |  | 31 | `alert`→`em_alert`, `event_rule`→`em_match_rule`, `processing_sn_node`→`sys_cluster_state`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `em_event0004` | Event |  | 31 | `alert`→`em_alert`, `event_rule`→`em_match_rule`, `processing_sn_node`→`sys_cluster_state`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `em_event0005` | Event |  | 31 | `alert`→`em_alert`, `event_rule`→`em_match_rule`, `processing_sn_node`→`sys_cluster_state`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `em_event0006` | Event |  | 31 | `alert`→`em_alert`, `event_rule`→`em_match_rule`, `processing_sn_node`→`sys_cluster_state`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `em_event_filter` | Event Filter | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `em_event_group` | Event Group |  | 8 |  |  |
| `em_event_group_assoc` | Event Group Association |  | 13 | `event`→`em_event`, `event_group`→`em_event_group` |  |
| `em_event_group_def` | Event Grouping Definition |  | 9 |  |  |
| `em_event_rule_black_list` | Event Rule Simple Field Exclusion List |  | 8 |  |  |
| `em_event_rule_calculation` | Event rule calculation |  | 7 |  |  |
| `em_event_rule_order` | Event Rule Order |  | 7 |  |  |
| `em_event_stats` | Event Processing Statistics |  | 12 |  |  |
| `em_event_type` | Event Type |  | 7 |  |  |
| `em_extra_data_json` | Em Extra Data Json |  | 11 |  |  |
| `em_group_impact_relations` | Group impact relations |  | 9 |  |  |
| `em_impact_changes` | Impact Changes |  | 11 | `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `em_impact_filter_service` | Impact Filter Service |  | 7 | `service`→[`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md) |  |
| `em_impact_graph` | Impact graph |  | 19 | `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `impact_rule`→`em_impact_rule`, `ns_path`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_impact_graph_history` | Impact Graph History |  | 9 | `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `em_impact_inclusion_class` | Impact Inclusion Class | [`sys_metadata`](../tables/sys_metadata.md) | 1 |  |  |
| `em_impact_infra_rel_def` | Infrastructure Relations |  | 10 | `impact_rule`→`em_impact_rule_definition`, `relation_type`→[`cmdb_rel_type`](../tables/cmdb_rel_type.md) |  |
| `em_impact_maint_ci` | Impact Maintenance cis |  | 9 | `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `ci_id`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_impact_maint_ci_deleted` | CI in maint status System Deleted SysIds |  | 7 |  |  |
| `em_impact_maint_cmdb_ci_alert` | CIs in maint on cmdb table with alerts |  | 6 | `ci_id`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_impact_manual_cluster` | Manual Cluster |  | 13 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `service`→[`cmdb_ci_service_discovered`](../tables/cmdb_ci_service_discovered.md) |  |
| `em_impact_rule` | Impact Rule |  | 16 | `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `impact_rule_definition`→`em_impact_rule_definition` |  |
| `em_impact_rule_backup` | Impact Rule Backup |  | 9 | `business_service`→[`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md), `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_impact_rule_definition` | Impact Rule Definition |  | 9 |  |  |
| `em_impact_status` | Impact Status |  | 20 | `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `element_id`→[`cmdb_ci`](../tables/cmdb_ci.md), `ns_path`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_impacted_ci` | Impacted configuration items |  | 8 | `alert_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `impacted_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_impacted_service` | Impacted Service |  | 10 | `service`→[`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md) |  |
| `em_incident_template` | Task Template | `sys_template` | 0 |  |  |
| `em_launch_application` | Launch Application | `em_alert_management_action` | 2 |  |  |
| `em_maintenance_rule` | Maintenance Rule |  | 15 |  |  |
| `em_map_alert_to_service` | Alert Services |  | 7 | `alert`→`em_alert`, `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `em_map_event_to_staging` | Event Staging Map |  | 7 | `event`→`em_event`, `threshold_staging`→`em_threshold_staging` |  |
| `em_mapping_pair` | Transform value pair | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `mapping_rule`→`em_mapping_rule` |  |
| `em_mapping_rule` | Event Field Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 21 | `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `event_rule`→`em_match_rule`, `sys_overrides`→`em_mapping_rule` |  |
| `em_match_field` | Event Match Field | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `match_rule`→`em_match_rule` |  |
| `em_match_rule` | Event Rule | [`sys_metadata`](../tables/sys_metadata.md) | 36 | `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `sys_overrides`→`em_match_rule`, `threshold_alert_template`→`em_alert_template` |  |
| `em_monitor_conf` | Monitoring Configuration |  | 21 | `script`→`em_monitor_scripts` |  |
| `em_monitor_jobs_state` | Monitoring Event Management Jobs |  | 18 | `job`→`sysauto` |  |
| `em_monitor_scripts` | Health Monitor Script |  | 9 |  |  |
| `em_monitor_state` | Monitoring State |  | 16 | `monitor_conf_sys_id`→`em_monitor_conf` |  |
| `em_registered_nodes` | Registered Nodes |  | 8 | `configuration_item_id`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_remediation_task` | Remediation task | [`task`](../tables/task.md) | 3 | `alert`→`em_alert`, `remediation_workflow`→`wf_workflow` | Remediation task, extends task. Records a remediation workflow to run for one alert. |
| `em_root_cause` | Probable Root Cause |  | 17 | `alert_source`→`em_alert`, `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `parent_alert`→`em_alert`, `root_cause_alert`→`em_alert`, `root_cause_task`→[`task`](../tables/task.md) |  |
| `em_rule_xml` | Event Rule XML |  | 7 |  |  |
| `em_self_health_error_handling` | Self Helth Error Handling |  | 13 | `alert`→`em_alert`, `event`→`em_event` |  |
| `em_service_bucket_map` | BS to bucket mapping |  | 7 | `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `em_service_candidate_process_mapping` | Service candidate process to process mapping |  | 12 | `first_ci_in_connection`→[`cmdb_ci`](../tables/cmdb_ci.md), `second_ci_in_connection`→[`cmdb_ci`](../tables/cmdb_ci.md), `service_candidate`→`sa_ml_application_service_candidate`, `source_process`→`cmdb_running_process`, `target_process`→`cmdb_running_process` |  |
| `em_sla_configuration` | SLA Configuration | [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | 5 |  | SLA Configuration, extends cmdb_ci_service. Says which CIs of a table, by filter, become available for Event Management SLAs. |
| `em_snmp_to_credentials` | Credentials for SNMP |  | 7 | `credentials`→`snmpv3_credentials`, `snmp`→`ecc_agent_ext_context_trap` |  |
| `em_suggested_relation_type` | CMDB Group CI Relation | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `cmdb_rel_type`→[`cmdb_rel_type`](../tables/cmdb_rel_type.md) |  |
| `em_task_type_choices` | Task Type Choices |  | 8 |  |  |
| `em_threshold_rule` | Threshold Rule |  | 20 | `threshold_alert_template`→`em_alert_template` |  |
| `em_threshold_staging` | Threshold Staging |  | 15 | `alert`→`em_alert`, `rule`→`em_threshold_rule`, `rule_new`→`em_match_rule` |  |
| `em_unique_nodes` | License Usage |  | 11 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `em_xmlstats_data` | Em Xmlstats Data |  | 11 |  |  |

## Event Management Connectors

13 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `em_related_alert_correlation` | Related Alert Correlation |  | 11 |  |  |
| `sn_em_connector_custom_field_mapping` | Custom Push Connector Mapping |  | 11 | `push_connector_definition`→`sn_em_connector_listener` |  |
| `sn_em_connector_definition_metrics` | Connector Definition Metric |  | 10 | `connector_definition`→`em_connector_definition` |  |
| `sn_em_connector_definition_metrics_solarwinds` | Connector Definition Metric Solarwinds |  | 10 | `connector_definition`→`em_connector_definition` |  |
| `sn_em_connector_event_data` | EM Connectors Event Data |  | 15 |  |  |
| `sn_em_connector_event_sync_configuration` | Event Forwarding Configuration |  | 11 | `credentials`→`discovery_credentials` |  |
| `sn_em_connector_instance_metrics` | Connector Instance Metrics |  | 11 | `connector_instance`→`em_connector_instance` |  |
| `sn_em_connector_instance_metrics_solarwinds` | Connector Instance Metrics Solarwinds |  | 10 | `connector_instance`→`em_connector_instance` |  |
| `sn_em_connector_listener` | Push Connectors | [`sys_metadata`](../tables/sys_metadata.md) | 12 | `mid_server_script_include`→`ecc_agent_script_include` |  |
| `sn_em_connector_listener_debug` | Push Connectors Debug |  | 10 |  |  |
| `sn_em_connector_push_config` | Push Connector Configurations |  | 8 | `push_connector`→`sn_em_connector_listener` |  |
| `sn_em_connector_push_instance` | Push Connector Instance |  | 14 | `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `mid_server`→`ecc_agent`, `push_connector_definition`→`sn_em_connector_listener` |  |
| `sn_em_connector_push_instance_config_param` | Push Connector Instance Configuration Parameters |  | 8 | `push_connector_instance`→`sn_em_connector_push_instance` |  |

## Service Analytics

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `em_agg_group_cmdb` | CMDB Alert Groups |  | 8 | `connected_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `group_id`→`em_agg_group` |  |

## Tag Based Alert Clustering Engine

9 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `em_tbac_agg_group_alert_history` | Aggregation Group Alerts History |  | 16 | `alert_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `alert_id`→`em_alert`, `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `group_id`→`em_agg_group` |  |
| `em_tbac_agg_group_history` | Aggregation Groups History |  | 17 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `group_alert_id`→`em_alert`, `group_definition_id`→`sn_em_tbac_alert_clustering_definitions`, `group_id`→`em_agg_group`, `main_alert_id`→`em_alert` |  |
| `em_tbac_group_history_ci_relations` | Aggregation Groups CI Relations History |  | 11 | `ci_id`→[`cmdb_ci`](../tables/cmdb_ci.md), `group_id`→`em_agg_group`, `sys_overrides`→`sn_em_tbac_group_history_ci_relations` |  |
| `sn_em_tbac_alert_clustering_def_assignment_group` | Tag Based Alert Clustering Definitions Assignment Groups |  | 8 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `rule`→`sn_em_tbac_alert_clustering_definitions` |  |
| `sn_em_tbac_alert_clustering_definitions` | Tag Based Alert Clustering Definition | [`sys_metadata`](../tables/sys_metadata.md) | 23 | `alert_correlation_rule`→`em_alert_correlation_rule`, `sys_overrides`→`sn_em_tbac_alert_clustering_definitions` |  |
| `sn_em_tbac_alert_clustering_definitions_tags_m2m` | Tag Based Alert Clustering Definitions Tags M2M | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `alert_clustering_definition`→`sn_em_tbac_alert_clustering_definitions`, `alert_clustering_tag`→`sn_em_tbac_alert_clustering_tags`, `sys_overrides`→`sn_em_tbac_alert_clustering_definitions_tags_m2m` |  |
| `sn_em_tbac_alert_clustering_tags` | Tag Based Alert Clustering Tag | [`sys_metadata`](../tables/sys_metadata.md) | 13 | `sys_overrides`→`sn_em_tbac_alert_clustering_tags` |  |
| `sn_em_tbac_sim_session` | Alert Grouping Simulation Session |  | 19 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_em_tbac_sim_session_alerts` | Alert Grouping Simulation Alerts |  | 64 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `incident`→[`task`](../tables/task.md), `kb`→[`kb_knowledge`](../tables/kb_knowledge.md), `orig_alert`→`em_alert`, `other_automation`→`sn_em_tbac_alert_clustering_definitions`, `parent`→`sn_em_tbac_sim_session_alerts`, `sim_session`→`sn_em_tbac_sim_session`, `sn_extra_data`→`em_alert_extra_data`, `source_rule`→`sn_em_tbac_alert_clustering_definitions`, `type`→`em_event_type` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
