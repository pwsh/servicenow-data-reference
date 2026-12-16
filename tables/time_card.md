---
table: time_card
label: "Time Card"
extends: null
ancestors: []
group: portfolio
display_field: week_starts_on
release: brazil
kind: table
availability: plugin (SPM Enterprise-Wide Deployment)
sources:
  - https://www.servicenow.com/docs/r/it-business-management/time-card-management/c_TimeCards.html
  - https://www.servicenow.com/docs/r/it-business-management/time-card-management/c_ManageCosts.html
---

# Time Card [`time_card`]

> **Plugin table:** created by the **[SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md)** plugin; not on a base instance.

**TL;DR:** Hours one person booked on one task or category in one week. Use it for effort per person, team, ticket or project.

- Table name: `time_card`  |  Label: Time Card  |  Release: Brazil
- Class chain: `time_card`
- Display field: `week_starts_on` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `time_card`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `approved_by` | Approved by | glide_list | `sys_user` | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | People who approved the card. List of sys_ids. |
| `approved_on` | Approved On | glide_date_time |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Time the card was approved. |
| `approver_list` | Approver list | glide_list | `sys_user` | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | People who may approve the card. List of sys_ids. |
| `category` | Category | string (choice) |  | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Kind of time, such as task work, meeting or time off. Filter out absence for workload reports. |
| `comments` | Comments | string |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Free text about the time booked. |
| `friday` | Friday | decimal |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Hours booked for Friday. |
| `labor_task` | Task | string |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Text about the work done. The link to the ticket is in task. |
| `monday` | Monday | decimal |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Hours booked for Monday. |
| `notes` | Notes | journal |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Journal notes on the card. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | instance, plugin: [SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md) | Data partition that decides who may see the row. Set by the system. |
| `project_time_category` | Project time category | reference | `project_time_category` | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Finer category for project time. |
| `rate_type` | Rate type | reference | `rate_type` | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Kind of rate used to cost the hours. |
| `remaining_effort` | Remaining effort | glide_duration |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Work still left on the task. |
| `resource_assignment` | Resource assignment | reference | `sn_plng_att_core_resource_assignment` | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Resource assignment whose actual hours this card feeds. Used by the newer planning. |
| `resource_plan` | Resource plan | reference | `resource_plan` | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Resource plan whose actual hours this card feeds. |
| `saturday` | Saturday | decimal |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Hours booked for Saturday. |
| `state` | State | string (choice) |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Approval status. Processed means approved and already turned into an expense line. |
| `sunday` | Sunday | decimal |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Hours booked for Sunday. |
| `task` | Task | reference | `task` | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Ticket or project task the time was spent on. Empty for time such as meetings (inferred). |
| `thursday` | Thursday | decimal |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Hours booked for Thursday. |
| `time_sheet` | Time sheet | reference | `time_sheet` | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Time sheet that holds the card. |
| `top_task` | Top task | reference | `planned_task` | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Project at the top of the task tree. |
| `total` | Total | decimal |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Hours of the week, the sum of the seven day columns. |
| `tuesday` | Tuesday | decimal |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Hours booked for Tuesday. |
| `user` | User | reference | `sys_user` | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Person whose time it is. Join here for department and cost center. |
| `wednesday` | Wednesday | decimal |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Hours booked for Wednesday. |
| `week_starts_on` | Week starts on | glide_date |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | First day of the week the card is for. |

## Inherited columns available on `time_card`

These come from parent classes (or are platform system fields) and can be queried directly on `time_card`.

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

### Choice values for `time_card.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `project_work` | Project/Project Task |
| `task_work` | Task work |
| `admin` | Admin |
| `meeting` | Meeting |
| `ktlo` | KTLO |
| `ooo` | Out of office |
| `training` | Training |
| `external_labor` | External labor |
| `time_off` | Time off |
| `appointment` | Appointment |
| `call` | Phone call |

### Choice values for `time_card.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Pending` | Pending |
| `Submitted` | Submitted |
| `Approved` | Approved |
| `Rejected` | Rejected |
| `Processed` | Processed |
| `Recalled` | Recalled |

## Outgoing references from `time_card` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `approved_by` | `sys_user` | comma-separated sys_ids; split then join |
| `approver_list` | `sys_user` | comma-separated sys_ids; split then join |
| `partition` | `sn_spm_ewd_partition` | `partition.?` |
| `project_time_category` | `project_time_category` | `project_time_category.?` |
| `rate_type` | `rate_type` | `rate_type.?` |
| `resource_assignment` | `sn_plng_att_core_resource_assignment` | `resource_assignment.?` |
| `resource_plan` | `resource_plan` | `resource_plan.number` |
| `task` | `task` | `task.number` |
| `time_sheet` | `time_sheet` | `time_sheet.?` |
| `top_task` | `planned_task` | `top_task.number` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `time_card` or its parents)

| From table | Column | Points at |
|---|---|---|
| `fm_expense_line` | `time_card` | `time_card` |

## Related tables and join paths

- `sys_user` — via time_card.user -> sys_user. Person
- `task` — via time_card.task -> task. Ticket or project task
- `resource_plan` — via time_card.resource_plan -> resource_plan. Plan it counts against
- `time_sheet` — via time_card.time_sheet -> time_sheet. Sheet that holds the card

## Notes for models

- On the checked instance the table has no parent table, but it has its own user, task, state, week and hours. It has no number column, and nothing read shows that it should have one. No basic column is clearly missing, so the gap seen on pm_project and dmn_demand does not show here. The same app delivers all four tables on that instance, so still compare the columns with sys_db_object and sys_dictionary on your own instance.
- One row covers a week. For a month or a day use time_card_daily, which the docs say is filled when a card is approved, or split the seven day columns.
- Count states Approved and Processed for booked effort. A recalled card is being corrected.
- total is already the sum of the days. Do not add it to them.
- Join user to sys_user for department and cost center. The person may have moved since then.
- Cost is not stored here. Approved project time creates expense lines when cost management is on.
- The checked instance has no rows.
- Instance check: plugin: Not on a base instance; created by the SPM Enterprise-Wide Deployment plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-business-management/time-card-management/c_TimeCards.html
- https://www.servicenow.com/docs/r/it-business-management/time-card-management/c_ManageCosts.html
