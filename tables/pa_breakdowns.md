---
table: pa_breakdowns
label: "Breakdown"
extends: sys_metadata
ancestors: [sys_metadata]
group: analytics
display_field: name
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/create-breakdown-mapping.html
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-architecture.html
---

# Breakdown [`pa_breakdowns`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** A way to split a score, such as by priority, assignment group or category.

- Table name: `pa_breakdowns`  |  Label: Breakdown  |  Release: Brazil
- Class chain: `pa_breakdowns` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_breakdowns`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `data_source` | Data source | reference | `sys_data_source` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Outside data source, for external breakdowns. |
| `default_filter` | Default elements filter | reference | `pa_filters` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Filter applied first to the elements. |
| `description` | Description | translated_text |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | What the breakdown groups by. |
| `dimension` | Breakdown source | reference | `pa_dimensions` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Breakdown source: the list of possible elements. |
| `display` | Display | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if it is shown in lists of breakdowns. |
| `facts_table` | Facts table | table_name |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Table of the field mapping on the breakdown itself. Mappings per table are in pa_breakdown_mappings. |
| `field` | Field | field_name |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Column of the facts table that holds the element. |
| `groups` | Groups | glide_list | `sys_user_group` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Groups that can see it, when visible_to is 3. |
| `id` | ID | integer |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Internal number. Join on sys_id. |
| `name` | Name | translated_field |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Name, for example Priority or Assignment Group. |
| `role_override` | Visible by all roles | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if every role can see it. |
| `roles` | Roles | user_roles |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Roles that can see it. |
| `script` | Script | reference | `pa_scripts` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Script that returns the element, when scripted is true. |
| `scripted` | Scripted | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if a script maps records to elements. |
| `sql_statement` | SQL statement | string |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Query for an external source. |
| `sys_overrides` | Overrides | reference | `pa_breakdowns` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Breakdown in a parent domain that this one replaces. |
| `type` | Type | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | 1 automated, 2 manual, 3 external. |
| `users` | Users | glide_list | `sys_user` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Users who can see it, when visible_to is 3. |
| `visible_to` | Visible to | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | 2 everyone, 3 only the listed groups and users. |

## Inherited columns available on `pa_breakdowns`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_breakdowns`.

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

### Choice values for `pa_breakdowns.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Automated |
| `2` | Manual |
| `3` | External |

### Choice values for `pa_breakdowns.visible_to`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `2` | Everyone |
| `3` | Groups and Users |

## Outgoing references from `pa_breakdowns` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `data_source` | `sys_data_source` | `data_source.?` |
| `default_filter` | `pa_filters` | `default_filter.?` |
| `dimension` | `pa_dimensions` | `dimension.name` |
| `groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `script` | `pa_scripts` | `script.?` |
| `sys_overrides` | `pa_breakdowns` | `sys_overrides.name` |
| `users` | `sys_user` | comma-separated sys_ids; split then join |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pa_breakdowns` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pa_breakdowns` | `sys_overrides` | `pa_breakdowns` |
| `pa_indicator_breakdowns` | `breakdown` | `pa_breakdowns` |
| `pa_indicators` | `managed_breakdown` | `pa_breakdowns` |
| `pa_scores_l1` | `breakdown` | `pa_breakdowns` |
| `pa_scores_l2` | `breakdown_level2` | `pa_breakdowns` |
| `pa_targets` | `breakdown` | `pa_breakdowns` |
| `pa_targets` | `breakdown_level2` | `pa_breakdowns` |
| `treemap_metric` | `default_breakdown` | `pa_breakdowns` |

## Related tables and join paths

- `pa_dimensions` — via pa_breakdowns.dimension -> pa_dimensions. Possible elements
- `pa_indicator_breakdowns` — via pa_indicator_breakdowns.breakdown -> pa_breakdowns. Indicators that use it
- `pa_scores_l1` — via pa_scores_l1.breakdown -> pa_breakdowns. Scores

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- The column used can differ per table. The mappings are in pa_breakdown_mappings (not curated).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/create-breakdown-mapping.html
- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-architecture.html
