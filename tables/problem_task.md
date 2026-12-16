---
table: problem_task
label: "Problem Task"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-task-form.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/create-problem-task.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/map-problem-task-state.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/understanding-state-trans-prob-task.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-mgmt-properties.html
---

# Problem Task [`problem_task`]

**TL;DR:** A unit of work under one problem, either a Root Cause Analysis task or a General task, assigned to subject matter experts.

- Table name: `problem_task`  |  Label: Problem Task  |  Release: Brazil
- Class chain: `problem_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `problem_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `problem` | Problem | reference | `problem` | instance | Parent problem the task investigates. |
| `problem_task_type` | Type | string (choice) |  | instance | Root Cause Analysis versus General task. |
| `state` | State | integer (choice) |  | instance | Task lifecycle state; overrides task.state. 151, 154, 157 documented; legacy values from the migration mapping. |
| `close_code` | Close code | string (choice) |  | instance | Whether the task was completed or canceled (new state model). |
| `cause_code` | Cause code | string (choice) |  | instance | Cause category such as environmental disaster, hardware issue, people/process/documentation. |
| `workaround` | Workaround | html |  | instance | Workaround found (Root Cause Analysis tasks only). |
| `fix_notes` | Proposed fix notes | html |  | instance | Proposed fix (Root Cause Analysis tasks only). |
| `completed_by` | Completed by | reference | `sys_user` | documented, NOT on base instance (name inferred) | User who completed the task (read-only). |
| `completed_at` | Completed | glide_date_time |  | documented, NOT on base instance (name inferred) | When the task was completed or canceled. |
| `cause_notes` | Cause notes | html |  | instance |  |
| `other_reason` | Other reason | string |  | instance |  |
| `prb_task_model` | Model | reference | `prb_task_model` | instance |  |
| `reopen_count` | Reopen count | integer |  | instance |  |
| `reopened_at` | Last reopened at | glide_date_time |  | instance |  |
| `reopened_by` | Last reopened by | reference | `sys_user` | instance |  |
| `started_at` | Started at | glide_date_time |  | instance |  |
| `started_by` | Started by | reference | `sys_user` | instance |  |
| `vendor` | Vendor | reference | `core_company` | instance |  |

## Inherited columns available on `problem_task`

These come from parent classes (or are platform system fields) and can be queried directly on `problem_task`.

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
| `sla_due` | due_date |  | `task` |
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
| `activity_due` | due_date |  | `task` |
| `approval_set` | glide_date_time |  | `task` |
| `user_input` | user_input |  | `task` |
| `wf_activity` | reference | `wf_activity` | `task` |
| `rejection_goto` | reference | `task` | `task` |
| `route_reason` | integer |  | `task` |
| `contract` | reference | `ast_contract` | `task` |
| `task_effective_number` | string |  | `task` |
| `universal_request` | reference | `task` | `task` |
| `skills` | glide_list | `cmn_skill` | `task` |
| `sn_esign_document` | reference | `sys_attachment` | `task` |
| `sn_esign_esignature_configuration` | reference | `sn_esign_configuration` | `task` |
| `sn_hr_le_activity` | reference | `sn_hr_le_activity_base` | `task` |
| `cmdb_ci_business_app` | reference | `cmdb_ci_business_app` | `task` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `problem_task.problem_task_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `general` | General |
| `rca` | Root Cause Analysis |
| `model` | Model |

### Choice values for `problem_task.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `151` | New |
| `152` | Assess |
| `154` | Work in Progress |
| `157` | Closed |

### Choice values for `problem_task.close_code`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `completed` | Completed |
| `canceled` | Canceled |

### Choice values for `problem_task.cause_code`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `environmental disaster` | Environmental disaster |
| `hardware issue` | Hardware issue |
| `people process documentation` | People / Process / Documentation |
| `software issue` | Software issue |
| `vendor issue` | Vendor issue |
| `other` | Other |

## Outgoing references from `problem_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `problem` | `problem` | `problem.number` |
| `completed_by` | `sys_user` | `completed_by.name` |
| `prb_task_model` | `prb_task_model` | `prb_task_model.?` |
| `reopened_by` | `sys_user` | `reopened_by.name` |
| `started_by` | `sys_user` | `started_by.name` |
| `vendor` | `core_company` | `vendor.name` |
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
| `contract` | `ast_contract` | `contract.vendor_contract` |
| `universal_request` | `task` | `universal_request.number` |
| `skills` | `cmn_skill` | comma-separated sys_ids; split then join |
| `sn_esign_document` | `sys_attachment` | `sn_esign_document.file_name` |
| `sn_esign_esignature_configuration` | `sn_esign_configuration` | `sn_esign_esignature_configuration.?` |
| `sn_hr_le_activity` | `sn_hr_le_activity_base` | `sn_hr_le_activity.?` |
| `cmdb_ci_business_app` | `cmdb_ci_business_app` | `cmdb_ci_business_app.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `problem_task` or its parents)

| From table | Column | Points at |
|---|---|---|
| `asmt_assessment_instance` | `task_id` | `task` |
| `cmdb_ci_outage` | `task_number` | `task` |
| `cmdb_health_result` | `additional_tasks` | `task` |
| `cmdb_health_result` | `task` | `task` |
| `comm_plan` | `source` | `task` |
| `dmn_demand` | `related_records` | `task` |
| `fm_expense_line` | `task` | `task` |
| `kb_knowledge` | `source` | `task` |
| `problem` | `first_reported_by_task` | `task` |
| `resource_plan` | `task` | `task` |
| `sm_order` | `initiated_from` | `task` |
| `sm_task` | `initiated_from` | `task` |
| `sn_grc_profile` | `task` | `task` |
| `sn_hr_core_case` | `initiated_from` | `task` |
| `sn_hr_core_case` | `transferred_to` | `task` |
| `sn_hr_core_task` | `depends_on` | `task` |
| `sn_si_m2m_task_affected_user` | `task` | `task` |
| `sn_ti_m2m_task_observable` | `task` | `task` |
| `sysapproval_approver` | `sysapproval` | `task` |
| `task` | `parent` | `task` |
| `task` | `rejection_goto` | `task` |
| `task` | `universal_request` | `task` |
| `task_ci` | `task` | `task` |
| `task_cmdb_ci_business_app` | `task` | `task` |
| `task_cmdb_ci_service` | `task` | `task` |
| `task_outage` | `task` | `task` |
| `task_service_offering` | `task` | `task` |
| `task_sla` | `task` | `task` |
| `time_card` | `task` | `task` |

## Related tables and join paths

- `problem` — via problem_task.problem -> problem. Parent problem

## Notes for models

- Number prefix is likely PTASK; not stated in the Brazil docs (task.json lists none for this class). Extends task, so CI, due date, priority, assignment, short_description, description, work notes and close notes are inherited.
- The parent link is problem_task.problem (form label 'Source problem'). The column name is documented through the property problem.duplicate.records_to_move, which lists problem_task.problem. It is separate from the generic task.parent.
- Types: Root Cause Analysis (help find root cause and a proposed fix) and General (everything else). Type shows only in the new state model and is read-only after creation. Column name problem_task_type is inferred.
- Close notes apply only to General tasks (inherited close_notes); Root Cause Analysis tasks use proposed fix notes and workaround. A coordinator must copy cause and fix notes from an RCA task onto the problem manually; nothing is synced automatically.
- New state model: 151 New, Assess, 154 Work in Progress, 157 Closed (values 151/154/157 documented in the mapping page; Assess value inferred as 152). Closed carries close_code Completed or Canceled. Legacy model: -5 Pending, 1 Open, 2 Work in Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Closed Skipped. Migration: -5/1 -> 151, 2 -> 154, 3 -> 157 as Complete, 4 and 7 -> 157 as Canceled.
- Closing or canceling the parent problem cancels open problem tasks when problem.closed.cancel_open_tasks is true (default); creating tasks on a closed problem requires problem.closed.can_create_tasks.
- Not documented and therefore omitted: other_reason, started_by/started_at.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-task-form.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/create-problem-task.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/map-problem-task-state.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/understanding-state-trans-prob-task.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-mgmt-properties.html
