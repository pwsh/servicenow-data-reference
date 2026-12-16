---
table: cmn_rota
label: "Shift"
extends: null
ancestors: []
group: oncall
display_field: name
release: brazil
kind: table
availability: plugin (On-Call Scheduling)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/manage-schedules-and-shifts.html
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/oncall-schedule-engine.html
---

# Shift [`cmn_rota`]

> **Plugin table:** created by the **[On-Call Scheduling](../plugins/on-call-scheduling.md)** plugin; not on a base instance.

**TL;DR:** One on-call shift of a support group: which hours are covered and what happens when nobody responds. Start here for questions about who is on call for a group.

- Table name: `cmn_rota`  |  Label: Shift  |  Release: Brazil
- Class chain: `cmn_rota`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_rota`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Whether the shift is in use. Filter on true for current coverage. |
| `background_color` | Background Color | color |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Color of the shift in the calendar. Display only. |
| `based_on` | Based on | reference | `cmn_schedule` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Schedule this shift was derived from, if any. |
| `catch_all` | Catch-all | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Who is contacted last when nobody in the escalation answered. |
| `catch_all_member` | Catch-all member | reference | `sys_user` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | The one person contacted when the last-resort option is an individual. |
| `catch_all_roster` | Catch-all roster | reference | `cmn_rota_roster` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Roster contacted as last resort when the whole escalation went unanswered. |
| `catch_all_wait_time` | Catch-all wait time | glide_duration |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Waiting time that belongs to the last-resort contact. |
| `coverage_interval` | Get coverage for | repeat_count |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | How many days or weeks of coverage to fetch; the unit is in coverage_lead_type. |
| `coverage_lead_type` | Coverage interval | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Unit for coverage_interval, daily or weekly. |
| `group` | Group | reference | `sys_user_group` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Support group that the shift covers. Start here to find on-call people for a group. |
| `last_reminder_time` | Last reminder time | glide_date_time |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | When the most recent reminder about upcoming on-call duty went out for this shift. |
| `name` | Name | string |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Name of the shift. |
| `override_user_contact_preference` | Override user preference | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | True when the shift's contact settings win over each person's own. |
| `reminder_lead_time` | Reminder lead time (days) | integer |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Days before duty starts that the reminder is sent. |
| `schedule` | Schedule | reference | `cmn_schedule` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Hours during which the shift needs coverage. Not who is on duty; that is per member. |
| `schedule_engine` | Schedule engine | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Which generation of the scheduling logic computes the rotations. |
| `send_reminders` | Send on-call reminders | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Whether members get reminders of upcoming duty. |
| `state` | State | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Draft while unfinished; empty means the shift is published. |
| `use_custom_escalation` | Use custom escalation | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | True when escalation follows the shift's escalation sets, not the plain roster order. |

## Inherited columns available on `cmn_rota`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_rota`.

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

### Choice values for `cmn_rota.catch_all`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `group_manager` | Notify Group Manager |
| `individual` | Notify Individual |
| `all` | Notify All |

### Choice values for `cmn_rota.coverage_lead_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `daily` | Daily |
| `weekly` | Weekly |

### Choice values for `cmn_rota.schedule_engine`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `old_schedule_engine` | Old schedule engine |
| `2024_schedule_engine` | 2024 schedule engine |

### Choice values for `cmn_rota.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `draft` | Draft |

## Outgoing references from `cmn_rota` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `based_on` | `cmn_schedule` | `based_on.name` |
| `catch_all_member` | `sys_user` | `catch_all_member.name` |
| `catch_all_roster` | `cmn_rota_roster` | `catch_all_roster.name` |
| `group` | `sys_user_group` | `group.name` |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_rota` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmn_rota_escalation_set` | `cmn_rota` | `cmn_rota` |
| `cmn_rota_roster` | `rota` | `cmn_rota` |

## Related tables and join paths

- `sys_user_group` — via cmn_rota.group -> sys_user_group. Group that the shift covers.
- `cmn_rota_roster` — via cmn_rota_roster.rota -> cmn_rota. Rosters of the shift.
- `cmn_schedule` — via cmn_rota.schedule -> cmn_schedule. Hours that need coverage.
- `cmn_rota_escalation_set` — via cmn_rota_escalation_set.cmn_rota -> cmn_rota. Custom escalation rules.

## Notes for models

- Chain: cmn_rota (group) -> cmn_rota_roster (rota) -> cmn_rota_member (roster) -> cmn_schedule (rotation_schedule) -> cmn_schedule_span (schedule).
- Who is on call now, step by step: take active shifts of the group whose state is not draft, their active rosters, and members with from <= today and to empty or >= today. Then find the member whose rotation schedule has an entry that covers this moment, and check that the moment also lies inside cmn_rota.schedule.
- Plain SQL cannot answer this reliably. A repeating entry is stored once with its repeat rule, so the current turn has to be computed, in the schedule's time zone. Then exclusions, time off and cover entries still have to be applied. Use the on-call calendar or the platform's on-call script functions for the live answer (script functions not checked).
- SQL works well for coverage reports: groups without an active shift, rosters without members, shifts still in draft.
- state is empty for a published shift, so test for empty or not equal to draft.
- One group can have several shifts, and one shift several rosters. Expect more than one person on call.
- Instance check: plugin: Not on a base instance; created by the On-Call Scheduling plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/manage-schedules-and-shifts.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/oncall-schedule-engine.html
