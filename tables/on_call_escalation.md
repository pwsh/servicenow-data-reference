---
table: on_call_escalation
label: "On-Call Escalation"
extends: null
ancestors: []
group: oncall
display_field: source
release: brazil
kind: table
availability: plugin (On-Call Scheduling)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/subflows-installed-on-call-scheduling.html
---

# On-Call Escalation [`on_call_escalation`]

> **Plugin table:** created by the **[On-Call Scheduling](../plugins/on-call-scheduling.md)** plugin; not on a base instance.

**TL;DR:** One run of an on-call escalation for a record, such as an incident. Use it to measure how fast support groups respond.

- Table name: `on_call_escalation`  |  Label: On-Call Escalation  |  Release: Brazil
- Class chain: `on_call_escalation`
- Display field: `source` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `on_call_escalation`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `acknowledged` | Acknowledged | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Whether someone confirmed the call for help. |
| `acknowledged_at` | Acknowledged at | glide_date_time |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | When it was confirmed. Empty if nobody did. |
| `acknowledged_comm` | Acknowledged notification | reference | `on_call_escalation_comm` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | The notification that was confirmed; leads to the person who responded. |
| `active` | Active | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Whether the escalation is still running. |
| `category` | Category | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Style of escalation: assign on confirmation, assign automatically, only notify, or conference call. |
| `channels` | Channels | glide_list |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Communication channels used, as a list. |
| `end_time` | End time | glide_date_time |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | When the escalation ended. |
| `group` | Group | reference | `sys_user_group` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Support group that was called. |
| `ignore_def_reminders` | Ignore Definition Reminders | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | True when reminder settings of the step definitions are skipped. |
| `pa_number_list` | Number List | integer (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Technical helper for Performance Analytics breakdowns. Not a measurement. |
| `parent_escalation_level` | Parent escalation level | reference | `on_call_escalation_level` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Level of another escalation that started this one. |
| `source` | Source | document_id |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Sys_id of the record being escalated, often an incident. Its table is in the table column. |
| `start_time` | Start time | glide_date_time |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | When the escalation began. |
| `status` | Status | string (choice) |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Live, completed or cancelled. |
| `subflow_context` | Subflow context | reference | `sys_flow_context` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Technical link to the flow run behind the escalation. |
| `table` | Table | table_name |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Table name of the record in source. |
| `time_to_acknowledge` | Time to acknowledge | glide_duration |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Time from start to confirmation. Use it for response time averages. |
| `workflow_context` | Workflow context | reference | `wf_context` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Technical link to the older workflow run, if one was used. |

## Inherited columns available on `on_call_escalation`

These come from parent classes (or are platform system fields) and can be queried directly on `on_call_escalation`.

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

### Choice values for `on_call_escalation.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `assign_by_acknowledgement` | Assign By Acknowledgement |
| `auto_assignment` | Auto Assignment |
| `notify_manual_assignment` | Notify And Manual Assignment |
| `conferencing` | Conferencing Hunt |

### Choice values for `on_call_escalation.pa_number_list`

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

### Choice values for `on_call_escalation.status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `live` | Live |
| `completed` | Completed |
| `cancelled` | Cancelled |

## Outgoing references from `on_call_escalation` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `acknowledged_comm` | `on_call_escalation_comm` | `acknowledged_comm.?` |
| `group` | `sys_user_group` | `group.name` |
| `parent_escalation_level` | `on_call_escalation_level` | `parent_escalation_level.?` |
| `subflow_context` | `sys_flow_context` | `subflow_context.?` |
| `workflow_context` | `wf_context` | `workflow_context.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sys_user_group` — via on_call_escalation.group -> sys_user_group. Group that was called.
- `incident` — via on_call_escalation.source -> incident. Escalated ticket, when table is incident.

## Notes for models

- The checked instance has no rows.
- Details are in child tables: on_call_escalation_level (escalation), then on_call_escalation_con_attempt (escalation_level), then on_call_escalation_comm (contact_attempt) with the person in user.
- Join the ticket with source = its sys_id and table = its table name.
- One ticket can have several escalations. Count distinct source for tickets.
- For the average response time use only rows where acknowledged is true.
- Durations are stored as a date-time counted from 1970-01-01 00:00:00. Convert to seconds before you average or compare.
- Instance check: plugin: Not on a base instance; created by the On-Call Scheduling plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/subflows-installed-on-call-scheduling.html
