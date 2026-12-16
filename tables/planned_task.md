---
table: planned_task
label: "Planned Task"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Planned Task)
sources:
---

# Planned Task [`planned_task`]

> **Plugin table:** created by the **[Planned Task](../plugins/grc-profile-dependencies.md)** plugin; not on a base instance.

**TL;DR:** Parent class for tasks that are planned: projects, GRC issues, audit engagements, policy exceptions and third-party assessments. It adds planned and actual dates, effort, cost and the position in a plan to task.

- Table name: `planned_task`  |  Label: Planned Task  |  Release: Brazil
- Class chain: `planned_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_audit_engagement`, `sn_grc_issue`, `sn_vdr_risk_asmt_assessment`, `sn_vdr_risk_asmt_vdr_tiering_assessment`

## Columns defined on `planned_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `actual_benefits` | Actual benefit | currency |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Benefit actually achieved, in currency. |
| `allow_dates_outside_schedule` | Allow dates outside schedule | boolean |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | If true, the task may start or end outside the working hours of its schedule. |
| `benefits` | Planned benefit | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Benefit expected from the task, in currency. |
| `budget_cost` | Budget cost | currency |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Budgeted amount or first cost estimate. |
| `calculation_type` | Calculation | string (choice) |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Whether dates and duration are calculated by the planning engine or entered by hand. |
| `capex_cost` | Planned capital | currency |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Planned capital expenditure. |
| `constraint_date` | Constraint date | glide_date_time |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Date used by time_constraint to fix or limit the start. |
| `cost` | Total planned cost | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Total planned cost; rolled up from child tasks when roll-up is on. |
| `critical_path` | Critical path | boolean |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | True if a delay of this task delays the whole plan. |
| `dependency` | Dependency | decoration |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Display helper for predecessor tasks; holds no usable data. |
| `duration` | Planned duration | glide_duration |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Planned duration. |
| `effort` | Planned effort | glide_duration |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Planned work effort. |
| `end` | end date | glide_date |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Date part of end_date. |
| `end_date` | Planned end date | glide_date_time |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Planned end date and time. |
| `end_date_derived_from` | End date derived from | reference | `planned_task` | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Task whose dates determine this task's end date. |
| `has_conflict` | Has Issue | boolean |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | True if planning found a conflict for this task. |
| `html_description` | HTML description | html |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Formatted description. |
| `key_milestone` | Key milestone | boolean |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Marks a milestone as a key one for reporting. |
| `level` | Level | integer |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Depth in the task tree. |
| `milestone` | Milestone | boolean |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | True if the task is a milestone (a point in time without duration). |
| `model_id` | Model ID | reference | `cmdb_model` | instance, plugin: [Planned Task](../plugins/grc-profile-dependencies.md) | Product model the task relates to. |
| `mpp_task_id` | MPP task id | integer |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Task number from an imported Microsoft Project file. |
| `opex_cost` | Planned operating | currency |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Planned operating expenditure. |
| `orig_sys_id` | Orig sys ID | reference | `planned_task` | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Task this one was copied from. |
| `orig_top_task_id` | Orig top task ID | reference | `planned_task` | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Top task of the plan this one was copied from. |
| `override_status` | Override status | boolean |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | True if the status colour was set by hand instead of calculated. |
| `percent_complete` | Percent complete | percent_complete |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Progress in percent. |
| `phase_type` | Phase type | string (choice) |  | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Delivery method of the phase. |
| `relation_applied` | Relation applied | reference | `planned_task_rel_planned_task` | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Dependency record that last moved this task's dates. |
| `remaining_duration` | Remaining duration | glide_duration |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Duration still to go. |
| `remaining_effort` | Remaining effort | glide_duration |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Effort still to go. |
| `resource_allocated_cost` | Resource allocated cost | currency |  | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Cost of the resources already allocated. |
| `resource_planned_cost` | Resource planned cost | currency |  | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Cost of the planned resources. |
| `rollup` | Rollup | boolean |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | True if the task has children and takes calculated values from them. |
| `run_calc_brs` | Run calculation brs | boolean |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Internal switch for the calculation business rules. |
| `schedule_end_date` | Original end date | glide_date_time |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | End date as first planned. |
| `schedule_start_date` | Original start date | glide_date_time |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Start date as first planned. |
| `shadow` | Shadow | boolean |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Internal flag for a placeholder copy of a task. |
| `software_model` | Software Model | reference | `cmdb_software_product_model` | instance, plugin: [Planned Task](../plugins/grc-profile-dependencies.md) | Software product model the task relates to. |
| `start` | start date | glide_date |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Date part of start_date. |
| `start_date` | Planned start date | glide_date_time |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Planned start date and time. |
| `start_date_derived_from` | Start date derived from | reference | `planned_task` | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Task whose dates determine this task's start date. |
| `status` | Status | string (choice) |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Health colour of the task. This is not the workflow state; that is task.state. |
| `sub_tree_root` | Sub tree root | reference | `planned_task` | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Root of the sub-plan this task belongs to. |
| `task` | Task | composite_field |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Form layout helper; holds no usable data. |
| `time_card_at_top_task` | Generate time cards for top task only | boolean |  | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | If true, time cards are created only for the top task. |
| `time_constraint` | Time constraint | string (choice) |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Rule that decides how the start date is set. |
| `time_zone` | Time Zone | string |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Time zone used for planning. |
| `top_portfolio` | Top portfolio | reference | `pm_portfolio` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Portfolio at the top of the plan. |
| `top_program` | Top program | reference | `pm_program` | instance, plugin: [Program Management](../plugins/project-and-financial-management.md) | Program at the top of the plan. |
| `top_task` | Top task | reference | `planned_task` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Highest parent task of the plan, often the project. |
| `version` | Version | integer |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Version number of the plan record. |
| `wbs` | WBS | string |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Position in the work breakdown structure, such as 1.2.3. |
| `wbs_order` | WBS Order | integer |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Sort order within the same work breakdown level. |
| `work_cost` | Actual cost | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Actual cost; rolled up from child tasks when roll-up is on. |
| `work_duration` | Actual duration | glide_duration |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Actual duration. |
| `work_effort` | Actual effort | glide_duration |  | instance, plugin: [Planned Task_v2](../plugins/grc-profile-dependencies.md) | Actual work effort. |

## Inherited columns available on `planned_task`

These come from parent classes (or are platform system fields) and can be queried directly on `planned_task`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `number` | string |  | `task` |
| `short_description` | string |  | `task` |
| `description` | string |  | `task` |
| `state` | integer |  | `task` |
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

### Choice values for `planned_task.calculation_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `automatic` | Automatic |
| `manual` | Manual |

### Choice values for `planned_task.phase_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `waterfall` | Waterfall |
| `agile` | Agile |
| `test` | Test |

### Choice values for `planned_task.status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_status` | No status |
| `green` | Green |
| `yellow` | Yellow |
| `red` | Red |

### Choice values for `planned_task.time_constraint`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `asap` | Start ASAP |
| `start_on` | Start on specific date |
| `snet` | Start no earlier than |
| `snlt` | Start no later than |

## Outgoing references from `planned_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `end_date_derived_from` | `planned_task` | `end_date_derived_from.number` |
| `model_id` | `cmdb_model` | `model_id.display_name` |
| `orig_sys_id` | `planned_task` | `orig_sys_id.number` |
| `orig_top_task_id` | `planned_task` | `orig_top_task_id.number` |
| `relation_applied` | `planned_task_rel_planned_task` | `relation_applied.?` |
| `software_model` | `cmdb_software_product_model` | `software_model.display_name` |
| `start_date_derived_from` | `planned_task` | `start_date_derived_from.number` |
| `sub_tree_root` | `planned_task` | `sub_tree_root.number` |
| `top_portfolio` | `pm_portfolio` | `top_portfolio.name` |
| `top_program` | `pm_program` | `top_program.?` |
| `top_task` | `planned_task` | `top_task.number` |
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

## Incoming references (tables that point at `planned_task` or its parents)

| From table | Column | Points at |
|---|---|---|
| `planned_task` | `end_date_derived_from` | `planned_task` |
| `planned_task` | `orig_sys_id` | `planned_task` |
| `planned_task` | `orig_top_task_id` | `planned_task` |
| `planned_task` | `start_date_derived_from` | `planned_task` |
| `planned_task` | `sub_tree_root` | `planned_task` |
| `planned_task` | `top_task` | `planned_task` |
| `resource_plan` | `top_task` | `planned_task` |
| `time_card` | `top_task` | `planned_task` |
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

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Planned Task plugin.
- Use the child table (for example sn_grc_issue) when you know which kind of record you need. Querying planned_task returns all of them, and sys_class_name tells them apart.
- status is the health colour. The workflow state is task.state, and each child table defines its own state values.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

