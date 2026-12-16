---
table: dmn_demand
label: "Dmn Demand"
extends: null
ancestors: []
group: portfolio
display_field: null
release: brazil
kind: table
availability: plugin (SPM Enterprise-Wide Deployment)
sources:
  - https://www.servicenow.com/docs/r/it-business-management/strategic-planning/demand-form-dw.html
  - https://www.servicenow.com/docs/r/it-business-management/demand-management/r_DemandManagementProcessFlow.html
  - https://www.servicenow.com/docs/r/it-business-management/demand-management/reset-demand-to-draft-state.html
  - https://www.servicenow.com/docs/r/it-business-management/components-installed-with-ewd.html
---

# Dmn Demand [`dmn_demand`]

> **Plugin table:** created by the **[SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md)** plugin; not on a base instance.

**TL;DR:** A request for new work that is assessed and ranked before it becomes a project, change or other work item.

- Table name: `dmn_demand`  |  Label: Dmn Demand  |  Release: Brazil
- Class chain: `dmn_demand`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `dmn_demand`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `apm_idea_action` | Action | reference | `apm_idea_action` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Enterprise Architecture action linked to the demand (inferred from the reference). |
| `approved_end_date` | Approved end date | glide_date |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Approved end, agreed after the demand was ranked. Copied to the project. |
| `approved_start_date` | Approved start date | glide_date |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Approved start, agreed after the demand was ranked. Copied to the project. |
| `assessment_required` | Assessment Required | boolean |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | True if stakeholders must assess the demand. |
| `assumptions` | Assumptions | html |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Assumptions behind the scope and estimates. |
| `barriers` | Barriers | html |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | What could stop the demand. |
| `business_applications` | Impacted Business Applications | glide_list | `cmdb_ci_business_app` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Business applications the demand affects. List of sys_ids. |
| `business_capabilities` | Business Capabilities | glide_list | `cmdb_ci_business_capability` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Business capabilities the demand supports. List of sys_ids. |
| `business_case` | Business case | html |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Reasons for the demand. |
| `business_unit` | Business Unit | reference | `business_unit` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Business unit of the person who submitted the demand. |
| `calculation_type` | Project calculation | string (choice) |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Whether task dates of the later project are calculated automatically or by hand. |
| `capital_budget` | Capital budget | currency |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Approved capital budget, summed over all fiscal years. |
| `capital_outlay` | Capital expense | currency |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Planned capital expense. Compare with capital_budget. |
| `category` | Category | string (choice) |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Strategic demands become projects or stories. Operational ones become changes or defects. |
| `change` | Change | reference | `change_request` | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Change request created from the demand. |
| `close_demand` | Close Demand | string (choice) |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | When the demand closes by itself: on creation or on closure of the project. |
| `collaborators` | Collaborators | glide_list | `sys_user` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | People who may also edit the demand. List of sys_ids. |
| `demand` | Demand | composite_field |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Technical combined display field. Not a link to another demand. |
| `demand_actual_cost` | Demand Actual Cost | currency |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Cost so far, calculated from approved time cards. |
| `demand_actual_effort` | Demand Actual Effort | glide_duration |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Time spent so far, taken from approved time cards. |
| `demand_manager` | Demand manager | reference | `sys_user` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Person who manages the demand. |
| `department` | Department | reference | `cmn_department` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Department of the demand, by default that of the submitter. |
| `discount_rate` | Discount Rate % | decimal |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Interest rate in percent used for the net present value. |
| `enablers` | Enablers | html |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | What helps the demand succeed. |
| `expected_risk` | Risk Level | string (choice) |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Expected risk level, chosen from a list. See score_risk for the scored value. |
| `expected_roi` | ROI % | decimal |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Expected return in percent, based on total cost and financial return. |
| `expense_type` | Expense type | string (choice) |  | instance, plugin: [SPM Planning Attributes Core](../plugins/project-and-financial-management.md) | Main kind of expense, capital or operating. |
| `financial_benefit` | Financial benefit | currency |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Expected gain in money before cost is deducted. |
| `financial_return` | Financial return | currency |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Expected gain after cost, worked out from benefit and total cost. |
| `goal` | Goal | reference | `goal` | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Single goal, in another table than primary_goal. See also goals. |
| `goals` | Goals | glide_list | `goal` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Goals the demand supports. List of sys_ids. |
| `idea` | Idea | reference | `idea` | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Idea the demand was created from. |
| `impacted_business_units` | Impacted Business Units | glide_list | `business_unit` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Business units that feel the effect of the demand. List of sys_ids. |
| `in_scope` | In scope | html |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | What the demand covers. |
| `investment_class` | Investment Class | string (choice) |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Whether the money keeps the business running or changes it. |
| `investment_type` | Investment Type | string (choice) |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Main purpose of the investment. |
| `irr_value` | Internal rate of return % | decimal |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Interest rate in percent at which the net present value is zero. |
| `labor_costs` | Labor costs | currency |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Expected cost of labor. |
| `model_id` | Model ID | reference | `cmdb_model` | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Product model the demand is about. |
| `npv_value` | Net present value | currency |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Value today of the expected future cash flows. |
| `operational_budget` | Operating budget | currency |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Approved operating budget, summed over all fiscal years. |
| `operational_outlay` | Operating expense | currency |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Planned operating expense. Compare with operational_budget. |
| `other_costs` | Other costs | currency |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Expected cost apart from labor. |
| `out_of_scope` | Out of scope | html |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | What the demand does not cover. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | instance, plugin: [SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md) | Data partition that decides who may see the row. Set by the system. |
| `portfolio` | Portfolio | reference | `pm_portfolio` | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Portfolio the demand belongs to. |
| `primary_goal` | Primary goal | reference | `sn_gf_goal` | instance, plugin: [Goal Framework](../plugins/project-and-financial-management.md) | Most important goal, in the table sn_gf_goal. |
| `primary_program` | Program | reference | `pm_program` | instance, plugin: [Program Management](../plugins/project-and-financial-management.md) | Program the demand belongs to. |
| `project` | Project | reference | `pm_project` | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Project created from the demand. Empty if none exists yet. |
| `project_manager` | Project Manager | reference | `sys_user` | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Manager of the project that comes from the demand. |
| `rate_model` | Rate Model | reference | `rate_model` | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Rates used to turn hours into cost. |
| `related_records` | Related Records | glide_list | `task` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Other tickets linked to the demand, such as changes, problems or projects. List of sys_ids. |
| `requested_by` | Planned end date | glide_date |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Planned end date. Despite the name it holds a date, not a person. |
| `resource_allocated_cost` | Resource allocated cost | currency |  | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Cost of the people confirmed for the demand. |
| `resource_planned_cost` | Resource planned cost | currency |  | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Cost of the people planned for the demand. |
| `risk_of_not_performing` | Risk of not performing | html |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | What could go wrong if the demand is refused. |
| `risk_of_performing` | Risk of performing | html |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | What could go wrong if the demand is done. |
| `score` | Score | decimal |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Total demand score. High risk or size lowers it. |
| `score_cost` | Cost | decimal |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Part of the score for cost. |
| `score_risk` | Risk | decimal |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Part of the score for risk, from the assessment. |
| `score_size` | Size | decimal |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Part of the score for size, from the assessment. |
| `score_strategic_allignment` | Strategic Alignment | decimal |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Part of the score for strategic fit. The column name is misspelled in the system. |
| `score_value` | Value | decimal |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Part of the score for business value. |
| `size` | T-Shirt size | string (choice) |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Rough size of the demand, from small to extra extra large. |
| `software_model` | Software Model | reference | `cmdb_software_product_model` | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Software model the demand is about. |
| `stage` | Stage | decoration |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Technical display field for the stage. |
| `start_date` | Planned start date | glide_date |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Planned start date. The planned end is in requested_by. |
| `strategic_objectives` | Strategies | glide_list | `strategic_objective` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Strategies the demand supports. List of sys_ids. |
| `submitted_date` | Submitted on | glide_date |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Day the demand was submitted. |
| `submitter` | Submitted by | reference | `sys_user` | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Person who submitted the demand. |
| `total_costs` | Total planned cost | currency |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | Planned capital and operating expense together. |
| `type` | Type | string (choice) |  | instance, plugin: [Demand Management](../plugins/project-and-financial-management.md) | What the demand will become, such as a project or change. Choices depend on the category. |
| `visited_state` | Visited States | string |  | instance, plugin: [Demand Core](../plugins/project-and-financial-management.md) | Technical list of states the demand has already passed. |

## Inherited columns available on `dmn_demand`

These come from parent classes (or are platform system fields) and can be queried directly on `dmn_demand`.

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

### Choice values for `dmn_demand.calculation_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NULL_OVERRIDE` | -- None -- |

### Choice values for `dmn_demand.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `strategic` | Strategic |
| `operational` | Operational |

### Choice values for `dmn_demand.expected_risk`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `critical` | Critical |
| `high` | High |
| `moderate` | Moderate |
| `low` | Low |
| `planning` | Planning |

### Choice values for `dmn_demand.expense_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `capex` | Capex |
| `opex` | Opex |

### Choice values for `dmn_demand.size`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `small` | S - Small |
| `medium` | M - Medium |
| `large` | L - Large |
| `xlarge` | XL - Extra Large |
| `xxlarge` | XXL - Extra Extra Large |

## Outgoing references from `dmn_demand` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `apm_idea_action` | `apm_idea_action` | `apm_idea_action.?` |
| `business_applications` | `cmdb_ci_business_app` | comma-separated sys_ids; split then join |
| `business_capabilities` | `cmdb_ci_business_capability` | comma-separated sys_ids; split then join |
| `business_unit` | `business_unit` | `business_unit.name` |
| `change` | `change_request` | `change.number` |
| `collaborators` | `sys_user` | comma-separated sys_ids; split then join |
| `demand_manager` | `sys_user` | `demand_manager.name` |
| `department` | `cmn_department` | `department.name` |
| `goal` | `goal` | `goal.?` |
| `goals` | `goal` | comma-separated sys_ids; split then join |
| `idea` | `idea` | `idea.?` |
| `impacted_business_units` | `business_unit` | comma-separated sys_ids; split then join |
| `model_id` | `cmdb_model` | `model_id.display_name` |
| `partition` | `sn_spm_ewd_partition` | `partition.?` |
| `portfolio` | `pm_portfolio` | `portfolio.name` |
| `primary_goal` | `sn_gf_goal` | `primary_goal.?` |
| `primary_program` | `pm_program` | `primary_program.?` |
| `project` | `pm_project` | `project.?` |
| `project_manager` | `sys_user` | `project_manager.name` |
| `rate_model` | `rate_model` | `rate_model.?` |
| `related_records` | `task` | comma-separated sys_ids; split then join |
| `software_model` | `cmdb_software_product_model` | `software_model.display_name` |
| `strategic_objectives` | `strategic_objective` | comma-separated sys_ids; split then join |
| `submitter` | `sys_user` | `submitter.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `dmn_demand` or its parents)

| From table | Column | Points at |
|---|---|---|
| `pm_project` | `demand` | `dmn_demand` |

## Related tables and join paths

- `pm_project` — via dmn_demand.project -> pm_project. Project created from it
- `pm_portfolio` — via dmn_demand.portfolio -> pm_portfolio. Portfolio
- `sys_user` — via dmn_demand.submitter -> sys_user. Person who asked for it
- `cmdb_ci_business_app` — via dmn_demand.business_applications -> cmdb_ci_business_app. Applications affected (list)
- `change_request` — via dmn_demand.change -> change_request. Change created from it

## Notes for models

- Incomplete on the checked instance: the table has no parent table and lacks basic columns such as number, short_description and state, although a choice list for state exists. The instance seems to hold only part of the structure. Normally a demand extends task (general platform knowledge, inferred; the docs pages read do not say so). Check sys_db_object (super_class) and sys_dictionary on your own instance before you write a query.
- The state choice list has 1 Draft, 2 Submitted, 3 Screening, -4 Qualified, 8 Approved, 9 Completed, 10 Deferred, 5 Incomplete, 7 Rejected.
- requested_by is the planned end date, not a person. The person who submitted the demand is in submitter.
- A demand can keep its own cost after it became a project (inferred). Do not add both together.
- If data partitions are set up, rows can be hidden, even from administrators.
- The checked instance has 19 rows.
- Instance check: plugin: Not on a base instance; created by the SPM Enterprise-Wide Deployment plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-business-management/strategic-planning/demand-form-dw.html
- https://www.servicenow.com/docs/r/it-business-management/demand-management/r_DemandManagementProcessFlow.html
- https://www.servicenow.com/docs/r/it-business-management/demand-management/reset-demand-to-draft-state.html
- https://www.servicenow.com/docs/r/it-business-management/components-installed-with-ewd.html
