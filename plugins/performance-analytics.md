---
plugin: performance-analytics
title: "Performance Analytics"
plugin_id: "com.snc.pa.premium"
kind: plugin
labels: ["Performance Analytics", "Data Snapshots", "Data Snapshots Analytics", "Data Snapshots Model", "PA Calculations", "Performance Analytics - Diagnostics", "Performance Analytics - KPI Signals", "Performance Analytics - Scores Migration"]
export: instance-hr
release: brazil
doc_type: plugin
---

# Performance Analytics

Collects scores of indicators (KPIs) at regular times and shows them as trends, with breakdowns and targets. Premium unlocks creating your own indicators and keeping scores longer than 180 days.

## What it adds

- Indicators, their source tables with filters, breakdowns and targets.
- Collected scores, with up to two breakdowns per score.
- Optional Data Snapshots for any number of breakdowns, KPI signals and diagnostics.

## Install and dependencies

- Name: Performance Analytics (`com.snc.pa.premium`)
- Kind: plugin, version 1.0.0
- Checked in export `instance-hr`. The installer recorded: HR Service Delivery (core, Employee Relations, Lifecycle Events), Performance Analytics Premium, CSDM Activation, AIOps Experience and Cloud Discovery Workspace.
- Packages (`sys_package` names used in `plugin` tags): Performance Analytics, Data Snapshots, Data Snapshots Analytics, Data Snapshots Model, PA Calculations, Performance Analytics - Diagnostics, Performance Analytics - KPI Signals, Performance Analytics - Scores Migration
- Requires:
  - Performance Analytics (com.snc.pa)

## License

Premium needs a paid subscription in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- 902 indicators, 335 indicator sources and 219 breakdowns came with the installed applications. 4,149 first-level and 6,921 second-level scores are present.
- Four pa_ tables refuse a row count: pa_cdc_hierarchy, pa_datasnapshots_raptor_features, pa_filters and pa_single_expression.

> **Inventory caveat for `instance-hr`:** Several plugins and store apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`pa_indicators`](../tables/pa_indicators.md) | One KPI. | Delivered with applications, or created by analysts. |
| [`pa_scores_l1`](../tables/pa_scores_l1.md) | One score per indicator, period and breakdown element. | Scheduled data collection jobs. |
| [`pa_scores_l2`](../tables/pa_scores_l2.md) | Scores split by a second breakdown. | Scheduled data collection jobs. |
| [`pa_targets`](../tables/pa_targets.md) | A goal for an indicator. | Users and analysts. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`pa_aggregates`](../tables/pa_aggregates.md) | Time series | [`sys_metadata`](../tables/sys_metadata.md) | yes | A time series: a calculation over several periods, such as a 7-day average or a year-to-date sum. |
| [`pa_breakdowns`](../tables/pa_breakdowns.md) | Breakdown | [`sys_metadata`](../tables/sys_metadata.md) | yes | A way to split a score, such as by priority, assignment group or category. |
| [`pa_cubes`](../tables/pa_cubes.md) | Indicator Source | [`sys_metadata`](../tables/sys_metadata.md) | yes | An indicator source: one table with a filter, used by one or more indicators. |
| [`pa_dimensions`](../tables/pa_dimensions.md) | Breakdown Source | [`sys_metadata`](../tables/sys_metadata.md) | yes | A breakdown source: the list of elements a breakdown can have, read from a table such as sys_user_group or sys_choice. |
| [`pa_indicator_breakdowns`](../tables/pa_indicator_breakdowns.md) | Indicator Breakdown | [`sys_metadata`](../tables/sys_metadata.md) | yes | Connects indicators with the breakdowns that can be used for them. |
| [`pa_indicators`](../tables/pa_indicators.md) | Indicator | [`pa_indicators_definition`](../tables/pa_indicators_definition.md) | yes | A Performance Analytics indicator (KPI), such as Number of open incidents. |
| [`pa_indicators_definition`](../tables/pa_indicators_definition.md) | Pa Indicators Definition | [`sys_metadata`](../tables/sys_metadata.md) | yes | Parent of pa_indicators. |
| [`pa_scores_l1`](../tables/pa_scores_l1.md) | Score Level 1 |  | yes | Collected scores of indicators: one row per indicator, period and breakdown element, plus the total. |
| [`pa_scores_l2`](../tables/pa_scores_l2.md) | Score Level 2 |  | yes | Scores split by two breakdowns at once. |
| [`pa_target_values`](../tables/pa_target_values.md) | Target value | [`sys_metadata`](../tables/sys_metadata.md) | yes | The score to reach from a certain date. |
| [`pa_targets`](../tables/pa_targets.md) | Target | [`sys_metadata`](../tables/sys_metadata.md) | yes | A goal for an indicator, for all records or for one breakdown element. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [performance-analytics-catalog.md](performance-analytics-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Data Snapshots | 5 | 34 |  |
| Data Snapshots Analytics | 4 | 35 |  |
| Data Snapshots Model | 27 | 187 |  |
| PA Calculations | 1 | 4 |  |
| Performance Analytics | 84 | 914 | [`pa_aggregates`](../tables/pa_aggregates.md), [`pa_breakdowns`](../tables/pa_breakdowns.md), [`pa_cubes`](../tables/pa_cubes.md), [`pa_dimensions`](../tables/pa_dimensions.md), [`pa_indicator_breakdowns`](../tables/pa_indicator_breakdowns.md), [`pa_indicators`](../tables/pa_indicators.md), [`pa_indicators_definition`](../tables/pa_indicators_definition.md), [`pa_scores_l1`](../tables/pa_scores_l1.md), [`pa_scores_l2`](../tables/pa_scores_l2.md), [`pa_target_values`](../tables/pa_target_values.md), [`pa_targets`](../tables/pa_targets.md) |
| Performance Analytics - Diagnostics | 12 | 78 |  |
| Performance Analytics - KPI Signals | 4 | 72 |  |
| Performance Analytics - Scores Migration | 3 | 25 |  |

## Columns added to existing tables

_None found._

## Choices added

_None found._

## Columns of the new tables

### [`pa_aggregates`](../tables/pa_aggregates.md) Time series

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `func` | Function | integer |  | Function applied over the periods, stored as a number. The codes were not checked. |
| `interval` | Interval | integer |  | Period the function covers, such as week, month or year to date. |
| `name` | Name | translated_field |  | Name of the time series. |
| `order` | Order | integer |  | Position in the list. |
| `range` | Range | integer |  | Number of periods in a running calculation. |
| `sys_overrides` | Overrides | reference | [`pa_aggregates`](../tables/pa_aggregates.md) | Time series in a parent domain that this one replaces. |

### [`pa_breakdowns`](../tables/pa_breakdowns.md) Breakdown

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `data_source` | Data source | reference | `sys_data_source` | Outside data source, for external breakdowns. |
| `default_filter` | Default elements filter | reference | `pa_filters` | Filter applied first to the elements. |
| `description` | Description | translated_text |  | What the breakdown groups by. |
| `dimension` | Breakdown source | reference | [`pa_dimensions`](../tables/pa_dimensions.md) | Breakdown source: the list of possible elements. |
| `display` | Display | boolean |  | True if it is shown in lists of breakdowns. |
| `facts_table` | Facts table | table_name |  | Table of the field mapping on the breakdown itself. Mappings per table are in pa_breakdown_mappings. |
| `field` | Field | field_name |  | Column of the facts table that holds the element. |
| `groups` | Groups | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups that can see it, when visible_to is 3. |
| `id` | ID | integer |  | Internal number. Join on sys_id. |
| `name` | Name | translated_field |  | Name, for example Priority or Assignment Group. |
| `role_override` | Visible by all roles | boolean |  | True if every role can see it. |
| `roles` | Roles | user_roles |  | Roles that can see it. |
| `script` | Script | reference | `pa_scripts` | Script that returns the element, when scripted is true. |
| `scripted` | Scripted | boolean |  | True if a script maps records to elements. |
| `sql_statement` | SQL statement | string |  | Query for an external source. |
| `sys_overrides` | Overrides | reference | [`pa_breakdowns`](../tables/pa_breakdowns.md) | Breakdown in a parent domain that this one replaces. |
| `type` | Type | integer |  | 1 automated, 2 manual, 3 external. |
| `users` | Users | glide_list | [`sys_user`](../tables/sys_user.md) | Users who can see it, when visible_to is 3. |
| `visible_to` | Visible to | integer |  | 2 everyone, 3 only the listed groups and users. |

### [`pa_cubes`](../tables/pa_cubes.md) Indicator Source

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `benchmarking` | Benchmarking indicator source | boolean |  | True if it is used for benchmarks. |
| `calendar` | Calendars | string |  | Standard or business calendar. |
| `calendar_freq` | Calendar Frequency | string |  | Frequency when a business calendar is used. |
| `conditions` | Conditions | conditions |  | Filter on the facts table, as an encoded query. It usually has a date condition. |
| `description` | Description | translated_text |  | What the source is for. |
| `facts_table` | Facts table | table_name |  | Table or database view the records come from, for example incident. |
| `facts_table_pk` | View Table Key | string |  | Key column of a database view. |
| `facts_table_pktable` | View Table | string |  | Table the key of a database view belongs to. |
| `facts_table_pkview` | List View | string |  | List view used to show the records. |
| `frequency` | Valid for frequency | integer |  | Frequency the source is valid for. Same codes as pa_indicators_definition.frequency (inferred). |
| `max_record_fetch_count` | Maximum number of fetched records | integer |  | Highest number of records read in one collection. |
| `name` | Name | translated_field |  | Name of the source, for example Incidents.Open. |
| `override_record_collection` | Override records collection | boolean |  | True if this source has its own record limit. |
| `report_source` | Report source | reference | `sys_report_source` | Report source whose table and filter are reused. |
| `report_source_updated_at` | Report source updated at | glide_date_time |  | When the report source was last updated. |
| `sys_overrides` | Overrides | reference | [`pa_cubes`](../tables/pa_cubes.md) | Indicator source in a parent domain that this one replaces. |

### [`pa_dimensions`](../tables/pa_dimensions.md) Breakdown Source

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | DC active | boolean |  | True if elements are collected for this source. |
| `conditions` | Conditions | conditions |  | Filter on the table, as an encoded query. |
| `description` | Description | translated_text |  | What the list of elements is. |
| `empty_value` | Label for unmatched | translated_field |  | Label for records without a matching element. |
| `facts_table` | Facts table | table_name |  | Table the elements come from, for example sys_user_group or sys_choice. |
| `field` | Field | field_name |  | Column with the value that identifies an element, often sys_id. |
| `manual_breakdown` | Manual Breakdown | string |  | Manual breakdown that supplies the elements. |
| `name` | Name | translated_field |  | Name of the breakdown source. |
| `security_type` | Security type | string |  | Whether the security list blocks (1) or allows (2) the listed elements. |
| `sys_overrides` | Overrides | reference | [`pa_dimensions`](../tables/pa_dimensions.md) | Breakdown source in a parent domain that this one replaces. |

### [`pa_indicator_breakdowns`](../tables/pa_indicator_breakdowns.md) Indicator Breakdown

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `breakdown` | Breakdown | reference | [`pa_breakdowns`](../tables/pa_breakdowns.md) | Breakdown that can be used with the indicator. |
| `display` | Display | boolean |  | True if it is offered to users. |
| `indicator` | Indicator | reference | [`pa_indicators`](../tables/pa_indicators.md) | The indicator. |
| `order` | Order | integer |  | Position in the list of breakdowns. |
| `sql_statement` | SQL statement | string |  | Query for an external source. |
| `sys_overrides` | Overrides | reference | [`pa_indicator_breakdowns`](../tables/pa_indicator_breakdowns.md) | Assignment in a parent domain that this one replaces. |

### [`pa_indicators`](../tables/pa_indicators.md) Indicator

Extends [`pa_indicators_definition`](../tables/pa_indicators_definition.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `allow_multi_element_aggregation` | Allow aggregation of multiple breakdown element scores | boolean |  | True if scores of several breakdown elements may be added up. |
| `benchmarking` | Benchmarking indicator | boolean |  | True if it is a benchmarking indicator. |
| `collect_breakdown_matrix` | Collect breakdown matrix | boolean |  | True if scores are also collected for pairs of breakdowns. Those are in pa_scores_l2. |
| `collect_records` | Collect records | boolean |  | True if the record IDs behind each score are kept in pa_snapshots. |
| `contributor` | Contributor | reference | [`sys_user`](../tables/sys_user.md) | Person responsible for supplying the score. |
| `cube` | Indicator source | reference | [`pa_cubes`](../tables/pa_cubes.md) | Indicator source: the table and filter the score is calculated from. |
| `data_source` | Data source | reference | `sys_data_source` | Outside data source, for external indicators. |
| `default_aggregate` | Default time series | reference | [`pa_aggregates`](../tables/pa_aggregates.md) | Time series shown first, such as a 7-day average. |
| `default_chart_type` | Default chart type | string |  | Chart type shown first. |
| `excluded_statistics` | Excluded Statistics | slushbucket |  | Statistics that are not offered for this indicator. |
| `forecast_base_periods` | Periods | integer |  | Number of earlier periods the forecast uses. |
| `forecast_base_start` | Start date | integer_date |  | Date from which scores are used for the forecast. |
| `forecast_base_type` | Forecast based on | integer |  | Which scores the forecast uses: all, earlier periods or from a fixed start. |
| `forecast_lower_limit` | Forecast lower limit | decimal |  | Lowest value a forecast may reach. |
| `forecast_method` | Forecast method used | integer |  | Statistical method of the forecast. |
| `forecast_periods` | Periods to forecast | integer |  | Number of periods to forecast. |
| `forecast_preselect_observations` | Preselect observations | boolean |  | Forecast setting that lets the method choose the scores it uses. |
| `forecast_robust_estimation` | Robust Estimation | boolean |  | Forecast setting that reduces the effect of outliers. |
| `forecast_upper_limit` | Forecast upper limit | decimal |  | Highest value a forecast may reach. |
| `formula` | Formula | formula |  | Calculation over other indicators, for type 2. |
| `formula_aggregate_whole` | Apply time series to result | boolean |  | True if a time series is applied to the result of the formula and not to each part. |
| `has_managed_indicators` | Has managed indicators | boolean |  | True if other indicators are managed by this one. |
| `id` | ID | integer |  | Internal number of the indicator. Join on sys_id, not on this. |
| `is_mlb_enabled` | Data snapshots enabled | boolean |  | True if Data Snapshots is used, which allows any number of breakdowns. |
| `is_mlb_supported` | Data snapshots supported | boolean |  | True if Data Snapshots can be used. |
| `key` | Key | boolean |  | True for a key indicator. |
| `label` | Label | translated_field |  | Short name for display. |
| `linked_indicator` | Linked indicator | reference | [`pa_indicators`](../tables/pa_indicators.md) | Related indicator. |
| `live_group_profile` | Live group profile | reference | `live_group_profile` | Discussion group for the indicator. |
| `managed_breakdown` | Managed breakdown | reference | [`pa_breakdowns`](../tables/pa_breakdowns.md) | Breakdown through which the managing indicator controls this one. |
| `managed_element` | Managed element | breakdown_element |  | Breakdown element this managed indicator stands for. |
| `managing_indicator` | Managing indicator | reference | [`pa_indicators`](../tables/pa_indicators.md) | Indicator that manages this one. |
| `order` | Order | integer |  | Position in lists. |
| `override_periods` | Override collection periods | boolean |  | True if this indicator has its own retention periods. |
| `precision` | Precision | integer |  | Number of decimals shown. |
| `related_breakdowns` | Breakdown count | integer |  | Number of assigned breakdowns. |
| `related_jobs` | Job count | integer |  | Number of collection jobs. 0 means no scheduled job fills it. |
| `render_continuous_lines` | Render continuous lines | boolean |  | True if the chart draws a line across missing scores. |
| `score_periods` | Periods to keep scores | integer |  | How many periods of scores are kept. |
| `scores_format` | Number format | string |  | Number format of the score. |
| `scores_modified_at` | Scores modified at | glide_date_time |  | When scores last changed. Use it to see whether data is fresh. |
| `script` | Script | reference | `pa_scripts` | Script that returns the value of a record, when scripted is true. |
| `scripted` | Scripted | boolean |  | True if a script supplies the value. |
| `show_delta` | Show delta | boolean |  | True if the change from the previous score is shown. |
| `show_realtime_score` | Show real-time score | boolean |  | True if the current value is calculated live next to the collected one. |
| `snapshot_periods` | Periods to keep snapshots | integer |  | How many periods of record snapshots are kept. |
| `sql_statement` | SQL statement | string |  | Query for an external source. |
| `value_when_nil` | Value when nil | decimal |  | Value used when there are no records. |

### [`pa_indicators_definition`](../tables/pa_indicators_definition.md) Pa Indicators Definition

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `aggregate` | Aggregate | string |  | How records become a score: 1 count, 2 sum, 3 average, 4 minimum, 5 maximum, 6 count distinct. |
| `calendar` | Calendars | string |  | Standard or business calendar the periods follow. |
| `calendar_freq` | Calendar Frequency | string |  | Collection frequency when a business calendar is used. |
| `conditions` | Conditions | conditions |  | Extra filter on top of the indicator source, as an encoded query. |
| `description` | Description | translated_text |  | What the indicator measures. |
| `direction` | Direction | integer |  | Which way is good: 1 none, 2 minimize, 3 maximize. |
| `display` | Show in library | boolean |  | True if the indicator is shown in the indicator library. |
| `field` | Field | field_name |  | Column that is summed, averaged or counted distinct. |
| `formula_allow_null` | Allow formula component to be NULL | boolean |  | True if a formula may use a missing score. |
| `frequency` | Frequency | integer |  | How often scores are collected: 10 daily, 20 weekly, 30 every two weeks, 35 every four weeks, 40 monthly, 50 every two months, 60 quarterly, 65 fiscal quarterly, 70 every six months, 80 yearly, 85 fiscal yearly. |
| `groups` | Groups | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups that can see it, when visible_to is 3. |
| `name` | Name | translated_field |  | Name of the indicator. |
| `role_override` | Visible by all roles | boolean |  | True if every role can see it. |
| `roles` | Roles | user_roles |  | Roles that can see it. |
| `sys_overrides` | Overrides | reference | [`pa_indicators_definition`](../tables/pa_indicators_definition.md) | Indicator in a parent domain that this one replaces. |
| `type` | Type | integer |  | Where scores come from: 1 automated, 2 formula, 3 manual, 4 external. |
| `unit` | Unit | reference | `pa_units` | Unit of the score, such as % or days. |
| `users` | Users | glide_list | [`sys_user`](../tables/sys_user.md) | Users who can see it, when visible_to is 3. |
| `visible_to` | Visible to | integer |  | 2 everyone, 3 only the listed groups and users. |

### [`pa_scores_l1`](../tables/pa_scores_l1.md) Score Level 1

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `breakdown` | Breakdown | reference | [`pa_breakdowns`](../tables/pa_breakdowns.md) | Breakdown of the score. Empty for the total score. |
| `element` | Element | breakdown_element |  | Breakdown element, as its stored value or sys_id. Empty for the total score. |
| `id` | ID | auto_increment |  | Automatic number, also the display value. pa_scores_l2.ref_id points to the row. |
| `indicator` | Indicator | reference | [`pa_indicators`](../tables/pa_indicators.md) | Indicator the score belongs to. |
| `start_at` | Start at | integer_date |  | First day of the period as a number in the form yyyymmdd. Not a date type. |
| `value` | Value | decimal |  | The score. |

### [`pa_scores_l2`](../tables/pa_scores_l2.md) Score Level 2

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `breakdown_level2` | Breakdown level2 | reference | [`pa_breakdowns`](../tables/pa_breakdowns.md) | Second breakdown. |
| `element_level2` | Element level2 | breakdown_element |  | Element of the second breakdown, as its stored value or sys_id. |
| `id` | ID | auto_increment |  | Automatic number. |
| `ref_id` | Ref ID | reference | [`pa_scores_l1`](../tables/pa_scores_l1.md) | First-level score this row splits further. It supplies indicator, period and first breakdown. |
| `value` | Value | decimal |  | The score for the pair of elements. |

### [`pa_target_values`](../tables/pa_target_values.md) Target value

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `next_target` | Next target start | integer_date |  | Start of the next target value, as yyyymmdd. |
| `target` | Target | reference | [`pa_targets`](../tables/pa_targets.md) | The target. |
| `target_at` | Start date | integer_date |  | First day the value applies, as yyyymmdd. |
| `target_name` | Item | string |  | Name shown for the value. |
| `target_review` | Review date | integer_date |  | Date on which the target should be reviewed, as yyyymmdd. |
| `value` | Value | decimal |  | Score to reach. |

### [`pa_targets`](../tables/pa_targets.md) Target

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True if the target is in use. |
| `aggregate` | Time series | reference | [`pa_aggregates`](../tables/pa_aggregates.md) | Time series the target applies to. Empty for the plain score. |
| `any_element` | Any element | boolean |  | True if the target applies to every element of the breakdown. |
| `breakdown` | Breakdown | reference | [`pa_breakdowns`](../tables/pa_breakdowns.md) | Breakdown, when the target is for one element. |
| `breakdown_level2` | 2nd Breakdown | reference | [`pa_breakdowns`](../tables/pa_breakdowns.md) | Second breakdown. |
| `color_scheme` | Color scheme | reference | `pa_target_color_schemes` | Colours for on track and off track. |
| `display_name` | Item | string |  | Name shown for the target. |
| `element` | Element | breakdown_element |  | Element of the breakdown. |
| `element_level2` | 2nd Element | breakdown_element |  | Element of the second breakdown. |
| `indicator` | Indicator | reference | [`pa_indicators`](../tables/pa_indicators.md) | Indicator the target is for. |
| `owner` | Owner | reference | [`sys_user`](../tables/sys_user.md) | User a personal target belongs to. Empty for a global target (inferred). |
| `responsible_users` | Responsible users | glide_list | [`sys_user`](../tables/sys_user.md) | People responsible for reaching the target. |
| `sys_overrides` | Overrides | reference | [`pa_targets`](../tables/pa_targets.md) | Target in a parent domain that this one replaces. |
| `values_modified_at` | Values modified at | glide_date_time |  | When target values last changed. |

## Notes for models

- Premium added no tables or columns to the ones this reference covers. It unlocks features of the Performance Analytics plugin (com.snc.pa), which was already active.
- Scores answer how something changed over time. For the current situation, query the source table.
- Table names differ from the labels: pa_cubes are indicator sources, pa_dimensions are breakdown sources and pa_aggregates are time series.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-overview.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-architecture.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-data-flow.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/c_IndicatorSources.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-vs-reporting-pa.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
