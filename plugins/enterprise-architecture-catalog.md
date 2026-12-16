---
plugin: enterprise-architecture
title: "Enterprise Architecture"
plugin_id: "com.snc.apm"
kind: plugin
labels: ["Enterprise Architecture", "Technology Portfolio Management"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Enterprise Architecture: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [enterprise-architecture.md](enterprise-architecture.md).

## Enterprise Architecture

31 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`apm_app_indicator_score`](../tables/apm_app_indicator_score.md) | Indicator Score |  | 17 | `apm_application_profile_indicator`→[`apm_application_profile_indicator`](../tables/apm_application_profile_indicator.md), `cmdb_ci_business_app`→[`cmdb_ci`](../tables/cmdb_ci.md), `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md) | One score of one item on one indicator in one fiscal period. |
| [`apm_app_score`](../tables/apm_app_score.md) | CI Score |  | 9 | `cmdb_ci_business_app`→[`cmdb_ci`](../tables/cmdb_ci.md), `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md) | One total score of a business application or business capability per fiscal period. |
| `apm_application_category` | Application Category |  | 9 | `apm_application_category_group`→`apm_application_category_group` | Purpose categories for business applications. |
| `apm_application_category_group` | Application Category Group |  | 8 |  | Groups of application categories. |
| `apm_application_family` | Application Family |  | 8 |  | Families of related applications. |
| [`apm_application_profile`](../tables/apm_application_profile.md) | Profile |  | 10 |  | A scoring profile: a named set of indicators with weights. |
| [`apm_application_profile_indicator`](../tables/apm_application_profile_indicator.md) | Profile Indicator |  | 11 | `apm_application_profile`→[`apm_application_profile`](../tables/apm_application_profile.md), `apm_metric`→[`apm_metric`](../tables/apm_metric.md) | One indicator in one scoring profile, with its weight. The bridge between scores, indicators and profiles. |
| `apm_bubble_chart` | Application Bubble Chart | [`sys_metadata`](../tables/sys_metadata.md) | 18 | `x_indicator`→[`apm_metric`](../tables/apm_metric.md), `y_indicator`→[`apm_metric`](../tables/apm_metric.md), `z_indicator`→[`apm_metric`](../tables/apm_metric.md) | Settings of the application bubble charts. |
| `apm_capability_map_instance` | Capability Map Instance | `sp_instance` | 8 | `cmdb_rel_type`→[`cmdb_rel_type`](../tables/cmdb_rel_type.md) |  |
| `apm_idea_action` | Demand Action | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  | Actions that projects and demands can refer to. |
| [`apm_metric`](../tables/apm_metric.md) | Indicator | [`treemap_metric`](../tables/treemap_metric.md) | 12 | `asmt_metric_category`→`asmt_metric_category`, `asmt_metric_type`→[`asmt_metric_type`](../tables/asmt_metric_type.md) | An indicator that measures business applications or capabilities, for example cost, quality or technical risk. |
| `apm_metric_dependency` | Indicator Dependency |  | 8 | `child`→[`apm_metric`](../tables/apm_metric.md), `parent`→[`apm_metric`](../tables/apm_metric.md) | Parent and child links between indicators. |
| `sn_apm_architectural_artifact` | Architectural Artifact | `ds_document` | 2 | `approved_version`→`sn_apm_architectural_version`, `architectural_category`→`sn_apm_architectural_category` | Architecture documents and diagrams. |
| `sn_apm_architectural_category` | Architectural Category |  | 8 | `parent_category`→`sn_apm_architectural_category` |  |
| `sn_apm_architectural_version` | Architectural Artifact Version | `ds_document_version` | 3 |  |  |
| `sn_apm_blacklisted_relationship` | Blacklisted Relationship |  | 8 | `cmdb_relationship_type`→[`cmdb_rel_type`](../tables/cmdb_rel_type.md) |  |
| `sn_apm_business_service_hardware` | Map Application Service To Hardware |  | 8 | `cmdb_ci_hardware`→[`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md), `cmdb_ci_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Links an application service to a hardware CI. |
| `sn_apm_data_domain` | Data Domain |  | 10 | `parent`→`sn_apm_data_domain` | Subject areas for information objects, as a tree. |
| `sn_apm_hardware_model_suggestion` | Hardware Model Suggestion |  | 11 | `cmdb_ci_hardware`→[`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md), `cmdb_sam_sw_discovery_model`→`cmdb_sam_sw_discovery_model`, `cmdb_sam_sw_install`→[`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md), `cmdb_software_product_model`→[`cmdb_software_product_model`](../tables/cmdb_software_product_model.md), `run_log_id`→`sn_apm_suggestion_engine_run_log` | Hardware models the system found, as proposals. |
| `sn_apm_related_entities` | Related Entities | `ds_document_references` | 0 |  |  |
| `sn_apm_service_software_model_suggestion` | Retrieved Software Models |  | 14 | `cmdb_ci_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `cmdb_software_product_model`→[`cmdb_software_product_model`](../tables/cmdb_software_product_model.md), `run_log_id`→`sn_apm_suggestion_engine_run_log` | Software models the system found for a service, as proposals. |
| `sn_apm_suggestion_engine_run_log` | Technology Models Retrieval Logs |  | 16 | `cmdb_ci_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `run_by`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_apm_tpm_app_service_hardware_model` | Application Service Hardware Models |  | 10 | `cmdb_ci_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `cmdb_hardware_product_model`→[`cmdb_hardware_product_model`](../tables/cmdb_hardware_product_model.md) | Hardware models an application service runs on. |
| [`sn_apm_tpm_business_application_risk`](../tables/sn_apm_tpm_business_application_risk.md) | Business Application Risk |  | 8 | `cmdb_ci_business_app`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | Current technology risk level of a business application, as low, moderate, high or not assessed. |
| `sn_apm_tpm_business_service_risk` | Application Service Risk |  | 8 | `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Technology risk level of an application service. |
| `sn_apm_tpm_hardware_model_risk` | Hardware Model Risk |  | 8 | `cmdb_hardware_product_model`→[`cmdb_hardware_product_model`](../tables/cmdb_hardware_product_model.md) | Risk level of a hardware model. |
| `sn_apm_tpm_hm_risk_param_score` | Hardware Risk Parameter Score |  | 9 | `hardware_model`→[`cmdb_hardware_product_model`](../tables/cmdb_hardware_product_model.md), `risk_parameter`→`sn_apm_tpm_risk_parameter` | The single risk factors behind the risk of a hardware model. |
| `sn_apm_tpm_risk_param_score` | Software Risk Parameter Score |  | 10 | `risk_parameter`→`sn_apm_tpm_risk_parameter`, `software_model`→[`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | The single risk factors behind the risk of a software model. |
| `sn_apm_tpm_risk_parameter` | Risk Parameter |  | 11 |  | List of risk factors, such as lifecycle stage and time left. |
| [`sn_apm_tpm_service_software_model`](../tables/sn_apm_tpm_service_software_model.md) | Application Service Software Model |  | 12 | `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `software_model`→[`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Links an application service to a software model and version it runs on. |
| `sn_apm_tpm_software_model_risk` | Software Model Risk |  | 9 | `software_model`→[`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Risk level of a software model and version. |

## Technology Portfolio Management

7 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`sn_apm_tpm_discovered_technology`](../tables/sn_apm_tpm_discovered_technology.md) | TLM Discovered Technology |  | 16 | `business_application`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `discovered_model`→`cmdb_sam_sw_discovery_model`, `hardware_model`→[`cmdb_model`](../tables/cmdb_model.md), `installed_on`→[`cmdb_ci`](../tables/cmdb_ci.md), `technology_lifecycle`→[`sn_apm_tpm_technology_lifecycle`](../tables/sn_apm_tpm_technology_lifecycle.md) | One technology found for an application and service, with the CI it is installed on and a link to its lifecycle. |
| `sn_apm_tpm_discovered_technology_run_log` | TLM Discovered Technology Run Log |  | 11 | `business_application`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Log of the job runs that refresh the technologies. |
| `sn_apm_tpm_server_discovered_models` | TLM Server Discovered Models |  | 9 |  |  |
| `sn_apm_tpm_tech_debt_reason_config` | TLM Tech Debt Reason Config |  | 11 |  |  |
| [`sn_apm_tpm_technology_lifecycle`](../tables/sn_apm_tpm_technology_lifecycle.md) | TLM Technology Lifecycle |  | 27 | `discovered_model`→`cmdb_sam_sw_discovery_model`, `hardware_lifecycles`→`cmdb_hardware_model_lifecycle`, `hardware_model`→[`cmdb_model`](../tables/cmdb_model.md), `software_lifecycles`→`sam_sw_product_lifecycle`, `software_product`→`samp_sw_product` | One technology (a software product version or a hardware model) with its vendor lifecycle dates. |
| `sn_apm_tpm_technology_lifecycle_exception` | TLM Technology Lifecycle Exception |  | 13 | `lifecycles`→`sam_sw_product_lifecycle`, `technology_lifecycle`→[`sn_apm_tpm_technology_lifecycle`](../tables/sn_apm_tpm_technology_lifecycle.md) | Lifecycle dates that were estimated or not found and need a check. |
| [`sn_apm_tpm_technology_risk`](../tables/sn_apm_tpm_technology_risk.md) | TLM Technology Risk |  | 11 | `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md) | Lifecycle risk score per month of a business application, an application service, a software product or a hardware model. |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
