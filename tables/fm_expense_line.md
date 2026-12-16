---
table: fm_expense_line
label: "Expense Line"
extends: null
ancestors: []
group: asset
display_field: number
release: brazil
kind: table
availability: plugin (Expense Line)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/expense-line/c_ExpenseLine.html
  - https://www.servicenow.com/docs/r/it-service-management/expense-line/r_InstalledWithExpenseLine.html
  - https://www.servicenow.com/docs/r/it-service-management/expense-line/c_CreateExpenseLinesAutomatically.html
  - https://www.servicenow.com/docs/r/it-service-management/expense-line/c_ExpenseLinesAndAllocations.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/expense-line-fields-eam.html
  - https://www.servicenow.com/docs/r/it-business-management/time-card-management/c_ManageCosts.html
  - https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
---

# Expense Line [`fm_expense_line`]

> **Plugin table:** created by the **[Expense Line](../plugins/project-and-financial-management.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One cost on one date, linked to what caused it: an asset, CI, contract, task or user. Use it for cost over time by cost center.

- Table name: `fm_expense_line`  |  Label: Expense Line  |  Release: Brazil
- Class chain: `fm_expense_line`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `fm_expense_line`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `amount` | Amount | currency |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Amount of the cost. Credits are negative, so a plain sum gives the net cost. |
| `asset` | Asset | reference | `alm_asset` | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Asset that caused the cost. Set from the source record when possible. |
| `base_expense` | Base expense | reference | `fm_expense_line` | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | First expense in a chain of derived expenses. Empty on original expenses. |
| `category` | Category | string (choice) |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Hardware, software or labor. |
| `ci` | Configuration Item | reference | `cmdb_ci` | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | CI that caused the cost. One expense can have both an asset and its CI. |
| `contract` | Contract | reference | `ast_contract` | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Contract that caused the cost. Use it to compare booked cost with contract value. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Cost center charged. Use this instead of the asset's present cost center for past periods. |
| `cost_id` | Cost ID | document_id |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Cost record, such as a rate card cost, that created this expense. Its table is in cost_table. |
| `cost_plan` | Cost plan | reference | `cost_plan` | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Planned cost that this expense counts against. |
| `cost_table` | Cost table | table_name |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Table of the record in cost_id. |
| `date` | Date | glide_date |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Day of the expense. Use it for periods; process_date only shows when processing ran. |
| `expense_type` | Expense type | string (choice) |  | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Capital or operating cost. New lines are opex by default, so check the source. |
| `fixed_asset` | Fixed asset | reference | `alm_fixed_assets` | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Accounting asset that groups the asset named on this line. |
| `inherited` | Inherited | boolean |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | True when the cost is inherited from another line. Exclude these rows to avoid double counting. |
| `investment` | Investment | reference | `sn_invst_pln_invst_investment` | instance, plugin: [Financials Core](../plugins/project-and-financial-management.md) | Investment in planning that the cost belongs to. |
| `month` | Month | string |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Year and month of the date as text, such as 2026-03. Handy for grouping. |
| `number` | Number | string |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Number of the expense line. |
| `parent` | Parent | reference | `fm_expense_line` | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Expense line this one is linked to when inherited is true. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | instance, plugin: [SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md) | Technical partition for access rules. Set by the system. |
| `process_date` | Process date | glide_date_time |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | When the line was processed. Not the date of the cost. |
| `rate_card` | Rate Card | reference | `fm_rate_card` | instance, plugin: [Cost Management](../plugins/project-and-financial-management.md) | Rate card that created the cost. Empty for costs that come straight from an asset. |
| `rate_type` | Rate type | reference | `rate_type` | instance, plugin: [Cost Management](../plugins/project-and-financial-management.md) | Kind of rate on the rate card. |
| `recalled` | Recalled | boolean |  | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | True when the expense was taken back (inferred). Check these rows before adding them up. |
| `resource_type` | Cost type | reference | `resource_type_definition` | instance, plugin: [PPM Standard](../plugins/project-and-financial-management.md) | Kind of cost, linked to a resource type definition. The label is Cost type. |
| `short_description` | Short description | string |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | One-line text about the expense. |
| `source_id` | Source ID | document_id |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Record that caused the cost, from any table. Its table is in source_table. |
| `source_table` | Source table | table_name |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Table of the record in source_id. Filter on it before you join. |
| `state` | State | string (choice) |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Whether allocation has run. Pending lines are still costs. |
| `summary_type` | Summary type | string (choice) |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Purpose of the cost: run, grow or transform the business. |
| `task` | Task | reference | `task` | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Task that caused the cost, such as a change or project task. |
| `time_card` | Time card | reference | `time_card` | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Time card behind a labor cost. |
| `type` | Type | string (choice) |  | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | One-time or recurring cost. Every posting of a recurring cost has its own row. |
| `user` | User | reference | `sys_user` | instance, plugin: [Expense Line](../plugins/project-and-financial-management.md) | Person the cost was charged to. |

## Inherited columns available on `fm_expense_line`

These come from parent classes (or are platform system fields) and can be queried directly on `fm_expense_line`.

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

### Choice values for `fm_expense_line.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `hardware` | hardware |
| `labor` | Labor |
| `software` | software |

### Choice values for `fm_expense_line.expense_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `capex` | Capex |
| `opex` | Opex |

### Choice values for `fm_expense_line.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `pending` | Pending |
| `processed` | Processed |

### Choice values for `fm_expense_line.summary_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `grow_business` | Grow Business |
| `run_business` | Run Business |
| `transform_business` | Transform Business |

### Choice values for `fm_expense_line.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `one-time` | One-time |
| `recurring` | Recurring |

## Outgoing references from `fm_expense_line` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `asset` | `alm_asset` | `asset.display_name` |
| `base_expense` | `fm_expense_line` | `base_expense.number` |
| `ci` | `cmdb_ci` | `ci.name` |
| `contract` | `ast_contract` | `contract.vendor_contract` |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `cost_plan` | `cost_plan` | `cost_plan.?` |
| `fixed_asset` | `alm_fixed_assets` | `fixed_asset.?` |
| `investment` | `sn_invst_pln_invst_investment` | `investment.?` |
| `parent` | `fm_expense_line` | `parent.number` |
| `partition` | `sn_spm_ewd_partition` | `partition.?` |
| `rate_card` | `fm_rate_card` | `rate_card.?` |
| `rate_type` | `rate_type` | `rate_type.?` |
| `resource_type` | `resource_type_definition` | `resource_type.?` |
| `task` | `task` | `task.number` |
| `time_card` | `time_card` | `time_card.week_starts_on` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `fm_expense_line` or its parents)

| From table | Column | Points at |
|---|---|---|
| `fm_expense_line` | `base_expense` | `fm_expense_line` |
| `fm_expense_line` | `parent` | `fm_expense_line` |

## Related tables and join paths

- `cmn_cost_center` — via fm_expense_line.cost_center -> cmn_cost_center. Who was charged
- `alm_asset` — via fm_expense_line.asset -> alm_asset. Asset behind the cost
- `cmdb_ci` — via fm_expense_line.ci -> cmdb_ci. CI behind the cost
- `ast_contract` — via fm_expense_line.contract -> ast_contract. Contract behind the cost
- `task` — via fm_expense_line.task -> task. Work behind the cost
- `sys_user` — via fm_expense_line.user -> sys_user. Person charged
- `fm_expense_line` — via fm_expense_line.parent -> fm_expense_line. Line it was inherited from
- `fm_expense_allocation` — via fm_expense_allocation.expense_line -> fm_expense_line. How the cost is split

## Notes for models

- source_id can point to any table named in source_table. The columns asset, ci, contract, task, user and cost_center are filled from that source, so join on them when you can.
- Double counting, case 1: rows with inherited = true repeat a cost from another line. Use inherited = false for totals.
- Double counting, case 2: a new asset creates a line from its cost. Do not add alm_asset.cost or purchase order totals to expense lines.
- Double counting, case 3: fm_expense_allocation splits a line among users, groups or departments. Sum lines or allocations, not both.
- Double counting, case 4: one line can have asset, ci and contract filled together. Sums by asset and sums by contract overlap.
- Rate cards and distribution costs create new lines each month. Compare them with yearly_cost on the contract only over a full year.
- cost_center can be empty. For those rows you can fall back to the cost center of the asset, but that is the owner today, not on the date of the cost.
- Labor costs come from approved project time cards or from closed tasks with a rate card.
- state = pending means allocation has not run. It does not mean the cost is unconfirmed.
- Money columns are standard currency fields. Each stores the amount as entered, its currency code and a converted value in the system's reference currency. Reports and exports normally show the session currency of the user, so run them as one user and state the currency. The conversion is made when the value is saved, so old values keep their old rate (inferred).
- The checked instance has 2692 lines.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/expense-line/c_ExpenseLine.html
- https://www.servicenow.com/docs/r/it-service-management/expense-line/r_InstalledWithExpenseLine.html
- https://www.servicenow.com/docs/r/it-service-management/expense-line/c_CreateExpenseLinesAutomatically.html
- https://www.servicenow.com/docs/r/it-service-management/expense-line/c_ExpenseLinesAndAllocations.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/expense-line-fields-eam.html
- https://www.servicenow.com/docs/r/it-business-management/time-card-management/c_ManageCosts.html
- https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
