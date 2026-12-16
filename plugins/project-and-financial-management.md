---
plugin: project-and-financial-management
title: "Project, Portfolio and Financial Management"
plugin_id: "com.snc.financial_planning_pmo"
kind: plugin
labels: ["PPM Standard", "Project Management", "Project Portfolio Suite", "Program Management", "Resource Management", "Resource Management Workspace", "Time Card Management", "Cost Management", "Demand Management", "Innovation Management", "Financial Planning Core", "Financials Core", "Core Plugin For ITFM and Financial Planning", "SPM Enterprise-Wide Deployment", "SPM Planning Attributes Core", "Project Workbench", "Project Workspace", "Rate Model", "Expense Line", "Fiscal Calendar", "Timeline Visualization", "Goal Framework", "Demand Core", "Portfolio Management"]
export: instance-modules
release: brazil
doc_type: plugin
---

# Project, Portfolio and Financial Management

Manages demands, projects, programs and portfolios with their resources, time cards, budgets and costs. Listed here by table only; the reference has no full pages for it.

## What it adds

- Projects and project tasks as children of planned_task.
- Demands, ideas, resource plans, time cards.
- Budgets, cost plans, expense allocation and expense lines, some of them tied to cost centers.

## Install and dependencies

- Name: Project, Portfolio and Financial Management (`com.snc.financial_planning_pmo`)
- Kind: plugin
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): PPM Standard, Project Management, Project Portfolio Suite, Program Management, Resource Management, Resource Management Workspace, Time Card Management, Cost Management, Demand Management, Innovation Management, Financial Planning Core, Financials Core, Core Plugin For ITFM and Financial Planning, SPM Enterprise-Wide Deployment, SPM Planning Attributes Core, Project Workbench, Project Workspace, Rate Model, Expense Line, Fiscal Calendar, Timeline Visualization, Goal Framework, Demand Core, Portfolio Management
- Requires:
  - Planned Task v2 (com.snc.planned_task_v2)

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- Very little demo data: for example one program.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`dmn_demand`](../tables/dmn_demand.md) | Dmn Demand |  | yes | A request for new work that is assessed and ranked before it becomes a project, change or other work item. |
| [`fiscal_period`](../tables/fiscal_period.md) | Fiscal Period | [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | yes | One period of the financial year: a year, quarter, month or week. |
| [`fm_expense_line`](../tables/fm_expense_line.md) | Expense Line |  | yes | One booked cost, linked to a source record. |
| `im_idea_core` | Idea | [`task`](../tables/task.md) | no |  |
| `itfm_budget_task` | Budget Task | [`task`](../tables/task.md) | no |  |
| [`pm_portfolio`](../tables/pm_portfolio.md) | Portfolio |  | yes | A group of projects, programs and demands managed together. |
| [`pm_project`](../tables/pm_project.md) | Pm Project |  | yes | A project with its portfolio, business case, money and scores. |
| [`resource_plan`](../tables/resource_plan.md) | Resource Plan |  | yes | A request for people to work on a project, demand or daily operations, with planned, confirmed and actual hours and cost. |
| [`time_card`](../tables/time_card.md) | Time Card |  | yes | Hours a person worked on a task in a week. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [project-and-financial-management-catalog.md](project-and-financial-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Core Plugin For ITFM and Financial Planning | 1 | 33 |  |
| Cost Management | 29 | 166 |  |
| Demand Management | 4 | 52 |  |
| Expense Line | 1 | 41 | [`fm_expense_line`](../tables/fm_expense_line.md) |
| Financial Planning Core | 26 | 365 |  |
| Financials Core | 18 | 286 |  |
| Fiscal Calendar | 2 | 6 | [`fiscal_period`](../tables/fiscal_period.md) |
| Goal Framework | 2 | 62 |  |
| Innovation Management | 4 | 44 |  |
| PPM Standard | 16 | 150 |  |
| Project Management | 12 | 222 | [`pm_portfolio`](../tables/pm_portfolio.md) |
| Project Portfolio Suite | 3 | 28 |  |
| Project Workbench | 2 | 15 |  |
| Project Workspace | 1 | 24 |  |
| Rate Model | 7 | 73 |  |
| Resource Management | 10 | 175 |  |
| Resource Management Workspace | 1 | 15 |  |
| SPM Enterprise-Wide Deployment | 44 | 1014 | [`dmn_demand`](../tables/dmn_demand.md), [`pm_project`](../tables/pm_project.md), [`resource_plan`](../tables/resource_plan.md), [`time_card`](../tables/time_card.md) |
| SPM Planning Attributes Core | 8 | 126 |  |
| Time Card Management | 2 | 43 |  |
| Timeline Visualization | 2 | 34 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `partition` | Partition | reference | `sn_spm_ewd_partition` | Technical partition for access separation. |
| [`planned_task`](../tables/planned_task.md) | `actual_benefits` | Actual benefit | currency |  | Benefit actually achieved, in currency. |
| [`planned_task`](../tables/planned_task.md) | `benefits` | Planned benefit | currency |  | Benefit expected from the task, in currency. |
| [`planned_task`](../tables/planned_task.md) | `cost` | Total planned cost | currency |  | Total planned cost; rolled up from child tasks when roll-up is on. |
| [`planned_task`](../tables/planned_task.md) | `phase_type` | Phase type | string |  | Delivery method of the phase. |
| [`planned_task`](../tables/planned_task.md) | `resource_allocated_cost` | Resource allocated cost | currency |  | Cost of the resources already allocated. |
| [`planned_task`](../tables/planned_task.md) | `resource_planned_cost` | Resource planned cost | currency |  | Cost of the planned resources. |
| [`planned_task`](../tables/planned_task.md) | `time_card_at_top_task` | Generate time cards for top task only | boolean |  | If true, time cards are created only for the top task. |
| [`planned_task`](../tables/planned_task.md) | `top_portfolio` | Top portfolio | reference | [`pm_portfolio`](../tables/pm_portfolio.md) | Portfolio at the top of the plan. |
| [`planned_task`](../tables/planned_task.md) | `top_program` | Top program | reference | `pm_program` | Program at the top of the plan. |
| [`planned_task`](../tables/planned_task.md) | `top_task` | Top task | reference | [`planned_task`](../tables/planned_task.md) | Highest parent task of the plan, often the project. |
| [`planned_task`](../tables/planned_task.md) | `work_cost` | Actual cost | currency |  | Actual cost; rolled up from child tasks when roll-up is on. |
| [`sys_user`](../tables/sys_user.md) | `average_daily_fte` | Average Daily FTE Hours/Hours Per Person Day | decimal |  | Working hours per day, used to convert full-time equivalents to hours in resource planning. |
| [`sys_user`](../tables/sys_user.md) | `time_sheet_policy` | Time sheet policy | reference | `time_sheet_policy` | Time sheet policy of the user; the default applies when empty. |
| [`sys_user_group`](../tables/sys_user_group.md) | `average_daily_fte` | Average Daily FTE Hours/Hours Per Person Day | decimal |  | Working hours per day, used to convert full-time equivalents to hours in resource planning. |
| [`sys_user_group`](../tables/sys_user_group.md) | `hourly_rate` | Hourly rate | currency |  | Default hourly rate for calculating the cost of the group's tasks. |

## Choices added

### `im_idea_core.state`

| Value | Label |
|---|---|
| `-1` | Under Review |
| `-2` | Need more information |
| `-5` | Draft (inactive) |
| `1` | Submitted |
| `2` | In Backlog |
| `3` | Completed |
| `4` | Planned |
| `5` | In Development |
| `7` | Unlikely to implement |
| `8` | Duplicate |
| `9` | Already exists |

### `itfm_budget_task.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `2` | Published |
| `3` | Awaiting Input |
| `4` | Pending Approval |
| `5` | Approved |

### `itfm_budget_task.type`

| Value | Label |
|---|---|
| `budget` | Budget |
| `forecast` | Forecast |

### `planned_task.phase_type`

| Value | Label |
|---|---|
| `agile` | Agile |
| `test` | Test |
| `waterfall` | Waterfall |

## Columns of the new tables

### [`dmn_demand`](../tables/dmn_demand.md) Dmn Demand

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `apm_idea_action` | Action | reference | `apm_idea_action` | Enterprise Architecture action linked to the demand (inferred from the reference). |
| `approved_end_date` | Approved end date | glide_date |  | Approved end, agreed after the demand was ranked. Copied to the project. |
| `approved_start_date` | Approved start date | glide_date |  | Approved start, agreed after the demand was ranked. Copied to the project. |
| `assessment_required` | Assessment Required | boolean |  | True if stakeholders must assess the demand. |
| `assumptions` | Assumptions | html |  | Assumptions behind the scope and estimates. |
| `barriers` | Barriers | html |  | What could stop the demand. |
| `business_applications` | Impacted Business Applications | glide_list | [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | Business applications the demand affects. List of sys_ids. |
| `business_capabilities` | Business Capabilities | glide_list | [`cmdb_ci_business_capability`](../tables/cmdb_ci_business_capability.md) | Business capabilities the demand supports. List of sys_ids. |
| `business_case` | Business case | html |  | Reasons for the demand. |
| `business_unit` | Business Unit | reference | [`business_unit`](../tables/business_unit.md) | Business unit of the person who submitted the demand. |
| `calculation_type` | Project calculation | string |  | Whether task dates of the later project are calculated automatically or by hand. |
| `capital_budget` | Capital budget | currency |  | Approved capital budget, summed over all fiscal years. |
| `capital_outlay` | Capital expense | currency |  | Planned capital expense. Compare with capital_budget. |
| `category` | Category | string |  | Strategic demands become projects or stories. Operational ones become changes or defects. |
| `change` | Change | reference | [`change_request`](../tables/change_request.md) | Change request created from the demand. |
| `close_demand` | Close Demand | string |  | When the demand closes by itself: on creation or on closure of the project. |
| `collaborators` | Collaborators | glide_list | [`sys_user`](../tables/sys_user.md) | People who may also edit the demand. List of sys_ids. |
| `demand` | Demand | composite_field |  | Technical combined display field. Not a link to another demand. |
| `demand_actual_cost` | Demand Actual Cost | currency |  | Cost so far, calculated from approved time cards. |
| `demand_actual_effort` | Demand Actual Effort | glide_duration |  | Time spent so far, taken from approved time cards. |
| `demand_manager` | Demand manager | reference | [`sys_user`](../tables/sys_user.md) | Person who manages the demand. |
| `department` | Department | reference | [`cmn_department`](../tables/cmn_department.md) | Department of the demand, by default that of the submitter. |
| `discount_rate` | Discount Rate % | decimal |  | Interest rate in percent used for the net present value. |
| `enablers` | Enablers | html |  | What helps the demand succeed. |
| `expected_risk` | Risk Level | string |  | Expected risk level, chosen from a list. See score_risk for the scored value. |
| `expected_roi` | ROI % | decimal |  | Expected return in percent, based on total cost and financial return. |
| `expense_type` | Expense type | string |  | Main kind of expense, capital or operating. |
| `financial_benefit` | Financial benefit | currency |  | Expected gain in money before cost is deducted. |
| `financial_return` | Financial return | currency |  | Expected gain after cost, worked out from benefit and total cost. |
| `goal` | Goal | reference | `goal` | Single goal, in another table than primary_goal. See also goals. |
| `goals` | Goals | glide_list | `goal` | Goals the demand supports. List of sys_ids. |
| `idea` | Idea | reference | `idea` | Idea the demand was created from. |
| `impacted_business_units` | Impacted Business Units | glide_list | [`business_unit`](../tables/business_unit.md) | Business units that feel the effect of the demand. List of sys_ids. |
| `in_scope` | In scope | html |  | What the demand covers. |
| `investment_class` | Investment Class | string |  | Whether the money keeps the business running or changes it. |
| `investment_type` | Investment Type | string |  | Main purpose of the investment. |
| `irr_value` | Internal rate of return % | decimal |  | Interest rate in percent at which the net present value is zero. |
| `labor_costs` | Labor costs | currency |  | Expected cost of labor. |
| `model_id` | Model ID | reference | [`cmdb_model`](../tables/cmdb_model.md) | Product model the demand is about. |
| `npv_value` | Net present value | currency |  | Value today of the expected future cash flows. |
| `operational_budget` | Operating budget | currency |  | Approved operating budget, summed over all fiscal years. |
| `operational_outlay` | Operating expense | currency |  | Planned operating expense. Compare with operational_budget. |
| `other_costs` | Other costs | currency |  | Expected cost apart from labor. |
| `out_of_scope` | Out of scope | html |  | What the demand does not cover. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | Data partition that decides who may see the row. Set by the system. |
| `portfolio` | Portfolio | reference | [`pm_portfolio`](../tables/pm_portfolio.md) | Portfolio the demand belongs to. |
| `primary_goal` | Primary goal | reference | `sn_gf_goal` | Most important goal, in the table sn_gf_goal. |
| `primary_program` | Program | reference | `pm_program` | Program the demand belongs to. |
| `project` | Project | reference | [`pm_project`](../tables/pm_project.md) | Project created from the demand. Empty if none exists yet. |
| `project_manager` | Project Manager | reference | [`sys_user`](../tables/sys_user.md) | Manager of the project that comes from the demand. |
| `rate_model` | Rate Model | reference | `rate_model` | Rates used to turn hours into cost. |
| `related_records` | Related Records | glide_list | [`task`](../tables/task.md) | Other tickets linked to the demand, such as changes, problems or projects. List of sys_ids. |
| `requested_by` | Planned end date | glide_date |  | Planned end date. Despite the name it holds a date, not a person. |
| `resource_allocated_cost` | Resource allocated cost | currency |  | Cost of the people confirmed for the demand. |
| `resource_planned_cost` | Resource planned cost | currency |  | Cost of the people planned for the demand. |
| `risk_of_not_performing` | Risk of not performing | html |  | What could go wrong if the demand is refused. |
| `risk_of_performing` | Risk of performing | html |  | What could go wrong if the demand is done. |
| `score` | Score | decimal |  | Total demand score. High risk or size lowers it. |
| `score_cost` | Cost | decimal |  | Part of the score for cost. |
| `score_risk` | Risk | decimal |  | Part of the score for risk, from the assessment. |
| `score_size` | Size | decimal |  | Part of the score for size, from the assessment. |
| `score_strategic_allignment` | Strategic Alignment | decimal |  | Part of the score for strategic fit. The column name is misspelled in the system. |
| `score_value` | Value | decimal |  | Part of the score for business value. |
| `size` | T-Shirt size | string |  | Rough size of the demand, from small to extra extra large. |
| `software_model` | Software Model | reference | [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Software model the demand is about. |
| `stage` | Stage | decoration |  | Technical display field for the stage. |
| `start_date` | Planned start date | glide_date |  | Planned start date. The planned end is in requested_by. |
| `strategic_objectives` | Strategies | glide_list | `strategic_objective` | Strategies the demand supports. List of sys_ids. |
| `submitted_date` | Submitted on | glide_date |  | Day the demand was submitted. |
| `submitter` | Submitted by | reference | [`sys_user`](../tables/sys_user.md) | Person who submitted the demand. |
| `total_costs` | Total planned cost | currency |  | Planned capital and operating expense together. |
| `type` | Type | string |  | What the demand will become, such as a project or change. Choices depend on the category. |
| `visited_state` | Visited States | string |  | Technical list of states the demand has already passed. |

### [`fiscal_period`](../tables/fiscal_period.md) Fiscal Period

Extends [`cmn_schedule_span`](../tables/cmn_schedule_span.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `fiscal_end_date_time` | Fiscal end date time | glide_date_time |  | End of the fiscal period as a normal date-time. Use it for joins by date. |
| `fiscal_start_date_time` | Fiscal start date time | glide_date_time |  | Start of the fiscal period as a normal date-time. Use it for joins by date. |
| `fiscal_type` | Fiscal Type | string |  | Length of the period: year, quarter, month, week or a 4-4-5 style period. |
| `fiscal_year` | Fiscal Year | reference | [`fiscal_period`](../tables/fiscal_period.md) | The year row, in this same table, that contains the period. |
| `open` | Open | boolean |  | Whether the period is still open. |
| `parent_period` | Parent Period | reference | [`fiscal_period`](../tables/fiscal_period.md) | Next larger period, for example the quarter of a month. Not the inherited parent column. |

### [`fm_expense_line`](../tables/fm_expense_line.md) Expense Line

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `amount` | Amount | currency |  | Amount of the cost. Credits are negative, so a plain sum gives the net cost. |
| `asset` | Asset | reference | [`alm_asset`](../tables/alm_asset.md) | Asset that caused the cost. Set from the source record when possible. |
| `base_expense` | Base expense | reference | [`fm_expense_line`](../tables/fm_expense_line.md) | First expense in a chain of derived expenses. Empty on original expenses. |
| `category` | Category | string |  | Hardware, software or labor. |
| `ci` | Configuration Item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | CI that caused the cost. One expense can have both an asset and its CI. |
| `contract` | Contract | reference | [`ast_contract`](../tables/ast_contract.md) | Contract that caused the cost. Use it to compare booked cost with contract value. |
| `cost_center` | Cost center | reference | [`cmn_cost_center`](../tables/cmn_cost_center.md) | Cost center charged. Use this instead of the asset's present cost center for past periods. |
| `cost_id` | Cost ID | document_id |  | Cost record, such as a rate card cost, that created this expense. Its table is in cost_table. |
| `cost_plan` | Cost plan | reference | `cost_plan` | Planned cost that this expense counts against. |
| `cost_table` | Cost table | table_name |  | Table of the record in cost_id. |
| `date` | Date | glide_date |  | Day of the expense. Use it for periods; process_date only shows when processing ran. |
| `expense_type` | Expense type | string |  | Capital or operating cost. New lines are opex by default, so check the source. |
| `fixed_asset` | Fixed asset | reference | `alm_fixed_assets` | Accounting asset that groups the asset named on this line. |
| `inherited` | Inherited | boolean |  | True when the cost is inherited from another line. Exclude these rows to avoid double counting. |
| `investment` | Investment | reference | `sn_invst_pln_invst_investment` | Investment in planning that the cost belongs to. |
| `month` | Month | string |  | Year and month of the date as text, such as 2026-03. Handy for grouping. |
| `number` | Number | string |  | Number of the expense line. |
| `parent` | Parent | reference | [`fm_expense_line`](../tables/fm_expense_line.md) | Expense line this one is linked to when inherited is true. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | Technical partition for access rules. Set by the system. |
| `process_date` | Process date | glide_date_time |  | When the line was processed. Not the date of the cost. |
| `rate_card` | Rate Card | reference | `fm_rate_card` | Rate card that created the cost. Empty for costs that come straight from an asset. |
| `rate_type` | Rate type | reference | `rate_type` | Kind of rate on the rate card. |
| `recalled` | Recalled | boolean |  | True when the expense was taken back (inferred). Check these rows before adding them up. |
| `resource_type` | Cost type | reference | `resource_type_definition` | Kind of cost, linked to a resource type definition. The label is Cost type. |
| `short_description` | Short description | string |  | One-line text about the expense. |
| `source_id` | Source ID | document_id |  | Record that caused the cost, from any table. Its table is in source_table. |
| `source_table` | Source table | table_name |  | Table of the record in source_id. Filter on it before you join. |
| `state` | State | string |  | Whether allocation has run. Pending lines are still costs. |
| `summary_type` | Summary type | string |  | Purpose of the cost: run, grow or transform the business. |
| `task` | Task | reference | [`task`](../tables/task.md) | Task that caused the cost, such as a change or project task. |
| `time_card` | Time card | reference | [`time_card`](../tables/time_card.md) | Time card behind a labor cost. |
| `type` | Type | string |  | One-time or recurring cost. Every posting of a recurring cost has its own row. |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | Person the cost was charged to. |

### `im_idea_core` Idea

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `duplicate` | Duplicate | reference | `im_idea_core` | Duplicate |
| `idea_description` | Idea Description | html |  | Idea Description |
| `marked_for_delete` | Marked for delete | boolean |  | Marked for delete |
| `model_id` | Model ID | reference | [`cmdb_model`](../tables/cmdb_model.md) | Model ID |
| `module` | Module | reference | `im_module` | Module |
| `recent_activity_on` | Recent activity on | glide_date_time |  | Recent activity on |
| `score` | Score | integer |  | Score |
| `software_model` | Software Model | reference | [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Software Model |
| `submitter` | Submitted by | reference | [`sys_user`](../tables/sys_user.md) | Submitted by |
| `task` | Task | reference | [`task`](../tables/task.md) | Task |
| `view_count` | Views | integer |  | Views |

### `itfm_budget_task` Budget Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `fiscal_period` | Period | reference | [`fiscal_period`](../tables/fiscal_period.md) | Period |
| `plan` | Plan | reference | `itfm_plan` | Plan |
| `type` | Plan Type | choice |  | Plan Type |

### [`pm_portfolio`](../tables/pm_portfolio.md) Portfolio

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | False if the portfolio is no longer used. |
| `business_unit` | Business Unit | reference | [`business_unit`](../tables/business_unit.md) | Business unit the portfolio belongs to. |
| `category` | Category | string |  | Purpose of the investment: transform, grow or run the business. |
| `department` | Department | reference | [`cmn_department`](../tables/cmn_department.md) | Department the portfolio belongs to. |
| `description` | Description | string |  | Text about the content of the portfolio. |
| `name` | Name | string |  | Name of the portfolio. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | Data partition that decides who may see the row. Set by the system. |
| `portfolio_manager` | Portfolio manager | reference | [`sys_user`](../tables/sys_user.md) | Person who manages the portfolio. |
| `state` | State | string |  | Planning stage of the portfolio. |

### [`pm_project`](../tables/pm_project.md) Pm Project

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `apm_idea_action` | Action | reference | `apm_idea_action` | Enterprise Architecture action linked to the project (inferred from the reference). |
| `approved_end_date` | Approved end date | glide_date_time |  | Approved end. Task planning does not move it. Copied from the demand if there was one. |
| `approved_start_date` | Approved start date | glide_date_time |  | Approved start. Task planning does not move it. Copied from the demand if there was one. |
| `assumptions` | Assumptions | html |  | Assumptions behind the plan and estimates. |
| `attr_based_planning` | Attribute based planning | boolean |  | True if resources are planned by attributes instead of named people (inferred). |
| `auto_save` | Auto save | boolean |  | True if changes in the workspace are saved without a click. |
| `barriers` | Barriers | html |  | What could stop the project. |
| `business_applications` | Impacted Business Applications | glide_list | [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | Business applications the project changes or adds. List of sys_ids, so one project can match several. |
| `business_capabilities` | Business Capabilities | glide_list | [`cmdb_ci_business_capability`](../tables/cmdb_ci_business_capability.md) | Business capabilities the project changes or adds. List of sys_ids. |
| `business_case` | Business case | html |  | Reasons for doing the project. |
| `business_unit` | Business Unit | reference | [`business_unit`](../tables/business_unit.md) | Business unit the project belongs to. |
| `capex_estimate_to_completion` | Capital estimate to completion | currency |  | Capital money still to be spent until the project ends. |
| `capex_forecast_cost` | Capital estimate at completion | currency |  | Expected total capital cost when the project ends. |
| `demand` | Demand | reference | [`dmn_demand`](../tables/dmn_demand.md) | Demand the project was created from. Empty if it was created directly. |
| `department` | Department | reference | [`cmn_department`](../tables/cmn_department.md) | Department the project belongs to. |
| `discount_rate` | Discount Rate % | decimal |  | Interest rate in percent used for the net present value. |
| `enablers` | Enablers | html |  | What helps the project succeed. |
| `estimate_to_completion` | Estimate to completion | currency |  | Planned cost of the remaining fiscal periods. |
| `execution_type` | Execution type | string |  | Method used to run the project: waterfall, agile or hybrid. |
| `expense_type` | Expense type | string |  | Main kind of expense, capital or operating. |
| `forecast_cost` | Estimate at completion | currency |  | Expected total cost at the end: actual cost so far plus planned cost still to come. |
| `goal` | Goal | reference | `goal` | Single goal, in another table than primary_goal. See also goals. |
| `goals` | Goals | glide_list | `goal` | Goals the project supports. List of sys_ids. |
| `group_resource_assignee` | Group resource assignee | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups assigned to the project as resources. List of sys_ids. |
| `impacted_business_units` | Impacted Business Units | glide_list | [`business_unit`](../tables/business_unit.md) | Business units that feel the effect of the project. List of sys_ids. |
| `in_scope` | In scope | html |  | What the project covers. |
| `investment_class` | Investment Class | string |  | Whether the money keeps the business running or changes it. |
| `investment_type` | Investment Type | string |  | Main purpose of the investment, such as cost reduction. |
| `irr_value` | Internal rate of return % | decimal |  | Interest rate in percent at which the net present value is zero. |
| `marked_for_delete` | Marked for delete | boolean |  | True if the project is marked to be deleted. Exclude these rows. |
| `npv_value` | Net present value | currency |  | Value today of the expected future cash flows. |
| `opex_estimate_to_completion` | Operating estimate to completion | currency |  | Operating money still to be spent until the project ends. |
| `opex_forecast_cost` | Operating estimate at completion | currency |  | Expected total operating cost when the project ends. |
| `out_of_scope` | Out of scope | html |  | What the project does not cover. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | Data partition that decides who may see the row. Set by the system. |
| `phase` | Phase | string |  | Lifecycle phase of the project. Not the same as its state. |
| `primary_goal` | Primary goal | reference | `sn_gf_goal` | Most important goal, in the table sn_gf_goal. |
| `primary_portfolio` | Portfolio | reference | [`pm_portfolio`](../tables/pm_portfolio.md) | Main portfolio. Use it to group projects without counting any twice. |
| `primary_program` | Program | reference | `pm_program` | Main program the project belongs to. |
| `proj_dynamic_category` | Project dynamic category | reference | `dynamic_category` | Category that decides which extra attributes the project has (inferred). |
| `proj_type` | Project type | reference | `project_type` | Project type record. Not the same as project_type. |
| `proj_type_fields` | Project type fields | dynamic_attribute_store |  | Technical store for the extra attributes of the project type. |
| `project_manager` | Project manager | reference | [`sys_user`](../tables/sys_user.md) | Person who leads the project. |
| `project_schedule_date_format` | Project schedule date format | string |  | Whether planning shows dates with a time. |
| `project_type` | Project type | string |  | Whether it is a regular project or a workbench project. |
| `rate_model` | Rate Model | reference | `rate_model` | Rates used to turn hours into cost. |
| `resource_assignee` | Resource assignee | glide_list | [`sys_user`](../tables/sys_user.md) | People assigned to the project. List of sys_ids. |
| `resources_from_resource_plan` | Derive assignee list from resource plan | boolean |  | True if only people from the resource plans can be assigned. |
| `risk` | Risk | string |  | Risk level of the project. |
| `risk_cost` | Risk cost | currency |  | Money value of all risks of the project together. |
| `risk_of_not_performing` | Risk of not performing | html |  | What could go wrong if the project is not done. |
| `risk_of_performing` | Risk of performing | html |  | What could go wrong if the project is done. |
| `roi` | Planned ROI % | decimal |  | Planned return as a percentage of the estimated cost. |
| `schedule` | Schedule | reference | [`cmn_schedule`](../tables/cmn_schedule.md) | Working calendar used to calculate dates and durations. |
| `score` | Score | decimal |  | Total project score, combined from the risk, value and size scores. |
| `score_risk` | Risk Score | decimal |  | Part of the score that comes from the project risk. |
| `score_size` | Size Score | decimal |  | Part of the score that comes from the planned cost. |
| `score_value` | Value Score | decimal |  | Part of the score that comes from the return percentage. |
| `show_on_program_status_report` | Show on Program Status Report | boolean |  | True if the project appears in the status report of its program. |
| `status_report` | Status Report | reference | `project_status` | Latest published status report. |
| `status_updated_by` | Status updated by | reference | [`sys_user`](../tables/sys_user.md) | Person who last changed the status color. |
| `status_updated_on` | Status updated on | glide_date_time |  | Time the status color was last changed. Use it to find projects without recent reporting. |
| `strategic_objectives` | Strategies | glide_list | `strategic_objective` | Strategies the project supports. List of sys_ids. |
| `time_card_preference` | Allow time card reporting on | string |  | Level at which time can be booked: project, tasks, both or none. |
| `time_component_from_planned` | Derive time component from planned dates | boolean |  | True if actual dates take their time of day from the planned dates. |
| `title` | Title | string |  | Title of the project. |
| `update_actual_effort_from_time_card` | Update actual effort from time card | string |  | Yes if approved time cards fill the actual effort. If no, booked time and effort can differ. |
| `update_score_on_value_change` | Recalculate score on project change | string |  | Yes if the score follows changes of cost, return or risk. |
| `value` | Planned return | currency |  | Planned return in money: planned benefit minus planned cost. Not the benefit itself. |

### [`resource_plan`](../tables/resource_plan.md) Resource Plan

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `actual_cost` | Actual cost | currency |  | Cost of the hours worked so far, from approved time cards. |
| `actual_hours` | Actual hours | decimal |  | Hours worked so far, summed from time cards. |
| `allocated_cost` | Confirmed / Allocated cost | currency |  | Cost of the confirmed or allocated hours. |
| `allocated_hours` | Confirmed / Allocated hours | decimal |  | Hours confirmed or allocated by the resource manager. Compare with planned_hours for the gap. |
| `allocated_members_list` | Confirmed / Allocated users | glide_list | [`sys_user`](../tables/sys_user.md) | People confirmed or allocated. List of sys_ids. |
| `assigned_cost` | Assigned cost | currency |  | Cost of the assigned hours. |
| `assigned_hours` | Assigned hours | decimal |  | Hours assigned to people. |
| `assignment_type` | Assignment type | string |  | Kind of assignment, as text. |
| `distribution` | Allocation type | string |  | Length of each allocation: a week, a month or the whole plan. |
| `distribution_type` | Allocation spread | string |  | How hours are spread over the days: evenly or as early as possible. |
| `employee_type` | Employee type | string |  | Kind of employee wanted, as text. |
| `end_date` | End date | glide_date |  | Last day of the plan. |
| `extension` | Extension | string |  | Whether a longer period was requested or has been allocated. Empty if never extended. |
| `extension_request_type` | Extension Request Type | string |  | Unit in which the extension was requested (inferred). |
| `extension_start_date` | Extension start date | glide_date |  | First day of the extended period. |
| `extension_value` | Extension value | decimal |  | Amount requested for the extension, in the unit of extension_request_type (inferred). |
| `fte` | FTE | decimal |  | Number of full-time people requested. Filled when request_type is FTE. |
| `group_resource` | Group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group asked to supply the people. The main link for team workload. |
| `is_roll_up_from_allocations` | Roll up from allocations | boolean |  | Technical flag: the plan takes its totals from its allocations. |
| `man_days` | Person days | decimal |  | Person days requested. Filled when request_type is Person Days. |
| `members_list` | Members list | glide_list | [`sys_user`](../tables/sys_user.md) | Named people requested, when specific members were chosen. List of sys_ids. |
| `members_preference` | Members preference | string |  | Whether all, any or only specific members are requested. |
| `migration` | Migration | string |  | Progress of moving the plan to resource assignments (inferred). |
| `notes` | Notes | journal_input |  | Entry field for notes. The history is in the journal table. |
| `notes_list` | Notes History | journal_list |  | Technical field that shows earlier notes. |
| `number` | Number | string |  | Number of the plan, used as display value. |
| `operational_work_type` | Operational work type | string |  | Kind of work outside projects, such as meetings or training. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | Data partition that decides who may see the row. Set by the system. |
| `percent_allocated` | % Plan | percent_complete |  | Share of the planned hours that has been allocated. |
| `percent_capacity` | % Capacity | decimal |  | Share of the capacity requested, for plans in percent. |
| `plan_type` | Plan type | string |  | Whether the plan is for a task or for daily operations. |
| `planned_cost` | Planned cost | currency |  | First cost estimate: planned hours times hourly rate. |
| `planned_hours` | Planned hours | decimal |  | Hours requested. Use this for demand on people. |
| `planned_schedule` | Planned schedule | reference | [`cmn_schedule`](../tables/cmn_schedule.md) | Working calendar used to calculate the planned hours. |
| `portfolio` | Portfolio | reference | [`pm_portfolio`](../tables/pm_portfolio.md) | Portfolio the plan belongs to. |
| `program` | Program | reference | `pm_program` | Program the plan belongs to. |
| `rate_model` | Rate model | reference | `rate_model` | Rates used to turn hours into cost. |
| `rate_override` | Rate override | boolean |  | True if resource_rate replaces the normal hourly rate. |
| `request_type` | Request type | string |  | Unit of the request: hours, FTE, person days or percent of capacity. |
| `resource_rate` | Resource rate | currency |  | Manual hourly rate. Only used when rate_override is true. |
| `resource_type` | Resource type | string |  | What is requested: a group, a user, a role or an attribute. |
| `role` | Role | reference | `resource_role` | Project role requested, not a system access role. |
| `short_description` | Name | string |  | Name of the plan. |
| `skills` | Skills | glide_list | [`cmn_skill`](../tables/cmn_skill.md) | Skills the people should have. List of sys_ids. |
| `start_date` | Start date | glide_date |  | First day of the plan. |
| `state` | State | integer |  | Status as a number. 1 to 3 are Planning, Requested and Allocated. 4 is Rejected, 7 Completed, 8 Canceled, 11 Confirmed. |
| `state_change_from_raw` | State change from allocation workbench | boolean |  | Technical flag: the state was changed in the allocation workbench. |
| `task` | Task | reference | [`task`](../tables/task.md) | Project, demand or other ticket the people are needed for. Empty for operational work (inferred). |
| `top_task` | Top task | reference | [`planned_task`](../tables/planned_task.md) | Project at the top of the task tree. Use it to total a whole project. |
| `user_resource` | User | reference | [`sys_user`](../tables/sys_user.md) | Person requested, when resource_type is user. |

### [`time_card`](../tables/time_card.md) Time Card

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `approved_by` | Approved by | glide_list | [`sys_user`](../tables/sys_user.md) | People who approved the card. List of sys_ids. |
| `approved_on` | Approved On | glide_date_time |  | Time the card was approved. |
| `approver_list` | Approver list | glide_list | [`sys_user`](../tables/sys_user.md) | People who may approve the card. List of sys_ids. |
| `category` | Category | string |  | Kind of time, such as task work, meeting or time off. Filter out absence for workload reports. |
| `comments` | Comments | string |  | Free text about the time booked. |
| `friday` | Friday | decimal |  | Hours booked for Friday. |
| `labor_task` | Task | string |  | Text about the work done. The link to the ticket is in task. |
| `monday` | Monday | decimal |  | Hours booked for Monday. |
| `notes` | Notes | journal |  | Journal notes on the card. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | Data partition that decides who may see the row. Set by the system. |
| `project_time_category` | Project time category | reference | `project_time_category` | Finer category for project time. |
| `rate_type` | Rate type | reference | `rate_type` | Kind of rate used to cost the hours. |
| `remaining_effort` | Remaining effort | glide_duration |  | Work still left on the task. |
| `resource_assignment` | Resource assignment | reference | `sn_plng_att_core_resource_assignment` | Resource assignment whose actual hours this card feeds. Used by the newer planning. |
| `resource_plan` | Resource plan | reference | [`resource_plan`](../tables/resource_plan.md) | Resource plan whose actual hours this card feeds. |
| `saturday` | Saturday | decimal |  | Hours booked for Saturday. |
| `state` | State | string |  | Approval status. Processed means approved and already turned into an expense line. |
| `sunday` | Sunday | decimal |  | Hours booked for Sunday. |
| `task` | Task | reference | [`task`](../tables/task.md) | Ticket or project task the time was spent on. Empty for time such as meetings (inferred). |
| `thursday` | Thursday | decimal |  | Hours booked for Thursday. |
| `time_sheet` | Time sheet | reference | `time_sheet` | Time sheet that holds the card. |
| `top_task` | Top task | reference | [`planned_task`](../tables/planned_task.md) | Project at the top of the task tree. |
| `total` | Total | decimal |  | Hours of the week, the sum of the seven day columns. |
| `tuesday` | Tuesday | decimal |  | Hours booked for Tuesday. |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | Person whose time it is. Join here for department and cost center. |
| `wednesday` | Wednesday | decimal |  | Hours booked for Wednesday. |
| `week_starts_on` | Week starts on | glide_date |  | First day of the week the card is for. |

## Notes for models

- Cost center questions about assets and CIs do not need this application. Use cmdb_ci.cost_center and alm_asset.cost_center; fm_expense_line holds booked costs.

## Sources

- none listed
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
