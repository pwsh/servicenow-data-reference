---
table: cmn_schedule
label: "Schedule"
extends: business_calendar
ancestors: [business_calendar, sys_metadata]
group: oncall
display_field: name
release: brazil
kind: table
availability: plugin (Advanced Schedules Support)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/oncall-schedule-engine.html
---

# Schedule [`cmn_schedule`]

> **Plugin table:** created by the **[Advanced Schedules Support](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** A schedule: working hours, holidays, maintenance windows, or the duty calendar of one on-call member. The times are in cmn_schedule_span.

- Table name: `cmn_schedule`  |  Label: Schedule  |  Release: Brazil
- Class chain: `cmn_schedule` → `business_calendar` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_schedule`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `document` | Document | string |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Table of the record the schedule was made for, if any. |
| `document_key` | Document key | string |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Sys_id of the record the schedule was made for, if any. |
| `name` | Name | string |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Name of the schedule. Use this one, not the inherited calendar_name. |
| `read_only` | Read only | boolean |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | True when users cannot change the schedule in the interface. |
| `type` | Type | string |  | instance, plugin: [Advanced Schedules Support](../plugins/features-active-by-default.md) | Kind of schedule, as text. |

## Inherited columns available on `cmn_schedule`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_schedule`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `cal_type` | string |  | `business_calendar` |
| `calendar_name` | string |  | `business_calendar` |
| `description` | string |  | `business_calendar` |
| `is_legacy_schedule` | boolean |  | `business_calendar` |
| `label` | translated_field |  | `business_calendar` |
| `parent` | reference | `business_calendar` | `business_calendar` |
| `plural_label` | translated_field |  | `business_calendar` |
| `time_zone` | string |  | `business_calendar` |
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

## Outgoing references from `cmn_schedule` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `parent` | `business_calendar` | `parent.label` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_schedule` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci` | `maintenance_schedule` | `cmn_schedule` |
| `cmdb_ci` | `schedule` | `cmn_schedule` |
| `cmn_rota` | `based_on` | `cmn_schedule` |
| `cmn_rota` | `schedule` | `cmn_schedule` |
| `cmn_rota_member` | `rotation_schedule` | `cmn_schedule` |
| `cmn_schedule_span` | `schedule` | `cmn_schedule` |
| `contract_sla` | `schedule` | `cmn_schedule` |
| `pm_project` | `schedule` | `cmn_schedule` |
| `resource_plan` | `planned_schedule` | `cmn_schedule` |
| `sys_user` | `schedule` | `cmn_schedule` |
| `task_sla` | `schedule` | `cmn_schedule` |
| `business_calendar` | `parent` | `business_calendar` |
| `business_calendar_span` | `calendar` | `business_calendar` |

## Related tables and join paths

- `cmn_schedule_span` — via cmn_schedule_span.schedule -> cmn_schedule. Entries with the actual times.
- `cmn_rota` — via cmn_rota.schedule -> cmn_schedule. Coverage hours of a shift.
- `cmn_rota_member` — via cmn_rota_member.rotation_schedule -> cmn_schedule. Duty calendar of a member.
- `cmdb_ci` — via cmdb_ci.maintenance_schedule -> cmn_schedule. Maintenance window of a CI.

## Notes for models

- Extends business_calendar, so time_zone and the parent calendar are inherited columns.
- The rows mix purposes. On-call calendars are those referenced by cmn_rota.schedule and cmn_rota_member.rotation_schedule.
- cmdb_ci.schedule and cmdb_ci.maintenance_schedule also point here. Read the column names to know which kind of time you get.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/oncall-schedule-engine.html
