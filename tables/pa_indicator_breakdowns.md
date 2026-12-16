---
table: pa_indicator_breakdowns
label: "Indicator Breakdown"
extends: sys_metadata
ancestors: [sys_metadata]
group: analytics
display_field: indicator
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/create-breakdown-mapping.html
---

# Indicator Breakdown [`pa_indicator_breakdowns`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** Connects indicators with the breakdowns that can be used for them.

- Table name: `pa_indicator_breakdowns`  |  Label: Indicator Breakdown  |  Release: Brazil
- Class chain: `pa_indicator_breakdowns` → `sys_metadata`
- Display field: `indicator` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_indicator_breakdowns`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `breakdown` | Breakdown | reference | `pa_breakdowns` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Breakdown that can be used with the indicator. |
| `display` | Display | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if it is offered to users. |
| `indicator` | Indicator | reference | `pa_indicators` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | The indicator. |
| `order` | Order | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Position in the list of breakdowns. |
| `sql_statement` | SQL statement | string |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Query for an external source. |
| `sys_overrides` | Overrides | reference | `pa_indicator_breakdowns` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Assignment in a parent domain that this one replaces. |

## Inherited columns available on `pa_indicator_breakdowns`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_indicator_breakdowns`.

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

## Outgoing references from `pa_indicator_breakdowns` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `breakdown` | `pa_breakdowns` | `breakdown.name` |
| `indicator` | `pa_indicators` | `indicator.name` |
| `sys_overrides` | `pa_indicator_breakdowns` | `sys_overrides.indicator` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pa_indicator_breakdowns` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pa_indicator_breakdowns` | `sys_overrides` | `pa_indicator_breakdowns` |

## Related tables and join paths

- `pa_indicators` — via pa_indicator_breakdowns.indicator -> pa_indicators. Indicator
- `pa_breakdowns` — via pa_indicator_breakdowns.breakdown -> pa_breakdowns. Breakdown

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/create-breakdown-mapping.html
