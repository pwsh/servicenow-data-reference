---
table: change_request
label: "Change Request"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/change-management/c_ChangeStateModel.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/change-types.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/t_ProcessAChangeRequest.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/c_AffectedCIsAndImpactedServices.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/change-model-attributes.html
  - https://cdn.cdata.com/help/BNN/cis/pg_table-changerequest.htm
---

# Change Request [`change_request`]

**TL;DR:** A request to add, modify or remove something in the environment, typed normal/standard/emergency and driven by the change state model.

- Table name: `change_request`  |  Label: Change Request  |  Release: Brazil
- Class chain: `change_request` → `task`
- Display field: `number` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `change_request`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `type` | Type | string (choice) |  | documented | Change type: normal, standard or emergency; sets the state path and approvals. Changeable only in New with no approvals. Stored values assumed lower-case; docs give only the names. |
| `state` | State | integer (choice) |  | documented | Overrides task.state with the change state model; active states are negative. Normal uses all; Standard goes New -> Scheduled; Emergency goes to Authorize. Cancel is disabled in Review. |
| `phase` | Phase | string |  | crosscheck | Process phase of the change. |
| `phase_state` | Phase state | string |  | crosscheck | State within the phase. |
| `risk` | Risk | integer (choice) |  | crosscheck | Risk level, set manually or by the risk calculator (highest engine result wins). Integer values not in sources. |
| `category` | Category | string (choice) |  | crosscheck | Change category. |
| `start_date` | Planned start date | glide_date_time |  | crosscheck | Planned start of the change window. |
| `end_date` | Planned end date | glide_date_time |  | crosscheck | Planned end of the change window. |
| `requested_by` | Requested by | reference | `sys_user` | crosscheck | User requesting the change. |
| `requested_by_date` | Requested by date | glide_date_time |  | crosscheck | Date by which the change is requested. |
| `reason` | Reason | string (choice) |  | crosscheck | Reason for the change. |
| `justification` | Justification | html |  | crosscheck | Why the change is needed (shown to approvers). |
| `implementation_plan` | Implementation plan | html |  | crosscheck | Steps to implement. |
| `backout_plan` | Backout plan | html |  | crosscheck | How to roll back. |
| `test_plan` | Test plan | html |  | crosscheck | How the change is verified. |
| `change_plan` | Change plan | html |  | crosscheck | Overall change plan. |
| `risk_impact_analysis` | Risk and impact analysis | html |  | crosscheck | Free-text risk/impact analysis. |
| `conflict_status` | Conflict status | string (choice) |  | crosscheck | Result of conflict detection. |
| `conflict_last_run` | Conflict last run | glide_date_time |  | crosscheck | When conflict detection last ran. |
| `on_hold` | On hold | boolean |  | crosscheck | Whether the change is on hold. |
| `on_hold_reason` | On hold reason | string |  | crosscheck | Reason for the hold. |
| `close_code` | Close code | string (choice) |  | crosscheck | Closure outcome chosen when closing; choices not in sources. |
| `cab_date` | CAB date | glide_date_time |  | crosscheck | Date of the CAB meeting for this change. |
| `cab_recommendation` | CAB recommendation | string |  | crosscheck | CAB's recommendation. |
| `review_status` | Review status | string (choice) |  | crosscheck | Post-implementation review status. |
| `review_date` | Review date | glide_date |  | crosscheck | Date of review. |
| `review_comments` | Review comments | string |  | crosscheck | Review comments. |
| `scope` | Scope | integer (choice) |  | crosscheck | Size/scope of the change. |
| `production_system` | Production system | boolean |  | crosscheck | Whether production systems are affected. |
| `outside_maintenance_schedule` | Outside maintenance schedule | boolean |  | crosscheck | True when the planned window falls outside the CI maintenance schedule. |
| `std_change_producer_version` | Standard change producer version | reference | `std_change_producer_version` | crosscheck | Standard change template version used to create the change. |
| `chg_model` | Change model | reference | `chg_model` | inferred (name inferred) | Change model governing states and approvals. Docs describe change models; the column name is not confirmed. |
| `cab_required` | CAB required | boolean |  | inferred (name inferred) | Whether CAB approval is needed. Docs say CAB is required by type; the column is not confirmed. |

## Inherited columns available on `change_request`

These come from parent classes (or are platform system fields) and can be queried directly on `change_request`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `number` | string |  | `task` |
| `short_description` | string |  | `task` |
| `description` | string |  | `task` |
| `active` | boolean |  | `task` |
| `priority` | integer |  | `task` |
| `impact` | integer |  | `task` |
| `urgency` | integer |  | `task` |
| `assignment_group` | reference | `sys_user_group` | `task` |
| `assigned_to` | reference | `sys_user` | `task` |
| `opened_by` | reference | `sys_user` | `task` |
| `opened_at` | glide_date_time |  | `task` |
| `closed_by` | reference | `sys_user` | `task` |
| `closed_at` | glide_date_time |  | `task` |
| `close_notes` | string |  | `task` |
| `cmdb_ci` | reference | `cmdb_ci` | `task` |
| `business_service` | reference | `cmdb_ci_service` | `task` |
| `service_offering` | reference | `service_offering` | `task` |
| `company` | reference | `core_company` | `task` |
| `location` | reference | `cmn_location` | `task` |
| `parent` | reference | `task` | `task` |
| `work_notes` | journal_input |  | `task` |
| `comments` | journal_input |  | `task` |
| `work_notes_list` | glide_list | `sys_user` | `task` |
| `watch_list` | glide_list | `sys_user` | `task` |
| `comments_and_work_notes` | journal_list |  | `task` |
| `approval_history` | journal |  | `task` |
| `approval` | string |  | `task` |
| `due_date` | glide_date_time |  | `task` |
| `expected_start` | glide_date_time |  | `task` |
| `work_start` | glide_date_time |  | `task` |
| `work_end` | glide_date_time |  | `task` |
| `follow_up` | glide_date_time |  | `task` |
| `sla_due` | glide_date_time |  | `task` |
| `made_sla` | boolean |  | `task` |
| `escalation` | integer |  | `task` |
| `time_worked` | timer |  | `task` |
| `contact_type` | string |  | `task` |
| `correlation_id` | string |  | `task` |
| `correlation_display` | string |  | `task` |
| `upon_approval` | string |  | `task` |
| `upon_reject` | string |  | `task` |
| `knowledge` | boolean |  | `task` |
| `reassignment_count` | integer |  | `task` |
| `group_list` | glide_list | `sys_user_group` | `task` |
| `additional_assignee_list` | glide_list | `sys_user` | `task` |
| `business_duration` | glide_duration |  | `task` |
| `calendar_duration` | glide_duration |  | `task` |
| `order` | integer |  | `task` |
| `delivery_plan` | reference | `sc_cat_item_delivery_plan` | `task` |
| `delivery_task` | reference | `sc_cat_item_delivery_task` | `task` |
| `activity_due` | glide_date_time |  | `task` |
| `approval_set` | glide_date_time |  | `task` |
| `user_input` | string |  | `task` |
| `wf_activity` | reference | `wf_activity` | `task` |
| `rejection_goto` | reference | `task` | `task` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `change_request.type`

| Value | Label |
|---|---|
| `normal` | Normal |
| `standard` | Standard |
| `emergency` | Emergency |

### Choice values for `change_request.state`

| Value | Label |
|---|---|
| `-5` | New |
| `-4` | Assess |
| `-3` | Authorize |
| `-2` | Scheduled |
| `-1` | Implement |
| `0` | Review |
| `3` | Closed |
| `4` | Canceled |

## Outgoing references from `change_request` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `requested_by` | `sys_user` | `requested_by.name` |
| `std_change_producer_version` | `std_change_producer_version` | `std_change_producer_version.?` |
| `chg_model` | `chg_model` | `chg_model.?` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `business_service` | `cmdb_ci_service` | `business_service.name` |
| `service_offering` | `service_offering` | `service_offering.name` |
| `company` | `core_company` | `company.name` |
| `location` | `cmn_location` | `location.name` |
| `parent` | `task` | `parent.number` |
| `work_notes_list` | `sys_user` | comma-separated sys_ids; split then join |
| `watch_list` | `sys_user` | comma-separated sys_ids; split then join |
| `group_list` | `sys_user_group` | comma-separated sys_ids; split then join |
| `additional_assignee_list` | `sys_user` | comma-separated sys_ids; split then join |
| `delivery_plan` | `sc_cat_item_delivery_plan` | `delivery_plan.?` |
| `delivery_task` | `sc_cat_item_delivery_task` | `delivery_task.?` |
| `wf_activity` | `wf_activity` | `wf_activity.?` |
| `rejection_goto` | `task` | `rejection_goto.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `change_request` or its parents)

| From table | Column | Points at |
|---|---|---|
| `change_task` | `change_request` | `change_request` |
| `incident` | `caused_by` | `change_request` |
| `incident` | `rfc` | `change_request` |
| `problem` | `rfc` | `change_request` |
| `kb_knowledge` | `source` | `task` |
| `problem` | `first_reported_by_task` | `task` |
| `sysapproval_approver` | `sysapproval` | `task` |
| `task` | `parent` | `task` |
| `task` | `rejection_goto` | `task` |
| `task_ci` | `task` | `task` |
| `task_cmdb_ci_business_app` | `task` | `task` |
| `task_cmdb_ci_service` | `task` | `task` |
| `task_service_offering` | `task` | `task` |
| `task_sla` | `task` | `task` |

## Related tables and join paths

- `change_task` — via change_task.change_request -> change_request. Work items
- `task_ci` — via task_ci.task -> change_request. Affected CIs
- `task_cmdb_ci_service` — via task_cmdb_ci_service.task -> change_request. Impacted services
- `incident` — via incident.rfc / caused_by -> change_request. Related incidents

## Notes for models

- Number prefix CHG. Extends task. The planned window is start_date/end_date; work_start/work_end are inherited from task and hold actual times.
- state integers are documented and NEGATIVE for active states: -5 New, -4 Assess, -3 Authorize, -2 Scheduled, -1 Implement, 0 Review, 3 Closed, 4 Canceled. Do not use incident-style values. Upgraded instances may show old labels (-5 was Pending) until migrated.
- type: Normal goes through every state; Standard is pre-approved and skips Assess/Authorize (New -> Scheduled); Emergency skips Assess and goes to Authorize for CAB sign-off. Rejected changes return to New. Type can only change in New with no approvals.
- Entering Implement creates two change tasks (Implement, Post-implementation testing). Moving to Review cancels open change tasks; manually created tasks must be closed first.
- Affected CIs: task_ci; impacted services/CIs: task_cmdb_ci_service (filled by Refresh Impacted Services). cmdb_ci is the single primary CI and is editable only in states carrying the allow_ci_modification model attribute (default: New only).
- cab_required and chg_model are INFERRED names (docs describe the concepts, not columns); verify in sys_dictionary.
- Risk comes from impact and success probability via sn_chg_probability_risk_lookup (nine rows, bands High/Medium/Low); the highest engine result is used.
- Most column names come from the CData changerequest listing; the docs name only form labels (Requested by, Planned start/end date, Risk, Justification, Implementation plan, Risk and impact analysis, Backout plan, Close code, Close notes).

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/change-management/c_ChangeStateModel.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/change-types.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/t_ProcessAChangeRequest.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/c_AffectedCIsAndImpactedServices.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/change-model-attributes.html
- https://cdn.cdata.com/help/BNN/cis/pg_table-changerequest.htm
