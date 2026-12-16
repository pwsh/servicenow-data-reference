---
table: apm_metric
label: "Indicator"
extends: treemap_metric
ancestors: [treemap_metric]
group: portfolio
display_field: name
release: brazil
kind: table
availability: plugin (Enterprise Architecture)
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-create-indicator.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-setup-indicators.html
---

# Indicator [`apm_metric`]

> **Plugin table:** created by the **[Enterprise Architecture](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** An indicator that measures business applications or capabilities, for example cost, quality or technical risk. It defines the source of the value and the scale.

- Table name: `apm_metric`  |  Label: Indicator  |  Release: Brazil
- Class chain: `apm_metric` → `treemap_metric`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `apm_metric`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `asmt_metric_category` | Assessment Metric Category | reference | `asmt_metric_category` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Assessment category that supplies the value when the indicator comes from an assessment. |
| `asmt_metric_type` | Assessment Metric Type | reference | `asmt_metric_type` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Assessment type that supplies the value when the indicator comes from an assessment. |
| `ci_class` | CI Class | string (choice) |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Class of item the indicator measures, such as business application or business capability. |
| `condition` | Condition | string |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Filter that limits which records count for the indicator. |
| `consider_absolute_values` | Consider Absolute Values | boolean |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | True if plain values are used without scaling (inferred from the label). |
| `consolidate_field` | Consolidation Field | field_name |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Source field whose values are combined into one value per fiscal period. |
| `consolidation_type` | Consolidation | string (choice) |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | How several source values become one: sum, average, minimum or maximum. |
| `frequency` | Frequency | string (choice) |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Length of the fiscal period for which scores are made. |
| `max_weight` | Target maximum | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Upper target value, the top of the scoring scale. |
| `min_weight` | Target minimum | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Lower target value, the bottom of the scoring scale. |
| `normalization_script` | Normalization script | script |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Technical script that converts the raw value to the common scale. |

## Inherited columns available on `apm_metric`

These come from parent classes (or are platform system fields) and can be queried directly on `apm_metric`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `active` | boolean |  | `treemap_metric` |
| `automatic_refresh_interval` | string |  | `treemap_metric` |
| `click_through_url_script` | script |  | `treemap_metric` |
| `custom_script` | script |  | `treemap_metric` |
| `data_source` | string |  | `treemap_metric` |
| `default_breakdown` | reference | `pa_breakdowns` | `treemap_metric` |
| `dimension` | reference | `treemap_dimension` | `treemap_metric` |
| `direction` | string |  | `treemap_metric` |
| `name` | translated_text |  | `treemap_metric` |
| `order` | integer |  | `treemap_metric` |
| `query_aggregate_field` | field_name |  | `treemap_metric` |
| `query_aggregate_type` | string |  | `treemap_metric` |
| `query_conditions` | conditions |  | `treemap_metric` |
| `query_group_by` | field_name |  | `treemap_metric` |
| `query_table` | table_name |  | `treemap_metric` |
| `result_limit` | integer |  | `treemap_metric` |
| `result_precision` | integer |  | `treemap_metric` |
| `short_description` | string |  | `treemap_metric` |
| `source_pa_indicator` | reference | `pa_indicators` | `treemap_metric` |
| `unit` | reference | `pa_units` | `treemap_metric` |
| `url_navigation_type` | string |  | `treemap_metric` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `apm_metric.consolidation_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `SUM` | Sum |
| `AVG` | Average |
| `MIN` | Minimum |
| `MAX` | Maximum |

### Choice values for `apm_metric.frequency`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `daily` | Daily |
| `month` | Month |
| `quarter` | Quarter |
| `year` | Year |
| `445quarter` | Quarter |
| `445period` | Period |
| `quadweek` | Period |

## Outgoing references from `apm_metric` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `asmt_metric_category` | `asmt_metric_category` | `asmt_metric_category.?` |
| `asmt_metric_type` | `asmt_metric_type` | `asmt_metric_type.name` |
| `default_breakdown` | `pa_breakdowns` | `default_breakdown.name` |
| `dimension` | `treemap_dimension` | `dimension.?` |
| `source_pa_indicator` | `pa_indicators` | `source_pa_indicator.name` |
| `unit` | `pa_units` | `unit.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `apm_metric` or its parents)

| From table | Column | Points at |
|---|---|---|
| `apm_application_profile_indicator` | `apm_metric` | `apm_metric` |

## Related tables and join paths

- `treemap_metric` — via apm_metric.sys_id -> treemap_metric. Parent table with name and direction
- `asmt_metric_type` — via apm_metric.asmt_metric_type -> asmt_metric_type. Assessment that supplies the value
- `pa_indicators` — via apm_metric.source_pa_indicator -> pa_indicators. Performance Analytics source

## Notes for models

- Extends treemap_metric: name, active, direction, unit and the query columns are stored on the parent.
- An indicator counts only through a scoring profile. Join apm_application_profile_indicator.apm_metric.
- Not a Performance Analytics indicator. If the values come from there, source_pa_indicator links to pa_indicators.
- The checked instance has 17 rows.
- Instance check: plugin: Not on a base instance; created by the Enterprise Architecture plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-create-indicator.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-setup-indicators.html
