---
table: pa_aggregates
label: "Time series"
extends: sys_metadata
ancestors: [sys_metadata]
group: analytics
display_field: name
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
---

# Time series [`pa_aggregates`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** A time series: a calculation over several periods, such as a 7-day average or a year-to-date sum. Its label is Time series.

- Table name: `pa_aggregates`  |  Label: Time series  |  Release: Brazil
- Class chain: `pa_aggregates` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_aggregates`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `func` | Function | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Function applied over the periods, stored as a number. The codes were not checked. |
| `interval` | Interval | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Period the function covers, such as week, month or year to date. |
| `name` | Name | translated_field |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Name of the time series. |
| `order` | Order | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Position in the list. |
| `range` | Range | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Number of periods in a running calculation. |
| `sys_overrides` | Overrides | reference | `pa_aggregates` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Time series in a parent domain that this one replaces. |

## Inherited columns available on `pa_aggregates`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_aggregates`.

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

### Choice values for `pa_aggregates.interval`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Day |
| `2` | Week |
| `3` | Month |
| `4` | Quarter |
| `5` | Fiscal quarter |
| `6` | Year |
| `7` | Fiscal year |
| `14` | Week + |
| `15` | Month + |
| `16` | Quarter + |
| `17` | Fiscal quarter + |
| `18` | Year + |
| `19` | Fiscal year + |
| `8` | Week to date |
| `9` | Month to date |
| `10` | Quarter to date |
| `11` | Fiscal quarter to date |
| `12` | Year to date |
| `13` | Fiscal year to date |

## Outgoing references from `pa_aggregates` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_overrides` | `pa_aggregates` | `sys_overrides.name` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pa_aggregates` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pa_aggregates` | `sys_overrides` | `pa_aggregates` |
| `pa_indicators` | `default_aggregate` | `pa_aggregates` |
| `pa_targets` | `aggregate` | `pa_aggregates` |

## Related tables and join paths

- `pa_targets` — via pa_targets.aggregate -> pa_aggregates. Targets on a time series

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- Results are probably calculated when shown: the score tables have no column for the time series (inferred).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

