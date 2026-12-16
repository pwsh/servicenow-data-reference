---
table: apm_app_indicator_score
label: "Indicator Score"
extends: null
ancestors: []
group: portfolio
display_field: null
release: brazil
kind: table
availability: plugin (Enterprise Architecture)
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-attach-profile-indicators-with-application-scoring-profiles.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-with-eaw.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-schedule-job-generate-tpm-risk.html
---

# Indicator Score [`apm_app_indicator_score`]

> **Plugin table:** created by the **[Enterprise Architecture](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** One score of one item on one indicator in one fiscal period. Use it to explain why a total application score is high or low.

- Table name: `apm_app_indicator_score`  |  Label: Indicator Score  |  Release: Brazil
- Class chain: `apm_app_indicator_score`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `apm_app_indicator_score`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `apm_application_profile_indicator` | Indicator | reference | `apm_application_profile_indicator` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Profile indicator that was scored. Leads to both the indicator and the scoring profile. |
| `application_weight` | Application weight | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Raw measured value of the item for this indicator, before normalizing (inferred from the docs on technology risk). |
| `cmdb_ci_business_app` | Configuration Item | reference | `cmdb_ci` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Item that was scored. Points to cmdb_ci, so it may also be a business capability. |
| `fiscal_period` | Fiscal period | reference | `fiscal_period` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Period the indicator score belongs to. |
| `indicator_score` | Indicator score | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Score of the item on this indicator in the period. |
| `max_weight` | Target maximum | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Upper target value used for the scale when the score was made. |
| `min_weight` | Target minimum | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Lower target value used for the scale when the score was made. |
| `normalized_value` | Normalized value | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Raw value converted to a common scale, so that different indicators can be compared. |
| `total_weight` | Total weight | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Total weight used in the calculation. How it is formed is not documented in the pages read. |
| `valid_from` | Valid from | glide_date |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | First day the score is valid. |
| `valid_to` | Valid to | glide_date |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Last day the score is valid. |

## Inherited columns available on `apm_app_indicator_score`

These come from parent classes (or are platform system fields) and can be queried directly on `apm_app_indicator_score`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `apm_app_indicator_score` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `apm_application_profile_indicator` | `apm_application_profile_indicator` | `apm_application_profile_indicator.?` |
| `cmdb_ci_business_app` | `cmdb_ci` | `cmdb_ci_business_app.name` |
| `fiscal_period` | `fiscal_period` | `fiscal_period.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `apm_application_profile_indicator` — via apm_app_indicator_score.apm_application_profile_indicator -> apm_application_profile_indicator. Bridge to the indicator and the profile
- `cmdb_ci_business_app` — via apm_app_indicator_score.cmdb_ci_business_app -> cmdb_ci_business_app. Application that was scored (the column is typed as cmdb_ci)
- `fiscal_period` — via apm_app_indicator_score.fiscal_period -> fiscal_period. Period of the score

## Notes for models

- To get the indicator name, go through apm_application_profile_indicator (not curated): its apm_metric column points to the indicator, its apm_application_profile column to the profile, and weightage holds the weight.
- The same indicator can be in several profiles with different weights, so group by profile before you compare.
- use_in_app_score_calc on the profile indicator tells whether it counts toward the total in apm_app_score (inferred from the name).
- Many rows per application: one per indicator and period. Always filter on fiscal_period.
- Look at direction on the indicator (inherited from treemap_metric) to know whether a low raw value is good.
- For the technology lifecycle risk indicator, application_weight takes the risk score of the application, the same number as in sn_apm_tpm_technology_risk.
- The checked instance has 6440 rows, installed with demo data.
- Instance check: plugin: Not on a base instance; created by the Enterprise Architecture plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-attach-profile-indicators-with-application-scoring-profiles.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-with-eaw.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-schedule-job-generate-tpm-risk.html
