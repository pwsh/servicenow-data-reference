---
table: business_calendar_span
label: "Business Calendar Entry"
extends: null
ancestors: []
group: platform
display_field: span_name
release: brazil
kind: table
availability: plugin (Business Calendars)
sources:
---

# Business Calendar Entry [`business_calendar_span`]

> **Plugin table:** created by the **[Business Calendars](../plugins/field-service-management.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One period in a calendar, such as a week or a month. Parent table of schedule entries and fiscal periods.

- Table name: `business_calendar_span`  |  Label: Business Calendar Entry  |  Release: Brazil
- Class chain: `business_calendar_span`
- Display field: `span_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmn_schedule_span`, `fiscal_period`, `roster_schedule_span`

## Columns defined on `business_calendar_span`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `calendar` | Calendar | reference | `business_calendar` | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Calendar the period belongs to. |
| `counter` | Counter | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Running number of the period (inferred). |
| `end` | End | calendar_date_time |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | End of the period. |
| `index0` | Index0 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `index1` | Index1 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `index2` | Index2 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `index3` | Index3 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `index4` | Index4 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `index5` | Index5 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `index6` | Index6 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `index7` | Index7 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `index8` | Index8 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `index9` | Index9 | integer |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Technical position number in the calendar. |
| `span_name` | Name | reference | `business_calendar_span_name` | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Name record of the period. |
| `start` | Start | calendar_date_time |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Start of the period. |

## Inherited columns available on `business_calendar_span`

These come from parent classes (or are platform system fields) and can be queried directly on `business_calendar_span`.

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

## Outgoing references from `business_calendar_span` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `calendar` | `business_calendar` | `calendar.label` |
| `span_name` | `business_calendar_span_name` | `span_name.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `business_calendar` — via business_calendar_span.calendar -> business_calendar. Calendar that owns the period.
- `cmn_schedule_span` — via cmn_schedule_span.schedule -> cmn_schedule. Child table with schedule entries.

## Notes for models

- For rows of cmn_schedule_span and its children use their own columns (schedule, start_date_time), not calendar, start and end (inferred).
- 316 of the 2393 rows on the checked instance are schedule entries, including fiscal periods.
- No page about this table was read. The text rests on names, types and choices.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

