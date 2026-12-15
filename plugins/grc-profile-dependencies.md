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
| `planned_task` | A task with a planned start, end, duration, effort and cost, arranged in a parent-child tree. | Users in project or GRC task forms, plus the scheduling business rules that roll up dates and percent complete. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| `planned_task` | Planned Task | [`task`](../tables/task.md) | no | Planned Task, extends task. Adds time, effort, cost, WBS, milestone, critical-path and dependency fields for planned work arranged in a tree. Dates and percent complete of a parent are rolled up from its children by business rules. |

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

### `planned_task` Planned Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `allow_dates_outside_schedule` | Allow dates outside schedule | boolean |  | When true the task's dates may fall outside the working schedule (inferred). |
| `budget_cost` | Budget cost | currency |  | Budgeted cost of the task (inferred). |
| `calculation_type` | Calculation | string |  | Whether dates and effort are calculated by the system (automatic) or entered by hand (manual). |
| `capex_cost` | Planned capital | currency |  | Planned capital expenditure for the task (inferred from the label). |
| `constraint_date` | Constraint date | glide_date_time |  | Date used together with the time constraint, for example the no-earlier-than date. |
| `cost` | Total planned cost | currency |  | Total planned cost; belongs to the original Planned Task plugin. |
| `critical_path` | Critical path | boolean |  | True when the task sits on the critical path of the schedule (inferred). |
| `dependency` | Dependency | decoration |  | Decoration field that shows the task's predecessor and successor links; the links themselves live in planned_task_rel_planned_task (inferred). |
| `duration` | Planned duration | glide_duration |  | Planned duration: how long the task is expected to take, entered by hand. |
| `effort` | Planned effort | glide_duration |  | Planned effort: hours of work expected, entered by hand. |
| `end` | end date | glide_date |  | Date-only copy of the planned end, kept for date-based reports (inferred). |
| `end_date` | Planned end date | glide_date_time |  | Planned end date and time. For a child task it is derived from the planned start and the planned duration; for a parent it is rolled up from its children. |
| `end_date_derived_from` | End date derived from | reference | `planned_task` | The task whose end date this task's end date was taken from (inferred). |
| `has_conflict` | Has Issue | boolean |  | True when the schedule has an issue, such as a date that breaks a constraint or a dependency (inferred). |
| `html_description` | HTML description | html |  | Rich-text description of the task. |
| `key_milestone` | Key milestone | boolean |  | Marks the task as a key milestone (inferred). |
| `level` | Level | integer |  | Depth of the task in the task tree (inferred). |
| `milestone` | Milestone | boolean |  | Marks the task as a milestone, a point in time rather than work (inferred). |
| `model_id` | Model ID | reference | [`cmdb_model`](../tables/cmdb_model.md) | Hardware model (cmdb_model) the planned task relates to; belongs to the original Planned Task plugin (inferred). |
| `mpp_task_id` | MPP task id | integer |  | Identifier of the task in an imported Microsoft Project file (inferred). |
| `opex_cost` | Planned operating | currency |  | Planned operating expenditure for the task (inferred from the label). |
| `orig_sys_id` | Orig sys ID | reference | `planned_task` | The planned task this one was copied from, for example when creating a baseline or a copy (inferred). |
| `orig_top_task_id` | Orig top task ID | reference | `planned_task` | The top-level task of the tree this task was copied from (inferred). |
| `override_status` | Override status | boolean |  | When true the status colour is set by hand instead of being calculated (inferred). |
| `percent_complete` | Percent complete | percent_complete |  | Progress of the task in percent. A parent's value is rolled up from its children, weighted by planned duration; a child's value is entered by hand. |
| `relation_applied` | Relation applied | reference | `planned_task_rel_planned_task` | Dependency record (planned_task_rel_planned_task) that most recently shaped this task's dates (inferred). |
| `remaining_duration` | Remaining duration | glide_duration |  | Planned duration minus actual duration: the time left. |
| `remaining_effort` | Remaining effort | glide_duration |  | Planned effort minus actual effort: the work left. |
| `rollup` | Rollup | boolean |  | True for a parent task whose values are rolled up from its children (inferred). |
| `run_calc_brs` | Run calculation brs | boolean |  | Internal flag that triggers the calculation business rules on the next save (inferred). Do not set by hand. |
| `schedule_end_date` | Original end date | glide_date_time |  | Original (baseline) end date, kept when the plan is rescheduled (inferred from the label). |
| `schedule_start_date` | Original start date | glide_date_time |  | Original (baseline) start date, kept when the plan is rescheduled (inferred from the label). |
| `shadow` | Shadow | boolean |  | Marks a shadow copy of a task, used by the scheduling code rather than by people (inferred). |
| `software_model` | Software Model | reference | [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Software product model (cmdb_software_product_model) the planned task relates to; belongs to the original Planned Task plugin (inferred). |
| `start` | start date | glide_date |  | Date-only copy of the planned start, kept for date-based reports (inferred). |
| `start_date` | Planned start date | glide_date_time |  | Planned start date and time. When the task has an actual start, the planned end is calculated from that instead. |
| `start_date_derived_from` | Start date derived from | reference | `planned_task` | The task whose start date this task's start date was taken from (inferred). |
| `status` | Status | string |  | Health colour of the task: green, yellow, red or no status. |
| `sub_tree_root` | Sub tree root | reference | `planned_task` | Root of the sub-tree this task belongs to (inferred). |
| `task` | Task | composite_field |  | Composite display field that joins the short description and number of the task (added by Planned Task v2). |
| `time_constraint` | Time constraint | string |  | Scheduling constraint: start as soon as possible, start no earlier than, start no later than, or start on a specific date. Works with the constraint date. |
| `time_zone` | Time Zone | string |  | Time zone used when the task's dates are calculated (inferred). |
| `top_task` | Top task | reference | `planned_task` | Top-level task of the tree this task belongs to; empty or itself on the root. |
| `version` | Version | integer |  | Version counter of the task, bumped on baseline or copy operations (inferred). |
| `wbs` | WBS | string |  | Work breakdown structure code such as 1.2.3, showing the task's place in the tree. |
| `wbs_order` | WBS Order | integer |  | Sort position of the task among its siblings in the WBS (inferred). |
| `work_cost` | Actual cost | currency |  | Actual cost booked against the task so far. |
| `work_duration` | Actual duration | glide_duration |  | Actual duration so far, calculated from the time since the task became active. |
| `work_effort` | Actual effort | glide_duration |  | Actual effort spent so far, entered by hand. |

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
