---
plugin: major-incident-management
title: "Major Incident Management"
plugin_id: "com.snc.incident.mim"
kind: plugin
labels: ["Major Incident Management", "Incident Communications Management", "Task Communications Management", "Contact Management", "Universal Task", "Incident Management for Service Operations Workspace"]
export: instance-planning
release: brazil
doc_type: plugin
---

# Major Incident Management

Adds a process for the most serious incidents: somebody proposes a candidate, a major incident manager accepts it, and communication plans keep people informed. Its data shows which incidents were major and how well they were communicated.

## What it adds

- Columns on incident for the major incident state, who proposed and promoted it, and the review texts.
- Trigger rules that find major incident candidates.
- Communication plans and communication tasks, with definitions, channels and contacts.
- The task type Universal Task, and a post incident review record for the workspace.

## Install and dependencies

- Name: Incident Management - Major Incident Management (`com.snc.incident.mim`)
- Kind: plugin, version 1.0.0
- Checked in export `instance-planning`.
- Installed with it: Incident Communications Management (com.snc.iam) 1.0.1; Task Communications Management (com.snc.task_communication_management); Contact Management; Universal Task; Incident Management for Service Operations Workspace
- Packages (`sys_package` names used in `plugin` tags): Major Incident Management, Incident Communications Management, Task Communications Management, Contact Management, Universal Task, Incident Management for Service Operations Workspace
- Requires:
  - Incident Communications Management (com.snc.iam)
  - Task-Outage Relationship (com.snc.task_outage)
  - Incident Updates (com.snc.incident.updates)

## License

No licensing statement was found in the pages read. Check the entitlement before production use.

## On the developer instance (PDI)

- Installed with demo data on 2026-12-16: 13 communication plans, 38 communication tasks, 63 contacts and 6 trigger rules.
- There are no universal tasks and one post incident review.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`incident`](../tables/incident.md) | The major incident itself: an incident with major_incident_state filled. | Support staff or a trigger rule propose it, a major incident manager accepts or rejects it. |
| [`incident_alert`](../tables/incident_alert.md) | A communication plan of an incident. | Created from a plan definition, or by a communications manager. |
| [`incident_alert_task`](../tables/incident_alert_task.md) | One message or call in a plan. | Created with the plan, then worked on by its owner. |
| `contact` | One recipient of a plan or task, with the responsibility. | Set from contact definitions or added by hand. |
| `comm_channel_email` | The email of a communication task. | Created with the task and edited before sending. |
| `major_incident_trigger_rule` | A rule that marks candidates. | Incident managers and major incident administrators. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`comm_plan`](../tables/comm_plan.md) | Communication Plan |  | yes | General plan for keeping people informed about a task. |
| [`comm_task`](../tables/comm_task.md) | Communication Task | [`task`](../tables/task.md) | yes | One piece of communication in a plan, such as the hourly update to managers. |
| [`incident_alert`](../tables/incident_alert.md) | Incident Communication Plan | [`comm_plan`](../tables/comm_plan.md) | yes | Communication plan of an incident, with facts about the disruption and its resolution. |
| [`incident_alert_task`](../tables/incident_alert_task.md) | Incident Communication Task | [`comm_task`](../tables/comm_task.md) | yes | One communication step for an incident, such as the first message or a conference call. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [major-incident-management-catalog.md](major-incident-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Incident Communications Management | 2 | 18 | [`incident_alert`](../tables/incident_alert.md), [`incident_alert_task`](../tables/incident_alert_task.md) |
| Major Incident Management | 1 | 7 |  |
| Task Communications Management | 13 | 98 | [`comm_plan`](../tables/comm_plan.md), [`comm_task`](../tables/comm_task.md) |
| Universal Task | 8 | 38 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`incident`](../tables/incident.md) | `actions_taken` | Actions taken | journal_input |  | Log of updates on the major incident. Journal text is kept in sys_journal_field. |
| [`incident`](../tables/incident.md) | `lessons_learned` | Findings | html |  | Findings for the review after a major incident, as HTML. |
| [`incident`](../tables/incident.md) | `major_incident_state` | Major incident state | string |  | Step in the major incident process. Use accepted to list real major incidents; empty means ordinary. |
| [`incident`](../tables/incident.md) | `overview` | Overview | html |  | Overview text for the major incident, as HTML. |
| [`incident`](../tables/incident.md) | `promoted_by` | Promoted by | reference | [`sys_user`](../tables/sys_user.md) | Person who turned it into a major incident. |
| [`incident`](../tables/incident.md) | `promoted_on` | Promoted | glide_date_time |  | When it became a major incident. |
| [`incident`](../tables/incident.md) | `proposed_by` | Proposed by | reference | [`sys_user`](../tables/sys_user.md) | Person who suggested it as a candidate. |
| [`incident`](../tables/incident.md) | `proposed_on` | Proposed | glide_date_time |  | When it was suggested as a candidate. |
| [`incident`](../tables/incident.md) | `timeline` | Timeline | html |  | Course of events of the major incident, as HTML. |

## Choices added

_None found._

## Columns of the new tables

### [`comm_plan`](../tables/comm_plan.md) Communication Plan

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `assigned_to` | Assigned to | reference | [`sys_user`](../tables/sys_user.md) | Person responsible for the communication. |
| `assignment_group` | Assignment group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group responsible for the communication. |
| `closed_at` | Closed | glide_date_time |  | When the plan was closed. Empty while it is open. |
| `closed_by` | Closed by | reference | [`sys_user`](../tables/sys_user.md) | Person who closed the plan. |
| `comm_plan_definition` | Communication plan definition | reference | `comm_plan_definition` | Template the plan was made from. Empty for a plan made by hand. |
| `comm_plan_type` | Type | reference | `comm_plan_type_lookup` | Kind of communication, from a lookup table. |
| `comments` | Comments | journal_input |  | Entries visible to others. Journal text is kept in sys_journal_field. |
| `description` | Description | string |  | Longer text about the plan. |
| `number` | Number | string |  | Readable ID of the plan. |
| `opened_at` | Opened | glide_date_time |  | When the plan was created. |
| `opened_by` | Opened by | reference | [`sys_user`](../tables/sys_user.md) | Person who created the plan. |
| `order` | Order | integer |  | Sort position among plans. |
| `short_description` | Short description | string |  | Title of the plan. |
| `source` | Source | reference | [`task`](../tables/task.md) | Task the plan is about, for example the major incident. |
| `state` | State | string |  | Open, canceled or closed. Text values, not task numbers. |
| `work_notes` | Work notes | journal_input |  | Internal entries. Journal text is kept in sys_journal_field. |

### [`comm_task`](../tables/comm_task.md) Communication Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `comm_count` | Communication count | integer |  | How many times a message was sent for this task. |
| `comm_plan` | Communication plan | reference | [`comm_plan`](../tables/comm_plan.md) | Plan the task belongs to. |
| `comm_task_definition` | Communication task definition | reference | `comm_task_definition` | Template the task was made from. |
| `comm_task_type` | Type | reference | `comm_task_type_lookup` | Kind of communication, from a lookup table. |
| `communication_frequency` | Communication frequency | string |  | Whether the message is sent once or repeatedly. |
| `due_in` | Due in | glide_duration |  | Time allowed to act. Empty hides the next due information. |
| `last_communication` | Last communication sent | glide_date_time |  | When the latest message was sent. Empty if none was sent yet. |

### [`incident_alert`](../tables/incident_alert.md) Incident Communication Plan

Extends [`comm_plan`](../tables/comm_plan.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `actual_disruption_time` | Actual disruption time | glide_duration |  | How long the disruption really took. |
| `affected_users` | Affected users | string |  | Size band of the affected audience, not a number. |
| `background` | Background | string |  | Background text about the event. |
| `bs_impact` | Business/Service impact | string |  | Yes or no: is the business or a service affected. Text, not a boolean. |
| `estd_disruption_time` | Estimated disruption time | glide_duration |  | How long the disruption was expected to take. |
| `event_type` | Event type | string |  | Nature of the event: outage, degradation, capacity, delay or fail-over. |
| `lessons_learned` | Lessons learned | string |  | What was learned from the event. |
| `resolution_code` | Resolution code | string |  | Outcome of the plan. Set to complete by default, so check the state too. |
| `resolution_notes` | Resolution notes | string |  | Text about how it was resolved. |
| `resolved_at` | Resolved | glide_date_time |  | When the plan was marked resolved. |
| `resolved_by` | Resolved by | reference | [`sys_user`](../tables/sys_user.md) | Person who marked it resolved. |
| `severity` | Severity | string |  | Severity in words. Separate from incident.severity and priority. |
| `source_ci` | Source CI | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | CI that the event started from. |
| `source_incident` | Source incident | reference | [`incident`](../tables/incident.md) | Incident this plan communicates about. Main join to incident. |
| `summary` | Summary | string |  | Short account of the event. |
| `type` | Type | string |  | Audience: business or technical. |

### [`incident_alert_task`](../tables/incident_alert_task.md) Incident Communication Task

Extends [`comm_task`](../tables/comm_task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `incident_alert` | Incident Communication Plan | reference | [`incident_alert`](../tables/incident_alert.md) | Incident communication plan of this task. |
| `type` | Type | string |  | What to do: first message, update, resolution message, conference call, status page or phone system update. |

## Notes for models

- List of major incidents: incident.major_incident_state = accepted. Priority 1 is not the same; many priority 1 incidents were never promoted.
- Path from an incident to its messages: incident_alert.source_incident, then incident_alert_task.incident_alert, then comm_channel.comm_task.
- A demoted incident loses its major status. Read sys_audit for the history (not checked).
- Old texts call a communication plan an incident alert. The table name kept that word.
- Roles: mim_manager for the process, communication_manager for the messages.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/incident-management/installed-with-mim.html
- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/c_IncidentAlertManagement.html
- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/explore-inci-comm-mngmt.html
- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/incident-comm-plan-new-state-model.html
- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/communication-plan-definition.html
- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/communication-contact-definition.html
- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/c_IncidentAlertContact.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
