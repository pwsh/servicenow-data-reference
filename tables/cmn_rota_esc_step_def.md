---
table: cmn_rota_esc_step_def
label: "Shift Escalation Step Definition"
extends: null
ancestors: []
group: oncall
display_field: name
release: brazil
kind: table
availability: plugin (On-Call Scheduling)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/c_OnCallScheduling.html
---

# Shift Escalation Step Definition [`cmn_rota_esc_step_def`]

> **Plugin table:** created by the **[On-Call Scheduling](../plugins/on-call-scheduling.md)** plugin; not on a base instance.

**TL;DR:** One step of a custom escalation: whom to contact, how often, and how long to wait before the next step.

- Table name: `cmn_rota_esc_step_def`  |  Label: Shift Escalation Step Definition  |  Release: Brazil
- Class chain: `cmn_rota_esc_step_def`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_rota_esc_step_def`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cmn_notif_devices` | Devices | glide_list | `cmn_notif_device` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Notification devices contacted in this step. |
| `cmn_rota_roster_rtm` | Roster | reference | `cmn_rota_roster` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Single roster linked to the step. Compare with the list in cmn_rota_rosters. |
| `cmn_rota_rosters` | Rosters | glide_list | `cmn_rota_roster` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Rosters contacted in this step, as a list. |
| `escalation_level` | Escalation level | integer |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Step number; level 1 is tried first. |
| `escalation_set` | Escalation set | reference | `cmn_rota_escalation_set` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Escalation set the step belongs to. |
| `forced_communication_channel` | Forced communication channel | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Channel that must be used in this step. |
| `group_manager` | Group manager | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | True when the group's manager is contacted. |
| `group_manager_field` | Group manager field | field_name |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Field from which the manager is read. |
| `name` | Name | string |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Name of the step. |
| `reminders` | Number of reminders | integer |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | How many reminders are sent in this step. |
| `roster_escalation` | Roster escalation | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Whether only the member on duty or all roster members are contacted. |
| `roster_position` | Roster position | string |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Positions of the contacted rosters within the shift, as a comma list. |
| `rotate_through_member` | Rotate through member | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | True when the step goes through the roster's members one after another. |
| `sys_user_groups` | Groups | glide_list | `sys_user_group` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Extra groups contacted in this step. |
| `sys_users` | Users | glide_list | `sys_user` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Extra people contacted in this step. |
| `time_between_reminders` | Time between reminders | glide_duration |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Pause between reminders in this step. |
| `time_to_next_step` | Time to next step | glide_duration |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Wait before the next step starts. |

## Inherited columns available on `cmn_rota_esc_step_def`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_rota_esc_step_def`.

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

### Choice values for `cmn_rota_esc_step_def.forced_communication_channel`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `email` | Email |

### Choice values for `cmn_rota_esc_step_def.roster_escalation`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `current_member` | Current member |
| `all_members` | All members |

## Outgoing references from `cmn_rota_esc_step_def` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cmn_notif_devices` | `cmn_notif_device` | comma-separated sys_ids; split then join |
| `cmn_rota_roster_rtm` | `cmn_rota_roster` | `cmn_rota_roster_rtm.name` |
| `cmn_rota_rosters` | `cmn_rota_roster` | comma-separated sys_ids; split then join |
| `escalation_set` | `cmn_rota_escalation_set` | `escalation_set.name` |
| `sys_user_groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `sys_users` | `sys_user` | comma-separated sys_ids; split then join |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmn_rota_escalation_set` — via cmn_rota_esc_step_def.escalation_set -> cmn_rota_escalation_set. Set that owns the step.
- `cmn_rota_roster` — via cmn_rota_esc_step_def.cmn_rota_rosters -> cmn_rota_roster. Rosters in the step (list).
- `sys_user` — via cmn_rota_esc_step_def.sys_users -> sys_user. Extra people in the step (list).

## Notes for models

- Sort by escalation_level inside one escalation_set to read the chain.
- A step can contact rosters, groups, people and the group manager at once. Four columns are lists of sys_ids, so split them before joining.
- Durations are stored as a date-time counted from 1970-01-01 00:00:00. Convert to seconds before you average or compare.
- Instance check: plugin: Not on a base instance; created by the On-Call Scheduling plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/c_OnCallScheduling.html
