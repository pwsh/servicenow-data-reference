---
table: cmn_rota_roster
label: "Roster"
extends: null
ancestors: []
group: oncall
display_field: name
release: brazil
kind: table
availability: plugin (On-Call Scheduling)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/config-roster-oncall.html
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
---

# Roster [`cmn_rota_roster`]

> **Plugin table:** created by the **[On-Call Scheduling](../plugins/on-call-scheduling.md)** plugin; not on a base instance.

**TL;DR:** One line of duty inside a shift, such as primary or secondary. It holds the rotation rhythm and the reminder settings.

- Table name: `cmn_rota_roster`  |  Label: Roster  |  Release: Brazil
- Class chain: `cmn_rota_roster`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_rota_roster`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Whether the roster takes part in on-call operations. |
| `attempts` | Number of reminders | integer |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | How many reminders a silent member gets before escalation moves on. |
| `dow_for_rotate` | Day of week for rotation | integer (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Weekday on which duty changes hands. Here 1 is Monday, unlike rotation_start_dow. |
| `forced_communication_channel` | Forced communication channel | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Channel that must be used, whatever the member prefers. |
| `last_reminder_time` | Last reminder time | glide_date_time |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | When the last duty reminder was sent for this roster. |
| `name` | Name | string |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Name of the roster, for example primary or secondary. |
| `order` | Order | integer |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Position of the roster in the shift; lower is contacted earlier. |
| `reminder_lead_time` | Reminder lead time (days) | integer |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Days of notice in duty reminders for this roster. |
| `rota` | Shift | reference | `cmn_rota` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Shift this roster belongs to. |
| `rotation_all_day` | All day rotation | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | True when duty changes at the day boundary instead of a set clock time. |
| `rotation_interval_count` | Rotate every | repeat_count |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Number of intervals between changes, for example 2 with weekly means every two weeks. |
| `rotation_interval_type` | Rotation interval | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Unit of the rotation: day, week or month. |
| `rotation_payload` | Rotation payload | json |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Technical JSON data of the rotation setup. |
| `rotation_start_date` | Rotation start date | integer_date |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Date the rotation starts counting from. |
| `rotation_start_dom` | Start rotation on | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Day of the month for a monthly change, when monthly rotation uses a specific day. |
| `rotation_start_dom_type` | Monthly rotation type | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Whether a monthly change is on a fixed day or at the end of the month. |
| `rotation_start_dow` | Start rotation on | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Weekday the rotation starts on. Here 1 is Sunday, unlike dow_for_rotate. |
| `rotation_start_time` | Rotation start time | integer_time |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Clock time of the change, in the time zone of the shift's schedule. |
| `send_reminders` | Send on-call reminders | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Whether this roster's members are reminded of upcoming duty. |
| `time_before_escalation` | Time before escalation | glide_duration |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Time from first contacting a silent member to contacting the next one. |
| `time_between_reminders` | Time between reminders | glide_duration |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Pause between two reminders to the same member. |

## Inherited columns available on `cmn_rota_roster`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_rota_roster`.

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

### Choice values for `cmn_rota_roster.dow_for_rotate`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Monday |
| `2` | Tuesday |
| `3` | Wednesday |
| `4` | Thursday |
| `5` | Friday |
| `6` | Saturday |
| `7` | Sunday |

### Choice values for `cmn_rota_roster.forced_communication_channel`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `email` | Email |

### Choice values for `cmn_rota_roster.rotation_interval_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `daily` | Daily |
| `weekly` | Weekly |
| `monthly` | Monthly |

### Choice values for `cmn_rota_roster.rotation_start_dom`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 |
| `2` | 2 |
| `3` | 3 |
| `4` | 4 |
| `5` | 5 |
| `6` | 6 |
| `7` | 7 |
| `8` | 8 |
| `9` | 9 |
| `10` | 10 |
| `11` | 11 |
| `12` | 12 |
| `13` | 13 |
| `14` | 14 |
| `15` | 15 |
| `16` | 16 |
| `17` | 17 |
| `18` | 18 |
| `19` | 19 |
| `20` | 20 |
| `21` | 21 |
| `22` | 22 |
| `23` | 23 |
| `24` | 24 |
| `25` | 25 |
| `26` | 26 |
| `27` | 27 |
| `28` | 28 |
| `29` | 29 |
| `30` | 30 |
| `31` | 31 |

### Choice values for `cmn_rota_roster.rotation_start_dom_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `specific_day` | Specific day |
| `last_working_day_of_month` | Last day of the month |

### Choice values for `cmn_rota_roster.rotation_start_dow`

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

## Outgoing references from `cmn_rota_roster` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `rota` | `cmn_rota` | `rota.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_rota_roster` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmn_rota` | `catch_all_roster` | `cmn_rota_roster` |
| `cmn_rota_esc_step_def` | `cmn_rota_roster_rtm` | `cmn_rota_roster` |
| `cmn_rota_esc_step_def` | `cmn_rota_rosters` | `cmn_rota_roster` |
| `cmn_rota_member` | `roster` | `cmn_rota_roster` |
| `roster_schedule_span` | `roster` | `cmn_rota_roster` |

## Related tables and join paths

- `cmn_rota` — via cmn_rota_roster.rota -> cmn_rota. Shift and group.
- `cmn_rota_member` — via cmn_rota_member.roster -> cmn_rota_roster. People in the rotation.
- `roster_schedule_span` — via roster_schedule_span.roster -> cmn_rota_roster. Cover and time off.

## Notes for models

- Default escalation goes through the rosters of a shift by order. If cmn_rota.use_custom_escalation is true, the steps in cmn_rota_esc_step_def count instead.
- Weekday numbers differ: dow_for_rotate has 1 = Monday, rotation_start_dow has 1 = Sunday.
- With 2 reminders at a 10 minute pause, the next person is contacted after 30 minutes, because the first contact also has its waiting time.
- Durations are stored as a date-time counted from 1970-01-01 00:00:00. Convert to seconds before you average or compare.
- Instance check: plugin: Not on a base instance; created by the On-Call Scheduling plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/config-roster-oncall.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
