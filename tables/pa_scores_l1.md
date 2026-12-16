---
table: pa_scores_l1
label: "Score Level 1"
extends: null
ancestors: []
group: analytics
display_field: id
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-data-flow.html
---

# Score Level 1 [`pa_scores_l1`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** Collected scores of indicators: one row per indicator, period and breakdown element, plus the total.

- Table name: `pa_scores_l1`  |  Label: Score Level 1  |  Release: Brazil
- Class chain: `pa_scores_l1`
- Display field: `id` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pa_scores_l1`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `breakdown` | Breakdown | reference | `pa_breakdowns` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Breakdown of the score. Empty for the total score. |
| `element` | Element | breakdown_element |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Breakdown element, as its stored value or sys_id. Empty for the total score. |
| `id` | ID | auto_increment |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Automatic number, also the display value. pa_scores_l2.ref_id points to the row. |
| `indicator` | Indicator | reference | `pa_indicators` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Indicator the score belongs to. |
| `start_at` | Start at | integer_date |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | First day of the period as a number in the form yyyymmdd. Not a date type. |
| `value` | Value | decimal |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | The score. |

## Inherited columns available on `pa_scores_l1`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_scores_l1`.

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

## Outgoing references from `pa_scores_l1` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `breakdown` | `pa_breakdowns` | `breakdown.name` |
| `indicator` | `pa_indicators` | `indicator.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pa_scores_l1` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pa_scores_l2` | `ref_id` | `pa_scores_l1` |

## Related tables and join paths

- `pa_indicators` — via pa_scores_l1.indicator -> pa_indicators. Indicator
- `pa_breakdowns` — via pa_scores_l1.breakdown -> pa_breakdowns. Breakdown
- `pa_scores_l2` — via pa_scores_l2.ref_id -> pa_scores_l1. Second level

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- Total score: breakdown is empty. Always filter on breakdown, otherwise totals and parts are added together (inferred from the structure; check it on your data).
- start_at is a number such as 20261216. Convert it before joining to a calendar.
- Do not add up the scores of an indicator that counts open records per day. Use the last score of the period.
- Scores are kept for a limited number of periods, so copy them to a warehouse if you need a long history.
- The older table pa_scores has no rows on the checked instance.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/pa-data-flow.html
