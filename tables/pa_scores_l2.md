---
table: pa_scores_l2
label: "Score Level 2"
extends: null
ancestors: []
group: analytics
display_field: value
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/configure-breakdown-matrix.html
---

# Score Level 2 [`pa_scores_l2`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** Scores split by two breakdowns at once. Each row divides one pa_scores_l1 row by a second breakdown.

- Table name: `pa_scores_l2`  |  Label: Score Level 2  |  Release: Brazil
- Class chain: `pa_scores_l2`
- Display field: `value` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_scores_l2`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `breakdown_level2` | Breakdown level2 | reference | `pa_breakdowns` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Second breakdown. |
| `element_level2` | Element level2 | breakdown_element |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Element of the second breakdown, as its stored value or sys_id. |
| `id` | ID | auto_increment |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Automatic number. |
| `ref_id` | Ref ID | reference | `pa_scores_l1` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | First-level score this row splits further. It supplies indicator, period and first breakdown. |
| `value` | Value | decimal |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | The score for the pair of elements. |

## Inherited columns available on `pa_scores_l2`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_scores_l2`.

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

## Outgoing references from `pa_scores_l2` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `breakdown_level2` | `pa_breakdowns` | `breakdown_level2.name` |
| `ref_id` | `pa_scores_l1` | `ref_id.id` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `pa_scores_l1` — via pa_scores_l2.ref_id -> pa_scores_l1. First level
- `pa_breakdowns` — via pa_scores_l2.breakdown_level2 -> pa_breakdowns. Second breakdown

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- Collected for indicators whose collect_breakdown_matrix is true.
- The indicator and the period are on the pa_scores_l1 row.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/configure-breakdown-matrix.html
