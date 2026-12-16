---
table: pa_indicators
label: "Indicator"
extends: pa_indicators_definition
ancestors: [pa_indicators_definition, sys_metadata]
group: analytics
display_field: name
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/c_Indicators.html
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/automated-indicators.html
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/t_CreateAnAutomatedIndicator.html
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-data-flow.html
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-vs-reporting-pa.html
---

# Indicator [`pa_indicators`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** A Performance Analytics indicator (KPI), such as Number of open incidents. Collection jobs calculate its score at regular times, which builds a trend.

- Table name: `pa_indicators`  |  Label: Indicator  |  Release: Brazil
- Class chain: `pa_indicators` → `pa_indicators_definition` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_indicators`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `allow_multi_element_aggregation` | Allow aggregation of multiple breakdown element scores | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if scores of several breakdown elements may be added up. |
| `benchmarking` | Benchmarking indicator | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if it is a benchmarking indicator. |
| `collect_breakdown_matrix` | Collect breakdown matrix | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if scores are also collected for pairs of breakdowns. Those are in pa_scores_l2. |
| `collect_records` | Collect records | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if the record IDs behind each score are kept in pa_snapshots. |
| `contributor` | Contributor | reference | `sys_user` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Person responsible for supplying the score. |
| `cube` | Indicator source | reference | `pa_cubes` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Indicator source: the table and filter the score is calculated from. |
| `data_source` | Data source | reference | `sys_data_source` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Outside data source, for external indicators. |
| `default_aggregate` | Default time series | reference | `pa_aggregates` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Time series shown first, such as a 7-day average. |
| `default_chart_type` | Default chart type | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Chart type shown first. |
| `excluded_statistics` | Excluded Statistics | slushbucket |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Statistics that are not offered for this indicator. |
| `forecast_base_periods` | Periods | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Number of earlier periods the forecast uses. |
| `forecast_base_start` | Start date | integer_date |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Date from which scores are used for the forecast. |
| `forecast_base_type` | Forecast based on | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Which scores the forecast uses: all, earlier periods or from a fixed start. |
| `forecast_lower_limit` | Forecast lower limit | decimal |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Lowest value a forecast may reach. |
| `forecast_method` | Forecast method used | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Statistical method of the forecast. |
| `forecast_periods` | Periods to forecast | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Number of periods to forecast. |
| `forecast_preselect_observations` | Preselect observations | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Forecast setting that lets the method choose the scores it uses. |
| `forecast_robust_estimation` | Robust Estimation | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Forecast setting that reduces the effect of outliers. |
| `forecast_upper_limit` | Forecast upper limit | decimal |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Highest value a forecast may reach. |
| `formula` | Formula | formula |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Calculation over other indicators, for type 2. |
| `formula_aggregate_whole` | Apply time series to result | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if a time series is applied to the result of the formula and not to each part. |
| `has_managed_indicators` | Has managed indicators | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if other indicators are managed by this one. |
| `id` | ID | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Internal number of the indicator. Join on sys_id, not on this. |
| `is_mlb_enabled` | Data snapshots enabled | boolean |  | instance, plugin: [Data Snapshots](../plugins/performance-analytics.md) | True if Data Snapshots is used, which allows any number of breakdowns. |
| `is_mlb_supported` | Data snapshots supported | boolean |  | instance, plugin: [Data Snapshots](../plugins/performance-analytics.md) | True if Data Snapshots can be used. |
| `key` | Key | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True for a key indicator. |
| `label` | Label | translated_field |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Short name for display. |
| `linked_indicator` | Linked indicator | reference | `pa_indicators` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Related indicator. |
| `live_group_profile` | Live group profile | reference | `live_group_profile` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Discussion group for the indicator. |
| `managed_breakdown` | Managed breakdown | reference | `pa_breakdowns` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Breakdown through which the managing indicator controls this one. |
| `managed_element` | Managed element | breakdown_element |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Breakdown element this managed indicator stands for. |
| `managing_indicator` | Managing indicator | reference | `pa_indicators` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Indicator that manages this one. |
| `order` | Order | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Position in lists. |
| `override_periods` | Override collection periods | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if this indicator has its own retention periods. |
| `precision` | Precision | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Number of decimals shown. |
| `related_breakdowns` | Breakdown count | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Number of assigned breakdowns. |
| `related_jobs` | Job count | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Number of collection jobs. 0 means no scheduled job fills it. |
| `render_continuous_lines` | Render continuous lines | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if the chart draws a line across missing scores. |
| `score_periods` | Periods to keep scores | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | How many periods of scores are kept. |
| `scores_format` | Number format | string |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Number format of the score. |
| `scores_modified_at` | Scores modified at | glide_date_time |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | When scores last changed. Use it to see whether data is fresh. |
| `script` | Script | reference | `pa_scripts` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Script that returns the value of a record, when scripted is true. |
| `scripted` | Scripted | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if a script supplies the value. |
| `show_delta` | Show delta | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if the change from the previous score is shown. |
| `show_realtime_score` | Show real-time score | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if the current value is calculated live next to the collected one. |
| `snapshot_periods` | Periods to keep snapshots | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | How many periods of record snapshots are kept. |
| `sql_statement` | SQL statement | string |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Query for an external source. |
| `value_when_nil` | Value when nil | decimal |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Value used when there are no records. |

## Inherited columns available on `pa_indicators`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_indicators`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `aggregate` | string |  | `pa_indicators_definition` |
| `calendar` | string |  | `pa_indicators_definition` |
| `calendar_freq` | string |  | `pa_indicators_definition` |
| `conditions` | conditions |  | `pa_indicators_definition` |
| `description` | translated_text |  | `pa_indicators_definition` |
| `direction` | integer |  | `pa_indicators_definition` |
| `display` | boolean |  | `pa_indicators_definition` |
| `field` | field_name |  | `pa_indicators_definition` |
| `formula_allow_null` | boolean |  | `pa_indicators_definition` |
| `frequency` | integer |  | `pa_indicators_definition` |
| `groups` | glide_list | `sys_user_group` | `pa_indicators_definition` |
| `name` | translated_field |  | `pa_indicators_definition` |
| `role_override` | boolean |  | `pa_indicators_definition` |
| `roles` | user_roles |  | `pa_indicators_definition` |
| `sys_overrides` | reference | `pa_indicators_definition` | `pa_indicators_definition` |
| `type` | integer |  | `pa_indicators_definition` |
| `unit` | reference | `pa_units` | `pa_indicators_definition` |
| `users` | glide_list | `sys_user` | `pa_indicators_definition` |
| `visible_to` | integer |  | `pa_indicators_definition` |
| `sys_name` | string |  | `sys_metadata` |
| `sys_package` | reference | `sys_package` | `sys_metadata` |
| `sys_policy` | string |  | `sys_metadata` |
| `sys_scope` | reference | `sys_scope` | `sys_metadata` |
| `sys_update_name` | string |  | `sys_metadata` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `pa_indicators.default_chart_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `line` | Line Chart |
| `column` | Column Chart |
| `spline` | Spline Chart |
| `area` | Area Chart |

### Choice values for `pa_indicators.forecast_base_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | All Scores |
| `2` | Previous Periods |
| `3` | Fixed Start |

### Choice values for `pa_indicators.forecast_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | None |
| `1` | Auto |
| `2` | Linear |
| `3` | Seasonal |
| `6` | Seasonal Trend |
| `4` | STL (Seasonal Trend Loess) |
| `7` | Random Forest |
| `10` | Auto Regressive |

## Outgoing references from `pa_indicators` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `contributor` | `sys_user` | `contributor.name` |
| `cube` | `pa_cubes` | `cube.?` |
| `data_source` | `sys_data_source` | `data_source.?` |
| `default_aggregate` | `pa_aggregates` | `default_aggregate.name` |
| `linked_indicator` | `pa_indicators` | `linked_indicator.name` |
| `live_group_profile` | `live_group_profile` | `live_group_profile.?` |
| `managed_breakdown` | `pa_breakdowns` | `managed_breakdown.name` |
| `managing_indicator` | `pa_indicators` | `managing_indicator.name` |
| `script` | `pa_scripts` | `script.?` |
| `groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `sys_overrides` | `pa_indicators_definition` | `sys_overrides.name` |
| `unit` | `pa_units` | `unit.?` |
| `users` | `sys_user` | comma-separated sys_ids; split then join |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pa_indicators` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pa_indicator_breakdowns` | `indicator` | `pa_indicators` |
| `pa_indicators` | `linked_indicator` | `pa_indicators` |
| `pa_indicators` | `managing_indicator` | `pa_indicators` |
| `pa_scores_l1` | `indicator` | `pa_indicators` |
| `pa_targets` | `indicator` | `pa_indicators` |
| `treemap_metric` | `source_pa_indicator` | `pa_indicators` |
| `pa_indicators_definition` | `sys_overrides` | `pa_indicators_definition` |

## Related tables and join paths

- `pa_cubes` — via pa_indicators.cube -> pa_cubes. Table and filter
- `pa_scores_l1` — via pa_scores_l1.indicator -> pa_indicators. Scores
- `pa_indicator_breakdowns` — via pa_indicator_breakdowns.indicator -> pa_indicators. Assigned breakdowns
- `pa_targets` — via pa_targets.indicator -> pa_indicators. Targets

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- Scores are in pa_scores_l1 (total and one breakdown) and pa_scores_l2 (two breakdowns), not here. Indicators that use Data Snapshots keep their data elsewhere, which this reference does not cover.
- Use scores for trends over time. For the situation now, query the source table, for example incident.
- A formula indicator (type 2) is calculated from other indicators. Read formula to find them. Whether its result is also stored as a score was not checked.
- Creating indicators needs a Performance Analytics subscription.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/c_Indicators.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/automated-indicators.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/t_CreateAnAutomatedIndicator.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-data-flow.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-vs-reporting-pa.html
