---
plugin: ai-control-tower
title: "AI Control Tower"
plugin_id: "sn_ai_governance"
kind: store_app
labels: ["AI Control Tower Core", "AI Discovery", "AI Service Graph Connector for Amazon"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# AI Control Tower: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [ai-control-tower.md](ai-control-tower.md).

## AI Control Tower Core

23 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_ai_governance_ai_asset_virtual` | AI Asset Virtual | `sn_mif_sync_data` | 4 |  |  |
| `sn_ai_governance_ai_configurations_virtual` | AICT Configurations Virtual | `sn_mif_sync_data` | 2 |  |  |
| `sn_ai_governance_ai_inventory_usage` | AI Inventory Usage |  | 12 |  |  |
| `sn_ai_governance_assessment_request` | AI Asset Approval Request | [`task`](../tables/task.md) | 2 | `asset`→`sn_ai_governance_asset_governance_details` |  |
| `sn_ai_governance_assessment_task` | AI Asset Approval Task | [`task`](../tables/task.md) | 6 | `assessment_req`→`sn_ai_governance_assessment_request`, `reviewer`→[`sys_user`](../tables/sys_user.md), `reviewer_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_ai_governance_asset_governance_details` | AI Asset Governance Details |  | 19 | `asset`→`alm_ai_digital_asset`, `duplicate_of`→`sn_ai_governance_asset_governance_details`, `lifecycle_phase`→`sn_ai_governance_lifecycle` |  |
| `sn_ai_governance_asset_metadata_fields` | AI Governance Asset Metadata Fields |  | 9 |  |  |
| `sn_ai_governance_asset_metadata_staging` | Asset Metadata Staging |  | 7 | `asset`→`sn_ai_governance_asset_governance_details` |  |
| `sn_ai_governance_asset_semantic_tag` | Asset Semantic Tag |  | 7 |  |  |
| `sn_ai_governance_asset_state_lifecycle_mapping` | AI Asset State Lifecycle Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `asset_lifecycle_stage`→`life_cycle_stage`, `asset_lifecycle_stage_status`→`life_cycle_stage_status`, `pm_lifecycle_stage`→`life_cycle_stage`, `pm_lifecycle_stage_status`→`life_cycle_stage_status` |  |
| `sn_ai_governance_asset_use_purpose` | AI asset use and purpose |  | 15 | `ai_asset`→`sn_ai_governance_asset_governance_details` |  |
| `sn_ai_governance_automation_rule` | AI Control Tower Automation Rule |  | 14 | `sys_overrides`→`sn_ai_governance_automation_rule` |  |
| `sn_ai_governance_enrichment_field_strategy_m2m` | Enrichment Strategy Field Mapping |  | 9 | `field`→`sn_ai_governance_enrichment_target_field`, `strategy`→`sn_ai_governance_enrichment_strategy` |  |
| `sn_ai_governance_enrichment_recommendation` | Enrichment Recommendation |  | 15 | `strategy`→`sn_ai_governance_enrichment_strategy`, `task`→`sn_ai_governance_enrichment_task` |  |
| `sn_ai_governance_enrichment_strategy` | Enrichment Strategy |  | 11 |  |  |
| `sn_ai_governance_enrichment_target_field` | Enrichment Target Field |  | 9 |  |  |
| `sn_ai_governance_enrichment_task` | AI Enrichment Task | [`task`](../tables/task.md) | 3 | `asset`→`sn_ai_governance_asset_governance_details` |  |
| `sn_ai_governance_external_registration` | External registration |  | 13 | `governed_ai_asset`→`sn_ai_governance_asset_governance_details`, `remote_registry`→`sn_ai_governance_remote_registry` |  |
| `sn_ai_governance_lifecycle` | AI Asset Lifecycle |  | 8 | `parent`→`sn_ai_governance_lifecycle` |  |
| `sn_ai_governance_m2m_asset_detail_semantic_tag` | AI Governance Detail Semantic Tag Mapping |  | 7 | `ai_asset_governance_details`→`sn_ai_governance_asset_governance_details`, `semantic_tag`→`sn_ai_governance_asset_semantic_tag` |  |
| `sn_ai_governance_reconcile_duplicate_task` | AI Reconcile Duplicate Task | [`task`](../tables/task.md) | 3 | `main_asset`→`sn_ai_governance_asset_governance_details`, `original_main_asset`→`sn_ai_governance_asset_governance_details` |  |
| `sn_ai_governance_reconcile_duplicate_task_detail` | AI Reconcile Duplicate Task Detail |  | 10 | `ai_asset_governance_details`→`sn_ai_governance_asset_governance_details`, `ml_cluster`→`ml_cluster_detail`, `reconciliation_task`→`sn_ai_governance_reconcile_duplicate_task` |  |
| `sn_ai_governance_remote_registry` | Remote registry |  | 8 | `connection`→`sys_alias` |  |

## AI Discovery

17 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_ai_disc_ai_agent_asset_staging` | AI Agent Asset Staging | `sys_import_set_row` | 12 |  |  |
| `sn_ai_disc_ai_agent_usage_staging` | AI Agent Usage Staging | `sys_import_set_row` | 7 |  |  |
| `sn_ai_disc_ai_asset_additional_attributes` | AI Asset Additional Attributes |  | 9 |  |  |
| `sn_ai_disc_ai_asset_additional_attributes_staging` | AI Asset Additional Attributes Staging | `sys_import_set_row` | 4 |  |  |
| `sn_ai_disc_ai_asset_subcomponent_m2m_staging` | AI Asset Subcomponent M2M Staging | `sys_import_set_row` | 4 |  |  |
| `sn_ai_disc_ai_model_asset_staging` | AI Model Asset Staging | `sys_import_set_row` | 10 |  |  |
| `sn_ai_disc_ai_model_usage` | AI Model Usage |  | 12 | `ai_model`→`alm_ai_model_digital_asset` |  |
| `sn_ai_disc_ai_prompt_asset_staging` | AI Prompt Asset Staging | `sys_import_set_row` | 7 |  |  |
| `sn_ai_disc_ai_tool_asset_staging` | AI Tool Asset Staging | `sys_import_set_row` | 5 |  |  |
| `sn_ai_disc_ai_usage` | AI Agent Usage |  | 11 | `ai_system`→`alm_ai_system_digital_asset` |  |
| `sn_ai_disc_common_error_msgs_template` | AICT Discovery Error Messages Template |  | 13 |  |  |
| `sn_ai_disc_record_mutex` | AI Discovery NativeRecord Mutex |  | 9 |  |  |
| `sn_ai_disc_user_cost` | Per-User AI Asset Cost |  | 15 | `asset`→`alm_ai_digital_asset`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_ai_disc_user_usage` | Per-User AI Asset Usage |  | 14 | `asset`→`alm_ai_digital_asset`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_ai_discovery_data_execution` | AI Data Execution |  | 13 | `ai_discovery_data_source`→`sn_ai_discovery_data_source` |  |
| `sn_ai_discovery_data_source` | AI Data Source | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `alias`→`sys_alias`, `source_configuration`→`sn_ai_discovery_data_source_configuration` |  |
| `sn_ai_discovery_data_source_configuration` | AI Data Source Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `sub_flow`→`sys_hub_flow`, `usage_sub_flow`→`sys_hub_flow` |  |

## AI Service Graph Connector for Amazon

29 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_ai_disc_aws_sgc_agentcore_ai_system` | SG-AWS AgentCore AI Agents | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_agentcore_ai_tool` | SG-AWS AgentCore AI Tools | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_agentcore_ai_usage` | SG-AWS AgentCore AI Agents Usage | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_agentcore_m2m_stage` | AWS AgentCore M2M Stage |  | 10 |  |  |
| `sn_ai_disc_aws_sgc_agentcore_m2m_stage0000` | AWS AgentCore M2M Stage |  | 10 |  |  |
| `sn_ai_disc_aws_sgc_agentcore_m2m_stage0001` | AWS AgentCore M2M Stage |  | 10 |  |  |
| `sn_ai_disc_aws_sgc_agentcore_m2m_stage0002` | AWS AgentCore M2M Stage |  | 10 |  |  |
| `sn_ai_disc_aws_sgc_agentcore_m2m_stage0003` | AWS AgentCore M2M Stage |  | 10 |  |  |
| `sn_ai_disc_aws_sgc_agentcore_sbcomp_m2m` | AWS AgentCore AI System Subcomponent M2M | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_attachments` | AWS SGC Attachments |  | 6 |  |  |
| `sn_ai_disc_aws_sgc_aws_mapping` | AWS SGC mapping |  | 7 | `sn_cmdb_int_util_service_graph_connection`→`sn_cmdb_int_util_service_graph_connection` |  |
| `sn_ai_disc_aws_sgc_bedrock_addl_attr` | AWS Bedrock AI Asset Additional Attribute | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_bedrock_agent_alias` | AWS Bedrock Agent Alias |  | 9 | `ai_system_digital_asset_id`→`alm_ai_system_digital_asset` |  |
| `sn_ai_disc_aws_sgc_bedrock_ai_asset` | AWS Bedrock AI Asset | `sys_import_set_row` | 2 |  |  |
| `sn_ai_disc_aws_sgc_bedrock_ai_model` | AWS Bedrock AI Model | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_bedrock_ai_prompt` | AWS Bedrock AI Prompt | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_bedrock_ai_system` | AWS Bedrock AI System | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_bedrock_ai_tool` | AWS Bedrock AI Tool | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_bedrock_ai_usage` | AWS Bedrock AI Usage | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_bedrock_sbcomp_m2m` | AWS Bedrock AI System Subcomponent M2M | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_quick_ai_asset` | Amazon Quick AI Asset | `sys_import_set_row` | 4 |  |  |
| `sn_ai_disc_aws_sgc_quick_ai_prompt` | Amazon Quick AI Prompt | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_quick_ai_system` | Amazon Quick AI System | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_quick_ai_tool` | Amazon Quick AI Tool | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_quick_ai_usage` | AWS Quick AI Usage | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_quick_sbcomp_m2m` | Amazon Quick AI System Subcomponent M2M | `sys_import_set_row` | 1 |  |  |
| `sn_ai_disc_aws_sgc_rolesanywhere_credentials` | AWS Roles Anywhere Credentials | `discovery_credentials` | 7 | `keystore`→`sys_certificate` |  |
| `sn_ai_disc_aws_sgc_sg_awsac_connections` | SG-AWS AgentCore Service Graph Connections | `sn_cmdb_int_util_service_graph_connection` | 1 |  |  |
| `sn_ai_disc_aws_sgc_sg_awssagemaker_model` | AWS SageMaker AI Model | `sys_import_set_row` | 1 |  |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
