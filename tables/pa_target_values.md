---
table: pa_target_values
label: "Target value"
extends: sys_metadata
ancestors: [sys_metadata]
group: analytics
display_field: value
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/kpi-details-targets.html
---

# Target value [`pa_target_values`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** The score to reach from a certain date. A value applies until the next one starts.

- Table name: `pa_target_values`  |  Label: Target value  |  Release: Brazil
- Class chain: `pa_target_values` → `sys_metadata`
- Display field: `value` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_target_values`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `next_target` | Next target start | integer_date |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Start of the next target value, as yyyymmdd. |
| `target` | Target | reference | `pa_targets` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | The target. |
| `target_at` | Start date | integer_date |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | First day the value applies, as yyyymmdd. |
| `target_name` | Item | string |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Name shown for the value. |
| `target_review` | Review date | integer_date |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Date on which the target should be reviewed, as yyyymmdd. |
| `value` | Value | decimal |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Score to reach. |

## Inherited columns available on `pa_target_values`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_target_values`.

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

## Outgoing references from `pa_target_values` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `target` | `pa_targets` | `target.indicator` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `pa_targets` — via pa_target_values.target -> pa_targets. Target

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- For the target on a given day, take the latest target_at on or before it.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/kpi-details-targets.html
