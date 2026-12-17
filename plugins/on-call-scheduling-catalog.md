---
plugin: on-call-scheduling
title: "On-Call Scheduling"
plugin_id: "com.snc.on_call_rotation"
kind: plugin
labels: ["On-Call Scheduling", "On-Call UI Components for Configurable Workspaces"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# On-Call Scheduling: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [on-call-scheduling.md](on-call-scheduling.md).

## On-Call Scheduling

34 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`cmn_rota`](../tables/cmn_rota.md) | Shift |  | 25 | `based_on`→[`cmn_schedule`](../tables/cmn_schedule.md), `catch_all_member`→[`sys_user`](../tables/sys_user.md), `catch_all_roster`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `group`→[`sys_user_group`](../tables/sys_user_group.md), `schedule`→[`cmn_schedule`](../tables/cmn_schedule.md) | One on-call shift of a support group: which hours are covered and what happens when nobody responds. |
| `cmn_rota_contact_preference` | Shift Contact Preference |  | 11 | `cmn_rota`→[`cmn_rota`](../tables/cmn_rota.md), `cmn_rota_escalation_set`→[`cmn_rota_escalation_set`](../tables/cmn_rota_escalation_set.md), `communication_types`→`on_call_communication_type`, `group`→[`sys_user_group`](../tables/sys_user_group.md) | Contact settings of a shift. |
| [`cmn_rota_esc_step_def`](../tables/cmn_rota_esc_step_def.md) | Shift Escalation Step Definition |  | 22 | `cmn_notif_devices`→`cmn_notif_device`, `cmn_rota_roster_rtm`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `cmn_rota_rosters`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `escalation_set`→[`cmn_rota_escalation_set`](../tables/cmn_rota_escalation_set.md), `sys_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `sys_users`→[`sys_user`](../tables/sys_user.md) | One step of a custom escalation: whom to contact, how often, and how long to wait before the next step. |
| `cmn_rota_escalation` | Rotation Escalation |  | 14 | `group`→[`sys_user_group`](../tables/sys_user_group.md) | Rotation escalations by event, with group and record. Prefer on_call_escalation for response times. |
| [`cmn_rota_escalation_set`](../tables/cmn_rota_escalation_set.md) | Shift Escalation Set |  | 16 | `cmn_rota`→[`cmn_rota`](../tables/cmn_rota.md), `group`→[`sys_user_group`](../tables/sys_user_group.md), `group_escalation`→`on_call_group_escalation` | A set of custom escalation steps for a shift, used when a record matches its table and condition. |
| [`cmn_rota_member`](../tables/cmn_rota_member.md) | On-call Member |  | 11 | `member`→[`sys_user`](../tables/sys_user.md), `roster`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `rotation_schedule`→[`cmn_schedule`](../tables/cmn_schedule.md) | One person in one roster, with the dates of membership and the place in the rotation. |
| `cmn_rota_resp_cache` | Shift Response Cache |  | 11 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `rota`→[`cmn_rota`](../tables/cmn_rota.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| [`cmn_rota_roster`](../tables/cmn_rota_roster.md) | Roster |  | 26 | `rota`→[`cmn_rota`](../tables/cmn_rota.md) | One line of duty inside a shift, such as primary or secondary. |
| `on_call_add_member` | On-Call Add Member |  | 11 | `add_after`→[`sys_user`](../tables/sys_user.md), `current_roster`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `member`→[`sys_user`](../tables/sys_user.md), `rosters`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `rota`→[`cmn_rota`](../tables/cmn_rota.md) | Requests to add a member to a roster. |
| `on_call_communication_channel_config` | On-Call Communication Channel Config | [`sys_metadata`](../tables/sys_metadata.md) | 20 | `channel_subflow`→`sys_hub_flow`, `channel_type`→`on_call_communication_type` |  |
| `on_call_communication_type` | On-Call Communication Type | [`sys_metadata`](../tables/sys_metadata.md) | 1 |  | Channels that can be used for escalations. |
| [`on_call_escalation`](../tables/on_call_escalation.md) | On-Call Escalation |  | 24 | `acknowledged_comm`→`on_call_escalation_comm`, `group`→[`sys_user_group`](../tables/sys_user_group.md), `parent_escalation_level`→`on_call_escalation_level`, `subflow_context`→`sys_flow_context`, `workflow_context`→`wf_context` | One run of an on-call escalation for a record, such as an incident. |
| `on_call_escalation_comm` | On-Call Escalation Notification |  | 18 | `contact_attempt`→`on_call_escalation_con_attempt`, `delegate`→[`sys_user`](../tables/sys_user.md), `device`→`cmn_notif_device`, `user`→[`sys_user`](../tables/sys_user.md) | Single notifications with person, device, response and status. |
| `on_call_escalation_con_attempt` | On-Call Escalation Contact Attempt |  | 10 | `escalation_level`→`on_call_escalation_level` | Attempts to reach people within a level. |
| `on_call_escalation_level` | On-Call Escalation Level |  | 17 | `additional_escalations`→[`on_call_escalation`](../tables/on_call_escalation.md), `custom_escalation_step`→[`cmn_rota_esc_step_def`](../tables/cmn_rota_esc_step_def.md), `escalation`→[`on_call_escalation`](../tables/on_call_escalation.md), `roster`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `rota`→[`cmn_rota`](../tables/cmn_rota.md) | Levels reached in one escalation, with roster, shift and confirmation. |
| `on_call_escalation_response` | On-Call Escalation Response |  | 11 | `subflow_context`→`sys_flow_context`, `user`→[`sys_user`](../tables/sys_user.md), `wf_context`→`wf_context` | Temporary responses. Rows are deleted after use, so do not report on them. |
| `on_call_group_escalation` | Group Escalation |  | 9 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `rotas`→[`cmn_rota`](../tables/cmn_rota.md) | Escalation defined for a whole group. |
| `on_call_group_preference` | On-Call Group Preference |  | 12 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `rota_managers`→[`sys_user`](../tables/sys_user.md) | Settings per group: shift managers, approval of time off, overlap of shifts. |
| `on_call_remove_member` | On-Call Remove Member |  | 12 | `current_roster`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `ignore_shift`→[`cmn_rota`](../tables/cmn_rota.md), `rosters`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `rota`→[`cmn_rota`](../tables/cmn_rota.md), `user`→[`sys_user`](../tables/sys_user.md) | Requests to take a member out of a roster. |
| `on_call_swap_member` | On-Call Move Member |  | 12 | `current_roster`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `rosters`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `rota`→[`cmn_rota`](../tables/cmn_rota.md), `source_user`→[`sys_user`](../tables/sys_user.md), `target_user`→[`sys_user`](../tables/sys_user.md) | Requests to move or exchange members in the rotation. |
| `on_call_template_contact_attempt` | On-Call Contact Attempt Template |  | 9 | `communication_type`→`on_call_communication_type`, `preference_template`→`on_call_template_contact_preference` |  |
| `on_call_template_contact_preference` | On-Call Contact Preference Template |  | 8 |  |  |
| `on_call_template_escalation_policy` | On-Call Escalation Policy Template |  | 8 |  |  |
| `on_call_template_escalation_step` | On-Call Escalation Step Template |  | 20 | `cmn_notif_devices`→`cmn_notif_device`, `escalation_policy_template`→`on_call_template_escalation_policy`, `sys_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `sys_users`→[`sys_user`](../tables/sys_user.md) |  |
| `on_call_user_contact_preference` | On-Call User Contact Preference |  | 9 | `devices`→`cmn_notif_device`, `email`→`sys_on_call_contact_source`, `on_call_user_preference`→`on_call_user_preference` | How a member wants to be contacted. |
| `on_call_user_preference` | On-Call User Preference |  | 13 | `schedule`→[`cmn_schedule`](../tables/cmn_schedule.md), `user`→[`sys_user`](../tables/sys_user.md) | Personal on-call settings of a member. |
| [`roster_schedule_span`](../tables/roster_schedule_span.md) | Roster Schedule Entry | [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | 2 | `roster`→[`cmn_rota_roster`](../tables/cmn_rota_roster.md), `roster_schedule_span_proposal`→[`roster_schedule_span_proposal`](../tables/roster_schedule_span_proposal.md) | An exception in an on-call roster: cover by somebody else, extra time, or time off. |
| [`roster_schedule_span_proposal`](../tables/roster_schedule_span_proposal.md) | Roster schedule entry proposal | [`task`](../tables/task.md) | 3 | `proposed_cover`→[`sys_user`](../tables/sys_user.md), `roster_schedule_span`→[`roster_schedule_span`](../tables/roster_schedule_span.md) | A request for on-call time off that needs approval. |
| `sys_on_call_contact_source` | On-Call Contact Source | [`sys_metadata`](../tables/sys_metadata.md) | 7 |  |  |
| `sys_on_call_group_template` | On-Call Group Template | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  | Templates for setting up a group. |
| `sys_on_call_shift_template` | On-Call Shift Template | [`sys_metadata`](../tables/sys_metadata.md) | 12 | `holiday_schedule`→[`cmn_schedule`](../tables/cmn_schedule.md), `schedule_template`→[`cmn_schedule`](../tables/cmn_schedule.md), `sys_on_call_group_template`→`sys_on_call_group_template` | Templates for setting up a shift. |
| `trigger_rule` | Trigger Rule | [`sysrule_assignment`](../tables/sysrule_assignment.md) | 8 | `trigger_rule_table_cfg`→`trigger_rule_table_cfg`, `trigger_subflow`→`sys_hub_flow` | Rules that decide when an escalation starts for a record. |
| `trigger_rule_table_cfg` | Trigger Rule Table Config | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  | Tables that may have trigger rules although they are not tasks. |
| `trigger_rule_wf_context` | Trigger Rule Context |  | 10 | `parent_subflow_context`→`sys_flow_context`, `subflow_context`→`sys_flow_context`, `trigger_rule`→`trigger_rule` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
