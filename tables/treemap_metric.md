---
table: treemap_metric
label: "Treemap Indicator"
extends: null
ancestors: []
group: portfolio
display_field: name
release: brazil
kind: table
availability: plugin (Tree map)
sources:
---

# Treemap Indicator [`treemap_metric`]

> **Plugin table:** created by the **[Tree map](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** Definition of a measure shown in a treemap. Parent table of the Enterprise Architecture indicators in apm_metric.

- Table name: `treemap_metric`  |  Label: Treemap Indicator  |  Release: Brazil
- Class chain: `treemap_metric`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `apm_metric`

## Columns defined on `treemap_metric`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | False if the indicator is no longer offered. |
| `automatic_refresh_interval` | Automatic refresh interval | string (choice) |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Seconds between automatic refreshes of the treemap. 0 means no refresh. |
| `click_through_url_script` | Click through URL script | script |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Technical script that creates the link opened from a tile. |
| `custom_script` | Custom script | script |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Technical script that returns the data when the source is a custom script. |
| `data_source` | Data source | string (choice) |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Where the values come from: Performance Analytics, a script or a table query. |
| `default_breakdown` | Default breakdown | reference | `pa_breakdowns` | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Breakdown shown first when the data comes from Performance Analytics. |
| `dimension` | Category | reference | `treemap_dimension` | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Category the indicator is grouped under. |
| `direction` | Direction | string (choice) |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Whether a high value or a low value is good. Check this before ranking scores. |
| `name` | Name | translated_text |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Name of the indicator. Text can be translated. |
| `order` | Order | integer |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Sort position in the list of indicators. |
| `query_aggregate_field` | Aggregate field | field_name |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Field that is summed or averaged when the source is a table query. |
| `query_aggregate_type` | Aggregate type | string (choice) |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Calculation applied to the queried rows, such as count or sum. |
| `query_conditions` | Query conditions | conditions |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Filter applied to the query table. |
| `query_group_by` | Group by | field_name |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Field that splits the queried rows into tiles. |
| `query_table` | Query table | table_name |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Table the values are read from when the source is a query. |
| `result_limit` | Result limit | integer |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Largest number of tiles shown. |
| `result_precision` | Result precision | integer |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Number of decimals shown. |
| `short_description` | Short description | string |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Short text used as a heading. |
| `source_pa_indicator` | Indicator | reference | `pa_indicators` | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Performance Analytics indicator that supplies the values. Empty for other sources. |
| `unit` | Unit | reference | `pa_units` | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Unit of the values, for example a currency or a percentage. |
| `url_navigation_type` | Click through URL navigation type | string (choice) |  | instance, plugin: [Tree map](../plugins/features-active-by-default.md) | Where the link of a tile opens: new window, same window or dialog. |

## Inherited columns available on `treemap_metric`

These come from parent classes (or are platform system fields) and can be queried directly on `treemap_metric`.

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

### Choice values for `treemap_metric.automatic_refresh_interval`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Off |
| `300` | 5 minutes |
| `900` | 15 minutes |
| `1800` | 30 minutes |
| `3600` | 1 hour |

### Choice values for `treemap_metric.data_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `pa` | Performance Analytics |
| `script` | Custom Script |
| `condition` | Query Condition |

### Choice values for `treemap_metric.direction`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `maximize` | Maximize |
| `minimize` | Minimize |

### Choice values for `treemap_metric.query_aggregate_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `SUM` | SUM |
| `COUNT` | COUNT |
| `AVG` | AVG |
| `MIN` | MIN |
| `MAX` | MAX |

### Choice values for `treemap_metric.url_navigation_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `window` | New Window |
| `current` | Current Window |
| `modal` | Modal Dialog |

## Outgoing references from `treemap_metric` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `default_breakdown` | `pa_breakdowns` | `default_breakdown.name` |
| `dimension` | `treemap_dimension` | `dimension.?` |
| `source_pa_indicator` | `pa_indicators` | `source_pa_indicator.name` |
| `unit` | `pa_units` | `unit.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `apm_metric` — via apm_metric.sys_id -> treemap_metric. Child table for Enterprise Architecture
- `pa_indicators` — via treemap_metric.source_pa_indicator -> pa_indicators. Source of the values
- `pa_breakdowns` — via treemap_metric.default_breakdown -> pa_breakdowns. Breakdown shown first

## Notes for models

- Holds definitions only. The scores are in apm_app_indicator_score or in Performance Analytics.
- Which columns are filled depends on data_source: query columns for a condition, source_pa_indicator for Performance Analytics, custom_script for a script.
- The checked instance has 21 rows, of which 17 belong to apm_metric.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

