---
table: business_calendar
label: "Business Calendar"
extends: sys_metadata
ancestors: [sys_metadata]
group: platform
display_field: label
release: brazil
kind: table
availability: plugin (Business Calendars)
sources:
---

# Business Calendar [`business_calendar`]

> **Plugin table:** created by the **[Business Calendars](../plugins/field-service-management.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** Parent table of all calendars, business and fiscal. Classic schedules (cmn_schedule) are rows here too.

- Table name: `business_calendar`  |  Label: Business Calendar  |  Release: Brazil
- Class chain: `business_calendar` → `sys_metadata`
- Display field: `label` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmn_schedule`

## Columns defined on `business_calendar`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cal_type` | Calendar Type | string (choice) |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Whether it is a business or a fiscal calendar. |
| `calendar_name` | Name | string |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Name of the calendar. For schedules, read cmn_schedule.name. |
| `description` | Description | string |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Free text about the calendar. |
| `is_legacy_schedule` | Is legacy schedule | boolean |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | True when the row is a classic schedule (inferred from the name). |
| `label` | Label | translated_field |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Translated singular label shown to users. |
| `parent` | Parent | reference | `business_calendar` | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Calendar whose hours limit this one. Empty if it stands alone. |
| `plural_label` | Plural label | translated_field |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Translated plural label. |
| `time_zone` | Time zone | string (choice) |  | instance, plugin: [Business Calendars](../plugins/field-service-management.md) | Time zone of the calendar. Empty means floating, so no fixed zone. |

## Inherited columns available on `business_calendar`

These come from parent classes (or are platform system fields) and can be queried directly on `business_calendar`.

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

### Choice values for `business_calendar.cal_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `business_calendar` | Business Calendar |
| `fiscal_calendar` | Fiscal Calendar |

### Choice values for `business_calendar.time_zone`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NULL_OVERRIDE` | -- Floating -- |

## Outgoing references from `business_calendar` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `parent` | `business_calendar` | `parent.label` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `business_calendar` or its parents)

| From table | Column | Points at |
|---|---|---|
| `business_calendar` | `parent` | `business_calendar` |
| `business_calendar_span` | `calendar` | `business_calendar` |

## Related tables and join paths

- `business_calendar_span` — via business_calendar_span.calendar -> business_calendar. Periods of the calendar.
- `cmn_schedule` — via cmn_schedule.parent -> business_calendar. Schedules extend this table and can be limited by a parent.

## Notes for models

- Only 4 of the 107 rows on the checked instance are not schedules. Query cmn_schedule for working hours and on-call calendars.
- Name columns differ: calendar_name here, name on cmn_schedule.
- No page about this table was read. The text rests on names, types and choices.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

