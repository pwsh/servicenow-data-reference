---
plugin: security-incident-response-dependencies
title: "Security Incident Response Dependencies"
plugin_id: "com.snc.si_dep"
kind: plugin
labels: ["Service Management Core", "Geolocation", "Appointment Booking", "Column Level Encryption", "Managed documents", "Security Incident Response Dependencies", "Security Support Core"]
export: instance-sir
release: brazil
doc_type: plugin
---

# Security Incident Response Dependencies

A helper plugin that installs every plugin the Security Incident Response (SIR) application needs. It must be installed before the other Security Operations apps. Its visible effect on the PDI was the Service Management order and task tables, agent and position columns on users, vendors on groups, encryption contexts on attachments and roles, and two extra approval states. The security incident tables (sn_si_*) are not part of it: they came later, with the Security Incident Response store app (see security-incident-response).

## What it adds

- Service Management Core: sm_order (Service Order) and sm_task (Service Order Task), both extending task, plus the template tables cmdb_serviceorder_product_model and cmdb_servicetask_product_model. The same core underlies Field Service Management and Facilities.
- sys_user gains agent_status and on_schedule (Service Management Core) and geolocation_tracked, latitude, longitude, last_position_update (Geolocation). sys_user_group gains vendors.
- Appointment Booking adds has_appointment on sm_order and sm_task and an appointment reference on sm_task.
- Column Level Encryption adds encryption_context (reference to sys_encryption_context) on sys_attachment and sys_user_role.
- Managed documents adds code on cmn_department.
- Approval state choices more_info_required (More Information Required) and duplicate (Duplicate) on sysapproval_approver.state.

## Install and dependencies

- Name: Security Incident Response Dependencies (`com.snc.si_dep`)
- Kind: plugin
- Checked in export `instance-sir`. The installer recorded: Security Incident Response Dependencies (com.snc.si_dep).
- Installed with it: com.snc.security_support.core; com.snc.security_support.sir; com.snc.runbook_automation.runtime; com.snc.task_outage; com.snc.treemap; com.snc.whtp; com.glide.scope.access.restricted_caller; com.sn_dependentclient; com.glide.sg; com.glide.sg.agent_native_client
- Packages (`sys_package` names used in `plugin` tags): Service Management Core, Geolocation, Appointment Booking, Column Level Encryption, Managed documents, Security Incident Response Dependencies, Security Support Core
- Requires:
  - From the instance catalog (v_plugin, taken after the SIR install): com.snc.si_dep declares these required plugins: com.snc.security_support.core, com.snc.security_support.sir, com.snc.runbook_automation.runtime, com.snc.task_outage (Task-Outage Relationship), com.snc.treemap (Tree map), com.snc.whtp (WebKit HTML to PDF), com.glide.scope.access.restricted_caller, com.sn_dependentclient, com.glide.sg, com.glide.sg.agent_native_client. Their transitive closure has 49 plugins.
  - Docs list this install order for SIR integrations: Security Incident Response Dependency (com.snc.si_dep), Security Integration Framework, Security Support Common, Security Support Orchestration, Threat Intelligence Support Common, Trusted Security Circles, Security Operations Setup Assistant, Security Incident Response.
  - Plugins observed as providing the structure on the PDI: Service Management Core, Geolocation (com.snc.geolocation), Appointment Booking (com.snc.appointment_booking), Column Level Encryption, Managed documents.

## License

Security Incident Response is a licensed Security Operations product. A PDI can install the dependencies for development. Column Level Encryption Enterprise needs a separate subscription; the base feature does not.

## On the developer instance (PDI)

- Installed on the Brazil Patch 2 PDI after the GRC dependencies. The instance-sir export found 4 new tables, 83 new columns and 49 new choices.
- This plugin alone does not bring the sn_si_* tables. The application (sn_si 14.4.4) was installed afterwards and exported to instance-sir-app and instance-apps.
- Why Service Management Core arrives with the SIR dependencies is not stated in the pages read. The docs say Service Management Core is activated automatically with any service management application, so the SIR dependency bundle presumably activates it as a prerequisite (inferred). The SIR roles include a territory_admin role described for territories used for geolocation and dispatch, which fits this.
- From the instance table catalog (8,747 tables, after this plugin, before the SIR application): no sn_si_* table existed yet. Security Support Core added three tables (sn_sec_core_integration_item, sn_sec_core_integration_item_category, sn_sec_core_integration_item_config). The scoped app Map Integrations for Field Service is also present (sn_fsm_map_integr_usage, sn_fsm_straight_line_config, sn_fsm_travel_band_modifier); it fits with Service Management Core and Geolocation arriving in the same window, but which install brought it is not recorded (the store-app part of the catalog was not captured).
- From the instance's scoped-app list (sys_scope; sys_store_app and the dependency table are blocked over REST): three store apps explain the extra structure: Service Management Geolocation Host (sn_sm_geo 1.0.7), Map Integrations for Field Service (sn_fsm_map_integr 29.0.8) and Appointment Booking (sn_apptmnt_booking 30.0.3). Together with the plugins Service Management Core (com.snc.service_management.core, which requires Managed documents) and Geolocation (com.snc.geolocation), they supply sm_order/sm_task, the sys_user position and agent-status columns and the appointment columns. No active plugin declares Service Management Core or Geolocation as a requirement, and the store-app dependency field is not readable, so the link from com.snc.si_dep to these apps is inferred from timing (they appeared in the SIR export).
- From the instance's scoped-app list (sys_scope; sys_store_app and the dependency table are blocked over REST): at that point no Security Operations store app was installed (no sn_si, sn_sec_cmn, sn_vul_cmn). Only the plugin-level Security Support Core (com.snc.security_support.core) arrived. Security Center (sn_vsc 3.5.3) is present but is the platform's instance-security dashboard, not part of SIR.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sm_order`](../tables/sm_order.md) | A service order: a request for work that is qualified, approved, assigned and completed, which spawns one or more tasks. | Users and service catalog requests, inbound email, and the Service Management applications (field service, facilities). |
| [`sm_task`](../tables/sm_task.md) | A service order task: the unit of work done by one person in one session at one location. | Created from the order or its template; dispatchers assign it, and agents update status on the desktop or mobile app. |
| `cmdb_serviceorder_product_model` | A service order template (model) that sets defaults for new orders. | Administrators. |
| `cmdb_servicetask_product_model` | A service task template that sets defaults for new tasks. | Administrators. |
| [`sys_user`](../tables/sys_user.md) | Agent status and tracked position of field or service agents. | Agents (status), the mobile app and task forms (position). |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| `cmdb_serviceorder_product_model` | Service Order Model | [`cmdb_model`](../tables/cmdb_model.md) | no | Service Order Model, extends cmdb_model. A template for service orders: default priority, groups, skills, workflow and checklist for orders created from it. |
| `cmdb_servicetask_product_model` | Service Task Model | [`cmdb_model`](../tables/cmdb_model.md) | no | Service Task Model, extends cmdb_model. A template for service tasks: default groups, skills, estimated duration and checklist. |
| [`sm_order`](../tables/sm_order.md) | Service Order | [`task`](../tables/task.md) | yes | Service Order, extends task. Defines and manages work that has to be done. Moves through states 1 Draft, 10 Ready, 11 Awaiting Approval, 13 Approved, 15 Awaiting Qualification, 16 Assigned, 18 Work In Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Cancelled. The State field is read-only on the form; the process flow drives it. |
| [`sm_task`](../tables/sm_task.md) | Service Order Task | [`task`](../tables/task.md) | yes | Service Order Task, extends task. The unit of work done by one person in one session. States 1 Draft, 10 Pending Assignment, 16 Assigned, 17 Accepted, 18 Work In Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Cancelled. Carries the time window, travel and dispatch columns. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [security-incident-response-dependencies-catalog.md](security-incident-response-dependencies-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Managed documents | 1 | 7 |  |
| Security Support Core | 3 | 36 |  |
| Service Management Core | 3 | 43 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`cmn_department`](../tables/cmn_department.md) | `code` | Code | string |  | Short organisation code for the department, for example a cost-centre or document-routing code, as free text. Added with the Managed documents plugin so documents can be filed or routed by department. Purpose inferred from the plugin name; no docs page names this column. Do not assume it is unique. |
| [`sys_attachment`](../tables/sys_attachment.md) | `encryption_context` | Encryption context | reference | `sys_encryption_context` | Encryption context (sys_encryption_context) that protects this attachment. Empty for ordinary, unencrypted files. When Column Level Encryption is on for the table, the file is stored encrypted under this context and only users whose roles are tied to the context can read it. Added by Column Level Encryption. |
| [`sys_user`](../tables/sys_user.md) | `agent_status` | Work agent status | choice |  | Live work status of a field or service agent: on shift, off shift, on break, on route, on site, work paused or off work. The agent or the work-order actions (start travel, start work, pause) move it, and dispatchers read it to see who can take the next task. Empty for ordinary desk users. Added by Service Management Core. |
| [`sys_user`](../tables/sys_user.md) | `geolocation_tracked` | Geolocation tracked | boolean |  | Switch that says this user's position is recorded. When it is true, the client script on task forms (and the mobile app) writes the user's GPS coordinates to latitude and longitude. Set by an administrator or through the mobile location-tracking setup; leave it false for users who must not be tracked. Added by the Geolocation plugin (com.snc.geolocation). |
| [`sys_user`](../tables/sys_user.md) | `last_position_update` | Last position update | glide_date_time |  | Timestamp of the most recent position write for this user. Compare it with the current time to judge whether latitude and longitude are still fresh before using them for routing or dispatch. Role and exact writer inferred: it is filled by the same tracking code that sets latitude and longitude. Added by the Geolocation plugin. |
| [`sys_user`](../tables/sys_user.md) | `latitude` | Latitude | float |  | Last recorded latitude of the user in decimal degrees. Written by the Geolocation features when geolocation_tracked is true (task forms, mobile app); each change also adds a row to the geolocation history table. Empty when tracking is off. Added by the Geolocation plugin. |
| [`sys_user`](../tables/sys_user.md) | `longitude` | Longitude | float |  | Last recorded longitude of the user in decimal degrees. Written together with latitude by the Geolocation features while tracking is on, and mirrored into the geolocation history table. Empty when tracking is off. Added by the Geolocation plugin. |
| [`sys_user`](../tables/sys_user.md) | `on_schedule` | On schedule | choice |  | How the agent says their day is going against the plan: on time, ahead, or behind by under 30 minutes, 30 to 60 minutes, or over an hour. The agent sets it from the Profile page or the mobile Schedule Status screen, and the dispatcher sees it in Dispatcher Workspace. Use it as a hint for re-planning, not as a measured value. Added by Service Management Core. |
| [`sys_user_group`](../tables/sys_user_group.md) | `vendors` | Vendors | glide_list | [`core_company`](../tables/core_company.md) | List of vendor companies (core_company) that this group works with or can hand work to. Used by Service Management applications so a dispatch or assignment group can route service orders and tasks to an outside vendor (compare the Assigned vendor column on sm_order and sm_task). Meaning inferred from those columns; the docs page was not found. Added by Service Management Core. |
| [`sys_user_role`](../tables/sys_user_role.md) | `encryption_context` | Encryption context | reference | `sys_encryption_context` | Encryption context (sys_encryption_context) this role is tied to. A role listed on a context grants its holders access to data encrypted under that context; empty on roles that do not unlock any encrypted data. Set by an administrator when configuring Column Level Encryption. |

## Choices added

### `cmdb_serviceorder_product_model.availability`

| Value | Label |
|---|---|
| `on_both` | Desktop and Mobile |
| `on_desktop` | Desktop Only |
| `on_mobile` | Mobile Only |

### `cmdb_serviceorder_product_model.priority`

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Moderate |
| `4` | 4 - Low |
| `5` | 5 - Planning |

### `sm_order.request_type`

| Value | Label |
|---|---|
| `corrective` | Corrective |
| `preventative` | Preventative |

### `sm_order.short_description`

| Value | Label |
|---|---|
| `Climate control vent adjusting` | Climate control vent adjusting |
| `Lighting change` | Lighting change |
| `Workstation setup` | Workstation setup |

### `sm_order.sla_suspended_reason`

| Value | Label |
|---|---|
| `company` | Company |
| `group` | Group |
| `other` | Other |
| `user` | User |

### `sm_order.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `10` | Ready |
| `11` | Awaiting Approval |
| `13` | Approved |
| `15` | Awaiting Qualification |
| `16` | Assigned |
| `18` | Work In Progress |
| `3` | Closed Complete |
| `4` | Closed Incomplete |
| `7` | Cancelled |

### `sm_task.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `10` | Pending Assignment |
| `16` | Assigned |
| `17` | Accepted |
| `18` | Work In Progress |
| `3` | Closed Complete |
| `4` | Closed Incomplete |
| `7` | Cancelled |

### `sys_user.agent_status`

| Value | Label |
|---|---|
| `off_shift` | Off shift |
| `off_work` | Off work |
| `on_break` | On break |
| `on_route` | On route |
| `on_shift` | On shift |
| `on_site` | On site |
| `work_paused` | Work paused |

### `sys_user.on_schedule`

| Value | Label |
|---|---|
| `ahead` | Ahead of schedule |
| `behind_30to60` | Behind schedule, between 30 to 60 minutes |
| `behind_less30` | Behind schedule, less than 30 minutes |
| `behind_more60` | Behind schedule, more than an hour |
| `on_time` | On time |

### `sysapproval_approver.state`

| Value | Label |
|---|---|
| `more_info_required` | More Information Required |
| `duplicate` | Duplicate |

## Columns of the new tables

### `cmdb_serviceorder_product_model` Service Order Model

Extends [`cmdb_model`](../tables/cmdb_model.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `assignment_group` | Assignment group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that receives service orders created from this template. |
| `availability` | Availability | string |  | Where the template can be requested: desktop only, mobile only, or both (on_desktop, on_mobile, on_both). |
| `billable` | Billable | boolean |  | Whether orders from this template are billed to the requester or customer. |
| `category` | Category | reference | `sc_category` | Service catalog category (sc_category) the template is listed under. |
| `checklist_template` | Checklist Template | reference | `checklist_template` | Checklist (checklist_template) copied onto each new service order. |
| `is_migrated` | Migrated | boolean |  | Set on templates carried over from an older version of the data model (inferred). |
| `order_description` | Description | string |  | Default description text copied onto the service order. |
| `order_skills` | Skills | glide_list | [`cmn_skill`](../tables/cmn_skill.md) | Skills (cmn_skill) the order needs; copied to the order and used for skill-based assignment. |
| `priority` | Priority | integer |  | Default priority of the order, 1 Critical to 5 Planning. |
| `qualification_group` | Qualification group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that qualifies new orders from this template before they are dispatched. |
| `workflow` | Workflow | reference | `wf_workflow` | Workflow (wf_workflow) started for orders created from this template. |

### `cmdb_servicetask_product_model` Service Task Model

Extends [`cmdb_model`](../tables/cmdb_model.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `assignment_group` | Assignment group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that receives tasks created from this template. |
| `checklist_template` | Checklist Template | reference | `checklist_template` | Checklist (checklist_template) copied onto each new service task. |
| `dispatch_group` | Dispatch group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Dispatch group that schedules tasks created from this template. |
| `is_migrated` | Migrated | boolean |  | Set on templates carried over from an older version of the data model (inferred). |
| `task_description` | Description | string |  | Default description text copied onto the service task. |
| `task_estimated_duration` | Estimated duration | glide_duration |  | Default estimated duration copied onto new tasks. |
| `task_skills` | Skills | glide_list | [`cmn_skill`](../tables/cmn_skill.md) | Skills (cmn_skill) the task needs; copied to the task and used for skill-based assignment. |

### [`sm_order`](../tables/sm_order.md) Service Order

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `asset` | Asset | reference | [`alm_asset`](../tables/alm_asset.md) | Asset (alm_asset) the work is about, for example the machine to be repaired. |
| `assigned_vendor` | Assigned vendor | reference | [`core_company`](../tables/core_company.md) | Outside vendor (core_company) that has been given the work. |
| `billable` | Billable | boolean |  | Whether the work is billable. |
| `caller` | Caller | reference | [`sys_user`](../tables/sys_user.md) | The person who asked for the work. A sys_user reference. |
| `category` | Category | string |  | Free-text category (up to 100 characters); request_category is the structured value. |
| `estimated_end` | Estimated end | glide_date_time |  | Estimated end time, calculated from the start and the estimated duration. |
| `expected_end` | Expected end | glide_date_time |  | Time by which the order is expected to be finished, as entered or promised. |
| `has_appointment` | Has appointment | boolean |  | True when an appointment has been booked for this record. Added by Appointment Booking. |
| `initiated_from` | Initiated from | reference | [`task`](../tables/task.md) | The task record (for example an incident or request) that led to this record being created. |
| `is_catalog` | Is catalog | boolean |  | True when the order came from a service catalog request (inferred). |
| `opened_for` | Opened for | reference | [`sys_user`](../tables/sys_user.md) | The person the work is being done for. A sys_user reference. |
| `previous_agent` | Previous agent | reference | [`sys_user`](../tables/sys_user.md) | The agent who held the work before it was reassigned. Kept by the system on reassignment (inferred). |
| `qualification_group` | Qualification group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that qualifies the order, adding the technical detail before dispatch. |
| `request_category` | Category | reference | `sm_category` | Structured category (sm_category) of the order. |
| `request_type` | Request type | string |  | Corrective (fix something broken) or preventative (planned upkeep). |
| `requested_due_by` | Requested due by | glide_date_time |  | Date the requester wants the work finished by. |
| `secure_notes` | Secure notes | glide_encrypted |  | Encrypted notes, readable only by users with access to the encryption context. Use for sensitive details such as access codes. |
| `sla_suspended` | Suspended | boolean |  | True while the order's SLA clock is paused. |
| `sla_suspended_for` | Suspended for | string |  | Name of the party the SLA was paused for (inferred from the label). |
| `sla_suspended_on` | Suspended on | glide_date_time |  | Time the SLA clock was paused. |
| `sla_suspended_reason` | Suspended reason | string |  | Why the SLA clock is paused: company, group, user or other. |
| `spam` | Spam | boolean |  | Marks an order created by mistake or abuse, such as a bad inbound email (inferred). |
| `subcategory` | Subcategory | string |  | Free-text subcategory (up to 100 characters). |
| `substate` | Substate | integer |  | Finer-grained status shown beside State, as an integer. Meaning is configured per application (inferred). |
| `task_created` | Task created | boolean |  | True once the order's tasks have been generated, so they are not created twice (inferred). |
| `template` | Template | reference | [`cmdb_model`](../tables/cmdb_model.md) | The service model (cmdb_model) this record was created from. |
| `template_workflow_invoked` | Template Workflow Invoked | boolean |  | True once the workflow of the service model has been started for this order (inferred). |
| `vendor_reference` | Vendor reference | string |  | The vendor's own reference number for the work. |

### [`sm_task`](../tables/sm_task.md) Service Order Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `acknowledged_on` | Acknowledged on | glide_date_time |  | Time the assigned agent accepted the task. |
| `actual_travel_duration` | Actual travel duration | glide_duration |  | How long the agent actually travelled to the job. |
| `actual_travel_start` | Actual travel start | glide_date_time |  | Time the agent started travelling. |
| `appointment` | Appointment | reference | `sn_apptmnt_booking_appointment_booking` | The Appointment Booking record (sn_apptmnt_booking_appointment_booking) for this task. Added by Appointment Booking. |
| `asset` | Asset | reference | [`alm_asset`](../tables/alm_asset.md) | Asset (alm_asset) the work is about, for example the machine to be repaired. |
| `assigned_vendor` | Assigned vendor | reference | [`core_company`](../tables/core_company.md) | Outside vendor (core_company) that has been given the work. |
| `cloned_from` | Cloned from | reference | [`sm_task`](../tables/sm_task.md) | The task this one was cloned from. |
| `dispatch_group` | Dispatch group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Dispatch group that schedules this task and picks the agent. |
| `dispatched_on` | Dispatched on | glide_date_time |  | Time the task was dispatched to an agent. |
| `estimated_end` | Estimated end | glide_date_time |  | Estimated end time, calculated from the start and the estimated duration. |
| `estimated_travel_duration` | Estimated travel duration | glide_duration |  | Estimated travel time to the job. |
| `estimated_work_duration` | Estimated work duration | glide_duration |  | Estimated time to do the work on site. |
| `expected_travel_start` | Scheduled travel start | glide_date_time |  | Scheduled time the agent should leave for the job. |
| `has_appointment` | Has appointment | boolean |  | True when an appointment has been booked for this record. Added by Appointment Booking. |
| `has_follow_on` | Has follow on | boolean |  | True when more work is needed after this task, so a follow-on task is expected (inferred). |
| `initiated_from` | Initiated from | reference | [`task`](../tables/task.md) | The task record (for example an incident or request) that led to this record being created. |
| `is_fixed_window` | Is fixed window | boolean |  | True when the time window cannot be moved. Auto-dispatch and routing then either keep it or leave the task unscheduled. |
| `opened_for` | Opened for | reference | [`sys_user`](../tables/sys_user.md) | The person the work is being done for. A sys_user reference. |
| `previous_agent` | Previous agent | reference | [`sys_user`](../tables/sys_user.md) | The agent who held the work before it was reassigned. Kept by the system on reassignment (inferred). |
| `routing_in_progress` | Routing in progress | boolean |  | True while the route optimiser is working on this task (inferred). Do not edit. |
| `secure_notes` | Secure notes | glide_encrypted |  | Encrypted notes, readable only by users with access to the encryption context. Use for sensitive details such as access codes. |
| `substate` | Substate | integer |  | Finer-grained status shown beside State, as an integer. Meaning is configured per application (inferred). |
| `template` | Template | reference | [`cmdb_model`](../tables/cmdb_model.md) | The service model (cmdb_model) this record was created from. |
| `under_warranty` | Under warranty | boolean |  | True when the asset or work is covered by warranty. |
| `vendor_reference` | Vendor reference | string |  | The vendor's own reference number for the work. |
| `window_end` | Window end | glide_date_time |  | End of the time window in which the task is to be done. |
| `window_start` | Window start | glide_date_time |  | Start of the time window in which the task is to be done. |

## Notes for models

- The application's own tables are documented in security-incident-response. sn_si_incident extends sm_order and sn_si_task extends sm_task, which explains why this bundle needs Service Management Core.
- The docs state that a security incident can only be created after activating the Security Incident Response Dependencies plugin.
- The task state labels differ per application. The sm_order choices seen here (Awaiting Approval, Approved, Awaiting Qualification) are a superset: the docs say each Service Management application shows only the states it uses.
- sm_order.short_description has three sample choices (Climate control vent adjusting, Lighting change, Workstation setup) seeded as choice values. They are sample text, not a closed set.
- Position columns on sys_user are only written for users with geolocation_tracked set. Do not treat empty coordinates as an agent being offline.
- The vendors column on sys_user_group and the code column on cmn_department are described from their names; the docs pages read do not name them.
- Task-Outage Relationship (com.snc.task_outage) is a declared requirement of com.snc.si_dep. It links tasks to outage records (task_outage); that table is outside the export's scope.

## Sources

- https://www.servicenow.com/docs/r/security-management/security-incident-response/install-and-configure-shodan.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/c_ServiceManagement.html
- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_InstallWServMgmtCore.html
- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestStates.html
- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestTaskStates.html
- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_TaskWindows.html
- https://www.servicenow.com/docs/r/servicenow-platform/r_InstalledWithGeolocation.html
- https://www.servicenow.com/docs/r/platform-security/exploring-column-level-encryption.html
- https://www.servicenow.com/docs/r/field-service-management/appointment-booking-components.html
- https://www.servicenow.com/docs/r/field-service-management/field-service-scheduling/set-agent-status-desktop-ui.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/logging-incident.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
