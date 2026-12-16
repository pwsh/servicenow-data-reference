---
table: cmn_schedule_span
label: "Schedule Entry"
extends: business_calendar_span
ancestors: [business_calendar_span]
group: oncall
display_field: name
release: brazil
kind: table
availability: plugin (Advanced Schedules Support)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
---

# Schedule Entry [`cmn_schedule_span`]

> **Plugin table:** created by the **[Advanced Schedules Support](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One entry in a schedule: a working time block, a holiday, an on-call turn or time off. It may stand for a whole repeating series.

- Table name: `cmn_schedule_span`  |  Label: Schedule Entry  |  Release: Brazil
- Class chain: `cmn_schedule_span` → `business_calendar_span`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `fiscal_period`, `roster_schedule_span`

## Columns defined on `cmn_schedule_span`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `all_day` | All day | boolean |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | True when the entry covers entire days. |
| `days_of_week` | Repeat on | days_of_week |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Weekdays of a weekly repeat, stored as day digits. |
| `end_date_time` | End date time | schedule_date_time |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | End of the first occurrence, not of the whole series. See the table notes for its format. |
| `float_day` | Float day | string (choice) |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Weekday for a rule such as second Tuesday. 1 is Sunday. |
| `float_week` | Float week | string (choice) |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Which week of the month the rule means, first to fourth or last. |
| `group` | Group | reference | `sys_user_group` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Group the entry is for. Added by On-Call Scheduling. |
| `month` | Month | month_of_year |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Month for a yearly repeat. |
| `monthly_type` | Monthly type | string (choice) |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | How a monthly repeat picks its day. |
| `name` | Name | string |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Title of the entry, for example a holiday. |
| `notes` | Notes | string |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Free text. Added by On-Call Scheduling. |
| `override_start_date` | Overridden Start Date | integer_date |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Date of the occurrence that this entry replaces. |
| `parent` | Overridden Item | reference | `cmn_schedule_span` | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Repeating entry that this single occurrence replaces. Empty for normal entries. |
| `repeat_count` | Repeat every | repeat_count |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Interval between repeats, for example 2 with weekly is every other week. |
| `repeat_type` | Repeats | repeat_type (choice) |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Repeat rule. Empty means the entry happens once. |
| `repeat_until` | Repeat until | integer_date |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Last date of the series. Empty means no end date is set. |
| `schedule` | Schedule | reference | `cmn_schedule` | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Schedule this entry belongs to. |
| `show_as` | Show as | string (choice) |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | How the time counts: busy, free, tentative or on call. |
| `start_date_time` | Start date time | schedule_date_time |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Start of the first occurrence. Later ones must be computed from the repeat rule. |
| `type` | Type | string (choice) |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Kind of entry: excluded time, time off, on-call duty, meeting and so on. |
| `user` | User | reference | `sys_user` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Person the entry is for, such as the one on duty or absent. |
| `yearly_type` | Yearly type | string (choice) |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Whether a yearly repeat uses a fixed date or a rule. |

## Inherited columns available on `cmn_schedule_span`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_schedule_span`.

| Column | Type | References | Defined on |
|---|---|---|---|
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

### Choice values for `cmn_schedule_span.float_day`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Sunday |
| `2` | Monday |
| `3` | Tuesday |
| `4` | Wednesday |
| `5` | Thursday |
| `6` | Friday |
| `7` | Saturday |

### Choice values for `cmn_schedule_span.float_week`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1st |
| `2` | 2nd |
| `3` | 3rd |
| `4` | 4th |
| `last` | Last |

### Choice values for `cmn_schedule_span.monthly_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `dom` | Day of the month |
| `ldom` | Last Day of the Month |
| `lwdom` | Last Week Day of the Month |
| `nth` | Day of the Week |

### Choice values for `cmn_schedule_span.repeat_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NULL_OVERRIDE` | Does not repeat |
| `daily` | Daily |
| `weekdays` | Every Weekday (Mon-Fri) |
| `weekends` | Every Weekend (Sat, Sun) |
| `weekMWF` | Every Mon, Wed, Fri |
| `weekTT` | Every Tue, Thu |
| `weekly` | Weekly |
| `monthly` | Monthly |
| `yearly` | Yearly |
| `specific` | Specific |

### Choice values for `cmn_schedule_span.show_as`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `busy` | Busy |
| `free` | Free |
| `tentative` | Tentative |
| `on_call` | On call |

### Choice values for `cmn_schedule_span.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `time_off` | Time off |
| `appointment` | Appointment |
| `meeting` | Meeting |
| `call` | Phone call |
| `exclude` | Excluded |
| `on_call` | On call |
| `time_off_in_approval` | Time off - In approval |
| `time_off_rejected` | Time off - rejected |

### Choice values for `cmn_schedule_span.yearly_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `doy` | Day of the year |
| `float` | Floating |

## Outgoing references from `cmn_schedule_span` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `group` | `sys_user_group` | `group.name` |
| `parent` | `cmn_schedule_span` | `parent.name` |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `user` | `sys_user` | `user.name` |
| `calendar` | `business_calendar` | `calendar.label` |
| `span_name` | `business_calendar_span_name` | `span_name.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_schedule_span` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmn_schedule_span` | `parent` | `cmn_schedule_span` |

## Related tables and join paths

- `cmn_schedule` — via cmn_schedule_span.schedule -> cmn_schedule. Schedule that owns the entry.
- `sys_user` — via cmn_schedule_span.user -> sys_user. Person on duty or absent.
- `sys_user_group` — via cmn_schedule_span.group -> sys_user_group. Support group.

## Notes for models

- A repeating entry is one row. start_date_time and end_date_time describe only its first occurrence, so a plain BETWEEN on them misses all later ones.
- start_date_time and end_date_time are schedule_date_time values, not normal date-times. They hold local time as text such as 20261216T080000, and a trailing Z means UTC (general platform knowledge, not checked).
- The time zone comes from the schedule, not from the entry.
- type exclude cuts time out of a schedule. Subtract these rows. show_as free has a similar sense.
- A row with parent filled replaces one occurrence, on override_start_date, of the parent series.
- Child tables: fiscal_period and roster_schedule_span. Filter on sys_class_name if you want only plain entries; 187 of the 316 rows on the checked instance are fiscal periods.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
