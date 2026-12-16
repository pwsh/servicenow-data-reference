---
table: pa_indicators_definition
label: "Pa Indicators Definition"
extends: sys_metadata
ancestors: [sys_metadata]
group: analytics
display_field: name
release: brazil
kind: table
availability: plugin (Performance Analytics)
sources:
  - https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/c_Indicators.html
---

# Pa Indicators Definition [`pa_indicators_definition`]

> **Plugin table:** created by the **[Performance Analytics](../plugins/performance-analytics.md)** plugin; already active before any plugin was added on the checked instance.

**TL;DR:** Parent of pa_indicators. It holds the general settings of a Performance Analytics indicator (KPI): name, calculation, frequency and visibility.

- Table name: `pa_indicators_definition`  |  Label: Pa Indicators Definition  |  Release: Brazil
- Class chain: `pa_indicators_definition` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `pa_indicators`

## Columns defined on `pa_indicators_definition`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `aggregate` | Aggregate | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | How records become a score: 1 count, 2 sum, 3 average, 4 minimum, 5 maximum, 6 count distinct. |
| `calendar` | Calendars | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Standard or business calendar the periods follow. |
| `calendar_freq` | Calendar Frequency | string (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Collection frequency when a business calendar is used. |
| `conditions` | Conditions | conditions |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Extra filter on top of the indicator source, as an encoded query. |
| `description` | Description | translated_text |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | What the indicator measures. |
| `direction` | Direction | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Which way is good: 1 none, 2 minimize, 3 maximize. |
| `display` | Show in library | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if the indicator is shown in the indicator library. |
| `field` | Field | field_name |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Column that is summed, averaged or counted distinct. |
| `formula_allow_null` | Allow formula component to be NULL | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if a formula may use a missing score. |
| `frequency` | Frequency | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | How often scores are collected: 10 daily, 20 weekly, 30 every two weeks, 35 every four weeks, 40 monthly, 50 every two months, 60 quarterly, 65 fiscal quarterly, 70 every six months, 80 yearly, 85 fiscal yearly. |
| `groups` | Groups | glide_list | `sys_user_group` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Groups that can see it, when visible_to is 3. |
| `name` | Name | translated_field |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Name of the indicator. |
| `role_override` | Visible by all roles | boolean |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | True if every role can see it. |
| `roles` | Roles | user_roles |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Roles that can see it. |
| `sys_overrides` | Overrides | reference | `pa_indicators_definition` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Indicator in a parent domain that this one replaces. |
| `type` | Type | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Where scores come from: 1 automated, 2 formula, 3 manual, 4 external. |
| `unit` | Unit | reference | `pa_units` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Unit of the score, such as % or days. |
| `users` | Users | glide_list | `sys_user` | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | Users who can see it, when visible_to is 3. |
| `visible_to` | Visible to | integer (choice) |  | instance, plugin: [Performance Analytics](../plugins/performance-analytics.md) | 2 everyone, 3 only the listed groups and users. |

## Inherited columns available on `pa_indicators_definition`

These come from parent classes (or are platform system fields) and can be queried directly on `pa_indicators_definition`.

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

### Choice values for `pa_indicators_definition.visible_to`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `2` | Everyone |
| `3` | Groups and Users |

## Outgoing references from `pa_indicators_definition` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `sys_overrides` | `pa_indicators_definition` | `sys_overrides.name` |
| `unit` | `pa_units` | `unit.?` |
| `users` | `sys_user` | comma-separated sys_ids; split then join |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pa_indicators_definition` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pa_indicators_definition` | `sys_overrides` | `pa_indicators_definition` |

## Related tables and join paths

- `pa_indicators` — via pa_indicators extends this table. The indicators

## Notes for models

- Part of the Performance Analytics plugin (com.snc.pa), which was active on the checked instance before Premium was added.
- Query pa_indicators. It returns these columns too.
- The meaning of the type, direction, aggregate and frequency numbers comes from the choice lists of pa_indicators.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/now-intelligence/performance-analytics/c_Indicators.html
