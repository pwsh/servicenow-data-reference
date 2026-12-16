---
table: roster_schedule_span
label: "Roster Schedule Entry"
extends: cmn_schedule_span
ancestors: [cmn_schedule_span, business_calendar_span]
group: oncall
display_field: name
release: brazil
kind: table
availability: plugin (On-Call Scheduling)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/config-update-shift-oncall.html
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/schedule-time-off-and-cover-oncall.html
---

# Roster Schedule Entry [`roster_schedule_span`]

> **Plugin table:** created by the **[On-Call Scheduling](../plugins/on-call-scheduling.md)** plugin; not on a base instance.

**TL;DR:** An exception in an on-call roster: cover by somebody else, extra time, or time off. It must be applied on top of the normal rotation.

- Table name: `roster_schedule_span`  |  Label: Roster Schedule Entry  |  Release: Brazil
- Class chain: `roster_schedule_span` → `cmn_schedule_span` → `business_calendar_span`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `roster_schedule_span`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `roster` | Roster | reference | `cmn_rota_roster` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Roster the exception applies to. |
| `roster_schedule_span_proposal` | Roster schedule span proposal | reference | `roster_schedule_span_proposal` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Time-off request that produced the entry, if any. |

## Inherited columns available on `roster_schedule_span`

These come from parent classes (or are platform system fields) and can be queried directly on `roster_schedule_span`.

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

## Outgoing references from `roster_schedule_span` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `roster` | `cmn_rota_roster` | `roster.name` |
| `roster_schedule_span_proposal` | `roster_schedule_span_proposal` | `roster_schedule_span_proposal.number` |
| `group` | `sys_user_group` | `group.name` |
| `parent` | `cmn_schedule_span` | `parent.name` |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `user` | `sys_user` | `user.name` |
| `calendar` | `business_calendar` | `calendar.label` |
| `span_name` | `business_calendar_span_name` | `span_name.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `roster_schedule_span` or its parents)

| From table | Column | Points at |
|---|---|---|
| `roster_schedule_span_proposal` | `roster_schedule_span` | `roster_schedule_span` |
| `cmn_schedule_span` | `parent` | `cmn_schedule_span` |

## Related tables and join paths

- `cmn_rota_roster` — via roster_schedule_span.roster -> cmn_rota_roster. Roster that is changed.
- `sys_user` — via roster_schedule_span.user -> sys_user. Person who covers or is absent.
- `roster_schedule_span_proposal` — via roster_schedule_span.roster_schedule_span_proposal -> roster_schedule_span_proposal. Request behind the entry.

## Notes for models

- The checked instance has no rows.
- The person is in the inherited user column, the kind in type (on_call, time_off, time_off_in_approval, time_off_rejected).
- Ignore time_off_in_approval and time_off_rejected when you compute who is on duty: those absences do not count (inferred).
- Instance check: plugin: Not on a base instance; created by the On-Call Scheduling plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/config-update-shift-oncall.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/schedule-time-off-and-cover-oncall.html
