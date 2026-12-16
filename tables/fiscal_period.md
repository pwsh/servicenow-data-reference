---
table: fiscal_period
label: "Fiscal Period"
extends: cmn_schedule_span
ancestors: [cmn_schedule_span, business_calendar_span]
group: org
display_field: name
release: brazil
kind: table
availability: plugin (Fiscal Calendar)
sources:
---

# Fiscal Period [`fiscal_period`]

> **Plugin table:** created by the **[Fiscal Calendar](../plugins/project-and-financial-management.md)** plugin; not on a base instance.

**TL;DR:** One period of the financial year: a year, quarter, month or week. Use it to group costs by fiscal time.

- Table name: `fiscal_period`  |  Label: Fiscal Period  |  Release: Brazil
- Class chain: `fiscal_period` → `cmn_schedule_span` → `business_calendar_span`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `fiscal_period`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `fiscal_end_date_time` | Fiscal end date time | glide_date_time |  | instance, plugin: [Fiscal Calendar](../plugins/project-and-financial-management.md) | End of the fiscal period as a normal date-time. Use it for joins by date. |
| `fiscal_start_date_time` | Fiscal start date time | glide_date_time |  | instance, plugin: [Fiscal Calendar](../plugins/project-and-financial-management.md) | Start of the fiscal period as a normal date-time. Use it for joins by date. |
| `fiscal_type` | Fiscal Type | string (choice) |  | instance, plugin: [Fiscal Calendar](../plugins/project-and-financial-management.md) | Length of the period: year, quarter, month, week or a 4-4-5 style period. |
| `fiscal_year` | Fiscal Year | reference | `fiscal_period` | instance, plugin: [Fiscal Calendar](../plugins/project-and-financial-management.md) | The year row, in this same table, that contains the period. |
| `open` | Open | boolean |  | instance, plugin: [Fiscal Calendar](../plugins/project-and-financial-management.md) | Whether the period is still open. |
| `parent_period` | Parent Period | reference | `fiscal_period` | instance, plugin: [Fiscal Calendar](../plugins/project-and-financial-management.md) | Next larger period, for example the quarter of a month. Not the inherited parent column. |

## Inherited columns available on `fiscal_period`

These come from parent classes (or are platform system fields) and can be queried directly on `fiscal_period`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `all_day` | boolean |  | `cmn_schedule_span` |
| `days_of_week` | days_of_week |  | `cmn_schedule_span` |
| `end_date_time` | schedule_date_time |  | `cmn_schedule_span` |
| `float_day` | string |  | `cmn_schedule_span` |
| `float_week` | string |  | `cmn_schedule_span` |
| `group` | reference | `sys_user_group` | `cmn_schedule_span` |
| `month` | month_of_year |  | `cmn_schedule_span` |
| `monthly_type` | string |  | `cmn_schedule_span` |
| `name` | string |  | `cmn_schedule_span` |
| `notes` | string |  | `cmn_schedule_span` |
| `override_start_date` | integer_date |  | `cmn_schedule_span` |
| `parent` | reference | `cmn_schedule_span` | `cmn_schedule_span` |
| `repeat_count` | repeat_count |  | `cmn_schedule_span` |
| `repeat_type` | repeat_type |  | `cmn_schedule_span` |
| `repeat_until` | integer_date |  | `cmn_schedule_span` |
| `schedule` | reference | `cmn_schedule` | `cmn_schedule_span` |
| `show_as` | string |  | `cmn_schedule_span` |
| `start_date_time` | schedule_date_time |  | `cmn_schedule_span` |
| `type` | string |  | `cmn_schedule_span` |
| `user` | reference | `sys_user` | `cmn_schedule_span` |
| `yearly_type` | string |  | `cmn_schedule_span` |
| `calendar` | reference | `business_calendar` | `business_calendar_span` |
| `counter` | integer |  | `business_calendar_span` |
| `end` | calendar_date_time |  | `business_calendar_span` |
| `index0` | integer |  | `business_calendar_span` |
| `index1` | integer |  | `business_calendar_span` |
| `index2` | integer |  | `business_calendar_span` |
| `index3` | integer |  | `business_calendar_span` |
| `index4` | integer |  | `business_calendar_span` |
| `index5` | integer |  | `business_calendar_span` |
| `index6` | integer |  | `business_calendar_span` |
| `index7` | integer |  | `business_calendar_span` |
| `index8` | integer |  | `business_calendar_span` |
| `index9` | integer |  | `business_calendar_span` |
| `span_name` | reference | `business_calendar_span_name` | `business_calendar_span` |
| `start` | calendar_date_time |  | `business_calendar_span` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `fiscal_period.fiscal_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `month` | Month |
| `quarter` | Quarter |
| `year` | Year |
| `week` | Week |
| `445quarter` | Quarter |
| `445period` | Period |
| `quadweek` | Period |

## Outgoing references from `fiscal_period` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `fiscal_year` | `fiscal_period` | `fiscal_year.name` |
| `parent_period` | `fiscal_period` | `parent_period.name` |
| `group` | `sys_user_group` | `group.name` |
| `parent` | `cmn_schedule_span` | `parent.name` |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `user` | `sys_user` | `user.name` |
| `calendar` | `business_calendar` | `calendar.label` |
| `span_name` | `business_calendar_span_name` | `span_name.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `fiscal_period` or its parents)

| From table | Column | Points at |
|---|---|---|
| `apm_app_indicator_score` | `fiscal_period` | `fiscal_period` |
| `apm_app_score` | `fiscal_period` | `fiscal_period` |
| `fiscal_period` | `fiscal_year` | `fiscal_period` |
| `fiscal_period` | `parent_period` | `fiscal_period` |
| `sn_apm_tpm_technology_risk` | `fiscal_period` | `fiscal_period` |
| `cmn_schedule_span` | `parent` | `cmn_schedule_span` |

## Related tables and join paths

- `fiscal_period` — via fiscal_period.fiscal_year -> fiscal_period. Year of the period.
- `fiscal_period` — via fiscal_period.parent_period -> fiscal_period. Next larger period.
- `cmn_schedule` — via fiscal_period.schedule -> cmn_schedule. Fiscal calendar, through the inherited column.

## Notes for models

- Find the period of a date with fiscal_start_date_time <= date and fiscal_end_date_time >= date, plus one fiscal_type. Without the type filter each date matches a year, a quarter and a month, and sums multiply.
- fiscal_year and parent_period point to rows of this same table.
- The inherited start_date_time is in schedule format. Prefer the fiscal_ columns.
- No page about this table was read. The text rests on names, types and choices.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

