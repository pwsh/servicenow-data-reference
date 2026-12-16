---
plugin: discovery
title: "Discovery"
plugin_id: "com.snc.discovery"
kind: plugin
labels: ["Discovery", "Discovery - IP Based", "Discovery Core", "Discovery and Service Mapping Patterns", "CMDB CI Class Models", "Normalization Data Services Client", "ITOM Content Service", "Base ITOM Error Management", "Cloud Provisioning and Governance", "Expanded Model and Asset Classes", "Data Foundation Model", "Configuration Management (CMDB)", "Global"]
export: instance-discovery
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Discovery: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [discovery.md](discovery.md).

## CMDB CI Class Models

17 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | Unique Certificate | [`cmdb_ci`](../tables/cmdb_ci.md) | 37 | `issuer`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md), `root_issuer`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md), `subject_alternative_name`→`certificate_domain` | A unique TLS/SSL certificate, shared across the endpoints that use it; populated by certificate discovery. |
| `cmdb_ci_firewall_cluster` | Firewall Cluster | `cmdb_ci_cluster` | 2 |  |  |
| `cmdb_ci_firewall_cluster_fortinet` | Fortinet Firewall Cluster | `cmdb_ci_firewall_cluster` | 0 |  |  |
| `cmdb_ci_firewall_cluster_juniper` | Juniper Firewall Cluster | `cmdb_ci_firewall_cluster` | 0 |  |  |
| [`cmdb_ci_firewall_device`](../tables/cmdb_ci_firewall_device.md) | Firewall Device | [`cmdb_ci_ip_firewall`](../tables/cmdb_ci_ip_firewall.md) | 13 | `firewall_manager`→[`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md) | A firewall device, usually found through its central manager. |
| `cmdb_ci_firewall_device_cisco` | Cisco Firewall Device | [`cmdb_ci_firewall_device`](../tables/cmdb_ci_firewall_device.md) | 0 |  |  |
| `cmdb_ci_firewall_device_fortinet` | Fortinet Firewall Device | [`cmdb_ci_firewall_device`](../tables/cmdb_ci_firewall_device.md) | 2 | `fortimanager`→`cmdb_ci_fortimanager_network_manager` |  |
| `cmdb_ci_firewall_device_group` | Firewall Device Group | [`cmdb_ci`](../tables/cmdb_ci.md) | 3 | `firewall_manager`→[`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md) | Group of firewall devices managed together; populated by firewall-manager patterns. |
| `cmdb_ci_firewall_device_group_fortinet` | Fortinet Firewall ADOM | `cmdb_ci_firewall_device_group` | 5 | `fortimanager`→`cmdb_ci_fortimanager_network_manager` |  |
| `cmdb_ci_firewall_device_group_panorama` | Panorama Firewall Device Group | `cmdb_ci_firewall_device_group` | 1 |  |  |
| `cmdb_ci_firewall_device_juniper` | Juniper Firewall Device | [`cmdb_ci_firewall_device`](../tables/cmdb_ci_firewall_device.md) | 0 |  |  |
| `cmdb_ci_firewall_device_palo_alto` | Palo Alto Firewall Device | [`cmdb_ci_firewall_device`](../tables/cmdb_ci_firewall_device.md) | 23 |  |  |
| [`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md) | Firewall Manager | [`cmdb_ci`](../tables/cmdb_ci.md) | 19 |  | Central firewall management server; populated by firewall patterns. |
| `cmdb_ci_firewall_manager_panorama` | Panorama Firewall Manager | [`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md) | 19 |  |  |
| `cmdb_ci_firewall_policy_group` | Firewall Policy Group | `cmdb_ci_networking_policy_group` | 0 |  |  |
| [`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) | Firewall Security Policy | [`cmdb_ci`](../tables/cmdb_ci.md) | 21 | `firewall_manager`→[`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md), `last_audited_by`→[`sys_user`](../tables/sys_user.md) | Firewall security policy; populated by firewall patterns. |
| `cmdb_ci_firewall_sec_policy_panorama` | Panorama Firewall Security Policy | [`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) | 9 |  |  |

## Configuration Management (CMDB)

20 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `cmdb_ci_firewall_network` | Firewall Hardware | [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md) | 0 |  |  |
| `cmdb_health_config` | CMDB Health Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `metric`→`cmdb_health_metric`, `sys_overrides`→`cmdb_health_config` |  |
| `cmdb_health_metric` | CMDB Health Metric | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `parent`→`cmdb_health_metric` |  |
| `cmdb_health_metric_pref` | CMDB Health Metric Preference | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `metric`→`cmdb_health_metric`, `sys_overrides`→`cmdb_health_metric_pref`, `task_assignee_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `cmdb_health_metric_status` | CMDB Health Metric Status |  | 12 | `metric`→`cmdb_health_metric` |  |
| `cmdb_health_orphan_rule` | CMDB Health Orphan Rule | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `sys_overrides`→`cmdb_health_orphan_rule` |  |
| `cmdb_health_processor_status` | CMDB Health Processor Status |  | 12 | `metric`→`cmdb_health_metric` |  |
| [`cmdb_health_result`](../tables/cmdb_health_result.md) | CMDB Health Result |  | 21 | `additional_tasks`→[`task`](../tables/task.md), `ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `metric`→`cmdb_health_metric`, `metric_status`→`cmdb_health_metric_status`, `task`→[`task`](../tables/task.md) | One failed health check of one CI, such as duplicate, stale, orphan or missing a required field. |
| `cmdb_health_result_count` | CMDB Health Result Count |  | 9 | `metric`→`cmdb_health_metric` |  |
| `cmdb_health_result_group_map` | CMDB Health Result Group Mapping |  | 9 | `group`→`cmdb_group`, `result`→[`cmdb_health_result`](../tables/cmdb_health_result.md) |  |
| `cmdb_health_result_rel_all` | CMDB Relationship All Rules Health Results |  | 16 | `cmdb_rel_type`→[`cmdb_rel_type`](../tables/cmdb_rel_type.md), `metric`→`cmdb_health_metric` |  |
| `cmdb_health_result_service_map` | CMDB Health Result Service Mapping |  | 9 | `health_result`→[`cmdb_health_result`](../tables/cmdb_health_result.md), `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `cmdb_health_scorecard` | CMDB Health Scorecard |  | 15 | `metric`→`cmdb_health_metric` |  |
| `cmdb_health_scorecard_group` | CMDB Group Health Scorecard | `cmdb_health_scorecard` | 1 | `cmdb_group`→`cmdb_group` |  |
| `cmdb_health_scorecard_group_threshold` | CMDB Health Group Scorecard Threshold | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `cmdb_group`→`cmdb_group`, `metric`→`cmdb_health_metric`, `sys_overrides`→`cmdb_health_scorecard_group_threshold` |  |
| `cmdb_health_scorecard_service` | CMDB Service Health Scorecard | `cmdb_health_scorecard` | 1 | `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) |  |
| `cmdb_health_scorecard_threshold` | CMDB Health Scorecard Threshold | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `metric`→`cmdb_health_metric`, `sys_overrides`→`cmdb_health_scorecard_threshold` |  |
| `cmdb_health_source_precedence` | CMDB Health Source Precedence |  | 8 | `metric`→`cmdb_health_metric` |  |
| `cmdb_health_staleness_rule` | CMDB Health Staleness Rule | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `sys_overrides`→`cmdb_health_staleness_rule` |  |
| `planned_change_validation_script` | Planned Change Validation Script | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |

## Discovery and Service Mapping Patterns

40 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_cloud_discovery_retry_configuration` | Retry Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 16 | `mid_script_include`→`ecc_agent_script_include`, `sys_overrides`→`sn_cloud_discovery_retry_configuration` |  |
| `sn_cloud_discovery_retry_metrics` | Cloud Discovery Retry Metrics |  | 14 | `discovery_status`→`discovery_status`, `ecc_queue`→`ecc_queue` |  |
| `sn_itom_pattern_acp_order_status` | ACP Order Status |  | 11 | `cmp_order`→`sn_cmp_order`, `credential`→`discovery_credentials` |  |
| `sn_itom_pattern_acp_resource_change` | ACP Resource Change |  | 13 | `order`→`sn_cmp_order`, `resource_status`→`sn_itom_pattern_acp_resource_status` |  |
| `sn_itom_pattern_acp_resource_change0000` | ACP Resource Change |  | 13 | `order`→`sn_cmp_order`, `resource_status`→`sn_itom_pattern_acp_resource_status`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_change0001` | ACP Resource Change |  | 13 | `order`→`sn_cmp_order`, `resource_status`→`sn_itom_pattern_acp_resource_status`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_change0002` | ACP Resource Change |  | 13 | `order`→`sn_cmp_order`, `resource_status`→`sn_itom_pattern_acp_resource_status`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_change0003` | ACP Resource Change |  | 13 | `order`→`sn_cmp_order`, `resource_status`→`sn_itom_pattern_acp_resource_status`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_change0004` | ACP Resource Change |  | 13 | `order`→`sn_cmp_order`, `resource_status`→`sn_itom_pattern_acp_resource_status`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_change0005` | ACP Resource Change |  | 13 | `order`→`sn_cmp_order`, `resource_status`→`sn_itom_pattern_acp_resource_status`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_change0006` | ACP Resource Change |  | 13 | `order`→`sn_cmp_order`, `resource_status`→`sn_itom_pattern_acp_resource_status`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_status` | ACP Resource Status |  | 11 |  |  |
| `sn_itom_pattern_acp_resource_status0000` | ACP Resource Status |  | 11 | `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_status0001` | ACP Resource Status |  | 11 | `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_status0002` | ACP Resource Status |  | 11 | `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_status0003` | ACP Resource Status |  | 11 | `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_status0004` | ACP Resource Status |  | 11 | `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_status0005` | ACP Resource Status |  | 11 | `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_resource_status0006` | ACP Resource Status |  | 11 | `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_itom_pattern_acp_supported_resource_types` | ACP Resource Type | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_itom_pattern_batch_job_execution` | Batch Job Execution |  | 9 |  |  |
| `sn_itom_pattern_batch_job_execution_logs` | Batch Job Execution Logs | `syslog` | 1 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_batch_job_execution_logs0000` | Batch Job Execution Logs | `syslog0000` | 1 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_batch_job_execution_logs0001` | Batch Job Execution Logs | `syslog0001` | 1 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_batch_job_execution_logs0002` | Batch Job Execution Logs | `syslog0002` | 1 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_batch_job_execution_logs0003` | Batch Job Execution Logs | `syslog0003` | 1 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_batch_job_execution_logs0004` | Batch Job Execution Logs | `syslog0004` | 1 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_batch_job_execution_logs0005` | Batch Job Execution Logs | `syslog0005` | 1 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_batch_job_execution_logs0006` | Batch Job Execution Logs | `syslog0006` | 1 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_batch_job_execution_logs0007` | Batch Job Execution Logs | `syslog0007` | 1 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_cloud_collection_config` | Cloud Collection Config |  | 7 |  |  |
| `sn_itom_pattern_container_enrich_scripts` | Container Enrich Scripts | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_itom_pattern_container_image_os_packages` | Container Image OS Packages |  | 9 | `image`→`cmdb_ci_oslv_image` |  |
| `sn_itom_pattern_container_image_repo_credentials` | Container Image Repository Credentials | `discovery_credentials` | 1 |  |  |
| `sn_itom_pattern_container_image_scan_status` | Container Image Scan Status |  | 11 | `discovery_status`→`discovery_status`, `image`→`cmdb_ci_oslv_image` |  |
| `sn_itom_pattern_image_registry_mid_server_mapping` | Image Registry to Mid Server Mapping | `discovery_credentials` | 2 | `mid_server`→`ecc_agent` |  |
| `sn_itom_pattern_kubernetes_credentials` | Kubernetes Credentials | `discovery_credentials` | 2 |  |  |
| `sn_itom_pattern_pcf_credentials` | CloudFoundry Credentials | `discovery_credentials` | 0 |  |  |
| `sn_itom_pattern_populate_sa_ldc_events` | Populate SA LDC Events |  | 9 | `batch_id`→`sn_itom_pattern_batch_job_execution` |  |
| `sn_itom_pattern_to_context` | Pattern to Context | [`sys_metadata`](../tables/sys_metadata.md) | 2 | `pattern`→`sa_pattern` |  |

## Global

8 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_devops_processed_inbound_event0000` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0001` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0002` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0003` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0004` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0005` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0006` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0007` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |

## ITOM Content Service

13 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_smart_content_candidate_process` | Process Classification Candidate |  | 14 |  |  |
| `sn_smart_content_category` | Smart Content Category |  | 12 |  |  |
| `sn_smart_content_classy_to_proc` | Smart Content Classification to Process |  | 7 | `classy`→`discovery_classy_proc` |  |
| `sn_smart_content_classy_to_work` | Smart Content Classification to Worknotes |  | 7 | `classy`→`discovery_classy_proc` |  |
| `sn_smart_content_client_staging` | Smart Content Client Change |  | 12 |  |  |
| `sn_smart_content_data_cleanup` | Smart Content Data Cleanup |  | 8 | `test_with`→`cmdb_running_process` |  |
| `sn_smart_content_dynamic` | Smart Content Dynamic |  | 10 |  |  |
| `sn_smart_content_not_relevant` | Not Relevant Process |  | 12 |  |  |
| `sn_smart_content_process_rules` | Smart Content Process Rules |  | 8 |  |  |
| `sn_smart_content_raw_data` | Smart Content Raw Data |  | 11 | `cluster`→`cmdb_process_groups` |  |
| `sn_smart_content_service_info` | Smart Content Service Fingerprint |  | 11 | `category`→`sn_smart_content_category`, `classifiers`→`discovery_classy_proc` |  |
| `sn_smart_content_service_raw_data` | Smart Content Service Raw Data |  | 10 |  |  |
| `sn_smart_content_snmp_oid` | SNMP OID |  | 15 |  |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
