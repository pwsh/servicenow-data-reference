---
plugin: on-call-scheduling
title: "On-Call Scheduling"
plugin_id: "com.snc.on_call_rotation"
kind: plugin
labels: ["On-Call Scheduling", "On-Call UI Components for Configurable Workspaces"]
export: instance-planning
release: brazil
doc_type: plugin
---

# On-Call Scheduling

Plans which member of a support group is on duty outside or during office hours, and calls the next person when the first does not answer. Support managers use its data to check coverage and response times.

## What it adds

- Shifts per group, rosters inside a shift, and members with their place in the rotation.
- Custom escalation sets with steps, as an alternative to the plain roster order.
- Trigger rules that start an escalation when a record matches.
- A log of each escalation with its levels, contact attempts, notifications and confirmations.
- Time-off requests and cover entries for rosters.
- The columns group and notes on schedule entries (cmn_schedule_span).

## Install and dependencies

- Name: On-Call Scheduling (`com.snc.on_call_rotation`)
- Kind: plugin, version 2.0.0
- Checked in export `instance-planning`.
- Packages (`sys_package` names used in `plugin` tags): On-Call Scheduling, On-Call UI Components for Configurable Workspaces
- Requires:
  - Schedules (com.glide.schedules)
  - Subscription Based Notifications (com.glide.notification)
  - Remote Tables (com.glide.script.vtable)

## License

No licensing statement was found in the pages read. Check the entitlement before production use.

## On the developer instance (PDI)

- Installed with demo data on 2026-12-16: 13 shifts, 22 rosters, 60 members, 3 escalation sets with 9 steps and 5 trigger rules.
- The escalation log and the time-off tables are empty, so response time queries could not be tested.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`cmn_rota`](../tables/cmn_rota.md) | One shift of a support group. | Shift administrators and shift managers. |
| [`cmn_rota_roster`](../tables/cmn_rota_roster.md) | One line of duty in a shift, with rotation and reminder settings. | Shift administrators. |
| [`cmn_rota_member`](../tables/cmn_rota_member.md) | One person in a roster. | Filled from the group at first, then kept by shift managers. |
| [`cmn_rota_esc_step_def`](../tables/cmn_rota_esc_step_def.md) | One step of a custom escalation. | Shift administrators. |
| [`roster_schedule_span`](../tables/roster_schedule_span.md) | Cover, extra time or time off in a roster. | Members and shift managers in the on-call calendar. |
| [`on_call_escalation`](../tables/on_call_escalation.md) | One run of an escalation for a record. | The on-call flows that a trigger rule starts. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`cmn_rota`](../tables/cmn_rota.md) | Shift |  | yes | One on-call shift of a support group: which hours are covered and what happens when nobody responds. |
| [`cmn_rota_esc_step_def`](../tables/cmn_rota_esc_step_def.md) | Shift Escalation Step Definition |  | yes | One step of a custom escalation: whom to contact, how often, and how long to wait before the next step. |
| [`cmn_rota_escalation_set`](../tables/cmn_rota_escalation_set.md) | Shift Escalation Set |  | yes | A set of custom escalation steps for a shift, used when a record matches its table and condition. |
| [`cmn_rota_member`](../tables/cmn_rota_member.md) | On-call Member |  | yes | One person in one roster, with the dates of membership and the place in the rotation. |
| [`cmn_rota_roster`](../tables/cmn_rota_roster.md) | Roster |  | yes | One line of duty inside a shift, such as primary or secondary. |
| [`on_call_escalation`](../tables/on_call_escalation.md) | On-Call Escalation |  | yes | One run of an on-call escalation for a record, such as an incident. |
| [`roster_schedule_span`](../tables/roster_schedule_span.md) | Roster Schedule Entry | [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | yes | An exception in an on-call roster: cover by somebody else, extra time, or time off. |
| [`roster_schedule_span_proposal`](../tables/roster_schedule_span_proposal.md) | Roster schedule entry proposal | [`task`](../tables/task.md) | yes | A request for on-call time off that needs approval. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [on-call-scheduling-catalog.md](on-call-scheduling-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| On-Call Scheduling | 34 | 411 | [`cmn_rota`](../tables/cmn_rota.md), [`cmn_rota_esc_step_def`](../tables/cmn_rota_esc_step_def.md), [`cmn_rota_escalation_set`](../tables/cmn_rota_escalation_set.md), [`cmn_rota_member`](../tables/cmn_rota_member.md), [`cmn_rota_roster`](../tables/cmn_rota_roster.md), [`on_call_escalation`](../tables/on_call_escalation.md), [`roster_schedule_span`](../tables/roster_schedule_span.md), [`roster_schedule_span_proposal`](../tables/roster_schedule_span_proposal.md) |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | `group` | Group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group the entry is for. Added by On-Call Scheduling. |
| [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | `user` | User | reference | [`sys_user`](../tables/sys_user.md) | Person the entry is for, such as the one on duty or absent. |
| [`incident`](../tables/incident.md) | `trigger_rule` | Trigger Rule | reference | `major_incident_trigger_rule` | Major incident rule that matched this incident. Empty if none did. |

## Choices added

_None found._

## Columns of the new tables

### [`cmn_rota`](../tables/cmn_rota.md) Shift

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | Whether the shift is in use. Filter on true for current coverage. |
| `background_color` | Background Color | color |  | Color of the shift in the calendar. Display only. |
| `based_on` | Based on | reference | [`cmn_schedule`](../tables/cmn_schedule.md) | Schedule this shift was derived from, if any. |
| `catch_all` | Catch-all | string |  | Who is contacted last when nobody in the escalation answered. |
| `catch_all_member` | Catch-all member | reference | [`sys_user`](../tables/sys_user.md) | The one person contacted when the last-resort option is an individual. |
| `catch_all_roster` | Catch-all roster | reference | [`cmn_rota_roster`](../tables/cmn_rota_roster.md) | Roster contacted as last resort when the whole escalation went unanswered. |
| `catch_all_wait_time` | Catch-all wait time | glide_duration |  | Waiting time that belongs to the last-resort contact. |
| `coverage_interval` | Get coverage for | repeat_count |  | How many days or weeks of coverage to fetch; the unit is in coverage_lead_type. |
| `coverage_lead_type` | Coverage interval | string |  | Unit for coverage_interval, daily or weekly. |
| `group` | Group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Support group that the shift covers. Start here to find on-call people for a group. |
| `last_reminder_time` | Last reminder time | glide_date_time |  | When the most recent reminder about upcoming on-call duty went out for this shift. |
| `name` | Name | string |  | Name of the shift. |
| `override_user_contact_preference` | Override user preference | boolean |  | True when the shift's contact settings win over each person's own. |
| `reminder_lead_time` | Reminder lead time (days) | integer |  | Days before duty starts that the reminder is sent. |
| `schedule` | Schedule | reference | [`cmn_schedule`](../tables/cmn_schedule.md) | Hours during which the shift needs coverage. Not who is on duty; that is per member. |
| `schedule_engine` | Schedule engine | string |  | Which generation of the scheduling logic computes the rotations. |
| `send_reminders` | Send on-call reminders | boolean |  | Whether members get reminders of upcoming duty. |
| `state` | State | string |  | Draft while unfinished; empty means the shift is published. |
| `use_custom_escalation` | Use custom escalation | boolean |  | True when escalation follows the shift's escalation sets, not the plain roster order. |

### [`cmn_rota_esc_step_def`](../tables/cmn_rota_esc_step_def.md) Shift Escalation Step Definition

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cmn_notif_devices` | Devices | glide_list | `cmn_notif_device` | Notification devices contacted in this step. |
| `cmn_rota_roster_rtm` | Roster | reference | [`cmn_rota_roster`](../tables/cmn_rota_roster.md) | Single roster linked to the step. Compare with the list in cmn_rota_rosters. |
| `cmn_rota_rosters` | Rosters | glide_list | [`cmn_rota_roster`](../tables/cmn_rota_roster.md) | Rosters contacted in this step, as a list. |
| `escalation_level` | Escalation level | integer |  | Step number; level 1 is tried first. |
| `escalation_set` | Escalation set | reference | [`cmn_rota_escalation_set`](../tables/cmn_rota_escalation_set.md) | Escalation set the step belongs to. |
| `forced_communication_channel` | Forced communication channel | string |  | Channel that must be used in this step. |
| `group_manager` | Group manager | boolean |  | True when the group's manager is contacted. |
| `group_manager_field` | Group manager field | field_name |  | Field from which the manager is read. |
| `name` | Name | string |  | Name of the step. |
| `reminders` | Number of reminders | integer |  | How many reminders are sent in this step. |
| `roster_escalation` | Roster escalation | string |  | Whether only the member on duty or all roster members are contacted. |
| `roster_position` | Roster position | string |  | Positions of the contacted rosters within the shift, as a comma list. |
| `rotate_through_member` | Rotate through member | boolean |  | True when the step goes through the roster's members one after another. |
| `sys_user_groups` | Groups | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Extra groups contacted in this step. |
| `sys_users` | Users | glide_list | [`sys_user`](../tables/sys_user.md) | Extra people contacted in this step. |
| `time_between_reminders` | Time between reminders | glide_duration |  | Pause between reminders in this step. |
| `time_to_next_step` | Time to next step | glide_duration |  | Wait before the next step starts. |

### [`cmn_rota_escalation_set`](../tables/cmn_rota_escalation_set.md) Shift Escalation Set

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | Whether the set is in use. |
| `cmn_rota` | Shift | reference | [`cmn_rota`](../tables/cmn_rota.md) | Shift that owns this set. |
| `condition` | Condition | conditions |  | Filter on the record that decides whether the set applies. |
| `default` | Default | boolean |  | True for the set the shift uses when no other matches. |
| `description` | Description | string |  | Free text about the set. |
| `group` | Group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Support group of the set. |
| `group_escalation` | Group escalation | reference | `on_call_group_escalation` | Group-level escalation that this set belongs to, if any. |
| `name` | Name | string |  | Name of the set. |
| `order` | Order | integer |  | Sequence in which sets are tested; lower first. |
| `override_user_contact_preference` | Override user preference | boolean |  | True when the set's contact settings win over personal ones. |
| `table` | Table | table_name |  | Name of the table whose records the set handles, such as incident. |

### [`cmn_rota_member`](../tables/cmn_rota_member.md) On-call Member

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `from` | From | glide_date |  | First date the person belongs to the roster. Not the date of a duty turn. |
| `member` | Member | reference | [`sys_user`](../tables/sys_user.md) | The person in the rotation. |
| `order` | Order | integer |  | Place in the rotation; decides whose turn follows whose. |
| `roster` | Roster | reference | [`cmn_rota_roster`](../tables/cmn_rota_roster.md) | Roster the person belongs to; leads to the shift and the group. |
| `rotation_schedule` | Rotation schedule | reference | [`cmn_schedule`](../tables/cmn_schedule.md) | Schedule with this member's duty turns. Its entries show when the person is on call. |
| `to` | To | glide_date |  | Last date in the roster. Empty means no end date. |

### [`cmn_rota_roster`](../tables/cmn_rota_roster.md) Roster

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | Whether the roster takes part in on-call operations. |
| `attempts` | Number of reminders | integer |  | How many reminders a silent member gets before escalation moves on. |
| `dow_for_rotate` | Day of week for rotation | integer |  | Weekday on which duty changes hands. Here 1 is Monday, unlike rotation_start_dow. |
| `forced_communication_channel` | Forced communication channel | string |  | Channel that must be used, whatever the member prefers. |
| `last_reminder_time` | Last reminder time | glide_date_time |  | When the last duty reminder was sent for this roster. |
| `name` | Name | string |  | Name of the roster, for example primary or secondary. |
| `order` | Order | integer |  | Position of the roster in the shift; lower is contacted earlier. |
| `reminder_lead_time` | Reminder lead time (days) | integer |  | Days of notice in duty reminders for this roster. |
| `rota` | Shift | reference | [`cmn_rota`](../tables/cmn_rota.md) | Shift this roster belongs to. |
| `rotation_all_day` | All day rotation | boolean |  | True when duty changes at the day boundary instead of a set clock time. |
| `rotation_interval_count` | Rotate every | repeat_count |  | Number of intervals between changes, for example 2 with weekly means every two weeks. |
| `rotation_interval_type` | Rotation interval | string |  | Unit of the rotation: day, week or month. |
| `rotation_payload` | Rotation payload | json |  | Technical JSON data of the rotation setup. |
| `rotation_start_date` | Rotation start date | integer_date |  | Date the rotation starts counting from. |
| `rotation_start_dom` | Start rotation on | string |  | Day of the month for a monthly change, when monthly rotation uses a specific day. |
| `rotation_start_dom_type` | Monthly rotation type | string |  | Whether a monthly change is on a fixed day or at the end of the month. |
| `rotation_start_dow` | Start rotation on | string |  | Weekday the rotation starts on. Here 1 is Sunday, unlike dow_for_rotate. |
| `rotation_start_time` | Rotation start time | integer_time |  | Clock time of the change, in the time zone of the shift's schedule. |
| `send_reminders` | Send on-call reminders | boolean |  | Whether this roster's members are reminded of upcoming duty. |
| `time_before_escalation` | Time before escalation | glide_duration |  | Time from first contacting a silent member to contacting the next one. |
| `time_between_reminders` | Time between reminders | glide_duration |  | Pause between two reminders to the same member. |

### [`on_call_escalation`](../tables/on_call_escalation.md) On-Call Escalation

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `acknowledged` | Acknowledged | boolean |  | Whether someone confirmed the call for help. |
| `acknowledged_at` | Acknowledged at | glide_date_time |  | When it was confirmed. Empty if nobody did. |
| `acknowledged_comm` | Acknowledged notification | reference | `on_call_escalation_comm` | The notification that was confirmed; leads to the person who responded. |
| `active` | Active | boolean |  | Whether the escalation is still running. |
| `category` | Category | string |  | Style of escalation: assign on confirmation, assign automatically, only notify, or conference call. |
| `channels` | Channels | glide_list |  | Communication channels used, as a list. |
| `end_time` | End time | glide_date_time |  | When the escalation ended. |
| `group` | Group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Support group that was called. |
| `ignore_def_reminders` | Ignore Definition Reminders | boolean |  | True when reminder settings of the step definitions are skipped. |
| `pa_number_list` | Number List | integer |  | Technical helper for Performance Analytics breakdowns. Not a measurement. |
| `parent_escalation_level` | Parent escalation level | reference | `on_call_escalation_level` | Level of another escalation that started this one. |
| `source` | Source | document_id |  | Sys_id of the record being escalated, often an incident. Its table is in the table column. |
| `start_time` | Start time | glide_date_time |  | When the escalation began. |
| `status` | Status | string |  | Live, completed or cancelled. |
| `subflow_context` | Subflow context | reference | `sys_flow_context` | Technical link to the flow run behind the escalation. |
| `table` | Table | table_name |  | Table name of the record in source. |
| `time_to_acknowledge` | Time to acknowledge | glide_duration |  | Time from start to confirmation. Use it for response time averages. |
| `workflow_context` | Workflow context | reference | `wf_context` | Technical link to the older workflow run, if one was used. |

### [`roster_schedule_span`](../tables/roster_schedule_span.md) Roster Schedule Entry

Extends [`cmn_schedule_span`](../tables/cmn_schedule_span.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `roster` | Roster | reference | [`cmn_rota_roster`](../tables/cmn_rota_roster.md) | Roster the exception applies to. |
| `roster_schedule_span_proposal` | Roster schedule span proposal | reference | [`roster_schedule_span_proposal`](../tables/roster_schedule_span_proposal.md) | Time-off request that produced the entry, if any. |

### [`roster_schedule_span_proposal`](../tables/roster_schedule_span_proposal.md) Roster schedule entry proposal

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `auto_swap_coverage` | Automatically swap coverage | boolean |  | True when approval also creates cover by the suggested person. |
| `proposed_cover` | Proposed coverage | reference | [`sys_user`](../tables/sys_user.md) | Colleague suggested to take over the duty. |
| `roster_schedule_span` | Roster schedule entry | reference | [`roster_schedule_span`](../tables/roster_schedule_span.md) | Calendar entry that waits for approval. |

## Notes for models

- Path from group to person: cmn_rota.group, cmn_rota_roster.rota, cmn_rota_member.roster, cmn_rota_member.member. This gives the candidates, not who is on duty at this moment.
- Who is on duty now cannot be read with a plain join, because turns are repeat rules in cmn_schedule_span that must be expanded, then corrected by roster_schedule_span. See the notes on cmn_rota.
- Views that start with v_ look like the easy answer, but the docs advise against building reports on them.
- Default escalation goes through the rosters in order. Custom escalation uses cmn_rota_escalation_set and its steps.
- Roles: rota_admin for setup, rota_manager for managing the shifts of a group.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/c_OnCallScheduling.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/t_ActivateOnCallScheduling.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/config-roster-oncall.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/oncall-schedule-engine.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/subflows-installed-on-call-scheduling.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/schedule-time-off-and-cover-oncall.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/on-call-scheduling-capabilities.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
