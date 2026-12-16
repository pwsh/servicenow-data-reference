---
plugin: service-graph-connectors
title: "Service Graph Connectors"
plugin_id: "sn_cmdb_int_util (Integration Commons for CMDB; each connector has its own scope)"
kind: store_app
labels: ["Service Graph Connectors", "Integration Commons for CMDB", "Content Pack for CMDB", "CMDB Workspace", "Service Graph Connector for AWS", "Service Graph Connector for Active Directory", "Service Graph Connector for BlueCat", "Service Graph Connector for Jamf", "Service Graph Connector for Microsoft Azure", "Service Graph Connector for Microsoft Intune", "Service Graph Connector for Microsoft SCCM", "Service Graph Connector for Rapid7", "Service Graph Connector for Splunk", "Service Graph Connector for Tanium", "Service Graph Connector for Tanium Atlas", "Service Graph Connector for Tanium Atlas Endpoints"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Service Graph Connectors: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [service-graph-connectors.md](service-graph-connectors.md).

## CMDB Workspace

71 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_cmdb_ws_app_svc_insight_data` | Application Service Insight Data | `sn_cmdb_ws_base_aggregate_data` | 1 | `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `sn_cmdb_ws_attestation_task_state` | CMDB Attestation Task state |  | 15 | `cmdb_data_management_task`→`cmdb_data_management_task` |  |
| `sn_cmdb_ws_attestation_task_to_ci` | CMDB Data Management Attestation Task To CIs |  | 8 | `ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `cmdb_data_management_task`→`cmdb_data_management_task` |  |
| `sn_cmdb_ws_base_aggregate_data` | Base Aggregate Data |  | 12 | `chart`→`sn_cmdb_ws_feature_category`, `group_by_table`→[`sys_db_object`](../tables/sys_db_object.md) |  |
| `sn_cmdb_ws_ci_additional_attributes` | CI additional attribute config | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `config_identifier_id`→`sn_cmdb_ws_config_identifier` |  |
| `sn_cmdb_ws_ci_class_config` | CI class config | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `config_identifier_id`→`sn_cmdb_ws_config_identifier` |  |
| `sn_cmdb_ws_ci_related_item_config` | CI Related Item Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `config_identifier_id`→`sn_cmdb_ws_config_identifier` |  |
| `sn_cmdb_ws_class_icon` | Class Icon |  | 8 |  |  |
| `sn_cmdb_ws_class_icon_mapping` | Class Icon Mapping |  | 7 | `icon`→`sn_cmdb_ws_class_icon`, `table_name`→[`sys_db_object`](../tables/sys_db_object.md) |  |
| `sn_cmdb_ws_config_identifier` | Config identifier | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `ux_application`→`sys_ux_page_registry` |  |
| `sn_cmdb_ws_config_migration_mapping` | Config Migration Mapping |  | 8 |  |  |
| `sn_cmdb_ws_config_model_context_m2m` | Workspace Configuration to Model Context Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `cmdb_model_context`→`sn_data_model_nav_model_context`, `config_identifier_id`→`sn_cmdb_ws_config_identifier`, `icon`→`st_sys_design_system_icon` |  |
| `sn_cmdb_ws_config_property` | Workspace Config Property | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `config_identifier_id`→`sn_cmdb_ws_config_identifier` |  |
| `sn_cmdb_ws_datacenter_type` | Datacenter Type |  | 8 |  |  |
| `sn_cmdb_ws_dm_certification_attribute_status` | CMDB Certification Attribute Status |  | 14 | `certification_task_to_document`→`sn_cmdb_ws_dm_certification_task_to_document`, `cmdb_data_management_task`→`cmdb_data_management_task` |  |
| `sn_cmdb_ws_dm_certification_policy` | CMDB Data Management Certification Policy | `cmdb_data_management_policy` | 5 |  |  |
| `sn_cmdb_ws_dm_certification_task_to_document` | CMDB Data Management Certification Task To Document |  | 14 | `cmdb_data_management_task`→`cmdb_data_management_task` |  |
| `sn_cmdb_ws_dm_ci_ledger` | CMDB Data Management CI Ledger |  | 17 | `ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `current_policy`→`cmdb_data_management_policy`, `policy_chain`→`cmdb_data_management_policy` |  |
| `sn_cmdb_ws_dm_policy_source` | CMDB Data Management Policy Source | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_cmdb_ws_dm_policy_source_rel` | CMDB Data Management Policy Source Rel | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `policy`→`cmdb_data_management_policy`, `source`→`sn_cmdb_ws_dm_policy_source` |  |
| `sn_cmdb_ws_dm_process_data` | CMDB Data Management Process Data |  | 16 | `policy_chain`→`cmdb_data_management_policy` |  |
| `sn_cmdb_ws_dm_task_execution_context` | CMDB Data Management Task Execution Context |  | 7 | `cmdb_data_management_task`→`cmdb_data_management_task` |  |
| `sn_cmdb_ws_explore_ci_related_item_config` | Explore CI Related Item Configuration | `sn_cmdb_ws_ci_related_item_config` | 3 | `icon`→`st_sys_design_system_icon`, `list_view`→`sys_ui_view` |  |
| `sn_cmdb_ws_feature_category` | Feature Category |  | 14 |  |  |
| `sn_cmdb_ws_feature_category_activation_audit` | Feature Category Activation Audit |  | 10 | `feature_category`→`sn_cmdb_ws_feature_category` |  |
| `sn_cmdb_ws_feature_category_execution_stats` | Feature Category Execution Statistics |  | 11 | `feature_category`→`sn_cmdb_ws_feature_category` |  |
| `sn_cmdb_ws_feature_category_metadata` | Feature Category Metadata | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `feature_category`→`sn_cmdb_ws_feature_category` |  |
| `sn_cmdb_ws_feature_category_runtime_attribute` | Feature Category Runtime Attribute |  | 11 | `feature_category`→`sn_cmdb_ws_feature_category` |  |
| `sn_cmdb_ws_group_metadata` | CMDB Group Metadata |  | 7 | `group`→`cmdb_group` |  |
| `sn_cmdb_ws_group_query_metadata` | CMDB Group Query Metadata |  | 8 | `encoded_query`→`cmdb_group_contains_encoded_query` |  |
| `sn_cmdb_ws_health_metric_qualifier` | CMDB health metric qualifier |  | 12 | `audit`→`cert_audit`, `metric`→`cmdb_health_metric`, `sys_overrides`→`sn_cmdb_ws_health_metric_qualifier` |  |
| `sn_cmdb_ws_imp_action_card_config` | Action Configuration |  | 15 |  |  |
| `sn_cmdb_ws_insight_data` | CMDB Insight Data |  | 9 | `ci_category`→`sn_cmdb_ws_insight_query_category` |  |
| `sn_cmdb_ws_insight_query_category` | CMDB Insight Query Category |  | 14 | `query`→`qb_saved_query` |  |
| `sn_cmdb_ws_integration_aggregate_data` | Integration Aggregate Data | `sn_cmdb_ws_base_aggregate_data` | 1 | `application`→`cmdb_inst_application` |  |
| `sn_cmdb_ws_model_table_field_mapping` | Model Table Field Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `model_table`→`sn_data_model_nav_model_table` |  |
| `sn_cmdb_ws_ms_chart_class_ci_count` | CMDB 360 Chart Class CI Count |  | 11 |  |  |
| `sn_cmdb_ws_ms_ci_dashboard_data` | CI Dashboard Data |  | 11 | `filter`→`sn_cmdb_ws_ms_ci_filter` |  |
| `sn_cmdb_ws_ms_ci_filter` | CMDB 360 CI Filter | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_cmdb_ws_ms_cis_by_number_of_sources` | CIs by Number of Sources |  | 11 | `cmdb_reference`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_cmdb_ws_ms_cis_with_single_source` | CIs With a Single Source |  | 11 | `cmdb_reference`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_cmdb_ws_ms_class_ci_count` | CMDB 360 Class CI Count |  | 9 |  |  |
| `sn_cmdb_ws_ms_class_metadata` | CMDB Workspace Multisource Class Metadata | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_cmdb_ws_ms_data_mismatch` | Multisource Data Mismatch Record |  | 17 | `cmdb_reference`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_cmdb_ws_ms_data_mismatch_config` | CMDB Workspace Multisource Data Mismatch Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |
| `sn_cmdb_ws_ms_discovery_sources_not_reporting` | Discovery sources not reporting CIs |  | 12 | `cmdb_reference`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_cmdb_ws_ms_settings_weight_type` | Multisource Workspace Settings Weight Type |  | 7 |  |  |
| `sn_cmdb_ws_ms_skip_class` | CMDB 360 Analytics Skipped Class | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_cmdb_ws_nlq_excluded_table` | NLQ Excluded Table |  | 7 |  |  |
| `sn_cmdb_ws_nlq_sample_search` | NLQ Sample Search |  | 6 |  |  |
| `sn_cmdb_ws_nlq_sample_search_table` | NLQ Sample Search Table |  | 8 | `sample_search`→`sn_cmdb_ws_nlq_sample_search` |  |
| `sn_cmdb_ws_node_map_profiles` | Node Map Profiles | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `config_identifier_id`→`sn_cmdb_ws_config_identifier`, `shared_preset`→`sn_cmdb_ws_unified_map_shared_preset` |  |
| `sn_cmdb_ws_node_map_reference` | Node Map References | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `config_identifier_id`→`sn_cmdb_ws_config_identifier` |  |
| `sn_cmdb_ws_node_map_related_item` | Node Map Related Item | [`sys_metadata`](../tables/sys_metadata.md) | 17 | `config_identifier_id`→`sn_cmdb_ws_config_identifier`, `highlight_field`→`sys_highlighted_value`, `icon`→`st_sys_design_system_icon` |  |
| `sn_cmdb_ws_node_map_table_attributes` | Table Attributes | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `config_identifier_id`→`sn_cmdb_ws_config_identifier` |  |
| `sn_cmdb_ws_operational_lifecycle` | Operational life cycle | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `config_identifier_id`→`sn_cmdb_ws_config_identifier`, `life_cycle_list`→`life_cycle_stage` |  |
| `sn_cmdb_ws_operational_lifecycle_for_unified_map` | Operational life cycle mode | `sn_cmdb_ws_operational_lifecycle` | 1 |  |  |
| `sn_cmdb_ws_partial_payload_item` | Partial Payload Item |  | 9 | `class_name`→[`sys_db_object`](../tables/sys_db_object.md), `partial_payload`→`cmdb_ire_partial_payloads` |  |
| `sn_cmdb_ws_product_insight_data` | CMDB Product Insight Data | `sn_cmdb_ws_base_aggregate_data` | 2 | `ci_category`→`sn_cmdb_ws_insight_query_category` |  |
| `sn_cmdb_ws_progress_monitor` | Progress Monitor |  | 11 |  |  |
| `sn_cmdb_ws_quick_links` | Quick Links |  | 14 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_cmdb_ws_rating_config` | Rating Configuration |  | 10 | `category`→`sn_cmdb_ws_feature_category` |  |
| `sn_cmdb_ws_reconcile_duplicate_task_group` | Remediate Duplicate Task Group |  | 10 | `identifier_entry`→`cmdb_identifier_entry` |  |
| `sn_cmdb_ws_reconcile_duplicate_task_group_m2m` | Group Task Mapping |  | 7 | `group`→`sn_cmdb_ws_reconcile_duplicate_task_group`, `task`→`reconcile_duplicate_task` |  |
| `sn_cmdb_ws_reconcile_duplicate_template_library` | CMDB Workspace De-duplication template library | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_cmdb_ws_reconcile_duplicate_template_schedule` | CMDB Workspace De-duplication template schedule | `sysauto_script` | 0 |  |  |
| `sn_cmdb_ws_reconcile_duplicate_template_suggested_task` | De-duplication template suggested task |  | 12 | `task`→`reconcile_duplicate_task`, `template`→`reconcile_duplicate_template` |  |
| `sn_cmdb_ws_service_graph_connector` | Service Graph Connector |  | 8 |  |  |
| `sn_cmdb_ws_um_perf_metrics` | Unified Map Performance Metrics |  | 22 | `app_id`→`sys_ux_page_registry`, `ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_cmdb_ws_unified_map_shared_preset` | Unified map shared preset | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `config_identifier_id`→`sn_cmdb_ws_config_identifier` |  |
| `sn_cmdb_ws_workload_aggregate_data` | Workload Aggregate Data | `sn_cmdb_ws_base_aggregate_data` | 4 | `user`→[`sys_user`](../tables/sys_user.md), `user_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |

## Content Pack for CMDB

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_cmdb_cmn_cont_sgc_attribute_mapping` | SGC Attribute Mapping |  | 13 | `connector`→`sn_cmdb_cmn_cont_sgc_connector_info`, `data_source`→`sn_cmdb_cmn_cont_sgc_data_source_info` |  |
| `sn_cmdb_cmn_cont_sgc_attribute_to_target_value` | SGC Attribute To Target Value |  | 7 | `attribute_mapping`→`sn_cmdb_cmn_cont_sgc_attribute_mapping` |  |
| `sn_cmdb_cmn_cont_sgc_connector_info` | SGC Connector Info |  | 12 | `sys_scope`→`sys_scope` |  |
| `sn_cmdb_cmn_cont_sgc_data_source_info` | SGC Data Source Info |  | 11 | `connector`→`sn_cmdb_cmn_cont_sgc_connector_info` |  |

## Integration Commons for CMDB

67 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_cmdb_int_util_attribute_recommendation` | CMDB Attribute Recommendation Source Data | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `class_recommendation`→`sn_cmdb_int_util_class_recommendation` |  |
| `sn_cmdb_int_util_attribute_recommendation_state` | CMDB Attribute Recommendation State | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `attribute_recommendation`→`sn_cmdb_int_util_attribute_recommendation`, `entity_mapping`→`sys_rte_eb_entity_mapping` |  |
| `sn_cmdb_int_util_bundleid_lookup` | BundleId Lookup | [`sys_metadata`](../tables/sys_metadata.md) | 10 |  |  |
| `sn_cmdb_int_util_ci_lookup_operation` | Robust Transform Engine CI Lookup Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_class_recommendation` | CMDB Class Recommendation Source Data | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_cmdb_int_util_class_recommendation_state` | CMDB Class Recommendation State | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `cmdb_inst_application_feed`→`cmdb_inst_application_feed` |  |
| `sn_cmdb_int_util_cleanse_company_operation` | Robust Transform Engine Entity Cleanse Company Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_firmware_version_operation` | Robust Transform Engine Entity Cleanse Firmware Version Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_hardware_model_number_operation` | Robust Transform Engine Entity Cleanse Hardware Model With Model Number Operatio | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_hardware_model_operation` | Robust Transform Engine Entity Cleanse Hardware Model Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_imei_with_alternate_value_return_if_invalid` | Robust Transform Engine Entity Cleanse IMEI With Alternate Value Return if Inval | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_ip_operation` | Robust Transform Engine Entity Cleanse IP Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_ip_version_operation` | Robust Transform Engine Entity Cleanse IP Version Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_mac_operation` | Robust Transform Engine Entity Cleanse MAC Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_os_operation` | Robust Transform Engine Entity Cleanse OS Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_serial_number_operation` | Robust Transform Engine Entity Cleanse Serial Number Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_serial_number_with_alternate_value_return_if_invalid` | Robust Transform Engine Entity Cleanse Serial Number With Alternate Value Return | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cleanse_software_model_operation` | Robust Transform Engine Entity Cleanse Software Model Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_cmdb_integration_class` | CMDB Integration Class | `sn_cmdb_int_util_cmdb_integration_data_dictionary` | 1 |  |  |
| `sn_cmdb_int_util_cmdb_integration_data_dictionary` | CMDB Integration Data Dictionary | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_cmdb_int_util_cmdb_integration_execution` | CMDB Integration Execution |  | 40 | `application`→`cmdb_inst_application`, `concurrent_import_set`→`sys_concurrent_import_set`, `connection`→`sn_cmdb_int_util_service_graph_connection`, `connection_state`→`sn_cmdb_int_util_service_graph_connections_state`, `import_set`→`sys_import_set`, `integration`→`sys_robust_import_set_transformer`, `scheduled_import`→`scheduled_import_set`, `scope`→`sys_scope`, `sys_execution_context`→`sys_execution_context` |  |
| `sn_cmdb_int_util_cmdb_integration_execution_audit` | CMDB Integration Execution Audit |  | 9 | `cmdb_integration_execution_import_set`→`sn_cmdb_int_util_cmdb_integration_execution_import_set` |  |
| `sn_cmdb_int_util_cmdb_integration_execution_error` | CMDB Integration Execution Error |  | 12 | `cmdb_integration_execution`→`sn_cmdb_int_util_cmdb_integration_execution`, `cmdb_integration_execution_import_set`→`sn_cmdb_int_util_cmdb_integration_execution_import_set` |  |
| `sn_cmdb_int_util_cmdb_integration_execution_import_set` | CMDB Integration Execution Import Set |  | 30 | `cmdb_integration_execution`→`sn_cmdb_int_util_cmdb_integration_execution`, `import_set`→`sys_import_set`, `transform_history`→`sys_import_set_run` |  |
| `sn_cmdb_int_util_cmdb_integration_field` | CMDB Integration Field | `sn_cmdb_int_util_cmdb_integration_data_dictionary` | 4 | `cmdb_class`→`sn_cmdb_int_util_cmdb_integration_class`, `cmdb_identifier_entrys`→`cmdb_identifier_entry`, `field`→[`sys_dictionary`](../tables/sys_dictionary.md) |  |
| `sn_cmdb_int_util_cmdb_integration_field_operation` | CMDB Integration Field Operation | `sn_cmdb_int_util_cmdb_integration_data_dictionary` | 4 | `field`→`sn_cmdb_int_util_cmdb_integration_field`, `sys_rte_eb_operation_types`→`sys_rte_eb_operation_type` |  |
| `sn_cmdb_int_util_cmdb_integration_lookup` | CMDB Integration Lookup | `sn_cmdb_int_util_cmdb_integration_data_dictionary` | 4 | `cmdb_class`→`sn_cmdb_int_util_cmdb_integration_class`, `cmdb_identifier_entrys`→`cmdb_identifier_entry`, `lookup_for_class`→`sn_cmdb_int_util_cmdb_integration_class` |  |
| `sn_cmdb_int_util_cmdb_integration_mapping_test_coverage` | CMDB Integration Mapping Test Coverage |  | 18 | `sys_atf_test_suite`→`sys_atf_test_suite`, `sys_scope`→`sys_scope` |  |
| `sn_cmdb_int_util_cmdb_integration_ref_model_member` | CMDB Integration Reference Model Member | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `sn_cmdb_int_util_cmdb_integration_data_dictionary`→`sn_cmdb_int_util_cmdb_integration_data_dictionary`, `sn_cmdb_int_util_cmdb_integration_reference_model`→`sn_cmdb_int_util_cmdb_integration_reference_model` |  |
| `sn_cmdb_int_util_cmdb_integration_reference_model` | CMDB Integration Reference Model | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_cmdb_int_util_cmdb_integration_related_entry` | CMDB Integration Related | `sn_cmdb_int_util_cmdb_integration_data_dictionary` | 3 | `cmdb_class`→`sn_cmdb_int_util_cmdb_integration_class`, `cmdb_related_entrys`→`cmdb_related_entry`, `related_class`→`sn_cmdb_int_util_cmdb_integration_class` |  |
| `sn_cmdb_int_util_cmdb_integration_relationship` | CMDB Integration Relationship | `sn_cmdb_int_util_cmdb_integration_data_dictionary` | 6 | `child_class`→`sn_cmdb_int_util_cmdb_integration_class`, `cmdb_metadata_containment`→`cmdb_metadata_containment`, `cmdb_metadata_hosting`→`cmdb_metadata_hosting`, `parent_class`→`sn_cmdb_int_util_cmdb_integration_class`, `relationship_type`→[`cmdb_rel_type`](../tables/cmdb_rel_type.md) |  |
| `sn_cmdb_int_util_cmdb_integration_source_analysis` | CMDB Integration Source Analysis | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `operations`→`sys_rte_eb_operation_type`, `reference_to`→[`sys_db_object`](../tables/sys_db_object.md), `servicenow_import_table`→[`sys_db_object`](../tables/sys_db_object.md), `servicenow_target_table`→[`sys_db_object`](../tables/sys_db_object.md) |  |
| `sn_cmdb_int_util_create_managed_api_product_model_operation` | Robust Transform Engine Entity Create Managed API Product Model Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_create_software_instance_name_operation` | Robust Transform Engine Entity Create Software Instance Name Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_derive_class_from_model_operation` | Robust Transform Engine Entity Derive Class From Model Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_derive_class_from_native_value_operation` | Robust Transform Engine Entity Derive Class From Native Value Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_derive_class_from_os_operation` | Robust Transform Engine Entity Derive Class From OS Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_derive_virtual_from_model_operation` | Robust Transform Engine Entity Derive Virtual From Model Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_derive_virtual_from_native_value_operation` | Robust Transform Engine Entity Derive Virtual From Native Value Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_derive_virtual_from_serial_number_operation` | Robust Transform Engine Entity Derive Virtual From Serial Number Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_duplicate_row_hash` | CMDB Duplicate Row Hash |  | 7 | `rule`→`sn_cmdb_int_util_duplicate_row_rule` |  |
| `sn_cmdb_int_util_duplicate_row_rule` | CMDB Duplicate Row Rule | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `data_source`→`sys_data_source` |  |
| `sn_cmdb_int_util_execution_diagnosis` | Execution diagnosis |  | 18 | `connector`→`sys_scope`, `data_source`→`sys_data_source`, `previous_level_diagnosis`→`sn_cmdb_int_util_execution_diagnosis` |  |
| `sn_cmdb_int_util_extract_and_scale_by_units_operation` | Robust Transform Engine Entity Extract and Scale by Units Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_first_non_null_operation` | Robust Transform Engine Entity First Non Null Value Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_ip_address_management_task` | IP Address Management Task | [`task`](../tables/task.md) | 1 |  |  |
| `sn_cmdb_int_util_mac_software_bundleid_lookup` | Mac Software BundleId Lookup | `sys_import_set_row` | 7 |  |  |
| `sn_cmdb_int_util_process_fqdn_operation` | Robust Transform Engine Entity Process FQDN Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_process_name_set_operation` | Robust Transform Engine Entity Process Name Set Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_recommendation_source` | CMDB Recommendation Data Source Count | [`sys_metadata`](../tables/sys_metadata.md) | 2 | `attribute_recommendation`→`sn_cmdb_int_util_attribute_recommendation` |  |
| `sn_cmdb_int_util_remove_record` | Integration Commons Remove Record | `sys_import_set_row` | 4 |  |  |
| `sn_cmdb_int_util_rte_eb_operation_type_parameter` | Robust Transform Engine Operation Parameter | [`sys_metadata`](../tables/sys_metadata.md) | 12 | `sys_rte_eb_operation_type`→`sys_rte_eb_operation_type` |  |
| `sn_cmdb_int_util_scale_unit_operation` | Robust Transform Engine Entity Scale Unit Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_scheduled_script_execution` | CMDB Integrations Scheduled Script Execution | `sysauto_script` | 0 |  |  |
| `sn_cmdb_int_util_service_graph_connection` | Service Graph Connections |  | 15 | `connection_alias`→`sys_alias`, `sys_scope`→`sys_scope` |  |
| `sn_cmdb_int_util_service_graph_connection_data_source` | Service Graph Connection Data Sources |  | 9 | `sn_cmdb_int_util_service_graph_connection`→`sn_cmdb_int_util_service_graph_connection`, `sys_data_source`→`sys_data_source`, `sys_scope`→`sys_scope` |  |
| `sn_cmdb_int_util_service_graph_connection_property` | Service Graph Connection Properties |  | 11 | `sn_cmdb_int_util_service_graph_connection`→`sn_cmdb_int_util_service_graph_connection`, `sys_scope`→`sys_scope` |  |
| `sn_cmdb_int_util_service_graph_connection_scheduled_data_import` | Service Graph Connection Scheduled Data Imports |  | 9 | `scheduled_import_set`→`scheduled_import_set`, `sn_cmdb_int_util_service_graph_connection`→`sn_cmdb_int_util_service_graph_connection`, `sys_scope`→`sys_scope` |  |
| `sn_cmdb_int_util_service_graph_connection_test_script` | Service Graph Connection Test Script | [`sys_metadata`](../tables/sys_metadata.md) | 1 |  |  |
| `sn_cmdb_int_util_service_graph_connections_state` | Service Graph Connections State | [`sys_metadata`](../tables/sys_metadata.md) | 23 | `parent`→`scheduled_data_import`, `service_graph_connection`→`sn_cmdb_int_util_service_graph_connection`, `sys_execution_context`→`sys_execution_context` |  |
| `sn_cmdb_int_util_service_graph_connector_metadata` | Service Graph Connector Metadata |  | 10 | `sys_scope`→`sys_scope` |  |
| `sn_cmdb_int_util_service_graph_resource_inclusion_whitelist` | Service Graph Resource Inclusion Whitelist |  | 8 |  |  |
| `sn_cmdb_int_util_sgc_support_article` | SGC Support Article |  | 8 |  |  |
| `sn_cmdb_int_util_software_bundle_id_lookup_operation` | Robust Transform Engine Entity Software Bundle Id Lookup Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_user_lookup_operation` | Robust Transform Engine Entity User Lookup Operation | `sys_rte_eb_template_operation` | 0 |  |  |
| `sn_cmdb_int_util_vm_lookup_operation` | Robust Transform Engine VM Lookup Operation  | `sys_rte_eb_template_operation` | 0 |  |  |

## Service Graph Connector for AWS

57 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_aws_extension_attributes` | SG-AWS Extension Attributes |  | 12 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `connection_alias_id`→`sys_alias` |  |
| `sn_aws_integ_aws_resource_keys` | SG-AWS Resource Keys |  | 12 | `connection_alias`→`sys_alias` |  |
| `sn_aws_integ_response_attachment` | SG-AWS Response Attachment |  | 6 |  |  |
| `sn_aws_integ_sg_aws_api_gateway` | SG-AWS-API-Gateway | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_application_properties` | SG AWS Application properties |  | 26 | `u_connection_alias_id`→`sys_alias` |  |
| `sn_aws_integ_sg_aws_datacenters` | SG-AWS-Datacenters | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_deploy_config` | SG-AWS-DEPLOY-CONFIG |  | 8 |  |  |
| `sn_aws_integ_sg_aws_diagnostic_details` | SG AWS Diagnostic Details |  | 19 | `diagnostic_id`→`sn_aws_integ_sg_aws_diagnostic_summary` |  |
| `sn_aws_integ_sg_aws_diagnostic_summary` | SG-AWS Diagnostic Summary |  | 26 | `connection_alias`→`sys_alias` |  |
| `sn_aws_integ_sg_aws_diagnostic_summary_notes` | SG AWS Diagnostic Summary Notes |  | 10 | `diagnostic_id`→`sn_aws_integ_sg_aws_diagnostic_summary` |  |
| `sn_aws_integ_sg_aws_dynamodb` | SG-AWS-DynamoDb | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_dynamodb_tags` | SG-AWS-DynamoDB-Tags | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_ec2` | SG-AWS-EC2 | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_eks_cluster` | SG-AWS-EKS-Cluster | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_eks_cluster_2` | SG-AWS-EKS-Cluster-2 | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_eks_diagnostic_details` | SG AWS EKS Diagnostic Details |  | 11 | `diagnostic_id`→`sn_aws_integ_sg_aws_diagnostic_summary` |  |
| `sn_aws_integ_sg_aws_eks_ec2_resource` | SG-AWS-EKS-EC2-Resource |  | 11 | `u_connection`→`sn_cmdb_int_util_service_graph_connection`, `u_connection_alias_id`→`sys_alias` |  |
| `sn_aws_integ_sg_aws_eks_full` | SG-AWS-EKS-FULL | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_eks_master` | SG-AWS-EKS-Master |  | 14 | `u_connection_alias_id`→`sys_alias` |  |
| `sn_aws_integ_sg_aws_elb_tags` | SG-AWS-ELB-Tags | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_elb_v1` | SG-AWS-ELB-V1 | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_elb_v2` | SG-AWS-ELB-V2 | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_fsx` | SG-AWS-FSX | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_generic_resources` | SG-AWS-Generic-Resources | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_generictags` | SG-AWS-GenericTags | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_get_inventory` | SG-AWS-Get-Inventory | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_hardware_type` | SG-AWS-Hardware-Type | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_image` | SG-AWS-Image | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_image_id` | SG-AWS-Image-Id | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_key_pair` | SG-AWS-Key-Pair | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_lambda` | SG-AWS-Lambda | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_lambda_tags` | SG-AWS-Lambda-Tags | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_network_interface` | SG-AWS-Network-Interface | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_org_unit_accounts` | SG-AWS-Org-Unit-Accounts | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_org_units` | SG-AWS-Org-Units | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_organization` | SG-AWS-Organization | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_rds` | SG-AWS-RDS | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_redshift_cluster` | SG-AWS-Redshift-Cluster | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_route53` | SG-AWS-Route53 | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_s3` | SG-AWS-S3 | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_security_group` | SG-AWS-Security-Group | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_server_hw_consolidation` | SG-AWS-Server-Hw-Consolidation | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_service_account` | SG-AWS-Service-Account | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_service_account_tags` | SG-AWS-Service-Account-Tags | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_setup_instructions` | SG AWS Setup Instructions |  | 12 |  |  |
| `sn_aws_integ_sg_aws_software_inventory` | SG-AWS-Software-Inventory | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_software_remove` | SG-AWS-Software-Remove | `sys_import_set_row` | 7 |  |  |
| `sn_aws_integ_sg_aws_software_remove_target` | SG-AWS-Software-Remove-Target | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_ssm_gets3object` | SG-AWS-SSM-GetS3Object | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_ssm_sendcommand` | SG-AWS-SSM-SendCommand | `sys_import_set_row` | 9 |  |  |
| `sn_aws_integ_sg_aws_storage_volume` | SG-AWS-Storage-Volume | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_subnets` | SG-AWS-Subnets | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_tag_data_requests` | SG-AWS-Tag-Data-Requests |  | 12 |  |  |
| `sn_aws_integ_sg_aws_tags` | SG-AWS-Tags | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_temp_software_staging` | SG-AWS-Software-Staging |  | 7 |  |  |
| `sn_aws_integ_sg_aws_vm_hw_consolidation` | SG-AWS-VM-Hw-Consolidation | `sys_import_set_row` | 1 |  |  |
| `sn_aws_integ_sg_aws_vpc` | SG-AWS-VPC | `sys_import_set_row` | 1 |  |  |

## Service Graph Connector for Active Directory

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sec_sgc_ad_active_directory_computer` | SGC Active Directory Computer |  | 49 | `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_sec_sgc_ad_active_directory_import` | SGC Active Directory Import | `sys_import_set_row` | 52 |  |  |

## Service Graph Connector for BlueCat

6 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_bluecat_integ_sg_bluecat_allocated_ip_address` | SG-BlueCat-Allocated IP Address | `sys_import_set_row` | 1 |  |  |
| `sn_bluecat_integ_sg_bluecat_blocks` | SG-BlueCat-Blocks | `sys_import_set_row` | 1 |  |  |
| `sn_bluecat_integ_sg_bluecat_configuration` | SG-BlueCat-Configuration | `sys_import_set_row` | 1 |  |  |
| `sn_bluecat_integ_sg_bluecat_connection` | SG-BlueCat-Connection |  | 7 | `connection_alias`→`sys_alias`, `task_user_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_bluecat_integ_sg_bluecat_detailed_subnetwork` | SG-BlueCat Detailed Subnetwork |  | 11 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `connection_id`→`sn_cmdb_int_util_service_graph_connection` |  |
| `sn_bluecat_integ_sg_bluecat_networks` | SG-BlueCat-Networks | `sys_import_set_row` | 1 |  |  |

## Service Graph Connector for Jamf

8 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_jamf_integrate_connections` | JAMF Connections (Deprecated) |  | 11 | `connection_alias`→`sys_alias` |  |
| `sn_jamf_integrate_extension_attributes` | SG-Jamf Extension Attributes |  | 8 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_jamf_integrate_jamf_remove_software` | SG-Jamf Remove Software | `sys_import_set_row` | 3 |  |  |
| `sn_jamf_integrate_jamf_software_usage` | SG-Jamf Software Usage | `sys_import_set_row` | 11 |  |  |
| `sn_jamf_integrate_remove_mobile_software` | SG-Jamf Remove Mobile Software | `sys_import_set_row` | 3 |  |  |
| `sn_jamf_integrate_sg_jamf_computers` | SG-Jamf Computers | `sys_import_set_row` | 1 |  |  |
| `sn_jamf_integrate_sg_jamf_mobile_devices` | SG-Jamf Mobile Devices | `sys_import_set_row` | 1 |  |  |
| `sn_jamf_sw_usage_breakdown` | SG-JAMF Software Usage Breakdown |  | 13 | `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md), `norm_product`→`samp_sw_product`, `user`→[`sys_user`](../tables/sys_user.md) |  |

## Service Graph Connector for Microsoft Azure

32 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sg_azure_extension_attributes` | SG-Azure Extension Attributes |  | 14 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_sg_azure_integ_attachment` | SG-Azure Attachments |  | 6 |  |  |
| `sn_sg_azure_integ_availability_sets` | SG-Azure Availability Sets | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_datacenter_updation` | SG-Azure Datacenter Updation | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_functions` | SG-Azure Functions | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_generic_resources` | SG-Azure Generic Resources | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_get_run_command` | SG-Azure Get Run Command | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_hardware_templates` | SG-Azure Hardware Template Updation | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_hw_consolidation` | SG-Azure HW Consolidation | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_hw_template` | SG-Azure Hardware Template | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_kubernetes_cluster` | SG-Azure Kubernetes Cluster | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_load_balancers` | SG-Azure Load Balancers | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_locations` | SG-Azure Locations | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_network` | SG-Azure Network | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_network_interface` | SG-Azure Network Interface | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_public_ip_address` | SG-Azure Public IP Address | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_resource_groups` | SG-Azure Resource Groups | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_run_command` | SG-Azure Run Command | `sys_import_set_row` | 13 |  |  |
| `sn_sg_azure_integ_scale_sets` | SG-Azure Scale Sets | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_scale_sets_vms` | SG-Azure Scale Sets VMs | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_security_group` | SG-Azure Security Group | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_service_graph_connection` | SG-Azure Service Graph Connections | `sn_cmdb_int_util_service_graph_connection` | 1 |  |  |
| `sn_sg_azure_integ_software` | SG-Azure Software | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_software_remove` | SG-Azure Software Remove | `sys_import_set_row` | 1 |  |  |
| `sn_sg_azure_integ_software_remove_target` | SG-Azure Software Remove Target | `sys_import_set_row` | 1 |  |  |
| `sn_sg_azure_integ_sql` | SG-Azure SQL | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_storage_accounts` | SG-Azure Storage Accounts | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_storage_volume` | SG-Azure Storage Volume | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_subscriptions` | SG-Azure Subscriptions | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_tcp` | SG-Azure TCP | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_virtual_machine` | SG-Azure Virtual Machine | `sys_import_set_row` | 2 |  |  |
| `sn_sg_azure_integ_vm_config_data` | SG-Azure VM Config Data | `sys_import_set_row` | 2 |  |  |

## Service Graph Connector for Microsoft Intune

9 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_intune_integrat_computer` | SG-Intune Computers | `sys_import_set_row` | 29 |  |  |
| `sn_intune_integrat_computer_related` | SG-Intune Computer Related |  | 20 | `hardware_item`→[`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md) |  |
| `sn_intune_integrat_computer_software` | SG-Intune Computer Software | `sys_import_set_row` | 8 |  |  |
| `sn_intune_integrat_device_related` | SG-Intune Device Related |  | 20 | `hardware_item`→[`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md) |  |
| `sn_intune_integrat_device_reports` | SG-Intune Device Reports | `sys_import_set_row` | 2 |  |  |
| `sn_intune_integrat_devices` | SG-Intune Devices | `sys_import_set_row` | 30 |  |  |
| `sn_intune_integrat_report_chunks` | SG-Intune Report Chunks |  | 11 | `data_source`→`sys_data_source` |  |
| `sn_intune_integrat_software` | SG-Intune Software | `sys_import_set_row` | 10 |  |  |
| `sn_intune_integrat_software_reports` | SG-Intune Software Reports | `sys_import_set_row` | 2 |  |  |

## Service Graph Connector for Microsoft SCCM

17 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sccm_integrate_instance` | SCCM Instance |  | 9 | `connection`→`sn_cmdb_int_util_service_graph_connection`, `connection_alias`→`sys_alias`, `mid_server`→`ecc_agent` |  |
| `sn_sccm_integrate_instance_member` | SCCM Instance Member |  | 9 | `data_source`→`sys_data_source`, `name`→`sn_sccm_integrate_instance`, `prime_data_source`→`sys_data_source` |  |
| `sn_sccm_integrate_sccm2019_disk` | SG-SCCM Disk | `sys_import_set_row` | 53 |  |  |
| `sn_sccm_integrate_sccm2019_last_discovered_update` | SG-SCCM Last Discovered Update | `sys_import_set_row` | 3 |  |  |
| `sn_sccm_integrate_sccm2019_network` | SG-SCCM Network | `sys_import_set_row` | 11 |  |  |
| `sn_sccm_integrate_sccm2019_os` | SG-SCCM Operating System | `sys_import_set_row` | 59 |  |  |
| `sn_sccm_integrate_sccm2019_processor` | SG-SCCM Processor | `sys_import_set_row` | 64 |  |  |
| `sn_sccm_integrate_sccm2019_software` | SG-SCCM Software | `sys_import_set_row` | 13 |  |  |
| `sn_sccm_integrate_sccm_2019_computer_id` | SG-SCCM Computer Identity | `sys_import_set_row` | 23 |  |  |
| `sn_sccm_integrate_sccm_2019_computer_ou` | SG-SCCM Computer Organization Unit | `sys_import_set_row` | 4 |  |  |
| `sn_sccm_integrate_sccm_2019_computer_related` | SG-SCCM Computer Related |  | 8 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_sccm_integrate_sccm_2019_removed_software` | SG-SCCM Removed Software | `sys_import_set_row` | 3 |  |  |
| `sn_sccm_integrate_sccm_2019_removed_target_software` | SG-SCCM Remove Software Target |  | 8 |  |  |
| `sn_sccm_integrate_sccm_2019_samp_usage` | SG-SCCM SAMP Usage | `sys_import_set_row` | 10 |  |  |
| `sn_sccm_integrate_sccm_2019_software_edition` | SG-SCCM Software Edition | `sys_import_set_row` | 7 |  |  |
| `sn_sccm_integrate_sccm_2019_software_last_used` | SG-SCCM Software Last Used | `sys_import_set_row` | 5 |  |  |
| `sn_sccm_sw_usage_2019_breakdown` | SG-SCCM Software Usage Breakdown |  | 13 | `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md), `norm_product`→`samp_sw_product`, `user`→[`sys_user`](../tables/sys_user.md) |  |

## Service Graph Connector for Rapid7

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sec_sgc_rapid7_sgc_rapid7_asset` | SGC Rapid7 Asset |  | 33 | `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_sec_sgc_rapid7_sgc_rapid7_asset_import` | SGC Rapid7 Asset Import | `sys_import_set_row` | 33 |  |  |

## Service Graph Connector for Splunk

8 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sec_sgc_splunk_asset_details` | Splunk Asset Details |  | 19 | `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_sec_sgc_splunk_asset_import` | SGC Splunk Asset Import | `sys_import_set_row` | 1 |  |  |
| `sn_sec_sgc_splunk_asset_open_port_details` | SGC Splunk Asset Open Port Details |  | 8 | `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_sec_sgc_splunk_asset_process_import` | SGC Splunk Asset Process Import | `sys_import_set_row` | 1 |  |  |
| `sn_sec_sgc_splunk_asset_service` | Splunk Asset Service |  | 12 | `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_sec_sgc_splunk_asset_service_import` | SGC Splunk Asset Service Import | `sys_import_set_row` | 1 |  |  |
| `sn_sec_sgc_splunk_asset_software_import` | SGC Splunk Asset Software Import | `sys_import_set_row` | 1 |  |  |
| `sn_sec_sgc_splunk_asset_win_driver_import` | SGC Splunk Asset Win Driver Import | `sys_import_set_row` | 1 |  |  |

## Service Graph Connector for Tanium

5 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_tanium_integ_connection` | SG Tanium Connection |  | 10 | `connection_alias`→`sys_alias`, `service_graph_connection`→`sn_cmdb_int_util_service_graph_connection` |  |
| `sn_tanium_integ_sg_tanium_applications` | SG-Tanium Applications | `sys_import_set_row` | 1 |  |  |
| `sn_tanium_integ_sg_tanium_import` | SG Tanium Import | `sys_import_set_row` | 1 |  |  |
| `sn_tanium_integ_sg_tanium_usage_import` | SG Tanium Usage Import | `sys_import_set_row` | 1 |  |  |
| `sn_tanium_integ_tanium_product_map` | SG Tanium Product Map |  | 9 | `sam_product`→`samp_sw_product`, `sam_publisher`→`samp_sw_publisher` |  |

## Service Graph Connector for Tanium Atlas

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sg_tanium_atlas_hardware_software` | SG-Tanium-Atlas Hardware-Software | `sys_import_set_row` | 1 |  |  |
| `sg_tanium_atlas_product_map` | SG-Tanium-Atlas Product Map |  | 9 | `sam_product`→`samp_sw_product`, `sam_publisher`→`samp_sw_publisher` |  |
| `sg_tanium_atlas_sensors` | SG-Tanium-Atlas Sensors |  | 11 | `sn_cmdb_int_util_service_graph_connection`→`sn_cmdb_int_util_service_graph_connection` |  |
| `sg_tanium_atlas_usage` | SG-Tanium-Atlas Usage | `sys_import_set_row` | 1 |  |  |

## Service Graph Connector for Tanium Atlas Endpoints

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sg_tanium_atlas_ep_custom_sensors` | SG-Tanium-Atlas-Endpoints Sensors |  | 10 | `sn_cmdb_int_util_service_graph_connection`→`sn_cmdb_int_util_service_graph_connection` |  |
| `sg_tanium_atlas_ep_hardware_software` | SG-Tanium-Atlas-Endpoints Hardware-Software | `sys_import_set_row` | 1 |  |  |
| `sg_tanium_atlas_ep_product_map` | SG-Tanium-Atlas-Endpoints Product Map |  | 9 | `sam_product`→`samp_sw_product`, `sam_publisher`→`samp_sw_publisher` |  |
| `sg_tanium_atlas_ep_usage` | SG-Tanium-Atlas-Endpoints Usage | `sys_import_set_row` | 1 |  |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
