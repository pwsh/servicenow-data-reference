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

## Configuration Management (CMDB)

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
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
