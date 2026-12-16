---
plugin: project-and-financial-management
title: "Project, Portfolio and Financial Management"
plugin_id: "com.snc.financial_planning_pmo"
kind: plugin
labels: ["PPM Standard", "Project Management", "Project Portfolio Suite", "Program Management", "Resource Management", "Resource Management Workspace", "Time Card Management", "Cost Management", "Demand Management", "Innovation Management", "Financial Planning Core", "Financials Core", "Core Plugin For ITFM and Financial Planning", "SPM Enterprise-Wide Deployment", "SPM Planning Attributes Core", "Project Workbench", "Project Workspace", "Rate Model", "Expense Line", "Fiscal Calendar", "Timeline Visualization", "Goal Framework", "Demand Core", "Portfolio Management"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Project, Portfolio and Financial Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [project-and-financial-management.md](project-and-financial-management.md).

## Core Plugin For ITFM and Financial Planning

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `itfm_gl_data_staged` | General Ledger Staged Data |  | 33 | `cleansed_row`→`itfm_gl_data_cleansed` |  |

## Cost Management

29 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `allocation_unit` | Allocation Units |  | 10 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `clm_m2m_rate_card_user` | Rate Card Users |  | 9 | `rate_card`→`fm_contract_rate_card`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `fm_budget` | Budget |  | 14 |  |  |
| `fm_budget_cost_center` | Budget Cost Center |  | 8 | `budget`→`fm_budget`, `cost_center`→[`cmn_cost_center`](../tables/cmn_cost_center.md) |  |
| `fm_ci_rate_card` | CI Rate Card | `fm_rate_card` | 3 |  |  |
| `fm_ci_rate_card_cmdb_ci_m2m` | CI Rate Cards |  | 7 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `rate_card`→`fm_ci_rate_card` |  |
| `fm_ci_rate_card_cost` | Rate Card Cost | `fm_recurring_rate_card` | 2 | `rate_card`→`fm_ci_rate_card` |  |
| `fm_cmdb_rel_cc` | CI Cost Center Relationship |  | 9 | `cmdb_ci`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `cost_center`→[`cmn_cost_center`](../tables/cmn_cost_center.md) |  |
| `fm_contract_rate_card` | Contract Rate Card | `fm_recurring_rate_card` | 2 | `contract`→[`ast_contract`](../tables/ast_contract.md) |  |
| `fm_distribution_cost` | Distribution Cost | `fm_recurring_rate_card` | 1 | `distribution_rule`→`fm_distribution_cost_rule` |  |
| `fm_distribution_cost_rule` | Distribution Cost Rule |  | 13 |  |  |
| `fm_distribution_units` | Distribution Units |  | 9 | `rate_card`→`fm_ci_rate_card` |  |
| `fm_expense_allocation_rule` | Expense Allocation Rule |  | 16 |  |  |
| `fm_expense_line_breakdown` | Expense Line Breakdowns |  | 11 | `expense_line`→[`fm_expense_line`](../tables/fm_expense_line.md), `rate_line`→`rate_model_line` |  |
| `fm_labor_rate_card` | Labor Rate Card | `fm_rate_card` | 3 | `rate_type`→`rate_type` |  |
| `fm_log` | Financial Management Log | `syslog` | 0 |  |  |
| `fm_log0000` | Financial Management Log | `syslog0000` | 0 |  |  |
| `fm_log0001` | Financial Management Log | `syslog0001` | 0 |  |  |
| `fm_log0002` | Financial Management Log | `syslog0002` | 0 |  |  |
| `fm_log0003` | Financial Management Log | `syslog0003` | 0 |  |  |
| `fm_log0004` | Financial Management Log | `syslog0004` | 0 |  |  |
| `fm_log0005` | Financial Management Log | `syslog0005` | 0 |  |  |
| `fm_log0006` | Financial Management Log | `syslog0006` | 0 |  |  |
| `fm_log0007` | Financial Management Log | `syslog0007` | 0 |  |  |
| `fm_rate_card` | Rate Card |  | 23 | `cost_center`→[`cmn_cost_center`](../tables/cmn_cost_center.md) |  |
| `fm_recurring_rate_card` | Rate Card | `fm_rate_card` | 7 |  |  |
| `fm_relationship_path` | Relationship Path |  | 11 | `relationship_type`→[`cmdb_rel_type`](../tables/cmdb_rel_type.md) |  |
| `fm_task_rate_card` | Task Rate Card | `fm_rate_card` | 3 |  |  |
| `rate_type` | Rate Type | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `sys_overrides`→`rate_type` |  |

## Demand Management

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `dmn_m2m_demand_stakeholder` | Demand Stakeholder |  | 16 | `demand`→[`dmn_demand`](../tables/dmn_demand.md), `stakeholder`→`dmn_stakeholder_register` |  |
| `dmn_stage_config` | Demand Stage Config | [`sys_metadata`](../tables/sys_metadata.md) | 7 |  |  |
| `dmn_stakeholder_register` | Stakeholder Register |  | 18 | `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `im_idea_core` | Idea | [`task`](../tables/task.md) | 11 | `duplicate`→`im_idea_core`, `model_id`→[`cmdb_model`](../tables/cmdb_model.md), `module`→`im_module`, `software_model`→[`cmdb_software_product_model`](../tables/cmdb_software_product_model.md), `submitter`→[`sys_user`](../tables/sys_user.md), `task`→[`task`](../tables/task.md) |  |

## Expense Line

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`fm_expense_line`](../tables/fm_expense_line.md) | Expense Line |  | 41 | `asset`→[`alm_asset`](../tables/alm_asset.md), `base_expense`→[`fm_expense_line`](../tables/fm_expense_line.md), `ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `contract`→[`ast_contract`](../tables/ast_contract.md), `cost_center`→[`cmn_cost_center`](../tables/cmn_cost_center.md), `cost_plan`→`cost_plan`, `fixed_asset`→`alm_fixed_assets`, `investment`→`sn_invst_pln_invst_investment`, `parent`→[`fm_expense_line`](../tables/fm_expense_line.md), `partition`→`sn_spm_ewd_partition`, `rate_card`→`fm_rate_card`, `rate_type`→`rate_type`, `resource_type`→`resource_type_definition`, `task`→[`task`](../tables/task.md), `time_card`→[`time_card`](../tables/time_card.md), `user`→[`sys_user`](../tables/sys_user.md) | One booked cost, linked to a source record. |

## Financial Planning Core

26 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `itfm_actuals_run_log` | Actuals Log |  | 11 | `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `plan_definition`→`itfm_plan_definition` |  |
| `itfm_ai_breakdown` | Plan Actual Breakdown | `itfm_pi_breakdown` | 0 |  |  |
| `itfm_budget` | Budget |  | 56 | `account_number`→`itfm_gl_accounts`, `budget_key`→`itfm_plan_key`, `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `business_unit`→[`business_unit`](../tables/business_unit.md), `cost_center`→[`cmn_cost_center`](../tables/cmn_cost_center.md), `cost_model`→`itfm_cost_model`, `demand`→[`dmn_demand`](../tables/dmn_demand.md), `department`→[`cmn_department`](../tables/cmn_department.md), `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `location`→[`cmn_location`](../tables/cmn_location.md), `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `project`→[`pm_project`](../tables/pm_project.md), `shared_service`→`itfm_shared_service`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `itfm_budget_period` | Budget Period |  | 7 | `budget_period`→[`fiscal_period`](../tables/fiscal_period.md) |  |
| `itfm_budget_target` | Budget Targets |  | 11 | `currency`→`fx_currency`, `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `plan_key`→`itfm_plan_key` |  |
| `itfm_budget_task` | Budget Task | [`task`](../tables/task.md) | 3 | `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `plan`→`itfm_plan` |  |
| `itfm_data_source` | Financial Data Source |  | 13 |  |  |
| `itfm_forecast_period` | Forecast Period |  | 8 | `forecast_period`→[`fiscal_period`](../tables/fiscal_period.md), `itfm_budget_period`→`itfm_budget_period` |  |
| `itfm_fx_config` | Budget Reference Rate Configuration |  | 7 | `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `fx_rate`→`itfm_fx_rate` |  |
| `itfm_fx_rate` | Budget Reference Rates |  | 10 | `from_currency`→`fx_currency`, `to_currency`→`fx_currency` |  |
| `itfm_gl_accounts` | General Ledger Accounts |  | 9 |  |  |
| `itfm_pi_breakdown` | Plan Item Breakdown |  | 27 | `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `forecast_period`→[`fiscal_period`](../tables/fiscal_period.md), `fx_rate`→`itfm_fx_rate`, `fx_rate_plan`→`itfm_fx_rate`, `plan_actuals`→`itfm_ai_breakdown`, `plan_item`→`itfm_plan_item` |  |
| `itfm_plan` | Plan | `itfm_plan_core` | 0 |  |  |
| `itfm_plan_actuals` | Plan Actuals | `itfm_plan_item` | 2 | `plan_definition`→`itfm_plan_definition` |  |
| `itfm_plan_core` | Plan Core |  | 16 | `currency`→`fx_currency`, `origin_plan`→`itfm_plan_core`, `parent_plan`→`itfm_plan_core`, `plan_definition`→`itfm_plan_definition`, `plan_key`→`itfm_plan_key` |  |
| `itfm_plan_data_source_field_map` | Planning Data Source Field Map |  | 10 | `itfm_data_source`→`itfm_data_source` |  |
| `itfm_plan_definition` | Budget Definition |  | 18 | `financial_owner`→[`sys_user`](../tables/sys_user.md), `financials_group`→`itfm_cost_allocation_group`, `source_table`→`itfm_data_source`, `sys_user_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `itfm_plan_item` | Plan Item |  | 53 | `account_number`→`itfm_gl_accounts`, `asset`→[`alm_asset`](../tables/alm_asset.md), `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `business_unit`→[`business_unit`](../tables/business_unit.md), `catalog_item`→[`sc_cat_item`](../tables/sc_cat_item.md), `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `contract`→[`ast_contract`](../tables/ast_contract.md), `cost_center`→[`cmn_cost_center`](../tables/cmn_cost_center.md), `currency`→`fx_currency`, `demand`→[`dmn_demand`](../tables/dmn_demand.md), `department`→[`cmn_department`](../tables/cmn_department.md), `external_labor`→[`sys_user`](../tables/sys_user.md), `labor`→[`sys_user`](../tables/sys_user.md), `location`→[`cmn_location`](../tables/cmn_location.md), `orig_plan_item`→`itfm_plan_item`, `override_category`→`itfm_budget_override_categories`, `plan`→`itfm_plan_core`, `plan_version`→`itfm_plan_versions`, `pm_project`→[`pm_project`](../tables/pm_project.md), `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `portfolio_task`→[`task`](../tables/task.md), `product_model`→[`cmdb_model`](../tables/cmdb_model.md), `resource_plan`→[`resource_plan`](../tables/resource_plan.md), `shared_service`→`itfm_shared_service`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `itfm_plan_item_execution` | Plan Item Execution |  | 16 | `plan_item`→`itfm_plan_item` |  |
| `itfm_plan_key` | Budget Key |  | 8 | `plan_definition`→`itfm_plan_definition` |  |
| `itfm_plan_run_log` | Planning Log |  | 9 | `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `plan_definition`→`itfm_plan_definition` |  |
| `itfm_plan_template_column` | Plan Template Column |  | 10 | `plan_definition`→`itfm_plan_definition` |  |
| `itfm_plan_versions` | Plan Versions | `itfm_plan_core` | 16 | `budget_task`→`itfm_budget_task`, `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `planner`→`itfm_planner` |  |
| `itfm_plan_viewer` | Plan Viewer |  | 11 | `viewer`→[`sys_user`](../tables/sys_user.md) |  |
| `itfm_plan_year_details` | Plan Yearly Details |  | 27 | `budget_task`→`itfm_budget_task`, `budget_task_list`→`itfm_budget_task`, `budgeted_version`→`itfm_plan_versions`, `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `forecast_version`→`itfm_plan_versions`, `last_promoted_by`→[`sys_user`](../tables/sys_user.md), `last_promoted_version`→`itfm_plan_versions`, `plan`→`itfm_plan_core`, `planner`→`itfm_planner`, `target`→`itfm_budget_target` |  |
| `itfm_planner` | Planners |  | 7 | `plan_key`→`itfm_plan_key`, `user`→[`sys_user`](../tables/sys_user.md) |  |

## Financials Core

18 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `business_case` | Business Case |  | 16 |  |  |
| `sn_invst_pln_financial_migration` | Financial Migration |  | 8 | `project_or_demand`→[`task`](../tables/task.md) |  |
| `sn_invst_pln_financials_progress_tracker` | Financials Progress Tracker |  | 8 | `investment`→`sn_invst_pln_invst_investment` |  |
| `sn_invst_pln_inbound_actuals` | Inbound Actuals |  | 23 | `cost_center`→[`cmn_cost_center`](../tables/cmn_cost_center.md), `project`→[`pm_project`](../tables/pm_project.md), `target_expense_line`→[`fm_expense_line`](../tables/fm_expense_line.md), `task`→[`task`](../tables/task.md) |  |
| `sn_invst_pln_inbound_actuals_config` | Inbound Actuals Configuration |  | 13 | `task`→[`task`](../tables/task.md) |  |
| `sn_invst_pln_invst_budget` | Investment Budget |  | 11 | `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `investment`→`sn_invst_pln_invst_investment`, `partition`→`sn_spm_ewd_partition`, `resource_type`→`resource_type_definition` |  |
| `sn_invst_pln_invst_budget_baseline` | Investment Budget Baseline | `baseline_core` | 7 | `budget_origin`→`sn_invst_pln_invst_budget`, `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `investment`→`sn_invst_pln_invst_investment`, `partition`→`sn_spm_ewd_partition`, `resource_type`→`resource_type_definition` |  |
| `sn_invst_pln_invst_funding_base` | Funding Base |  | 37 | `fund_period`→[`fiscal_period`](../tables/fiscal_period.md), `parent`→`sn_invst_pln_invst_funding_base_fund`, `source_funding_entity`→`sn_invst_pln_invst_funding_entity`, `source_funding_entity_owner`→[`sys_user`](../tables/sys_user.md), `source_investment`→`sn_invst_pln_invst_investment`, `source_investment_owner`→[`sys_user`](../tables/sys_user.md), `state`→`sn_invst_pln_invst_funding_state`, `target_investment`→`sn_invst_pln_invst_investment`, `target_investment_owner`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_invst_pln_invst_funding_base_breakdown` | Funding base breakdown |  | 25 | `fund_period`→[`fiscal_period`](../tables/fiscal_period.md), `sn_invst_pln_invst_funding_base`→`sn_invst_pln_invst_funding_base` |  |
| `sn_invst_pln_invst_funding_base_fund` | Funding | `sn_invst_pln_invst_funding_base` | 4 | `investment_funded_by`→[`sys_user`](../tables/sys_user.md), `parent_request`→`sn_invst_pln_invst_funding_base_request` |  |
| `sn_invst_pln_invst_funding_base_request` | Fund Request | `sn_invst_pln_invst_funding_base` | 3 | `investment_requested_by`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_invst_pln_invst_funding_configuration` | Preference |  | 12 |  |  |
| `sn_invst_pln_invst_funding_entity` | Investment Entity |  | 19 | `can_fund_entities`→`sn_invst_pln_invst_funding_entity`, `invst_br`→`sys_script`, `parent_source`→`sn_invst_pln_invst_funding_entity`, `ui_action`→`sys_ui_action` |  |
| `sn_invst_pln_invst_funding_state` | Funding State |  | 10 |  |  |
| `sn_invst_pln_invst_investment` | Investment |  | 45 | `business_case`→`business_case`, `child_investment`→`sn_invst_pln_invst_investment`, `co_owner`→[`sys_user`](../tables/sys_user.md), `funding_entity`→`sn_invst_pln_invst_funding_entity`, `owner`→[`sys_user`](../tables/sys_user.md), `parent_investment`→`sn_invst_pln_invst_investment`, `partition`→`sn_spm_ewd_partition`, `source_investment`→`sn_invst_pln_invst_investment`, `viewable_by`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_invst_pln_invst_investment_baseline` | Investment Baseline | `baseline_core` | 23 | `funding_entity`→`sn_invst_pln_invst_funding_entity`, `investment_origin`→`sn_invst_pln_invst_investment`, `migrated_baseline`→`baseline_core`, `partition`→`sn_spm_ewd_partition`, `sn_invst_pln_invst_investment_baseline_header`→`sn_invst_pln_invst_investment_baseline_header`, `top_baseline_header`→`sn_invst_pln_invst_investment_baseline_header` |  |
| `sn_invst_pln_invst_investment_baseline_header` | Investment Baseline Header |  | 10 | `investment`→`sn_invst_pln_invst_investment`, `partition`→`sn_spm_ewd_partition` |  |
| `sn_invst_pln_invst_work_association` | Associated Work |  | 12 | `investment`→`sn_invst_pln_invst_investment`, `source_funding_entity`→`sn_invst_pln_invst_funding_entity` |  |

## Fiscal Calendar

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `business_calendar_group_fiscal` | Fiscal calendar group | `business_calendar_group` | 0 |  |  |
| [`fiscal_period`](../tables/fiscal_period.md) | Fiscal Period | [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | 6 | `fiscal_year`→[`fiscal_period`](../tables/fiscal_period.md), `parent_period`→[`fiscal_period`](../tables/fiscal_period.md) | One period of the financial year: a year, quarter, month or week. |

## Goal Framework

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `imp_sn_gf_goal` | Goal Import Set | `sys_import_set_row` | 30 | `u_business_unit`→[`business_unit`](../tables/business_unit.md), `u_calendar_period`→[`business_calendar_span`](../tables/business_calendar_span.md), `u_company`→[`core_company`](../tables/core_company.md), `u_contributors`→[`sys_user`](../tables/sys_user.md), `u_department`→[`cmn_department`](../tables/cmn_department.md), `u_owner`→[`sys_user`](../tables/sys_user.md), `u_portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `u_strategic_priority`→`sn_gf_strategy`, `u_team`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `imp_sn_gf_goal_target` | Target Import Set | `sys_import_set_row` | 32 | `business_unit`→[`business_unit`](../tables/business_unit.md), `company`→[`core_company`](../tables/core_company.md), `department`→[`cmn_department`](../tables/cmn_department.md), `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `team`→[`sys_user_group`](../tables/sys_user_group.md), `u_contributors`→[`sys_user`](../tables/sys_user.md), `u_owner`→[`sys_user`](../tables/sys_user.md), `u_unit_of_measure`→`sn_gf_units` |  |

## Innovation Management

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `im_category` | Idea Category |  | 10 | `module`→`im_module`, `parent`→`im_category` |  |
| `im_category_config` | Idea Category Configuration |  | 11 | `module`→`im_module` |  |
| `im_m2m_idea_category` | Idea Categories |  | 10 | `idea`→`im_idea_core` |  |
| `im_module` | Idea module |  | 13 | `solution_def`→`ml_capability_definition_similarity` |  |

## PPM Standard

16 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `baseline_config` | Baseline Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `parent_config`→`baseline_config` |  |
| `baseline_config_field_map` | Baseline Configuration Field Map | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `baseline_config`→`baseline_config` |  |
| `baseline_core` | Baseline Core |  | 10 | `baseline_config`→`baseline_config`, `parent`→`baseline_core` |  |
| `dmn_decision_baseline` | Decision Baseline | `baseline_core` | 11 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `imp_cost_plan` | Cost Plan Import Set | `sys_import_set_row` | 22 | `u_cost_type`→`resource_type_definition`, `u_end_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `u_entered_currency`→`fx_currency`, `u_functional_currency`→`fx_currency`, `u_portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `u_product_model`→[`cmdb_model`](../tables/cmdb_model.md), `u_program`→`pm_program`, `u_project_demand`→[`task`](../tables/task.md), `u_resource_plan`→[`resource_plan`](../tables/resource_plan.md), `u_start_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `u_top_task`→[`task`](../tables/task.md) |  |
| `planned_task_custom_console_member` | Custom console member |  | 9 | `console`→`planned_task_custom_console`, `user`→[`sys_user`](../tables/sys_user.md), `user_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `pm_home_page_card` | Pm Home Page Card | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `config`→`pm_home_page_config` |  |
| `pm_home_page_config` | PM Home Page Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `pm_project_task_baseline` | Project Task Baseline | `baseline_core` | 7 | `assigned_to`→[`sys_user`](../tables/sys_user.md) |  |
| `project_action_baseline` | Action Baseline | `baseline_core` | 12 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `project_change_request_baseline` | Request Change Baseline | `baseline_core` | 12 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `project_key_milestone_baseline` | Milestone Baseline | `baseline_core` | 11 |  |  |
| `project_status_report_baseline` | Status Report Baseline | `baseline_core` | 4 | `project`→[`pm_project`](../tables/pm_project.md), `status_report`→`project_status` |  |
| `resource_assignment_baseline` | Resource Assignment Baseline | `baseline_core` | 14 | `group_resource`→[`sys_user_group`](../tables/sys_user_group.md), `parent_assignment`→`sn_plng_att_core_resource_assignment`, `resource_assignment_origin`→`sn_plng_att_core_resource_assignment`, `role`→`resource_role`, `skill`→[`cmn_skill`](../tables/cmn_skill.md), `task`→[`task`](../tables/task.md), `top_task`→[`planned_task`](../tables/planned_task.md), `user_resource`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_type_definition` | Cost Type Definition | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `gl_account`→`itfm_gl_accounts`, `sys_overrides`→`resource_type_definition` |  |
| `risk_baseline` | Risk Baseline | `baseline_core` | 11 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `original_task`→[`task`](../tables/task.md) |  |

## Project Management

12 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `imp_planned_task` | Import planned task | `sys_import_set_row` | 22 | `u_project`→[`planned_task`](../tables/planned_task.md) |  |
| `msp_import_field_config` | Project - MSP Import Field Mapping |  | 9 |  |  |
| `pm_app_config` | TeamSpace | [`sys_metadata`](../tables/sys_metadata.md) | 29 | `app`→`sys_app`, `application_menu`→`sys_app_application`, `roles`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| [`pm_portfolio`](../tables/pm_portfolio.md) | Portfolio |  | 16 | `business_unit`→[`business_unit`](../tables/business_unit.md), `department`→[`cmn_department`](../tables/cmn_department.md), `partition`→`sn_spm_ewd_partition`, `portfolio_manager`→[`sys_user`](../tables/sys_user.md) | A group of projects, programs and demands managed together. |
| `pm_portfolio_goal` | Portfolio Project Goal |  | 11 | `goal`→`goal`, `pm_portfolio_project`→`pm_portfolio_project` |  |
| `pm_portfolio_issue` | Portfolio Project Issue |  | 12 | `pm_portfolio_project`→`pm_portfolio_project` |  |
| `pm_portfolio_project` | Portfolio Project |  | 59 | `pm_project`→[`pm_project`](../tables/pm_project.md), `project_manager`→[`sys_user`](../tables/sys_user.md) |  |
| `pm_portfolio_risk` | Portfolio Project Risk |  | 15 | `pm_portfolio_project`→`pm_portfolio_project`, `risk`→`risk` |  |
| `pm_project_task_link` | Project Task Link | `pm_project_task` | 1 | `linked_task`→[`task`](../tables/task.md) |  |
| `project_template` | Project Template |  | 16 | `orginal`→[`pm_project`](../tables/pm_project.md) |  |
| `project_template_config` | Project Template Configuration |  | 14 |  |  |
| `project_template_task` | Project Template Task |  | 18 | `parent`→`project_template_task`, `project`→`project_template` |  |

## Project Portfolio Suite

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `pm_m2m_project_stakeholder` | Project Stakeholder |  | 15 | `project`→[`pm_project`](../tables/pm_project.md), `stakeholder`→`dmn_stakeholder_register` |  |
| `project_time_category` | Project Time Category | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `sys_overrides`→`project_time_category` |  |
| `time_sheet_exception` | Time Sheet Exception |  | 9 | `user`→[`sys_user`](../tables/sys_user.md) |  |

## Project Workbench

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `workbench_config` | Workbench Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 13 |  |  |
| `workbench_config_user` | Personalize Workbench | `workbench_config` | 2 | `user`→[`sys_user`](../tables/sys_user.md), `workbench`→`workbench_config` |  |

## Project Workspace

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `project_type` | Project Type |  | 24 | `dynamic_category`→`dynamic_category`, `form_view`→`sys_ui_view`, `form_view_rule`→`sysrule_view`, `workspace_view_rule`→`sysrule_view_workspace` |  |

## Rate Model

7 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `imp_rate_model_line` | Rate Line Import Set | `sys_import_set_row` | 8 |  |  |
| `rate_model` | Rate Model |  | 12 | `currency`→`fx_currency`, `rate_model_transaction_entity`→`rate_model_transaction_entity` |  |
| `rate_model_entity` | Rate Model Entity |  | 9 | `transaction_entity_code`→`rate_model_transaction_entity` |  |
| `rate_model_entity_attribute` | Rate Model Attribute |  | 10 | `rate_model`→`rate_model`, `rate_model_entity`→`rate_model_entity` |  |
| `rate_model_line` | Rate Line |  | 17 | `rate_model`→`rate_model`, `rate_type`→`rate_type` |  |
| `rate_model_line_attribute` | Rate Line Attribute |  | 8 | `rate_model_entity_attribute`→`rate_model_entity_attribute`, `rate_model_line`→`rate_model_line` |  |
| `rate_model_transaction_entity` | Rate Model Context |  | 9 |  |  |

## Resource Management

10 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `resource_event` | Resource Event |  | 28 | `allocation`→`resource_allocation`, `parent`→`resource_event`, `schedule`→[`cmn_schedule`](../tables/cmn_schedule.md), `task`→[`task`](../tables/task.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_event_color` | Resource Event Color |  | 10 | `color`→`sys_report_color`, `sys_overrides`→`resource_event_color` |  |
| `resource_plan_logs` | Resource Plan Logs |  | 21 | `action_by`→[`sys_user`](../tables/sys_user.md), `parent`→`resource_plan_logs`, `resource_assignment`→`sn_plng_att_core_resource_assignment`, `resource_plan`→[`resource_plan`](../tables/resource_plan.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_report` | Resource Report |  | 16 | `allocation`→`resource_allocation`, `group`→[`sys_user_group`](../tables/sys_user_group.md), `plan`→[`resource_plan`](../tables/resource_plan.md), `task`→[`task`](../tables/task.md), `type`→`resource_event`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_report_chart` | Resource Report Chart |  | 11 |  |  |
| `resource_report_daily` | Resource Report Daily |  | 43 | `parent`→`resource_report_daily`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_report_export` | Resource Report Export |  | 7 |  |  |
| `resource_report_monthly` | Resource Report Monthly |  | 22 | `hours_month1`→`resource_report_daily`, `hours_month10`→`resource_report_daily`, `hours_month11`→`resource_report_daily`, `hours_month12`→`resource_report_daily`, `hours_month2`→`resource_report_daily`, `hours_month3`→`resource_report_daily`, `hours_month4`→`resource_report_daily`, `hours_month5`→`resource_report_daily`, `hours_month6`→`resource_report_daily`, `hours_month7`→`resource_report_daily`, `hours_month8`→`resource_report_daily`, `hours_month9`→`resource_report_daily`, `parent`→`resource_report_monthly`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_role` | Resource Role |  | 9 |  |  |
| `time_card_category_map` | Time Card Category Map |  | 8 |  |  |

## Resource Management Workspace

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_rm_ws_resource_board` | Resource Board |  | 15 | `owner`→[`sys_user`](../tables/sys_user.md) |  |

## SPM Enterprise-Wide Deployment

44 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `benefit_plan` | Benefit Plan |  | 42 | `associated_benefit`→`benefit_plan`, `currency`→`fx_currency`, `end_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `functional_currency`→`fx_currency`, `investment`→`sn_invst_pln_invst_investment`, `milestone`→[`planned_task`](../tables/planned_task.md), `partition`→`sn_spm_ewd_partition`, `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `program`→`pm_program`, `sponsor`→[`sys_user`](../tables/sys_user.md), `start_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `task`→[`task`](../tables/task.md), `top_task`→[`task`](../tables/task.md) |  |
| `benefit_plan_baseline` | Benefit Plan Baseline |  | 31 | `benefit_plan_origin`→`benefit_plan`, `currency`→`fx_currency`, `end_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `functional_currency`→`fx_currency`, `investment`→`sn_invst_pln_invst_investment`, `milestone`→[`planned_task`](../tables/planned_task.md), `partition`→`sn_spm_ewd_partition`, `planned_task_baseline`→`planned_task_baseline`, `sponsor`→[`sys_user`](../tables/sys_user.md), `start_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md) |  |
| `benefit_plan_breakdown` | Benefit Plan Breakdown |  | 22 | `benefit_plan`→`benefit_plan`, `entered_currency`→`fx_currency`, `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `investment`→`sn_invst_pln_invst_investment`, `partition`→`sn_spm_ewd_partition`, `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `program`→`pm_program`, `reference_rate`→`itfm_fx_rate`, `task`→[`task`](../tables/task.md) |  |
| `benefit_plan_breakdown_baseline` | Benefit Plan Breakdown Baseline |  | 16 | `benefit_plan_breakdown`→`benefit_plan_breakdown`, `entered_currency`→`fx_currency`, `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `partition`→`sn_spm_ewd_partition`, `planned_task_baseline`→`planned_task_baseline` |  |
| `cost_plan` | Cost Plan |  | 38 | `currency`→`fx_currency`, `end_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `functional_currency`→`fx_currency`, `funding_entity`→`sn_invst_pln_invst_funding_entity`, `investment`→`sn_invst_pln_invst_investment`, `partition`→`sn_spm_ewd_partition`, `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `product_model`→[`cmdb_model`](../tables/cmdb_model.md), `program`→`pm_program`, `resource_plan`→[`resource_plan`](../tables/resource_plan.md), `resource_type`→`resource_type_definition`, `role`→`resource_role`, `start_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `task`→[`task`](../tables/task.md), `top_task`→[`task`](../tables/task.md) |  |
| `cost_plan_baseline` | Cost Plan Baseline |  | 27 | `cost_plan`→`cost_plan`, `end_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `entered_currency`→`fx_currency`, `functional_currency`→`fx_currency`, `investment`→`sn_invst_pln_invst_investment`, `partition`→`sn_spm_ewd_partition`, `planned_task_baseline`→`planned_task_baseline`, `product_model`→[`cmdb_model`](../tables/cmdb_model.md), `resource_plan`→[`resource_plan`](../tables/resource_plan.md), `resource_type`→`resource_type_definition`, `start_fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md) |  |
| `cost_plan_breakdown` | Cost Plan Breakdown |  | 29 | `cost_plan`→`cost_plan`, `entered_currency`→`fx_currency`, `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `fx_rate`→`itfm_fx_rate`, `investment`→`sn_invst_pln_invst_investment`, `partition`→`sn_spm_ewd_partition`, `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `program`→`pm_program`, `resource_type`→`resource_type_definition`, `task`→[`task`](../tables/task.md) |  |
| `cost_plan_breakdown_baseline` | Cost Plan Breakdown Baseline |  | 17 | `cost_plan_breakdown`→`cost_plan_breakdown`, `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `partition`→`sn_spm_ewd_partition`, `planned_task_baseline`→`planned_task_baseline` |  |
| `dmn_decision` | Dmn Decision |  | 11 | `original_parent`→[`task`](../tables/task.md), `partition`→`sn_spm_ewd_partition` |  |
| [`dmn_demand`](../tables/dmn_demand.md) | Dmn Demand |  | 77 | `business_applications`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `business_capabilities`→[`cmdb_ci_business_capability`](../tables/cmdb_ci_business_capability.md), `business_unit`→[`business_unit`](../tables/business_unit.md), `change`→[`change_request`](../tables/change_request.md), `collaborators`→[`sys_user`](../tables/sys_user.md), `demand_manager`→[`sys_user`](../tables/sys_user.md), `department`→[`cmn_department`](../tables/cmn_department.md), `goal`→`goal`, `goals`→`goal`, `idea`→`idea`, `impacted_business_units`→[`business_unit`](../tables/business_unit.md), `model_id`→[`cmdb_model`](../tables/cmdb_model.md), `partition`→`sn_spm_ewd_partition`, `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `primary_goal`→`sn_gf_goal`, `primary_program`→`pm_program`, `project`→[`pm_project`](../tables/pm_project.md), `project_manager`→[`sys_user`](../tables/sys_user.md), `rate_model`→`rate_model`, `related_records`→[`task`](../tables/task.md), `software_model`→[`cmdb_software_product_model`](../tables/cmdb_software_product_model.md), `strategic_objectives`→`strategic_objective`, `submitter`→[`sys_user`](../tables/sys_user.md) | A request for new work that is assessed and ranked before it becomes a project, change or other work item. |
| `dmn_demand_baseline` | Dmn Demand Baseline |  | 23 | `dmn_demand`→[`dmn_demand`](../tables/dmn_demand.md), `dmn_demand_baseline_header`→`dmn_demand_baseline_header`, `partition`→`sn_spm_ewd_partition` |  |
| `dmn_demand_baseline_header` | Dmn Demand Baseline Header |  | 12 | `demand`→[`dmn_demand`](../tables/dmn_demand.md), `partition`→`sn_spm_ewd_partition`, `plan`→`itfm_plan_versions` |  |
| `dmn_demand_task` | Dmn Demand Task |  | 10 | `partition`→`sn_spm_ewd_partition` |  |
| `dmn_requirement` | Dmn Requirement |  | 11 | `cmdb_ci_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `owner`→[`sys_user`](../tables/sys_user.md), `partition`→`sn_spm_ewd_partition`, `source`→[`sys_user`](../tables/sys_user.md) |  |
| `fm_expense_allocation` | Fm Expense Allocation |  | 17 | `allocation_rule`→`fm_expense_allocation_rule`, `expense_line`→[`fm_expense_line`](../tables/fm_expense_line.md), `partition`→`sn_spm_ewd_partition` |  |
| `pm_m2m_portfolio_project` | Pm M2m Portfolio Project |  | 9 | `partition`→`sn_spm_ewd_partition`, `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `project`→`pm_portfolio_project` |  |
| `pm_program` | Pm Program |  | 28 | `business_unit`→[`business_unit`](../tables/business_unit.md), `department`→[`cmn_department`](../tables/cmn_department.md), `goals`→`goal`, `impacted_business_units`→[`business_unit`](../tables/business_unit.md), `partition`→`sn_spm_ewd_partition`, `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `primary_goal`→`sn_gf_goal`, `program_manager`→[`sys_user`](../tables/sys_user.md), `related_portfolios`→[`pm_portfolio`](../tables/pm_portfolio.md), `strategic_objectives`→`strategic_objective` | A group of projects. |
| `pm_program_task` | Pm Program Task |  | 6 | `partition`→`sn_spm_ewd_partition` |  |
| [`pm_project`](../tables/pm_project.md) | Pm Project |  | 73 | `business_applications`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `business_capabilities`→[`cmdb_ci_business_capability`](../tables/cmdb_ci_business_capability.md), `business_unit`→[`business_unit`](../tables/business_unit.md), `demand`→[`dmn_demand`](../tables/dmn_demand.md), `department`→[`cmn_department`](../tables/cmn_department.md), `goal`→`goal`, `goals`→`goal`, `group_resource_assignee`→[`sys_user_group`](../tables/sys_user_group.md), `impacted_business_units`→[`business_unit`](../tables/business_unit.md), `partition`→`sn_spm_ewd_partition`, `primary_goal`→`sn_gf_goal`, `primary_portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `primary_program`→`pm_program`, `proj_dynamic_category`→`dynamic_category`, `proj_type`→`project_type`, `project_manager`→[`sys_user`](../tables/sys_user.md), `rate_model`→`rate_model`, `resource_assignee`→[`sys_user`](../tables/sys_user.md), `schedule`→[`cmn_schedule`](../tables/cmn_schedule.md), `status_report`→`project_status`, `status_updated_by`→[`sys_user`](../tables/sys_user.md), `strategic_objectives`→`strategic_objective` | A project with its portfolio, business case, money and scores. |
| `pm_project_baseline` | Pm Project Baseline |  | 39 | `partition`→`sn_spm_ewd_partition`, `planned_task_baseline`→`planned_task_baseline`, `pm_project`→[`pm_project`](../tables/pm_project.md), `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `program`→`pm_program` |  |
| `pm_project_task` | Pm Project Task |  | 11 | `group_resource_assignee`→[`sys_user_group`](../tables/sys_user_group.md), `partition`→`sn_spm_ewd_partition`, `resource_assignee`→[`sys_user`](../tables/sys_user.md) |  |
| `program_status` | Program Status |  | 36 | `partition`→`sn_spm_ewd_partition`, `program`→`pm_program` |  |
| `project_action` | Project Action |  | 10 | `original_parent`→[`task`](../tables/task.md), `partition`→`sn_spm_ewd_partition` |  |
| `project_change_request` | Project Change Request |  | 11 | `original_parent`→[`task`](../tables/task.md), `partition`→`sn_spm_ewd_partition` |  |
| `project_funding` | Project Funding |  | 22 | `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `partition`→`sn_spm_ewd_partition`, `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `program`→`pm_program`, `task`→[`task`](../tables/task.md) |  |
| `project_funding_baseline` | Project Funding Baseline |  | 12 | `fiscal_period`→[`fiscal_period`](../tables/fiscal_period.md), `partition`→`sn_spm_ewd_partition`, `planned_task_baseline`→`planned_task_baseline`, `project_funding`→`project_funding` |  |
| `project_status` | Project Status |  | 49 | `partition`→`sn_spm_ewd_partition`, `project`→[`pm_project`](../tables/pm_project.md), `template`→`sn_doc_page_template` |  |
| `project_timecard_exception` | Project Timecard Exception |  | 11 | `partition`→`sn_spm_ewd_partition`, `project`→[`pm_project`](../tables/pm_project.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `requested_allocation` | Requested Allocation |  | 16 | `partition`→`sn_spm_ewd_partition`, `resource_plan`→[`resource_plan`](../tables/resource_plan.md) |  |
| `requested_allocation_daily` | Requested Allocation Daily |  | 17 | `cost_rate_line`→`rate_model_line`, `partition`→`sn_spm_ewd_partition`, `requested_allocation`→`requested_allocation` |  |
| `resource_aggregate_daily` | Resource Aggregate Daily |  | 14 | `partition`→`sn_spm_ewd_partition`, `task`→[`task`](../tables/task.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_aggregate_monthly` | Resource Aggregate Monthly |  | 16 | `partition`→`sn_spm_ewd_partition`, `task`→[`task`](../tables/task.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_aggregate_weekly` | Resource Aggregate Weekly |  | 16 | `partition`→`sn_spm_ewd_partition`, `task`→[`task`](../tables/task.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_allocation` | Resource Allocation |  | 31 | `group_resource`→[`sys_user_group`](../tables/sys_user_group.md), `partition`→`sn_spm_ewd_partition`, `resource_assignment`→`sn_plng_att_core_resource_assignment`, `resource_plan`→[`resource_plan`](../tables/resource_plan.md), `role`→`resource_role`, `skill`→[`cmn_skill`](../tables/cmn_skill.md), `task`→[`task`](../tables/task.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `resource_allocation_daily` | Resource Allocation Daily |  | 32 | `actual_cost_rate_line`→`rate_model_line`, `allocated_cost_rate_line`→`rate_model_line`, `allocation`→`resource_allocation`, `partition`→`sn_spm_ewd_partition`, `task`→[`task`](../tables/task.md), `time_card_list`→[`time_card`](../tables/time_card.md), `top_task`→[`planned_task`](../tables/planned_task.md), `user`→[`sys_user`](../tables/sys_user.md), `user_event`→`user_calendar_event` |  |
| [`resource_plan`](../tables/resource_plan.md) | Resource Plan |  | 56 | `allocated_members_list`→[`sys_user`](../tables/sys_user.md), `group_resource`→[`sys_user_group`](../tables/sys_user_group.md), `members_list`→[`sys_user`](../tables/sys_user.md), `partition`→`sn_spm_ewd_partition`, `planned_schedule`→[`cmn_schedule`](../tables/cmn_schedule.md), `portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `program`→`pm_program`, `rate_model`→`rate_model`, `role`→`resource_role`, `skills`→[`cmn_skill`](../tables/cmn_skill.md), `task`→[`task`](../tables/task.md), `top_task`→[`planned_task`](../tables/planned_task.md), `user_resource`→[`sys_user`](../tables/sys_user.md) | A request for people to work on a project, demand or daily operations, with planned, confirmed and actual hours and cost. |
| `ridac_m2m` | Ridac M2m |  | 19 | `dmn_decision`→`dmn_decision`, `from_task`→[`task`](../tables/task.md), `issue`→`issue`, `partition`→`sn_spm_ewd_partition`, `project_action`→`project_action`, `project_change_request`→`project_change_request`, `risk`→`risk`, `to_task`→[`task`](../tables/task.md) |  |
| `sn_spm_ewd_entity_type` | EWD Entity type |  | 16 | `dynamic_category`→`dynamic_category`, `form_view`→`sys_ui_view`, `form_view_rule`→`sysrule_view`, `workspace_view_rule`→`sysrule_view_workspace` |  |
| `sn_spm_ewd_partition` | Partition |  | 8 | `partition_role`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `sn_spm_ewd_partition_dashboard` | Partition Dashboard |  | 8 | `dashboard`→`par_dashboard`, `partition`→`sn_spm_ewd_partition` |  |
| `sn_spm_ewd_partition_field_config` | Partition field configuration |  | 13 |  |  |
| `sn_spm_ewd_partitioned_table` | Partitioned table |  | 10 | `partition`→`sn_spm_ewd_partition` |  |
| [`time_card`](../tables/time_card.md) | Time Card |  | 33 | `approved_by`→[`sys_user`](../tables/sys_user.md), `approver_list`→[`sys_user`](../tables/sys_user.md), `partition`→`sn_spm_ewd_partition`, `project_time_category`→`project_time_category`, `rate_type`→`rate_type`, `resource_assignment`→`sn_plng_att_core_resource_assignment`, `resource_plan`→[`resource_plan`](../tables/resource_plan.md), `task`→[`task`](../tables/task.md), `time_sheet`→`time_sheet`, `top_task`→[`planned_task`](../tables/planned_task.md), `user`→[`sys_user`](../tables/sys_user.md) | Hours a person worked on a task in a week. |
| `time_card_daily` | Time Card Daily |  | 9 | `partition`→`sn_spm_ewd_partition`, `time_card`→[`time_card`](../tables/time_card.md) |  |

## SPM Planning Attributes Core

8 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_plng_att_core_capacity_generation_run_log` | Capacity generation run log |  | 10 |  |  |
| `sn_plng_att_core_cpaam_capacity` | Attribute Aggregate Monthly Capacity |  | 11 | `combination`→`sn_plng_att_core_cpaam_combination` |  |
| `sn_plng_att_core_cpaam_combination` | Attribute Aggregate Combination |  | 13 | `group_resource`→[`sys_user_group`](../tables/sys_user_group.md), `role`→`resource_role`, `skill`→[`cmn_skill`](../tables/cmn_skill.md) |  |
| `sn_plng_att_core_cpaam_effort` | Attribute Aggregate Monthly Effort |  | 12 | `combination`→`sn_plng_att_core_cpaam_combination`, `task`→[`task`](../tables/task.md) |  |
| `sn_plng_att_core_doc_page` | Doc page |  | 15 | `parent`→`sn_plng_att_core_doc_page`, `task`→[`task`](../tables/task.md) |  |
| `sn_plng_att_core_planning_attribute` | Planning attribute |  | 16 |  |  |
| `sn_plng_att_core_planning_attribute_col_config` | Planning attribute column configuration |  | 9 | `planning_attribute`→`sn_plng_att_core_planning_attribute` |  |
| `sn_plng_att_core_resource_assignment` | Resource assignment |  | 40 | `group_resource`→[`sys_user_group`](../tables/sys_user_group.md), `parent`→`sn_plng_att_core_resource_assignment`, `partition`→`sn_spm_ewd_partition`, `planned_schedule`→[`cmn_schedule`](../tables/cmn_schedule.md), `rate_model`→`rate_model`, `resource_allocation`→`resource_allocation`, `resource_plan`→[`resource_plan`](../tables/resource_plan.md), `role`→`resource_role`, `skill`→[`cmn_skill`](../tables/cmn_skill.md), `task`→[`task`](../tables/task.md), `top_task`→[`planned_task`](../tables/planned_task.md), `user_resource`→[`sys_user`](../tables/sys_user.md) |  |

## Time Card Management

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `time_sheet` | Time Sheet |  | 20 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `time_sheet_policy` | Time Sheet Policy |  | 23 | `default_rate_type`→`rate_type`, `sys_overrides`→`time_sheet_policy` |  |

## Timeline Visualization

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `roadmap_page` | Timeline Visualization | [`sys_metadata`](../tables/sys_metadata.md) | 32 |  |  |
| `roadmap_user_page` | Personalize Timeline | `roadmap_page` | 2 | `roadmap`→`roadmap_page`, `user`→[`sys_user`](../tables/sys_user.md) |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
