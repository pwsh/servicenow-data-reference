---
table: pm_portfolio
label: "Portfolio"
extends: null
ancestors: []
group: portfolio
display_field: name
release: brazil
kind: table
availability: plugin (Project Management)
sources:
  - https://www.servicenow.com/docs/r/it-business-management/portfolio-management/t_CreateAPortfolio.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-application-form.html
---

# Portfolio [`pm_portfolio`]

> **Plugin table:** created by the **[Project Management](../plugins/project-and-financial-management.md)** plugin; not on a base instance.

**TL;DR:** A group of projects, programs and demands managed together. Business applications can also belong to a portfolio.

- Table name: `pm_portfolio`  |  Label: Portfolio  |  Release: Brazil
- Class chain: `pm_portfolio`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `pm_portfolio`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Portfolio Management](../plugins/project-and-financial-management.md) | False if the portfolio is no longer used. |
| `business_unit` | Business Unit | reference | `business_unit` | instance, plugin: [Portfolio Management](../plugins/project-and-financial-management.md) | Business unit the portfolio belongs to. |
| `category` | Category | string (choice) |  | instance, plugin: [Portfolio Management](../plugins/project-and-financial-management.md) | Purpose of the investment: transform, grow or run the business. |
| `department` | Department | reference | `cmn_department` | instance, plugin: [Portfolio Management](../plugins/project-and-financial-management.md) | Department the portfolio belongs to. |
| `description` | Description | string |  | instance, plugin: [Portfolio Management](../plugins/project-and-financial-management.md) | Text about the content of the portfolio. |
| `name` | Name | string |  | instance, plugin: [Portfolio Management](../plugins/project-and-financial-management.md) | Name of the portfolio. |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | instance, plugin: [SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md) | Data partition that decides who may see the row. Set by the system. |
| `portfolio_manager` | Portfolio manager | reference | `sys_user` | instance, plugin: [Project Portfolio Suite](../plugins/project-and-financial-management.md) | Person who manages the portfolio. |
| `state` | State | string (choice) |  | instance, plugin: [Portfolio Management](../plugins/project-and-financial-management.md) | Planning stage of the portfolio. |

## Inherited columns available on `pm_portfolio`

These come from parent classes (or are platform system fields) and can be queried directly on `pm_portfolio`.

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

### Choice values for `pm_portfolio.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `ttb` | Transform business |
| `gtb` | Grow business |
| `rtb` | Run business |

### Choice values for `pm_portfolio.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `define` | Define |
| `analyse` | Analyze |
| `approve` | Approve |
| `charter` | Charter |

## Outgoing references from `pm_portfolio` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `business_unit` | `business_unit` | `business_unit.name` |
| `department` | `cmn_department` | `department.name` |
| `partition` | `sn_spm_ewd_partition` | `partition.?` |
| `portfolio_manager` | `sys_user` | `portfolio_manager.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `pm_portfolio` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_business_app` | `portfolio` | `pm_portfolio` |
| `dmn_demand` | `portfolio` | `pm_portfolio` |
| `planned_task` | `top_portfolio` | `pm_portfolio` |
| `pm_project` | `primary_portfolio` | `pm_portfolio` |
| `resource_plan` | `portfolio` | `pm_portfolio` |

## Related tables and join paths

- `pm_project` — via pm_project.primary_portfolio -> pm_portfolio. Projects
- `dmn_demand` — via dmn_demand.portfolio -> pm_portfolio. Demands
- `cmdb_ci_business_app` — via cmdb_ci_business_app.portfolio -> pm_portfolio. Applications
- `sys_user` — via pm_portfolio.portfolio_manager -> sys_user. Manager

## Notes for models

- Totals are not stored here. Add them up from the projects and demands that point to the portfolio.
- A project has one main portfolio but can belong to more, so portfolio totals can differ from lists on the form.
- The checked instance has no rows.
- Instance check: plugin: Not on a base instance; created by the Project Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-business-management/portfolio-management/t_CreateAPortfolio.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-application-form.html
