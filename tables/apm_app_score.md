---
table: apm_app_score
label: "CI Score"
extends: null
ancestors: []
group: portfolio
display_field: null
release: brazil
kind: table
availability: plugin (Enterprise Architecture)
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-attach-profile-indicators-with-application-scoring-profiles.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-application-form.html
---

# CI Score [`apm_app_score`]

> **Plugin table:** created by the **[Enterprise Architecture](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** One total score of a business application or business capability per fiscal period. Use it to rank applications or show a trend.

- Table name: `apm_app_score`  |  Label: CI Score  |  Release: Brazil
- Class chain: `apm_app_score`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `apm_app_score`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `application_score` | Score | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Overall score of the item in this fiscal period, built from its weighted indicator scores. |
| `cmdb_ci_business_app` | Configuration Item | reference | `cmdb_ci` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Item that was scored. Despite the column name it points to cmdb_ci, so it may also be a business capability. |
| `fiscal_period` | Fiscal period | reference | `fiscal_period` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Period the score is valid for. Filter on one period and one period type. |

## Inherited columns available on `apm_app_score`

These come from parent classes (or are platform system fields) and can be queried directly on `apm_app_score`.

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

## Outgoing references from `apm_app_score` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cmdb_ci_business_app` | `cmdb_ci` | `cmdb_ci_business_app.name` |
| `fiscal_period` | `fiscal_period` | `fiscal_period.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_business_app` — via apm_app_score.cmdb_ci_business_app -> cmdb_ci_business_app. Application that was scored (the column is typed as cmdb_ci)
- `fiscal_period` — via apm_app_score.fiscal_period -> fiscal_period. Period of the score
- `apm_app_indicator_score` — via apm_app_indicator_score.cmdb_ci_business_app -> cmdb_ci. Same item and period give the scores behind the total

## Notes for models

- To explain a total, read apm_app_indicator_score for the same item and the same fiscal period.
- There seems to be one row per item and period (not checked). Take one period before you join to applications. fiscal_period.fiscal_type tells months, quarters and years apart. Do not mix them.
- The item column points to cmdb_ci. Join to cmdb_ci_business_app or cmdb_ci_business_capability on sys_id to keep one kind.
- The scoring profile is not stored here. For applications it is in cmdb_ci_business_app.apm_application_profile, which shows the current profile, not the one used at that time.
- The checked instance has 740 rows, installed with demo data.
- Instance check: plugin: Not on a base instance; created by the Enterprise Architecture plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-attach-profile-indicators-with-application-scoring-profiles.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-application-form.html
