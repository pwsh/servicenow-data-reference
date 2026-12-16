---
plugin: enterprise-architecture
title: "Enterprise Architecture"
plugin_id: "com.snc.apm"
kind: plugin
labels: ["Enterprise Architecture", "Technology Portfolio Management"]
export: instance-planning
release: brazil
doc_type: plugin
---

# Enterprise Architecture

Keeps the list of business applications under review: what they are worth, what they cost and how risky their technology is. Architects and portfolio managers use it to decide which applications to keep, move or retire. Technology Portfolio Management adds vendor lifecycle dates and a monthly risk score.

## What it adds

- Indicators, scoring profiles and scores per fiscal period for business applications and business capabilities.
- Categories and families that sort business applications.
- Links from application services to the software and hardware models they run on, with a risk level for each step up to the business application.
- Lifecycle dates per technology (end of support, extended support and life) and a numeric risk score per month, from Technology Portfolio Management.
- Data domains for information objects, and stored architecture documents.
- Columns on cmdb_ci_business_app for the scoring profile, planned disposition, portfolio and migration target.

## Install and dependencies

- Name: Enterprise Architecture (`com.snc.apm`)
- Kind: plugin, version 1.0.0
- Checked in export `instance-planning`.
- Installed with it: Technology Portfolio Management (store app sn_apm_tpm) 1.12.1, installed afterwards
- Packages (`sys_package` names used in `plugin` tags): Enterprise Architecture, Technology Portfolio Management
- Requires:
  - Fiscal Calendar (com.snc.fiscal_calendar)
  - Tree map (com.snc.treemap)
  - com.snc.sp_workbench_widgets
  - com.snc.apm.business_planner
  - com.snc.pa.apm
  - com.snc.demand_core
  - com.snc.platform_document_management
  - A Software Asset Management plugin, for software lifecycle dates

## License

The docs describe the technology app as a purchase from the ServiceNow Store. License terms were not checked.

## On the developer instance (PDI)

- Both parts were installed with demo data on the checked developer instance on 2026-12-16.
- Row counts after the install: 87 business applications, 156 business capabilities, 740 total scores, 6440 indicator scores, 83 application risk levels, 11 technology lifecycles and 17 technology risk scores.
- The separate plugin for the Technology Reference Model (com.snc.apm_trm) was inactive.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`apm_app_score`](../tables/apm_app_score.md) | Total score of one application or capability in one period. | Calculated by the system (inferred). |
| [`apm_app_indicator_score`](../tables/apm_app_indicator_score.md) | Score on one indicator in one period. | Calculated by the system. The docs also mention making the scores again on demand. |
| [`apm_application_profile`](../tables/apm_application_profile.md) | One named set of indicators with weights. | Enterprise Architecture administrators. |
| [`apm_metric`](../tables/apm_metric.md) | Definition of one indicator. | Enterprise Architecture administrators. |
| [`sn_apm_tpm_business_application_risk`](../tables/sn_apm_tpm_business_application_risk.md) | Technology risk level of one application. | The risk calculation. |
| [`sn_apm_tpm_service_software_model`](../tables/sn_apm_tpm_service_software_model.md) | One software model used by one application service. | Suggested by the system or added by users (inferred from the columns). |
| [`sn_apm_tpm_technology_lifecycle`](../tables/sn_apm_tpm_technology_lifecycle.md) | One technology with its lifecycle dates. | A scheduled job that reads lifecycle data for software and hardware. |
| [`sn_apm_tpm_technology_risk`](../tables/sn_apm_tpm_technology_risk.md) | Risk score of an application, service, product or model in one month. | A scheduled job for technology risk. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`apm_app_indicator_score`](../tables/apm_app_indicator_score.md) | Indicator Score |  | yes | One score of one item on one indicator in one fiscal period. |
| [`apm_app_score`](../tables/apm_app_score.md) | CI Score |  | yes | One total score of a business application or business capability per fiscal period. |
| [`apm_application_profile`](../tables/apm_application_profile.md) | Profile |  | yes | A scoring profile: a named set of indicators with weights. |
| [`apm_application_profile_indicator`](../tables/apm_application_profile_indicator.md) | Profile Indicator |  | yes | One indicator in one scoring profile, with its weight. The bridge between scores, indicators and profiles. |
| [`apm_metric`](../tables/apm_metric.md) | Indicator | [`treemap_metric`](../tables/treemap_metric.md) | yes | An indicator that measures business applications or capabilities, for example cost, quality or technical risk. |
| [`sn_apm_tpm_business_application_risk`](../tables/sn_apm_tpm_business_application_risk.md) | Business Application Risk |  | yes | Current technology risk level of a business application, as low, moderate, high or not assessed. |
| [`sn_apm_tpm_discovered_technology`](../tables/sn_apm_tpm_discovered_technology.md) | TLM Discovered Technology |  | yes | One technology found for an application and service, with the CI it is installed on and a link to its lifecycle. |
| [`sn_apm_tpm_service_software_model`](../tables/sn_apm_tpm_service_software_model.md) | Application Service Software Model |  | yes | Links an application service to a software model and version it runs on. |
| [`sn_apm_tpm_technology_lifecycle`](../tables/sn_apm_tpm_technology_lifecycle.md) | TLM Technology Lifecycle |  | yes | One technology (a software product version or a hardware model) with its vendor lifecycle dates. |
| [`sn_apm_tpm_technology_risk`](../tables/sn_apm_tpm_technology_risk.md) | TLM Technology Risk |  | yes | Lifecycle risk score per month of a business application, an application service, a software product or a hardware model. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [enterprise-architecture-catalog.md](enterprise-architecture-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Enterprise Architecture | 31 | 287 | [`apm_app_indicator_score`](../tables/apm_app_indicator_score.md), [`apm_app_score`](../tables/apm_app_score.md), [`apm_application_profile`](../tables/apm_application_profile.md), [`apm_application_profile_indicator`](../tables/apm_application_profile_indicator.md), [`apm_metric`](../tables/apm_metric.md), [`sn_apm_tpm_business_application_risk`](../tables/sn_apm_tpm_business_application_risk.md), [`sn_apm_tpm_service_software_model`](../tables/sn_apm_tpm_service_software_model.md) |
| Technology Portfolio Management | 7 | 98 | [`sn_apm_tpm_discovered_technology`](../tables/sn_apm_tpm_discovered_technology.md), [`sn_apm_tpm_technology_lifecycle`](../tables/sn_apm_tpm_technology_lifecycle.md), [`sn_apm_tpm_technology_risk`](../tables/sn_apm_tpm_technology_risk.md) |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `accessibility_level` | Accessibility level | string |  | Accessibility rating of the application, from A to AAA. |
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `apm_application_family` | Application family | reference | `apm_application_family` | Set of related applications. |
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `apm_application_profile` | Application scoring profile | reference | [`apm_application_profile`](../tables/apm_application_profile.md) | Scoring profile that decides which indicators and weights apply. Empty means no profile is set. |
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `application_category` | Application category | reference | `apm_application_category` | Purpose or function category for rationalization. |
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `migration_strategy` | Migration Strategy | string |  | How the application will be moved. Only meaningful when the planned disposition is Migrate. |
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `planned_disposition` | Planned disposition | string |  | Invest, sustain, migrate, retire style decision. |
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `portfolio` | Portfolio | reference | [`pm_portfolio`](../tables/pm_portfolio.md) | Portfolio the application belongs to. |
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `reasoning` | Reasoning | string |  | Why this planned disposition was chosen. |
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `target_business_app` | Target Business Application | reference | [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | Application this one moves to in a migration. |
| [`cmdb_ci_information_object`](../tables/cmdb_ci_information_object.md) | `sn_apm_data_domain` | Data domain | reference | `sn_apm_data_domain` | Subject area the information belongs to. |
| [`dmn_demand`](../tables/dmn_demand.md) | `apm_idea_action` | Action | reference | `apm_idea_action` | Enterprise Architecture action linked to the demand (inferred from the reference). |
| [`pm_project`](../tables/pm_project.md) | `apm_idea_action` | Action | reference | `apm_idea_action` | Enterprise Architecture action linked to the project (inferred from the reference). |
| [`task`](../tables/task.md) | `cmdb_ci_business_app` | Business Application | reference | [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | Business application the task is about. Several per task are kept in task_cmdb_ci_business_app. |

## Choices added

_None found._

## Columns of the new tables

### [`apm_app_indicator_score`](../tables/apm_app_indicator_score.md) Indicator Score

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `apm_application_profile_indicator` | Indicator | reference | [`apm_application_profile_indicator`](../tables/apm_application_profile_indicator.md) | Profile indicator that was scored. Leads to both the indicator and the scoring profile. |
| `application_weight` | Application weight | float |  | Raw measured value of the item for this indicator, before normalizing (inferred from the docs on technology risk). |
| `cmdb_ci_business_app` | Configuration Item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Item that was scored. Points to cmdb_ci, so it may also be a business capability. |
| `fiscal_period` | Fiscal period | reference | [`fiscal_period`](../tables/fiscal_period.md) | Period the indicator score belongs to. |
| `indicator_score` | Indicator score | float |  | Score of the item on this indicator in the period. |
| `max_weight` | Target maximum | float |  | Upper target value used for the scale when the score was made. |
| `min_weight` | Target minimum | float |  | Lower target value used for the scale when the score was made. |
| `normalized_value` | Normalized value | float |  | Raw value converted to a common scale, so that different indicators can be compared. |
| `total_weight` | Total weight | float |  | Total weight used in the calculation. How it is formed is not documented in the pages read. |
| `valid_from` | Valid from | glide_date |  | First day the score is valid. |
| `valid_to` | Valid to | glide_date |  | Last day the score is valid. |

### [`apm_app_score`](../tables/apm_app_score.md) CI Score

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `application_score` | Score | float |  | Overall score of the item in this fiscal period, built from its weighted indicator scores. |
| `cmdb_ci_business_app` | Configuration Item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Item that was scored. Despite the column name it points to cmdb_ci, so it may also be a business capability. |
| `fiscal_period` | Fiscal period | reference | [`fiscal_period`](../tables/fiscal_period.md) | Period the score is valid for. Filter on one period and one period type. |

### [`apm_application_profile`](../tables/apm_application_profile.md) Profile

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ci_class` | CI Class | string |  | Kind of item the profile scores: business application or business capability. |
| `description` | Description | string |  | Explanation of what the profile is for. |
| `name` | Name | string |  | Name of the scoring profile. |
| `realign_weights` | Realign Weightage | boolean |  | True if indicator weights are adjusted again (inferred from the label). When this happens is not documented in the pages read. |

### [`apm_application_profile_indicator`](../tables/apm_application_profile_indicator.md) Profile Indicator

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `apm_application_profile` | Profile | reference | [`apm_application_profile`](../tables/apm_application_profile.md) | Scoring profile the indicator belongs to. |
| `apm_metric` | Indicator | reference | [`apm_metric`](../tables/apm_metric.md) | The indicator. Join here for its name. |
| `evaluate_profile_applications` | Evaluate With In Scoring Profile Applications | boolean |  | Whether scores are worked out against the other applications of the same profile (inferred from the label). |
| `use_in_app_score_calc` | Used in CI score calculation | boolean |  | True if the indicator counts toward the total score. |
| `weightage` | Weightage | float |  | Weight of the indicator in the total. Compare only within one profile. |

### [`apm_metric`](../tables/apm_metric.md) Indicator

Extends [`treemap_metric`](../tables/treemap_metric.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `asmt_metric_category` | Assessment Metric Category | reference | `asmt_metric_category` | Assessment category that supplies the value when the indicator comes from an assessment. |
| `asmt_metric_type` | Assessment Metric Type | reference | [`asmt_metric_type`](../tables/asmt_metric_type.md) | Assessment type that supplies the value when the indicator comes from an assessment. |
| `ci_class` | CI Class | string |  | Class of item the indicator measures, such as business application or business capability. |
| `condition` | Condition | string |  | Filter that limits which records count for the indicator. |
| `consider_absolute_values` | Consider Absolute Values | boolean |  | True if plain values are used without scaling (inferred from the label). |
| `consolidate_field` | Consolidation Field | field_name |  | Source field whose values are combined into one value per fiscal period. |
| `consolidation_type` | Consolidation | string |  | How several source values become one: sum, average, minimum or maximum. |
| `frequency` | Frequency | string |  | Length of the fiscal period for which scores are made. |
| `max_weight` | Target maximum | float |  | Upper target value, the top of the scoring scale. |
| `min_weight` | Target minimum | float |  | Lower target value, the bottom of the scoring scale. |
| `normalization_script` | Normalization script | script |  | Technical script that converts the raw value to the common scale. |

### [`sn_apm_tpm_business_application_risk`](../tables/sn_apm_tpm_business_application_risk.md) Business Application Risk

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cmdb_ci_business_app` | Business Application | reference | [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | Business application the risk level is about. Join here for owner, department and criticality. |
| `risk` | Risk | string |  | Current technology risk level. NA means not assessed, which is not the same as low. |

### [`sn_apm_tpm_discovered_technology`](../tables/sn_apm_tpm_discovered_technology.md) TLM Discovered Technology

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `business_application` | Business application | reference | [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | Business application that uses the technology. Can be empty. |
| `business_service` | Application service | reference | [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Application service that uses the technology. |
| `description` | Description | string |  | Text describing the technology. |
| `discovered_model` | Discovered model | reference | `cmdb_sam_sw_discovery_model` | Normalized software that was found. Used for software rows. |
| `hardware_model` | Product model | reference | [`cmdb_model`](../tables/cmdb_model.md) | Hardware product model. Used for hardware rows. |
| `installed_on` | Server | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Device on which it was found. |
| `number` | Number | string |  | Number of the record. |
| `run_id` | Run ID | GUID |  | Technical ID of the analysis run that wrote the row. |
| `technology_lifecycle` | TLM technology lifecycle | reference | [`sn_apm_tpm_technology_lifecycle`](../tables/sn_apm_tpm_technology_lifecycle.md) | Lifecycle record with the support and end of life dates. |
| `type` | Type | choice |  | Whether the row is about software or hardware. |

### [`sn_apm_tpm_service_software_model`](../tables/sn_apm_tpm_service_software_model.md) Application Service Software Model

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `business_service` | Application Service | reference | [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Application service that runs the software, not the business application itself. |
| `full_version` | Lifecycle Full Version | string |  | Full version of the software, used to find its lifecycle dates. |
| `ignore_risk` | Ignore Technical Risk | boolean |  | True if this software is left out of the risk calculation. Exclude or flag these rows in risk reports. |
| `primary_model` | Primary Software Model | boolean |  | True for the main software model of the application service. |
| `software_model` | Software Model | reference | [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Software model the application service uses. |
| `system_suggested` | System Suggested | boolean |  | True if the system proposed the link, false if a person added it (inferred). |

### [`sn_apm_tpm_technology_lifecycle`](../tables/sn_apm_tpm_technology_lifecycle.md) TLM Technology Lifecycle

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `description` | Description | string |  | Text that names the technology. Used as display value. |
| `discovered_model` | Discovered model | reference | `cmdb_sam_sw_discovery_model` | Software discovery model the product was recognized from. Only for software (inferred). |
| `earliest_lifecycle_date` | Earliest lifecycle date | glide_date |  | Earliest of the known lifecycle dates of the technology (inferred from the label). |
| `eoes_date` | End of extended support date | glide_date |  | Day on which extended vendor support ends. |
| `eol_date` | End of life date | glide_date |  | Day on which the product reaches end of life. |
| `eos_date` | End of support date | glide_date |  | Day on which regular vendor support ends. Often the first date to report on. |
| `ga_date` | GA date | glide_date |  | Day the product became generally available. |
| `hardware_lifecycles` | Hardware lifecycles | glide_list | `cmdb_hardware_model_lifecycle` | Hardware lifecycle records behind the dates. List of sys_ids. |
| `hardware_model` | Product model | reference | [`cmdb_model`](../tables/cmdb_model.md) | Product model, filled for hardware (inferred from the column name). |
| `match_exceptions` | Exception | integer |  | Exception marker from matching the product to lifecycle data. Its numbers are not documented in the pages read. |
| `match_notes` | Match notes | string |  | Explanation of how the lifecycle data was matched. |
| `match_status` | Match status | string |  | Outcome of matching the product to lifecycle data. |
| `product_edition` | Product edition | string |  | Edition of the software product. |
| `product_full_version` | Product full version | string |  | Complete version number of the software product. |
| `product_version` | Product version | string |  | Short version of the software product. |
| `run_id` | Run ID | GUID |  | Technical identifier of the job run that wrote the row. |
| `software_lifecycles` | Software lifecycles | glide_list | `sam_sw_product_lifecycle` | Software lifecycle records behind the dates. List of sys_ids. |
| `software_product` | Software product | reference | `samp_sw_product` | Software product in Software Asset Management. Only for software. |
| `trm_risk` | TRM risk | string |  | Risk that comes from the Technology Reference Model, the list of approved products (inferred). |
| `type` | Type | string |  | Whether the technology is hardware or software. |
| `type_model_product` | Composite unique key | string |  | Technical key, probably made of type, model and product. Keeps rows unique. |

### [`sn_apm_tpm_technology_risk`](../tables/sn_apm_tpm_technology_risk.md) TLM Technology Risk

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `fiscal_period` | Fiscal period | reference | [`fiscal_period`](../tables/fiscal_period.md) | Month the risk score is for. Filter on one month. |
| `product_edition` | Product edition | string |  | Edition, for rows about a software product (inferred). |
| `product_version` | Product version | string |  | Version, for rows about a software product (inferred). |
| `risk_score` | Risk score | integer |  | Lifecycle risk score. A product or model has at most 100. Services and applications are sums and can be higher. |
| `table_name` | Table Name | table_name |  | Table of the scored record. Use it to separate applications, services, products and models. |
| `technology` | Technology | document_id |  | The scored record itself. Holds a sys_id from the table in table_name. |

## Notes for models

- Score path: apm_app_score (total), apm_app_indicator_score (detail), apm_application_profile_indicator (weight), then apm_metric (indicator) and apm_application_profile (profile).
- End-of-life risk per business application: sn_apm_tpm_technology_risk for a score per month, sn_apm_tpm_business_application_risk for a simple level.
- Business applications and capabilities themselves are CMDB tables, not tables of this plugin.
- The docs use the newer name Technology Lifecycle Management for the store app. The instance still lists it under the old name.
- The docs also list tables of the Enterprise Architecture Workspace (prefixes sn_apm_ws_ and sn_apm_trm_). They were not found on the checked instance.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-with-eaw.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-tables.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-tpm.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-install-tpm.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-technology-risk-calc.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-schedule-job-generate-tpm-risk.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-create-indicator.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-attach-profile-indicators-with-application-scoring-profiles.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-capabilities.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
