---
plugin: itsm-applications
title: "SOW ITSM Advanced Applications"
plugin_id: "sn_sow_itsm_adv_ct"
kind: store_app
labels: ["SOW ITSM Advanced Applications", "Skills Management", "Walk-up Experience", "Global"]
export: instance-itsm
release: brazil
doc_type: plugin
---

# SOW ITSM Advanced Applications

A store application that adds the advanced ITSM workflows to Service Operations Workspace. Installing it pulled in the apps for major incidents, problems, changes, walk-up visits, on-call schedules and chat collaboration. It is what gives the checked instance the incident-to-problem and incident-to-change links, so use this install when a query needs incident.problem_id, incident.rfc or incident.caused_by.

## What it adds

- Three links on incident: problem_id (Problem), rfc (Change Request) and caused_by (Caused by Change). All three reach change_request or problem. Their sys_package is Global, so the exact app that supplies them among the installed set is not known.
- The legacy problem.problem_state choices 1 Open, 2 Known Error, 3 Pending Change, 4 Closed/Resolved. They sit beside the newer problem state model.
- task.skills, a list of skills (cmn_skill) on every task, from Skills Management. It feeds skill-based routing.
- wu_appointment (Walk-up Appointment), a task table for booked walk-up visits, from Walk-up Experience.
- Event Management tables (em_*, cmdb_ci_alert_group, cmdb_ci_service_manual) that first appeared in this export. They come from the separate Event Management plugin installed earlier; see event-management.
- Major Incident Management, Problem Management, Change Management, On-call Scheduling and Collaboration services added no table inside the export scope (the export covers only curated tables, their ancestors and subclasses).

## Install and dependencies

- Name: SOW ITSM Advanced Applications (`sn_sow_itsm_adv_ct`)
- Kind: store_app, version 9.4.2
- Checked in export `instance-itsm`. The installer recorded: SOW ITSM Advanced Applications (sn_sow_itsm_adv_ct 9.4.2) and its required apps.
- Installed with it: Major Incident Management; Problem Management; Change Management; Walk-up Experience; On-call Scheduling; Collaboration Services for Service Operations Workspace
- Packages (`sys_package` names used in `plugin` tags): SOW ITSM Advanced Applications, Skills Management, Walk-up Experience, Global
- Requires:
  - Store app sn_sow_itsm_adv_ct 9.4.2 and its required apps: Major Incident Management, Problem Management, Change Management, Walk-up Experience, On-call Scheduling, Collaboration Services for Service Operations Workspace. Plugin IDs of those apps were not captured from the instance.
  - Skills Management (platform plugin, listed in the docs as com.snc.skills_management) came with the install.

## License

Needs ITSM Pro or Enterprise style entitlement in production (inferred, not stated in the pages read). Free on a PDI for development.

## On the developer instance (PDI)

- Installed on a Brazil Patch 2 PDI. The earlier ITSM - Foundation app (2.4.4) had shown Installation blocked, so the incident links were missing until this install.
- After the install the instance had incident.problem_id, incident.rfc and incident.caused_by, the problem_state choices 1-4, task.skills and the wu_appointment table.
- Data tests: adding incidents in the problem's Incidents related list writes incident.problem_id and not incident.parent. Create Normal Change on a problem sets problem.rfc. Adding a change in the problem's Change Requests related list writes change_request.parent. Create Normal Change on an incident sets incident.rfc. incident.caused_by was set by hand and read back.
- Neither problem.rfc nor change_request.parent covers the other, so read both when walking from a problem to its fix changes.
- The Event Management tables in the same export are not from this app: the user had installed Event Management earlier, and its tables first became visible in this export because the earlier exports did not scope them.
- From the instance's scoped-app list (sys_scope; sys_store_app and the dependency table are blocked over REST): the install left these Service Operations Workspace store apps active at 9.4.2 or 9.4.3: Service Operations Workspace ITSM Advanced Applications (sn_sow_itsm_adv_ct), ITSM Applications (sn_sow_itsm_cont), ITSM Common (sn_sow_itsm_common), Workspace Core (sn_sow), Incident (sn_sow_inc), Problem (sn_sow_problem), Change (sn_sow_chg), Request (sn_sow_req), Major Incident Management (sn_sow_mim), Incident Communications Management (sn_sow_icm), On Call Scheduling (sn_sow_on_call), Collaboration Services (sn_sow_collab), Walk-up Experience for SOW (sn_sow_walkup), Interaction Management (sn_sow_interaction), Password Reset (sn_sow_pwd_reset), Record Page, Quick links, Interceptor UI, Admin Center and ITSM Admin Center. Walk-up Experience itself is sn_walkup 1.17.2.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| `wu_appointment` | One booked walk-up visit to an IT walk-up location, with the booked time window and the person. | Walk-up Experience record producers (one per location) and the appointment booking flow; agents update state in the workspace. |
| [`incident`](../tables/incident.md) | Incident rows gain problem_id, rfc and caused_by. | problem_id: the problem's Incidents related list or an agent on the form. rfc: the Create Normal Change action on the incident. caused_by: filled by hand. |
| [`problem`](../tables/problem.md) | Problem rows get the legacy problem_state choices; problem.rfc is set by Create Normal Change on the problem. | Agents and the problem actions. |
| [`task`](../tables/task.md) | task.skills on every task. | Agents, templates and routing rules. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`cmn_skill`](../tables/cmn_skill.md) | Skill | [`sys_metadata`](../tables/sys_metadata.md) | yes | A skill that people or groups can have, such as a technology or a language. |
| [`sys_user_has_skill`](../tables/sys_user_has_skill.md) | User Skill |  | yes | One skill of one person, with the level and the dates it is valid. |
| `wu_appointment` | Walk-up Appointment | [`task`](../tables/task.md) | no | Walk-up Appointment, extends task. A booked visit to a walk-up location with a time window, a contact and an interaction. States: 1 Draft, 10 Ready, 16 Assigned, 17 Accepted, 18 Work In Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Canceled. Create rows through the location's record producer, which must use the sn_appointment_variable_set and sn_walkup_variable_set variable sets. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [itsm-applications-catalog.md](itsm-applications-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Global | 8 | 248 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`incident`](../tables/incident.md) | `caused_by` | Caused by Change | reference | [`change_request`](../tables/change_request.md) | Change request that caused this incident (Caused by Change on the form). Entered by hand by the agent after root-cause work; no automation fills it (verified: set to CHG0040018 on INC0000014). Different from rfc, which is the change that fixes it. |
| [`incident`](../tables/incident.md) | `problem_id` | Problem | reference | [`problem`](../tables/problem.md) | The problem record this incident is linked to (Problem on the form), the main incident-to-problem link. Filled when an agent picks a problem on the incident, or when incidents are added through the problem's Incidents related list (verified on the instance: all added incidents got problem_id, none got parent). Use it, not parent, to find the incidents of a problem. |
| [`incident`](../tables/incident.md) | `rfc` | Change Request | reference | [`change_request`](../tables/change_request.md) | Change request raised to fix this incident (Change Request on the form). Create Normal Change on the incident fills it (verified: INC0008111 to CHG0030002). One change per incident; for the reverse direction read the change's own links. |
| [`task`](../tables/task.md) | `skills` | Skills | glide_list | [`cmn_skill`](../tables/cmn_skill.md) | Skills (cmn_skill) needed to work this task. Skill-based routing and assignment rules compare them with the skills of candidate agents, so fill it with the minimum skill set, not nice-to-haves. Edited on the task form or set by routing rules and templates. Added by Skills Management; absent on instances without it. |

## Choices added

### `problem.problem_state`

| Value | Label |
|---|---|
| `1` | Open |
| `3` | Pending Change |
| `2` | Known Error |
| `4` | Closed/Resolved |

### `wu_appointment.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `10` | Ready |
| `16` | Assigned |
| `17` | Accepted |
| `18` | Work In Progress |
| `3` | Closed Complete |
| `4` | Closed Incomplete |
| `7` | Canceled |

## Columns of the new tables

### [`cmn_skill`](../tables/cmn_skill.md) Skill

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | Whether the skill is in use. |
| `description` | Description | translated_text |  | What the skill covers. |
| `display_skill_name` | Display skill name | translated_text |  | Name shown to users, translated. Use name for matching. |
| `keywords` | Keywords | string |  | Search words for the skill. |
| `level_type` | Level type | reference | `cmn_skill_level_type` | Scale of proficiency levels that fits this skill. |
| `name` | Name | string |  | Name of the skill. |

### [`sys_user_has_skill`](../tables/sys_user_has_skill.md) User Skill

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | Whether the person's skill assignment is valid now. |
| `included_in_skill` | Included in skill | reference | [`sys_user_has_skill`](../tables/sys_user_has_skill.md) | The person's broader skill that brought this one along. |
| `included_in_skill_instance` | Included in skill instance | reference | `cmn_skill_contains` | Rule that links the broader skill with this one. |
| `inherited` | Inherited | boolean |  | True when the skill was not given directly but came through a group or broader skill. |
| `inherited_from` | Inherited from | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that passed on the skill. Empty for a direct assignment. |
| `skill` | Skill | reference | [`cmn_skill`](../tables/cmn_skill.md) | The skill. |
| `skill_acquisition_date` | Skill acquisition date | glide_date |  | Date the person gained the skill. |
| `skill_expiration_date` | Skill expiration date | glide_date |  | Date the skill lapses, for example a certificate. Empty means no date was set. |
| `skill_level` | Skill level | reference | `cmn_skill_level` | Proficiency of the person. Empty when no level was set. |
| `skill_level_inherited` | Skill level inherited | boolean |  | Whether the level also came by inheritance. |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | Person who has the skill. |

### `wu_appointment` Walk-up Appointment

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `appointment` | Appointment | reference | `sn_apptmnt_booking_appointment_booking` | The Appointment Booking record (sn_apptmnt_booking_appointment_booking) that holds the booked slot for this walk-up visit. |
| `contact` | Contact | reference | [`sys_user`](../tables/sys_user.md) | The person who booked, or is booked for, the visit. A sys_user reference. |
| `event_id` | Event ID | string |  | Identifier of the matching calendar event, if one was created (inferred: free text, up to 1000 characters). |
| `interaction` | Interaction | reference | [`interaction`](../tables/interaction.md) | The interaction record opened when the visitor checks in or is served, linking the appointment to the walk-up conversation. |
| `sn_appointment_rule_id` | Appointment Booking Configuration Rule | reference | `sn_apptmnt_booking_config_rule` | The Appointment Booking configuration rule that governed the slot choice for this appointment. |
| `window_end` | Window end | glide_date_time |  | End of the booked time window. |
| `window_start` | Window start | glide_date_time |  | Start of the booked time window. |
| `wu_location_queue` | Location Queue | reference | `wu_location_queue` | The walk-up location queue (wu_location_queue) the visit is booked at. For appointment booking, each walk-up queue counts as one bookable service. |

## Notes for models

- The column facts (names, types, references, choices) are verified on the instance. Which of the six required apps supplies each incident link is not known; the package is Global. Treat the SOW ITSM Advanced Applications plugin tag as 'present after this install', not as proof of the source app.
- Walk-up Experience needs the Appointment Booking plugin (com.snc.appointment_booking) to book slots; see security-incident-response-dependencies for the booking columns on sm_order and sm_task.
- Skills Management for ITSM is flagged in the docs as being prepared for future deprecation starting with Brazil, hidden and not installed on new instances. The task.skills column is a platform column and stays usable.
- Not tested: whether a Collaboration Services install adds any column. None showed up in the export scope.
- Query tips: incident to problem is incident.problem_id; incident to fix change is incident.rfc; incident to causing change is incident.caused_by; problem to fix change is problem.rfc and change_request.parent = the problem.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multiple-incidents-to-problem.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multi-change-req-to-prob.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/resolve-and-close-an-incident.html
- https://www.servicenow.com/docs/r/it-service-management/service-operations-workspace/sow-reference.html
- https://www.servicenow.com/docs/r/it-service-management/walk-up-experience/walkup-experience-landing-page.html
- https://www.servicenow.com/docs/r/it-service-management/walk-up-experience/create-rp-walkup-appointment.html
- https://www.servicenow.com/docs/r/it-service-management/walk-up-experience/enable-walkup-appointment-booking.html
- https://www.servicenow.com/docs/r/it-service-management/collaboration-services/collab-services-tcm.html
- https://www.servicenow.com/docs/r/servicenow-platform/skills-management/skills-management.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/activate-major-incident-management-plugin.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
