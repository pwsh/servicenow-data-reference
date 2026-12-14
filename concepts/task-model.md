---
title: Task model (task base table, incident, change, request, states, priority, links)
kind: concept
release: brazil
tags: [task, incident, incident_task, change_request, change_task, problem, sc_request, sc_req_item, sc_task, sys_class_name, number, state, active, approval, incident_state, request_state, stage, priority, impact, urgency, assignment_group, assigned_to, caller_id, opened_by, requested_for, parent, parent_incident, task-flattening]
sources:
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTable.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_ImportantTaskTableFields.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTableFlattening.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_ManyToManyTaskRelations.html
  - https://www.servicenow.com/docs/r/platform-administration/c_BPForStateFieldChoiceValues.html
  - https://www.servicenow.com/docs/r/platform-administration/time-configuration/c_TaskFieldsForMeasuringWorkTime.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/c_IncidentManagementStateModel.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/def-prio-lookup-rules.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/installed-with-incident.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/create-incident-task.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/inci-inci-task-state-sync.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/parent-child-state-sync.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/resolve-and-close-an-incident.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/reopening-incident.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/copy-incident-or-create-child-incident.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/create-request-from-incident.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/t_PromoteAnIncident.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/c_ChangeStateModel.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/normal-standard-emergency-states.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/state-model-activate-tasks.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/create-a-change-task.html
  - https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
  - https://www.servicenow.com/docs/r/it-service-management/request-management/req-item-state-mapping.html
  - https://www.servicenow.com/docs/r/it-service-management/request-management/state-closure-request.html
  - https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestStates.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/global-search-default-tables.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/exact-matches-global-search.html
updated: December 10, 2026
---

# Task model

> **Incident, problem and change links on Brazil:** `incident.problem_id` → `problem` (label "Problem") is the primary incident → problem link, `incident.rfc` → `change_request` (label "Change Request") is the change raised to fix the incident, and `incident.caused_by` → `change_request` (label "Caused by Change") is the change that caused it. All three are verified on Brazil. They are added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them. The other verified task-to-task links are `task.parent` → `task` (inherited by every task class), `incident.parent_incident` → `incident`, `problem.first_reported_by_task` → `task` (the problem's origin task, usually an incident), `problem.rfc` → `change_request`, `problem_task.problem`, `incident_task.incident` and `change_task.change_request`. `task_rel_task` was not on the checked instance, even after installing the ITSM apps.

**TL;DR for models:** `task` is the base table for all work records. Records are never created on `task` itself but on child tables such as `incident`, `incident_task`, `problem`, `change_request`, `change_task`, `sc_request`, `sc_req_item` and `sc_task`. `task.sys_class_name` tells you the child table. `task.number` is the display value (prefix + digits, e.g. `INC0038278`). `state` is an integer choice field whose values differ **per table**: change uses negative values (`-5` New … `0` Review, `3` Closed, `4` Canceled). `active` is true while work continues. `priority` is calculated from `impact` × `urgency`. Who is involved: `opened_by` (who logged it), `caller_id` (incident's affected user), `requested_for` (request side), `assignment_group` / `assigned_to` (who works it). Filter and join on **values and sys_ids**, and only display labels.

## Task hierarchy and sys_class_name

| Table | Label | Extends | Key parent link (column → target) |
|---|---|---|---|
| `task` | Task | — | `parent` → `task` (verified on the instance) |
| `incident` | Incident | `task` | `parent_incident` → `incident`; `parent` (from `task`) may hold a problem. `problem_id` → `problem`, `rfc` → `change_request` (fix), `caused_by` → `change_request` (cause); added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them |
| `incident_task` | Incident Task | `task` | `incident` → `incident` (label "Incident"; name inferred) |
| `problem` | Problem | `task` | `first_reported_by_task` → `task` (origin incident); `rfc` → `change_request` (fixing change); child incidents and changes point to it via `parent` |
| `change_request` | Change Request | `task` | `parent` (from `task`) may hold the problem it fixes |
| `change_task` | Change Task | `task` | `change_request` → `change_request` (label "Change"; name inferred) |
| `sc_request` | Request | `task` | `parent` (Request Parent mapping, e.g. from an incident) |
| `sc_req_item` | Requested Item (RITM) | `task` | `request` → `sc_request` (documented "request reference"); `cat_item` → `sc_cat_item` (name inferred) |
| `sc_task` | Catalog Task | `task` | `request_item` → `sc_req_item` (label "Request item"); `request` → `sc_request` (inferred) |

- The docs list many more task children (e.g. `planned_task`, project, release, HR and CSM tables). Querying `task` returns rows of **every** child class. Restrict with `sys_class_name=incident` or `sys_class_nameIN incident,change_request`.
- `sys_class_name` (label Task Type) is populated by the system when a record is created on a child table.
- `planned_task` (Planned Task plugin) extends `task` with duration and effort fields.
- Changing the `task` table changes all children. Dictionary overrides change a field for one child only, which is how each application gets its own `state` choices.

## Number prefixes

`number` is a string and is the display value of every task table. It is generated on insert. Prefixes are configured per table in `sys_number` (Number Maintenance). Global search uses those prefixes for exact match.

| Table | Default prefix (general platform knowledge — verify on instance) |
|---|---|
| `incident` | `INC` |
| `incident_task` | `TASK` / `ITASK` (varies by version) |
| `problem` | `PRB` |
| `change_request` | `CHG` |
| `change_task` | `CTASK` |
| `sc_request` | `REQ` |
| `sc_req_item` | `RITM` |
| `sc_task` | `SCTASK` |
| `task` (generic) | `TASK` |

Don't infer the class from the prefix in code. Read `sys_class_name`.

## Common task fields (documented on task)

| Column | Type | Meaning |
|---|---|---|
| `number` | string | display value |
| `short_description`, `description` | string | title and body |
| `state` | integer | status, with per-table choices (see below) |
| `active` | boolean | true while work continues; set by application business rules |
| `priority` | integer | calculated from impact and urgency by the `calculatePriority` business rule |
| `assigned_to` | reference → `sys_user` | assignee (reference qualifier: users with `itil`) |
| `opened_at`, `sys_created_on` | glide_date_time | first opened by a human / record created |
| `escalation` | integer | Normal → Moderate → High → Overdue (legacy, see approvals-and-slas.md) |
| `approval_history` | journal | approval log |
| `comments`, `work_notes` | journal_input | customer-visible vs internal notes (see journals-and-history.md) |
| `watch_list`, `work_notes_list` | glide_list → `sys_user` | notification lists |
| `time_worked` | timer | time spent while the form is open |
| `sys_class_name` | sys_class_name | child table |

Also on `task` (general platform knowledge — verify on instance): `assignment_group` → `sys_user_group`, `opened_by` → `sys_user`, `closed_at`, `closed_by`, `close_notes`, `impact`, `urgency`, `approval`, `parent`, `cmdb_ci`, `business_service`, `service_offering`, `company`, `location`, `due_date`, `sys_mod_count`.

## State, active and the base task state choices

- Base `task.state` labels (documented): Pending, Open, Work in Progress, Closed Complete, Closed Incomplete, Closed Skipped. Their values are `-5`, `1`, `2`, `3`, `4`, `7` (general platform knowledge, consistent with the old change labels below — verify on instance).
- Dictionary attributes on a `state` field, used by `TaskStateUtil`: `close_states` (semicolon list of inactive values; required), `default_close_state` (default `3`), `default_work_state` (default `2`).
- Rule of thumb from the docs: new **active** states get **negative** values. New **inactive** states get values above the highest closed value (above 7 for incident, above 8 for change `phase_state`).
- `active` is the safe "open vs closed" filter across classes: `active=true`. Don't compare `state` numbers across different classes.

## Incident states

The labels are documented. Only Resolved = 6 and Closed = 7 are documented as numbers (on `incident_state`). The other values are general platform knowledge — verify on instance.

| Label | `state` value | Notes |
|---|---|---|
| New | 1 | logged, not investigated |
| In Progress | 2 | assigned and being investigated |
| On Hold | 3 | needs `hold_reason`: Awaiting Caller / Change / Problem / Vendor. A caller update clears it and moves the incident back to In Progress |
| Resolved | 6 (documented) | fix or workaround provided |
| Closed | 7 (documented) | auto-closed after `glide.ui.autoclose.time` business days (default 7) |
| Canceled | 8 | duplicate or not an incident |

- `incident` has both `state` and the legacy `incident_state`. They are kept in sync (general platform knowledge — verify on instance).
- Resolution columns (labels documented, names inferred): `resolved_by`, `resolved_at`, `close_code` (Resolution code), `close_notes` (Resolution notes). Reopen tracking: `reopen_count`, `last_reopened_by`, `last_reopened_at`. A closed incident cannot be reopened. A "Please reopen" email creates a **new** incident instead.
- When an incident is closed, its open `incident_task` rows become Closed Incomplete. When it is canceled, they become Closed Skipped (property `com.snc.incident.incident_task.closure`).
- Parent → child incident sync (Kingston best-practice plugin): children follow In Progress, On Hold (except Awaiting Caller) and Resolved. They do **not** follow Closed.

## Change request states (negative values)

| Label | `state` value | Old label for the same value (pre-Geneva) |
|---|---|---|
| New | -5 | Pending |
| Assess | -4 | — |
| Authorize | -3 | — |
| Scheduled | -2 | — |
| Implement | -1 | — |
| Review | 0 | — |
| (not used) | 1 | Open |
| (not used) | 2 | Work in Progress |
| Closed | 3 | Closed Complete |
| Canceled | 4 | Closed Incomplete |
| (not used) | 7 | Closed Skipped |

- Normal changes pass through all states. Standard changes skip Assess and Authorize. Emergency changes skip Assess. Review cannot be canceled. "Revert to New" cancels pending approvals.
- `change_request.type` is normal / standard / emergency. Unauthorized changes start in Review.
- Old records keep their numeric value when the state model is activated, so value 4 is labelled "Canceled" even on records created as "Closed Incomplete". Map by value, not by label.
- `change_task.state` labels (documented): Pending, Open, In progress, Closed, Canceled. Values `-5`, `1`, `2`, `3`, `4` (general platform knowledge — verify on instance). `change_task_type`: Planning, Implementation, Testing, Review.

## Request, RITM and catalog task states

Request side: `sc_request` (REQ) → one or more `sc_req_item` (RITM, one per ordered item, holds the variables) → zero or more `sc_task` (SCTASK, fulfillment work).

| Table | Documented state labels | Values (general platform knowledge — verify on instance) |
|---|---|---|
| `sc_req_item.state` | Open, Work in Progress, Pending, Closed Complete, Closed Incomplete, Closed Skipped | 1, 2, -5, 3, 4, 7 |
| `sc_task.state` | (same task labels) | 1, 2, -5, 3, 4, 7 |
| `sc_request.state` | Closed Complete / Incomplete / Skipped used in closure rules | 1, 2, -5, 3, 4, 7 |

- Execution-plan closure rollup (documented): if all children are Closed Complete, the parent is Closed Complete. If any child is Closed Incomplete, the parent is Closed Incomplete. If all children are Closed Skipped, the parent is Closed Skipped. This applies SCTASK → RITM → REQ.
- `sc_request.request_state` is a separate string choice for the overall request (values such as `requested`, `in_process`, `closed_complete`, `closed_incomplete`, `closed_cancelled`, `closed_rejected` — general platform knowledge — verify on instance).
- `sc_req_item.stage` (label Stage, shown in global search) is a workflow stage string (e.g. `waiting_for_approval`, `fulfillment`, `complete`, `Request Cancelled` — general platform knowledge — verify on instance). Choices depend on the workflow.
- Note: the "Request states" / "Request task states" docs pages (Draft, Awaiting Qualification, Accepted…) describe **Field Service / Facilities** requests, not `sc_request`. Don't apply them to catalog requests.

## Approval field

- `task.approval` summarises approvals: Not Yet Requested / Requested / Approved / Rejected. Any rejection gives Rejected. All approvals give Approved. No approvers, or all not requested, gives Not Requested. Values are `not requested`, `requested`, `approved`, `rejected` (general platform knowledge — verify on instance). Detail rows live in `sysapproval_approver` (see approvals-and-slas.md).

## Priority = impact × urgency

`priority` is read-only by default. A data lookup rule (Priority Lookup Rules, role `data_lookup_admin`) sets it from `impact` and `urgency`. The default matrix (documented):

| impact \ urgency | 1 High | 2 Medium | 3 Low |
|---|---|---|---|
| **1 High** | 1 Critical | 2 High | 3 Moderate |
| **2 Medium** | 2 High | 3 Moderate | 4 Low |
| **3 Low** | 3 Moderate | 4 Low | 4 Low |

- Priority 5 Planning exists in the choice list but is not produced by the default matrix (general platform knowledge — verify on instance).
- The rule table is `dl_u_priority` (general platform knowledge — verify on instance). Report on the stored `priority` value. Don't recompute it.

## Assignment fields

- `assignment_group` → `sys_user_group` and `assigned_to` → `sys_user`. Assignment rules and data lookup rules fill them. Changing the group clears `assigned_to` (documented for incident tasks).
- `reassignment_count` (Reassignment count, documented on incident) counts group changes. To see the history of assignments, read the audit and history data (journals-and-history.md).

## People on a task: opened_by vs caller_id vs requested_for

| Column | Table | Meaning |
|---|---|---|
| `opened_by` → `sys_user` | `task` | who created or logged the record. The incident docs call this user the "requester" |
| `caller_id` → `sys_user` | `incident` | user affected by or reporting the incident (used in scripts as `current.caller_id`) |
| `requested_for` → `sys_user` | `sc_request`, `sc_req_item` | who the items are for. Set from the incident caller when a request is created from an incident |
| `assigned_to` → `sys_user` | `task` | the person working the task |

"Who raised it" is `opened_by`. "Who is affected" is `caller_id` (incident) or `requested_for` (request). These are often different people.

## Parent/child links between tasks

- Generic: `task.parent` → `task` (e.g. problem with child incidents, request with child catalog tasks). Children are found with `parent=<sys_id>`.
- Incident: `parent_incident` (Create Child Incident); major incidents mark the original incident as a child. Incident → problem is `incident.problem_id`; incident → change is `incident.rfc` (fix) and `incident.caused_by` (cause). These three are verified on Brazil, and each has been seen filled in data; they are added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them. Secondary links: `problem.first_reported_by_task` (origin) or `incident.parent` = the problem. Without the columns, an incident ↔ change tie can only be `task.parent` in either direction (unverified in data).
- Problem → change: `problem.rfc` (one; single field; set by Create Normal Change) and `change_request.parent` = the problem (many; written by the problem's "Change Requests" related list; Create Normal Change does not set it). Both are verified in data and neither covers the other; read both, `rfc` first.
- Request chain: `sc_task.request_item` → `sc_req_item.request` → `sc_request`. An incident-originated request links back via the Request Parent mapping (`sc_request.parent`; field per mapping record).
- Many-to-many: some releases and plugins store typed task-to-task links in `task_rel_task`. It was not on the checked Brazil instance, even after installing the ITSM apps; confirm it exists before relying on it.
- See also: concepts/problem-management.md (problem states, problem_task, incident → problem → change links).

## Storage note (flattening)

On MySQL, the `task` hierarchy uses **table per hierarchy**. All child classes live in one physical `task` table, with `sys_class_name` as the discriminator. Child-only columns may be glommed into shared physical columns. On replicated or warehouse data, check whether you have per-class tables (`incident`) or only `task`. See table-inheritance-and-storage.md.

## Sources

- Working with the Task table — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTable.html
- Important Task table fields — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_ImportantTaskTableFields.html
- Table flattening — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTableFlattening.html
- Many-to-many task relations — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_ManyToManyTaskRelations.html
- Configure state field choice values — https://www.servicenow.com/docs/r/platform-administration/c_BPForStateFieldChoiceValues.html
- Task fields for measuring work time — https://www.servicenow.com/docs/r/platform-administration/time-configuration/c_TaskFieldsForMeasuringWorkTime.html
- Incident life cycle — https://www.servicenow.com/docs/r/it-service-management/incident-management/c_IncidentManagementStateModel.html
- Define priority lookup rules — https://www.servicenow.com/docs/r/it-service-management/incident-management/def-prio-lookup-rules.html
- Components installed with Incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/installed-with-incident.html
- Create an incident task — https://www.servicenow.com/docs/r/it-service-management/incident-management/create-incident-task.html
- Incident / incident task sync — https://www.servicenow.com/docs/r/it-service-management/incident-management/inci-inci-task-state-sync.html
- Parent and child incident sync — https://www.servicenow.com/docs/r/it-service-management/incident-management/parent-child-state-sync.html
- Resolve and close an incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/resolve-and-close-an-incident.html
- Reopening an incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/reopening-incident.html
- Copy or create a child incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/copy-incident-or-create-child-incident.html
- Create a request from an incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/create-request-from-incident.html
- Create a record from an incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/t_PromoteAnIncident.html
- Change state model and transitions — https://www.servicenow.com/docs/r/it-service-management/change-management/c_ChangeStateModel.html
- State progression for change models — https://www.servicenow.com/docs/r/it-service-management/change-management/normal-standard-emergency-states.html
- Update change request states — https://www.servicenow.com/docs/r/it-service-management/change-management/state-model-activate-tasks.html
- Create a change task — https://www.servicenow.com/docs/r/it-service-management/change-management/create-a-change-task.html
- Request Management architecture — https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
- Requested item state mapping — https://www.servicenow.com/docs/r/it-service-management/request-management/req-item-state-mapping.html
- State closure in request fulfillment — https://www.servicenow.com/docs/r/it-service-management/request-management/state-closure-request.html
- Request states (Service Management, FSM/Facilities) — https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestStates.html
- Default display fields for global search tables — https://www.servicenow.com/docs/r/platform-administration/search-administration/global-search-default-tables.html
- Global search exact matches — https://www.servicenow.com/docs/r/platform-administration/search-administration/exact-matches-global-search.html
