---
table: pa_cubes
label: "Indicator Source"
extends: sys_metadata
ancestors: [sys_metadata]
group: analytics
display_field: null
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/c_IndicatorSources.html
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-architecture.html
---

# Indicator Source [`pa_cubes`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** An indicator source: one table with a filter, used by one or more indicators. The table is called pa_cubes, but its label is Indicator Source.

- Table name: `pa_cubes`  |  Label: Indicator Source  |  Release: Brazil
- Class chain: `pa_cubes` → `sys_metadata`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_cubes`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `benchmarking` | Benchmarking indicator source | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if it is used for benchmarks. |
| `calendar` | Calendars | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Standard or business calendar. |
| `calendar_freq` | Calendar Frequency | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Frequency when a business calendar is used. |
| `conditions` | Conditions | conditions |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Filter on the facts table, as an encoded query. It usually has a date condition. |
| `description` | Description | translated_text |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | What the source is for. |
| `facts_table` | Facts table | table_name |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Table or database view the records come from, for example incident. |
| `facts_table_pk` | View Table Key | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Key column of a database view. |
| `facts_table_pktable` | View Table | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Table the key of a database view belongs to. |
| `facts_table_pkview` | List View | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | List view used to show the records. |
| `frequency` | Valid for frequency | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Frequency the source is valid for. Same codes as pa_indicators_definition.frequency (inferred). |
| `max_record_fetch_count` | Maximum number of fetched records | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Highest number of records read in one collection. |
| `name` | Name | translated_field |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Name of the source, for example Incidents.Open. |
| `override_record_collection` | Override records collection | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if this source has its own record limit. |
| `report_source` | Report source | reference | `sys_report_source` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Report source whose table and filter are reused. |
| `report_source_updated_at` | Report source updated at | glide_date_time |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | When the report source was last updated. |
| `sys_overrides` | Overrides | reference | `pa_cubes` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Indicator source in a parent domain that this one replaces. |

## Inherited columns available on `pa_cubes`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_cubes`.

| Column | Type | References | Defined on |
|---|---|---|---|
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

## Outgoing references from `pa_cubes` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `report_source` | `sys_report_source` | `report_source.?` |
| `sys_overrides` | `pa_cubes` | `sys_overrides.?` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pa_cubes` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pa_cubes` | `sys_overrides` | `pa_cubes` |
| `pa_indicators` | `cube` | `pa_cubes` |

## Related tables and join paths

- `pa_indicators` — via pa_indicators.cube -> pa_cubes. Indicators that use it

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- To rebuild a score with your own query, combine facts_table and conditions here with conditions on the indicator.
- A date condition such as Today refers to the period being collected (inferred).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/c_IndicatorSources.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-architecture.html
