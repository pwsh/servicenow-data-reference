---
plugin: grc-profile-dependencies
title: "GRC: GRC Profile Dependencies"
plugin_id: "com.snc.grc_profile_dep"
kind: plugin
labels: ["Planned Task", "Planned Task_v2", "GRC Profile Dependencies"]
export: instance-grc
release: brazil
doc_type: plugin
---

# GRC: GRC Profile Dependencies

A helper plugin that installs the platform plugins the GRC Profiles application (the shared entity and issue base for Risk, Compliance and Audit) needs. On the PDI the only structure that showed up in the export is planned_task, a task table with scheduling fields. The GRC application tables themselves are not on the checked instance.

## What it adds

- planned_task (Planned Task) extends task and adds duration, effort, cost, WBS, milestone, dependency and rollup fields for multi-stage planned work. Planned Task_v2 adds most of the scheduling columns and a composite Task display field.
- Per the docs the Planned Task plugin cannot be activated on its own: it normally comes with the Project Management plugin. That GRC dependencies pulled it in is observed on the PDI; why it does is inferred.
- The GRC Profile Dependencies package added no column to a curated table.

## Install and dependencies

- Name: GRC: GRC Profile Dependencies (`com.snc.grc_profile_dep`)
- Kind: plugin
- Checked in export `instance-grc`. The installer recorded: GRC: GRC Profile Dependencies (com.snc.grc_profile_dep).
- Installed with it: com.snc.grc.common; com.snc.planned_task_v2; com.glide.sg; com.glide.sg.agent_native_client
- Packages (`sys_package` names used in `plugin` tags): Planned Task, Planned Task_v2, GRC Profile Dependencies
- Requires:
  - From the instance catalog (v_plugin, taken after the SIR install): com.snc.grc_profile_dep declares com.snc.grc.common, com.snc.planned_task_v2, com.glide.sg and com.glide.sg.agent_native_client as required plugins. So planned_task (Planned Task / Planned Task_v2) comes from this install.

## License

The GRC applications (Risk, Policy and Compliance, Audit) need their own subscriptions in production. Dependencies load on a PDI.

## On the developer instance (PDI)

- Installed on the Brazil Patch 2 PDI.
- This plugin brought no GRC application tables. GRC: Business Impact Analysis (sn_bia), installed later, added some sn_grc_* tables for approvals and workspaces; the Risk and Compliance applications (sn_risk_*, sn_compliance_*) have not been installed.
- From the instance catalog (v_plugin, taken after the SIR install): planned_task is attributed to this install with confidence, because com.snc.grc_profile_dep requires com.snc.planned_task_v2. The overlap with the SIR install does not affect it.
- From the instance catalog (v_plugin, taken after the SIR install): GRC: Risk Management Dependencies (com.snc.grc_risk_dep, which requires grc_profile_dep and com.snc.risk_asmt) is also active on the instance. It is not known whether it was installed on purpose or alongside; it added nothing in the export's scope.
- From the instance table catalog (8,747 tables, after the SIR dependencies, before BIA): no sn_grc_*, sn_compliance_* or sn_risk_* table existed.

> **Inventory caveat for `instance-grc`:** The Security Incident Response Dependencies install may already have been running while this export was taken. The instance catalog shows com.snc.grc_profile_dep requires com.snc.planned_task_v2, so planned_task belongs to this install.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`planned_task`](../tables/planned_task.md) | A task with a planned start, end, duration, effort and cost, arranged in a parent-child tree. | Users in project or GRC task forms, plus the scheduling business rules that roll up dates and percent complete. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`planned_task`](../tables/planned_task.md) | Planned Task | [`task`](../tables/task.md) | yes | Planned Task, extends task. Adds time, effort, cost, WBS, milestone, critical-path and dependency fields for planned work arranged in a tree. Dates and percent complete of a parent are rolled up from its children by business rules. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [grc-profile-dependencies-catalog.md](grc-profile-dependencies-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Planned Task | 4 | 93 | [`planned_task`](../tables/planned_task.md) |
| Planned Task_v2 | 11 | 135 |  |

## Columns added to existing tables

_None found._

## Choices added

### `planned_task.calculation_type`

| Value | Label |
|---|---|
| `automatic` | Automatic |
| `manual` | Manual |

### `planned_task.status`

| Value | Label |
|---|---|
| `green` | Green |
| `no_status` | No status |
| `red` | Red |
| `yellow` | Yellow |

### `planned_task.time_constraint`

| Value | Label |
|---|---|
| `asap` | Start ASAP |
| `snet` | Start no earlier than |
| `snlt` | Start no later than |
| `start_on` | Start on specific date |

## Columns of the new tables

### [`planned_task`](../tables/planned_task.md) Planned Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `allow_dates_outside_schedule` | Allow dates outside schedule | boolean |  | If true, the task may start or end outside the working hours of its schedule. |
| `budget_cost` | Budget cost | currency |  | Budgeted amount or first cost estimate. |
| `calculation_type` | Calculation | string |  | Whether dates and duration are calculated by the planning engine or entered by hand. |
| `capex_cost` | Planned capital | currency |  | Planned capital expenditure. |
| `constraint_date` | Constraint date | glide_date_time |  | Date used by time_constraint to fix or limit the start. |
| `cost` | Total planned cost | currency |  | Total planned cost; rolled up from child tasks when roll-up is on. |
| `critical_path` | Critical path | boolean |  | True if a delay of this task delays the whole plan. |
| `dependency` | Dependency | decoration |  | Display helper for predecessor tasks; holds no usable data. |
| `duration` | Planned duration | glide_duration |  | Planned duration. |
| `effort` | Planned effort | glide_duration |  | Planned work effort. |
| `end` | end date | glide_date |  | Date part of end_date. |
| `end_date` | Planned end date | glide_date_time |  | Planned end date and time. |
| `end_date_derived_from` | End date derived from | reference | [`planned_task`](../tables/planned_task.md) | Task whose dates determine this task's end date. |
| `has_conflict` | Has Issue | boolean |  | True if planning found a conflict for this task. |
| `html_description` | HTML description | html |  | Formatted description. |
| `key_milestone` | Key milestone | boolean |  | Marks a milestone as a key one for reporting. |
| `level` | Level | integer |  | Depth in the task tree. |
| `milestone` | Milestone | boolean |  | True if the task is a milestone (a point in time without duration). |
| `model_id` | Model ID | reference | [`cmdb_model`](../tables/cmdb_model.md) | Product model the task relates to. |
| `mpp_task_id` | MPP task id | integer |  | Task number from an imported Microsoft Project file. |
| `opex_cost` | Planned operating | currency |  | Planned operating expenditure. |
| `orig_sys_id` | Orig sys ID | reference | [`planned_task`](../tables/planned_task.md) | Task this one was copied from. |
| `orig_top_task_id` | Orig top task ID | reference | [`planned_task`](../tables/planned_task.md) | Top task of the plan this one was copied from. |
| `override_status` | Override status | boolean |  | True if the status colour was set by hand instead of calculated. |
| `percent_complete` | Percent complete | percent_complete |  | Progress in percent. |
| `relation_applied` | Relation applied | reference | `planned_task_rel_planned_task` | Dependency record that last moved this task's dates. |
| `remaining_duration` | Remaining duration | glide_duration |  | Duration still to go. |
| `remaining_effort` | Remaining effort | glide_duration |  | Effort still to go. |
| `rollup` | Rollup | boolean |  | True if the task has children and takes calculated values from them. |
| `run_calc_brs` | Run calculation brs | boolean |  | Internal switch for the calculation business rules. |
| `schedule_end_date` | Original end date | glide_date_time |  | End date as first planned. |
| `schedule_start_date` | Original start date | glide_date_time |  | Start date as first planned. |
| `shadow` | Shadow | boolean |  | Internal flag for a placeholder copy of a task. |
| `software_model` | Software Model | reference | [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Software product model the task relates to. |
| `start` | start date | glide_date |  | Date part of start_date. |
| `start_date` | Planned start date | glide_date_time |  | Planned start date and time. |
| `start_date_derived_from` | Start date derived from | reference | [`planned_task`](../tables/planned_task.md) | Task whose dates determine this task's start date. |
| `status` | Status | string |  | Health colour of the task. This is not the workflow state; that is task.state. |
| `sub_tree_root` | Sub tree root | reference | [`planned_task`](../tables/planned_task.md) | Root of the sub-plan this task belongs to. |
| `task` | Task | composite_field |  | Form layout helper; holds no usable data. |
| `time_constraint` | Time constraint | string |  | Rule that decides how the start date is set. |
| `time_zone` | Time Zone | string |  | Time zone used for planning. |
| `top_task` | Top task | reference | [`planned_task`](../tables/planned_task.md) | Highest parent task of the plan, often the project. |
| `version` | Version | integer |  | Version number of the plan record. |
| `wbs` | WBS | string |  | Position in the work breakdown structure, such as 1.2.3. |
| `wbs_order` | WBS Order | integer |  | Sort order within the same work breakdown level. |
| `work_cost` | Actual cost | currency |  | Actual cost; rolled up from child tasks when roll-up is on. |
| `work_duration` | Actual duration | glide_duration |  | Actual duration. |
| `work_effort` | Actual effort | glide_duration |  | Actual work effort. |

## Notes for models

- Main GRC application tables (not installed on the checked instance). Profiles and common base: sn_grc_profile (entity), sn_grc_item, sn_grc_content, sn_grc_document, sn_grc_issue, sn_grc_task. Risk Management: sn_risk_risk (extends sn_grc_item), sn_risk_definition (risk statement), sn_risk_framework, sn_risk_mitigation_task, sn_risk_acceptance_task, sn_risk_avoidance_task, sn_risk_transfer_task, sn_risk_m2m_risk_control. Policy and Compliance: sn_compliance_policy, sn_compliance_policy_statement (control objective), sn_compliance_control, sn_compliance_authority_document, sn_compliance_citation, sn_compliance_policy_exception.
- sn_grc_profile itself is named from the user's brief and general knowledge; the pages read show the sn_grc_* base tables but not that name. Mark it unverified.
- What com.snc.grc_profile_dep installs is not stated on any page found. The Risk Management install page says its own dependencies plugin installs the plugins the Risk application needs and that GRC: Profiles is a separate store app. Treat the contents of this bundle as inferred.
- planned_task type facts: percent_complete rolls up child values weighted by planned duration; remaining duration is planned minus actual.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_PlannedTask.html
- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_MeasureTimeAndEffort.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/install-risk-store-app.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/r_TableInsWRisk.html
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
