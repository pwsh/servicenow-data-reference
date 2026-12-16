---
table: resource_plan
label: "Resource Plan"
extends: null
ancestors: []
group: portfolio
display_field: number
release: brazil
kind: table
availability: plugin (SPM Enterprise-Wide Deployment)
sources:
  - https://www.servicenow.com/docs/r/it-business-management/resource-management/rsrc-plan-form.html
  - https://www.servicenow.com/docs/r/it-business-management/resource-management/rsrc-plan-form-tabs.html
  - https://www.servicenow.com/docs/r/it-business-management/resource-management/rsrc-form.html
  - https://www.servicenow.com/docs/r/it-business-management/resource-management/request-extension-allocated-resource-plan.html
---

# Resource Plan [`resource_plan`]

> **Plugin table:** created by the **[SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md)** plugin; not on a base instance.

**TL;DR:** A request for people to work on a project, demand or daily operations, with planned, confirmed and actual hours and cost.

- Table name: `resource_plan`  |  Label: Resource Plan  |  Release: Brazil
- Class chain: `resource_plan`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `resource_plan`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `actual_cost` | Actual cost | currency |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Cost of the hours worked so far, from approved time cards. |
| `actual_hours` | Actual hours | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Hours worked so far, summed from time cards. |
| `allocated_cost` | Confirmed / Allocated cost | currency |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Cost of the confirmed or allocated hours. |
| `allocated_hours` | Confirmed / Allocated hours | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Hours confirmed or allocated by the resource manager. Compare with planned_hours for the gap. |
| `allocated_members_list` | Confirmed / Allocated users | glide_list | `sys_user` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | People confirmed or allocated. List of sys_ids. |
| `assigned_cost` | Assigned cost | currency |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Cost of the assigned hours. |
| `assigned_hours` | Assigned hours | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Hours assigned to people. |
| `assignment_type` | Assignment type | string (choice) |  | instance, plugin: [SPM Planning Attributes Core](../plugins/project-and-financial-management.md) | Kind of assignment, as text. |
| `distribution` | Allocation type | string (choice) |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Length of each allocation: a week, a month or the whole plan. |
| `distribution_type` | Allocation spread | string (choice) |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | How hours are spread over the days: evenly or as early as possible. |
| `employee_type` | Employee type | string (choice) |  | instance, plugin: [SPM Planning Attributes Core](../plugins/project-and-financial-management.md) | Kind of employee wanted, as text. |
| `end_date` | End date | glide_date |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Last day of the plan. |
| `extension` | Extension | string (choice) |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Whether a longer period was requested or has been allocated. Empty if never extended. |
| `extension_request_type` | Extension Request Type | string |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Unit in which the extension was requested (inferred). |
| `extension_start_date` | Extension start date | glide_date |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | First day of the extended period. |
| `extension_value` | Extension value | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Amount requested for the extension, in the unit of extension_request_type (inferred). |
| `fte` | FTE | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Number of full-time people requested. Filled when request_type is FTE. |
| `group_resource` | Group | reference | `sys_user_group` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Group asked to supply the people. The main link for team workload. |
| `is_roll_up_from_allocations` | Roll up from allocations | boolean |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Technical flag: the plan takes its totals from its allocations. |
| `man_days` | Person days | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Person days requested. Filled when request_type is Person Days. |
| `members_list` | Members list | glide_list | `sys_user` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Named people requested, when specific members were chosen. List of sys_ids. |
| `members_preference` | Members preference | string (choice) |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Whether all, any or only specific members are requested. |
| `migration` | Migration | string (choice) |  | instance, plugin: [SPM Planning Attributes Core](../plugins/project-and-financial-management.md) | Progress of moving the plan to resource assignments (inferred). |
| `notes` | Notes | journal_input |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Entry field for notes. The history is in the journal table. |
| `notes_list` | Notes History | journal_list |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Technical field that shows earlier notes. |
| `number` | Number | string |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Number of the plan, used as display value. |
| `operational_work_type` | Operational work type | string (choice) |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Kind of work outside projects, such as meetings or training. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | instance, plugin: [SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md) | Data partition that decides who may see the row. Set by the system. |
| `percent_allocated` | % Plan | percent_complete |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Share of the planned hours that has been allocated. |
| `percent_capacity` | % Capacity | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Share of the capacity requested, for plans in percent. |
| `plan_type` | Plan type | string (choice) |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Whether the plan is for a task or for daily operations. |
| `planned_cost` | Planned cost | currency |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | First cost estimate: planned hours times hourly rate. |
| `planned_hours` | Planned hours | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Hours requested. Use this for demand on people. |
| `planned_schedule` | Planned schedule | reference | `cmn_schedule` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Working calendar used to calculate the planned hours. |
| `portfolio` | Portfolio | reference | `pm_portfolio` | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Portfolio the plan belongs to. |
| `program` | Program | reference | `pm_program` | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Program the plan belongs to. |
| `rate_model` | Rate model | reference | `rate_model` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Rates used to turn hours into cost. |
| `rate_override` | Rate override | boolean |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | True if resource_rate replaces the normal hourly rate. |
| `request_type` | Request type | string (choice) |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Unit of the request: hours, FTE, person days or percent of capacity. |
| `resource_rate` | Resource rate | currency |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Manual hourly rate. Only used when rate_override is true. |
| `resource_type` | Resource type | string (choice) |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | What is requested: a group, a user, a role or an attribute. |
| `role` | Role | reference | `resource_role` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Project role requested, not a system access role. |
| `short_description` | Name | string |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Name of the plan. |
| `skills` | Skills | glide_list | `cmn_skill` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Skills the people should have. List of sys_ids. |
| `start_date` | Start date | glide_date |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | First day of the plan. |
| `state` | State | integer (choice) |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Status as a number. 1 to 3 are Planning, Requested and Allocated. 4 is Rejected, 7 Completed, 8 Canceled, 11 Confirmed. |
| `state_change_from_raw` | State change from allocation workbench | boolean |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Technical flag: the state was changed in the allocation workbench. |
| `task` | Task | reference | `task` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Project, demand or other ticket the people are needed for. Empty for operational work (inferred). |
| `top_task` | Top task | reference | `planned_task` | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Project at the top of the task tree. Use it to total a whole project. |
| `user_resource` | User | reference | `sys_user` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Person requested, when resource_type is user. |

## Inherited columns available on `resource_plan`

These come from parent classes (or are platform system fields) and can be queried directly on `resource_plan`.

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

### Choice values for `resource_plan.distribution`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `weekly` | Weekly |
| `monthly` | Monthly |
| `plan_duration` | Plan duration |

### Choice values for `resource_plan.distribution_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `even` | Even |
| `front_load` | Front load |

### Choice values for `resource_plan.extension`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `requested` | Requested |
| `completed` | Allocated |

### Choice values for `resource_plan.migration`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `in_progress` | In progress |
| `completed` | Completed |
| `failed` | Migration failed |

### Choice values for `resource_plan.operational_work_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `ktlo` | KTLO |
| `admin` | Admin |
| `meeting` | Meeting |
| `training` | Training |
| `ooo` | Out of office |
| `external_labor` | External labor |
| `time_off` | Time off |
| `appointment` | Appointment |
| `call` | Phone call |

### Choice values for `resource_plan.plan_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `task` | Task |
| `operational_work` | Operational work |

### Choice values for `resource_plan.resource_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `group` | Group |
| `user` | User |
| `role` | Role |
| `attribute` | Attribute |

### Choice values for `resource_plan.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `10` | Cancel in progress |
| `11` | Confirmed |
| `12` | Confirmation in progress |
| `13` | Completion in progress |
| `9` | Allocation in progress |
| `1` | Planning |
| `2` | Requested |
| `3` | Allocated |
| `4` | Rejected |
| `5` | Change |
| `6` | Work In progress |
| `7` | Completed |
| `8` | Canceled |

## Outgoing references from `resource_plan` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `allocated_members_list` | `sys_user` | comma-separated sys_ids; split then join |
| `group_resource` | `sys_user_group` | `group_resource.name` |
| `members_list` | `sys_user` | comma-separated sys_ids; split then join |
| `partition` | `sn_spm_ewd_partition` | `partition.?` |
| `planned_schedule` | `cmn_schedule` | `planned_schedule.name` |
| `portfolio` | `pm_portfolio` | `portfolio.name` |
| `program` | `pm_program` | `program.?` |
| `rate_model` | `rate_model` | `rate_model.?` |
| `role` | `resource_role` | `role.?` |
| `skills` | `cmn_skill` | comma-separated sys_ids; split then join |
| `task` | `task` | `task.number` |
| `top_task` | `planned_task` | `top_task.number` |
| `user_resource` | `sys_user` | `user_resource.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `resource_plan` or its parents)

| From table | Column | Points at |
|---|---|---|
| `time_card` | `resource_plan` | `resource_plan` |

## Related tables and join paths

- `sys_user_group` — via resource_plan.group_resource -> sys_user_group. Group asked
- `sys_user` — via resource_plan.user_resource -> sys_user. Person asked
- `task` — via resource_plan.task -> task. Work the people are for
- `time_card` — via time_card.resource_plan -> resource_plan. Time booked
- `pm_portfolio` — via resource_plan.portfolio -> pm_portfolio. Portfolio

## Notes for models

- On the checked instance the table has no parent table, but it has its own number, short_description, state, dates and task. No basic column is clearly missing, so the gap seen on pm_project and dmn_demand does not show here. The same app delivers all four tables on that instance, so still compare the columns with sys_db_object and sys_dictionary on your own instance.
- Planned hours are requests, confirmed or allocated hours are promises, actual hours come from time cards. Never add the three.
- For workload use states 3 Allocated and 11 Confirmed. Leave out 4 Rejected and 8 Canceled.
- resource_type decides which column names the resource: group_resource, user_resource or role.
- Hours per person and period are in resource_allocation (not curated), not here.
- The docs say new customers will lose resource plans in later releases and recommend resource assignments instead, so this table may stay empty.
- The checked instance has no rows.
- Instance check: plugin: Not on a base instance; created by the SPM Enterprise-Wide Deployment plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-business-management/resource-management/rsrc-plan-form.html
- https://www.servicenow.com/docs/r/it-business-management/resource-management/rsrc-plan-form-tabs.html
- https://www.servicenow.com/docs/r/it-business-management/resource-management/rsrc-form.html
- https://www.servicenow.com/docs/r/it-business-management/resource-management/request-extension-allocated-resource-plan.html
