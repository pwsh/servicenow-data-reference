---
plugin: project-and-financial-management
title: "Project, Portfolio and Financial Management"
plugin_id: "com.snc.financial_planning_pmo"
kind: plugin
labels: ["PPM Standard", "Project Management", "Project Portfolio Suite", "Program Management", "Resource Management", "Resource Management Workspace", "Time Card Management", "Cost Management", "Demand Management", "Innovation Management", "Financial Planning Core", "Financials Core", "Core Plugin For ITFM and Financial Planning", "SPM Enterprise-Wide Deployment", "SPM Planning Attributes Core", "Project Workbench", "Project Workspace", "Rate Model", "Expense Line", "Fiscal Calendar", "Timeline Visualization", "Goal Framework"]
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
- Packages (`sys_package` names used in `plugin` tags): PPM Standard, Project Management, Project Portfolio Suite, Program Management, Resource Management, Resource Management Workspace, Time Card Management, Cost Management, Demand Management, Innovation Management, Financial Planning Core, Financials Core, Core Plugin For ITFM and Financial Planning, SPM Enterprise-Wide Deployment, SPM Planning Attributes Core, Project Workbench, Project Workspace, Rate Model, Expense Line, Fiscal Calendar, Timeline Visualization, Goal Framework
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
| `im_idea_core` | Idea | [`task`](../tables/task.md) | no |  |
| `itfm_budget_task` | Budget Task | [`task`](../tables/task.md) | no |  |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [project-and-financial-management-catalog.md](project-and-financial-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Core Plugin For ITFM and Financial Planning | 1 | 33 |  |
| Cost Management | 29 | 166 |  |
| Demand Management | 4 | 52 |  |
| Expense Line | 1 | 41 |  |
| Financial Planning Core | 26 | 365 |  |
| Financials Core | 18 | 286 |  |
| Fiscal Calendar | 2 | 6 |  |
| Goal Framework | 2 | 62 |  |
| Innovation Management | 4 | 44 |  |
| PPM Standard | 16 | 150 |  |
| Project Management | 12 | 222 |  |
| Project Portfolio Suite | 3 | 28 |  |
| Project Workbench | 2 | 15 |  |
| Project Workspace | 1 | 24 |  |
| Rate Model | 7 | 73 |  |
| Resource Management | 10 | 175 |  |
| Resource Management Workspace | 1 | 15 |  |
| SPM Enterprise-Wide Deployment | 44 | 1014 |  |
| SPM Planning Attributes Core | 8 | 126 |  |
| Time Card Management | 2 | 43 |  |
| Timeline Visualization | 2 | 34 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`planned_task`](../tables/planned_task.md) | `actual_benefits` | Actual benefit | currency |  | Benefit actually achieved, in currency. |
| [`planned_task`](../tables/planned_task.md) | `benefits` | Planned benefit | currency |  | Benefit expected from the task, in currency. |
| [`planned_task`](../tables/planned_task.md) | `cost` | Total planned cost | currency |  | Total planned cost; rolled up from child tasks when roll-up is on. |
| [`planned_task`](../tables/planned_task.md) | `phase_type` | Phase type | string |  | Delivery method of the phase. |
| [`planned_task`](../tables/planned_task.md) | `resource_allocated_cost` | Resource allocated cost | currency |  | Cost of the resources already allocated. |
| [`planned_task`](../tables/planned_task.md) | `resource_planned_cost` | Resource planned cost | currency |  | Cost of the planned resources. |
| [`planned_task`](../tables/planned_task.md) | `time_card_at_top_task` | Generate time cards for top task only | boolean |  | If true, time cards are created only for the top task. |
| [`planned_task`](../tables/planned_task.md) | `top_portfolio` | Top portfolio | reference | `pm_portfolio` | Portfolio at the top of the plan. |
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
| `fiscal_period` | Period | reference | `fiscal_period` | Period |
| `plan` | Plan | reference | `itfm_plan` | Plan |
| `type` | Plan Type | choice |  | Plan Type |

## Notes for models

- Cost center questions about assets and CIs do not need this application. Use cmdb_ci.cost_center and alm_asset.cost_center; fm_expense_line holds booked costs.

## Sources

- none listed
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
