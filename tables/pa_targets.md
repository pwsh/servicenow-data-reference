---
table: pa_targets
label: "Target"
extends: sys_metadata
ancestors: [sys_metadata]
group: analytics
display_field: indicator
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/kpi-details-targets.html
---

# Target [`pa_targets`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** A goal for an indicator, for all records or for one breakdown element. The numbers are in pa_target_values.

- Table name: `pa_targets`  |  Label: Target  |  Release: Brazil
- Class chain: `pa_targets` → `sys_metadata`
- Display field: `indicator` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_targets`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if the target is in use. |
| `aggregate` | Time series | reference | `pa_aggregates` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Time series the target applies to. Empty for the plain score. |
| `any_element` | Any element | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if the target applies to every element of the breakdown. |
| `breakdown` | Breakdown | reference | `pa_breakdowns` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Breakdown, when the target is for one element. |
| `breakdown_level2` | 2nd Breakdown | reference | `pa_breakdowns` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Second breakdown. |
| `color_scheme` | Color scheme | reference | `pa_target_color_schemes` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Colours for on track and off track. |
| `display_name` | Item | string |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Name shown for the target. |
| `element` | Element | breakdown_element |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Element of the breakdown. |
| `element_level2` | 2nd Element | breakdown_element |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Element of the second breakdown. |
| `indicator` | Indicator | reference | `pa_indicators` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Indicator the target is for. |
| `owner` | Owner | reference | `sys_user` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | User a personal target belongs to. Empty for a global target (inferred). |
| `responsible_users` | Responsible users | glide_list | `sys_user` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | People responsible for reaching the target. |
| `sys_overrides` | Overrides | reference | `pa_targets` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Target in a parent domain that this one replaces. |
| `values_modified_at` | Values modified at | glide_date_time |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | When target values last changed. |

## Inherited columns available on `pa_targets`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_targets`.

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

## Outgoing references from `pa_targets` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `aggregate` | `pa_aggregates` | `aggregate.name` |
| `breakdown` | `pa_breakdowns` | `breakdown.name` |
| `breakdown_level2` | `pa_breakdowns` | `breakdown_level2.name` |
| `color_scheme` | `pa_target_color_schemes` | `color_scheme.?` |
| `indicator` | `pa_indicators` | `indicator.name` |
| `owner` | `sys_user` | `owner.name` |
| `responsible_users` | `sys_user` | comma-separated sys_ids; split then join |
| `sys_overrides` | `pa_targets` | `sys_overrides.indicator` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pa_targets` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pa_target_values` | `target` | `pa_targets` |
| `pa_targets` | `sys_overrides` | `pa_targets` |

## Related tables and join paths

- `pa_indicators` — via pa_targets.indicator -> pa_indicators. Indicator
- `pa_target_values` — via pa_target_values.target -> pa_targets. Values

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- A target is global (everyone sees it) or personal (only its creator does).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/kpi-details-targets.html
