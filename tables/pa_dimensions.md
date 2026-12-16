---
table: pa_dimensions
label: "Breakdown Source"
extends: sys_metadata
ancestors: [sys_metadata]
group: analytics
display_field: name
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-architecture.html
---

# Breakdown Source [`pa_dimensions`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** A breakdown source: the list of elements a breakdown can have, read from a table such as sys_user_group or sys_choice. Its label is Breakdown Source.

- Table name: `pa_dimensions`  |  Label: Breakdown Source  |  Release: Brazil
- Class chain: `pa_dimensions` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_dimensions`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | DC active | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if elements are collected for this source. |
| `conditions` | Conditions | conditions |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Filter on the table, as an encoded query. |
| `description` | Description | translated_text |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | What the list of elements is. |
| `empty_value` | Label for unmatched | translated_field |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Label for records without a matching element. |
| `facts_table` | Facts table | table_name |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Table the elements come from, for example sys_user_group or sys_choice. |
| `field` | Field | field_name |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Column with the value that identifies an element, often sys_id. |
| `manual_breakdown` | Manual Breakdown | string |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Manual breakdown that supplies the elements. |
| `name` | Name | translated_field |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Name of the breakdown source. |
| `security_type` | Security type | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Whether the security list blocks (1) or allows (2) the listed elements. |
| `sys_overrides` | Overrides | reference | `pa_dimensions` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Breakdown source in a parent domain that this one replaces. |

## Inherited columns available on `pa_dimensions`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_dimensions`.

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

### Choice values for `pa_dimensions.security_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Deny List |
| `2` | Allow List |

## Outgoing references from `pa_dimensions` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_overrides` | `pa_dimensions` | `sys_overrides.name` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pa_dimensions` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pa_breakdowns` | `dimension` | `pa_dimensions` |
| `pa_dimensions` | `sys_overrides` | `pa_dimensions` |

## Related tables and join paths

- `pa_breakdowns` — via pa_breakdowns.dimension -> pa_dimensions. Breakdowns that use it

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- To turn pa_scores_l1.element into a name, look the value up in facts_table through field. If the source is a bucket group, look in pa_buckets (not curated). This is inferred from the structure.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-architecture.html
