---
table: pm_project
label: "Pm Project"
extends: null
ancestors: []
group: portfolio
display_field: null
release: brazil
kind: table
availability: plugin (SPM Enterprise-Wide Deployment)
sources:
  - https://www.servicenow.com/docs/r/it-business-management/project-management/create-a-project-form.html
  - https://www.servicenow.com/docs/r/it-business-management/project-management/project-and-project-task-states.html
  - https://www.servicenow.com/docs/r/it-business-management/components-installed-with-ewd.html
---

# Pm Project [`pm_project`]

> **Plugin table:** created by the **[SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md)** plugin; not on a base instance.

**TL;DR:** A project with its portfolio, business case, money and scores.

- Table name: `pm_project`  |  Label: Pm Project  |  Release: Brazil
- Class chain: `pm_project`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_audit_advanced_engagement_project`

## Columns defined on `pm_project`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `apm_idea_action` | Action | reference | `apm_idea_action` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Enterprise Architecture action linked to the project (inferred from the reference). |
| `approved_end_date` | Approved end date | glide_date_time |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Approved end. Task planning does not move it. Copied from the demand if there was one. |
| `approved_start_date` | Approved start date | glide_date_time |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Approved start. Task planning does not move it. Copied from the demand if there was one. |
| `assumptions` | Assumptions | html |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Assumptions behind the plan and estimates. |
| `attr_based_planning` | Attribute based planning | boolean |  | instance, plugin: [SPM Planning Attributes Core](../plugins/project-and-financial-management.md) | True if resources are planned by attributes instead of named people (inferred). |
| `auto_save` | Auto save | boolean |  | instance, plugin: [Project Workspace](../plugins/project-and-financial-management.md) | True if changes in the workspace are saved without a click. |
| `barriers` | Barriers | html |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | What could stop the project. |
| `business_applications` | Impacted Business Applications | glide_list | `cmdb_ci_business_app` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Business applications the project changes or adds. List of sys_ids, so one project can match several. |
| `business_capabilities` | Business Capabilities | glide_list | `cmdb_ci_business_capability` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Business capabilities the project changes or adds. List of sys_ids. |
| `business_case` | Business case | html |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Reasons for doing the project. |
| `business_unit` | Business Unit | reference | `business_unit` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Business unit the project belongs to. |
| `capex_estimate_to_completion` | Capital estimate to completion | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Capital money still to be spent until the project ends. |
| `capex_forecast_cost` | Capital estimate at completion | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Expected total capital cost when the project ends. |
| `demand` | Demand | reference | `dmn_demand` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Demand the project was created from. Empty if it was created directly. |
| `department` | Department | reference | `cmn_department` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Department the project belongs to. |
| `discount_rate` | Discount Rate % | decimal |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Interest rate in percent used for the net present value. |
| `enablers` | Enablers | html |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | What helps the project succeed. |
| `estimate_to_completion` | Estimate to completion | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Planned cost of the remaining fiscal periods. |
| `execution_type` | Execution type | string (choice) |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Method used to run the project: waterfall, agile or hybrid. |
| `expense_type` | Expense type | string (choice) |  | instance, plugin: [SPM Planning Attributes Core](../plugins/project-and-financial-management.md) | Main kind of expense, capital or operating. |
| `forecast_cost` | Estimate at completion | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Expected total cost at the end: actual cost so far plus planned cost still to come. |
| `goal` | Goal | reference | `goal` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Single goal, in another table than primary_goal. See also goals. |
| `goals` | Goals | glide_list | `goal` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Goals the project supports. List of sys_ids. |
| `group_resource_assignee` | Group resource assignee | glide_list | `sys_user_group` | instance, plugin: [SPM Planning Attributes Core](../plugins/project-and-financial-management.md) | Groups assigned to the project as resources. List of sys_ids. |
| `impacted_business_units` | Impacted Business Units | glide_list | `business_unit` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Business units that feel the effect of the project. List of sys_ids. |
| `in_scope` | In scope | html |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | What the project covers. |
| `investment_class` | Investment Class | string (choice) |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Whether the money keeps the business running or changes it. |
| `investment_type` | Investment Type | string (choice) |  | instance, plugin: [SPM Planning Attributes Core](../plugins/project-and-financial-management.md) | Main purpose of the investment, such as cost reduction. |
| `irr_value` | Internal rate of return % | decimal |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Interest rate in percent at which the net present value is zero. |
| `marked_for_delete` | Marked for delete | boolean |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | True if the project is marked to be deleted. Exclude these rows. |
| `npv_value` | Net present value | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Value today of the expected future cash flows. |
| `opex_estimate_to_completion` | Operating estimate to completion | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Operating money still to be spent until the project ends. |
| `opex_forecast_cost` | Operating estimate at completion | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Expected total operating cost when the project ends. |
| `out_of_scope` | Out of scope | html |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | What the project does not cover. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | instance, plugin: [SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md) | Data partition that decides who may see the row. Set by the system. |
| `phase` | Phase | string (choice) |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Lifecycle phase of the project. Not the same as its state. |
| `primary_goal` | Primary goal | reference | `sn_gf_goal` | instance, plugin: [Goal Framework](../plugins/project-and-financial-management.md) | Most important goal, in the table sn_gf_goal. |
| `primary_portfolio` | Portfolio | reference | `pm_portfolio` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Main portfolio. Use it to group projects without counting any twice. |
| `primary_program` | Program | reference | `pm_program` | instance, plugin: [Program Management](../plugins/project-and-financial-management.md) | Main program the project belongs to. |
| `proj_dynamic_category` | Project dynamic category | reference | `dynamic_category` | instance, plugin: [Project Workspace](../plugins/project-and-financial-management.md) | Category that decides which extra attributes the project has (inferred). |
| `proj_type` | Project type | reference | `project_type` | instance, plugin: [Project Workspace](../plugins/project-and-financial-management.md) | Project type record. Not the same as project_type. |
| `proj_type_fields` | Project type fields | dynamic_attribute_store |  | instance, plugin: [Project Workspace](../plugins/project-and-financial-management.md) | Technical store for the extra attributes of the project type. |
| `project_manager` | Project manager | reference | `sys_user` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Person who leads the project. |
| `project_schedule_date_format` | Project schedule date format | string (choice) |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Whether planning shows dates with a time. |
| `project_type` | Project type | string (choice) |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Whether it is a regular project or a workbench project. |
| `rate_model` | Rate Model | reference | `rate_model` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Rates used to turn hours into cost. |
| `resource_assignee` | Resource assignee | glide_list | `sys_user` | instance, plugin: [SPM Planning Attributes Core](../plugins/project-and-financial-management.md) | People assigned to the project. List of sys_ids. |
| `resources_from_resource_plan` | Derive assignee list from resource plan | boolean |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | True if only people from the resource plans can be assigned. |
| `risk` | Risk | string (choice) |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Risk level of the project. |
| `risk_cost` | Risk cost | currency |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Money value of all risks of the project together. |
| `risk_of_not_performing` | Risk of not performing | html |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | What could go wrong if the project is not done. |
| `risk_of_performing` | Risk of performing | html |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | What could go wrong if the project is done. |
| `roi` | Planned ROI % | decimal |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Planned return as a percentage of the estimated cost. |
| `schedule` | Schedule | reference | `cmn_schedule` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Working calendar used to calculate dates and durations. |
| `score` | Score | decimal |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Total project score, combined from the risk, value and size scores. |
| `score_risk` | Risk Score | decimal |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Part of the score that comes from the project risk. |
| `score_size` | Size Score | decimal |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Part of the score that comes from the planned cost. |
| `score_value` | Value Score | decimal |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Part of the score that comes from the return percentage. |
| `show_on_program_status_report` | Show on Program Status Report | boolean |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | True if the project appears in the status report of its program. |
| `status_report` | Status Report | reference | `project_status` | instance, plugin: [Project Workspace](../plugins/project-and-financial-management.md) | Latest published status report. |
| `status_updated_by` | Status updated by | reference | `sys_user` | instance, plugin: [Project Workspace](../plugins/project-and-financial-management.md) | Person who last changed the status color. |
| `status_updated_on` | Status updated on | glide_date_time |  | instance, plugin: [Project Workspace](../plugins/project-and-financial-management.md) | Time the status color was last changed. Use it to find projects without recent reporting. |
| `strategic_objectives` | Strategies | glide_list | `strategic_objective` | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Strategies the project supports. List of sys_ids. |
| `time_card_preference` | Allow time card reporting on | string (choice) |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Level at which time can be booked: project, tasks, both or none. |
| `time_component_from_planned` | Derive time component from planned dates | boolean |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | True if actual dates take their time of day from the planned dates. |
| `title` | Title | string |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Title of the project. |
| `update_actual_effort_from_time_card` | Update actual effort from time card | string (choice) |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Yes if approved time cards fill the actual effort. If no, booked time and effort can differ. |
| `update_score_on_value_change` | Recalculate score on project change | string (choice) |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Yes if the score follows changes of cost, return or risk. |
| `value` | Planned return | currency |  | instance, plugin: [Project Management](../plugins/project-and-financial-management.md) | Planned return in money: planned benefit minus planned cost. Not the benefit itself. |

## Inherited columns available on `pm_project`

These come from parent classes (or are platform system fields) and can be queried directly on `pm_project`.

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

### Choice values for `pm_project.execution_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `waterfall` | Waterfall |
| `agile` | Agile |
| `hybrid` | Hybrid |

### Choice values for `pm_project.expense_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `capex` | Capex |
| `opex` | Opex |

### Choice values for `pm_project.investment_class`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `run` | Run |
| `change` | Change |

### Choice values for `pm_project.investment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `cost_reduction` | Cost Reduction |
| `end_user_experience` | End User Experience |
| `legal_and_regulatory` | Legal and Regulatory |
| `revenue_generating` | Revenue Generating |
| `service_sustaining` | Service Sustaining |
| `strategic_enabler` | Strategic Enabler |
| `artificial_intelligence` | Artificial Intelligence |

### Choice values for `pm_project.phase`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `initiating` | Initiating |
| `planning` | Planning |
| `executing` | Executing |
| `delivering` | Delivering |
| `closing` | Closing |

### Choice values for `pm_project.project_schedule_date_format`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `date_time` | Date and Time |
| `date` | Date |

### Choice values for `pm_project.project_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `regular` | Regular |
| `workbench` | Workbench |

### Choice values for `pm_project.risk`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `critical` | Critical |
| `high` | High |
| `moderate` | Moderate |
| `low` | Low |
| `planning` | Planning |

### Choice values for `pm_project.time_card_preference`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `project` | Project only |
| `project_task` | Project tasks only |
| `project_project_task` | Project and project tasks |
| `no_time_card` | No time reporting |

### Choice values for `pm_project.update_actual_effort_from_time_card`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `pm_project.update_score_on_value_change`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

## Outgoing references from `pm_project` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `apm_idea_action` | `apm_idea_action` | `apm_idea_action.?` |
| `business_applications` | `cmdb_ci_business_app` | comma-separated sys_ids; split then join |
| `business_capabilities` | `cmdb_ci_business_capability` | comma-separated sys_ids; split then join |
| `business_unit` | `business_unit` | `business_unit.name` |
| `demand` | `dmn_demand` | `demand.?` |
| `department` | `cmn_department` | `department.name` |
| `goal` | `goal` | `goal.?` |
| `goals` | `goal` | comma-separated sys_ids; split then join |
| `group_resource_assignee` | `sys_user_group` | comma-separated sys_ids; split then join |
| `impacted_business_units` | `business_unit` | comma-separated sys_ids; split then join |
| `partition` | `sn_spm_ewd_partition` | `partition.?` |
| `primary_goal` | `sn_gf_goal` | `primary_goal.?` |
| `primary_portfolio` | `pm_portfolio` | `primary_portfolio.name` |
| `primary_program` | `pm_program` | `primary_program.?` |
| `proj_dynamic_category` | `dynamic_category` | `proj_dynamic_category.?` |
| `proj_type` | `project_type` | `proj_type.?` |
| `project_manager` | `sys_user` | `project_manager.name` |
| `rate_model` | `rate_model` | `rate_model.?` |
| `resource_assignee` | `sys_user` | comma-separated sys_ids; split then join |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `status_report` | `project_status` | `status_report.?` |
| `status_updated_by` | `sys_user` | `status_updated_by.name` |
| `strategic_objectives` | `strategic_objective` | comma-separated sys_ids; split then join |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pm_project` or its parents)

| From table | Column | Points at |
|---|---|---|
| `dmn_demand` | `project` | `pm_project` |

## Related tables and join paths

- `dmn_demand` — via pm_project.demand -> dmn_demand. Demand it came from
- `pm_portfolio` — via pm_project.primary_portfolio -> pm_portfolio. Portfolio
- `sys_user` — via pm_project.project_manager -> sys_user. Project manager
- `cmdb_ci_business_app` — via pm_project.business_applications -> cmdb_ci_business_app. Applications it changes (list)
- `resource_plan` — via resource_plan.top_task -> planned_task. People planned, if projects extend planned_task

## Notes for models

- Incomplete on the checked instance: the table has no parent table and lacks basic columns such as number, short_description and state. The instance seems to hold only part of the structure. Normally a project extends planned_task, and through it task. The project states page in the docs also names planned_task as the parent; that this holds for your instance is inferred. Check sys_db_object (super_class) and sys_dictionary on your own instance before you write a query.
- If your instance has the normal structure, planned and actual dates, percent complete, planned cost and status color come from planned_task, and number, state and assignment from task.
- Project states in the docs: -5 Pending, 1 Open, 2 Work in Progress, 3 Closed Complete, 4 Closed Incomplete, 7 Closed Skipped. This export has no state column for the table.
- phase, state and status color are three different things.
- business_applications, goals and similar columns are lists of sys_ids. Split them before joining.
- If data partitions are set up, rows can be hidden, even from administrators. Compare counts with the portfolio office.
- The checked instance has no rows.
- Instance check: plugin: Not on a base instance; created by the SPM Enterprise-Wide Deployment plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-business-management/project-management/create-a-project-form.html
- https://www.servicenow.com/docs/r/it-business-management/project-management/project-and-project-task-states.html
- https://www.servicenow.com/docs/r/it-business-management/components-installed-with-ewd.html
