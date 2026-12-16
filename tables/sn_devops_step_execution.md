---
table: sn_devops_step_execution
label: "Step Execution"
extends: null
ancestors: []
group: devops
display_field: number
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-insights-standard.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/using-dev-ops-model-change-flow.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
---

# Step Execution [`sn_devops_step_execution`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** One run of one pipeline step. It is the link between a pipeline run and its change request, and the table for counting deployments.

- Table name: `sn_devops_step_execution`  |  Label: Step Execution  |  Release: Brazil
- Class chain: `sn_devops_step_execution`
- Display field: `number` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_step_execution`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `calculated_impact` | Calculated impact | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Impact worked out for the change of this step run. |
| `calculated_risk` | Calculated risk | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Risk worked out for the change of this step run. |
| `change_comments` | Change Comments | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Comments about the change decision. |
| `change_request` | Change request | reference | `change_request` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Change request raised for this step run. Empty when no change was needed. |
| `committer_risk_score` | Committer risk score | decimal |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Risk score based on the people who wrote the commits. |
| `devops_data_on_change` | DevOps data on change | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Whether all DevOps data has reached the change request or only part of it. |
| `duration` | Duration | glide_duration |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | How long the step ran. Whether waiting for approval counts was not checked. |
| `end_time` | End time | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the step ended. Use it as the deployment date for finished production steps. |
| `number` | Number | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of the step run record. |
| `orchestration_task` | Orchestration task | reference | `sn_devops_orchestration_task` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Job in the outside tool that carried out the step. |
| `pipeline_execution` | Pipeline execution | reference | `sn_devops_pipeline_execution` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Pipeline run that this step run is part of. |
| `start_time` | Start time | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the step began. |
| `state` | State | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Progress of the step. Covers both the work and the change decision. |
| `step` | Step | reference | `sn_devops_step` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Step definition. Holds the type, the service and the change settings. |
| `task_execution` | Task execution | reference | `sn_devops_task_execution` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Job run behind the step. Holds the result, the log and the links to commits. |

## Inherited columns available on `sn_devops_step_execution`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_step_execution`.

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

### Choice values for `sn_devops_step_execution.devops_data_on_change`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `partial` | Partial |
| `complete` | Complete |

### Choice values for `sn_devops_step_execution.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `started` | Started |
| `completed` | Completed |
| `pending_decision` | Pending Decision |
| `decided` | Decided |
| `canceled_by_user` | Canceled by user |
| `failed` | Failed |
| `approved` | Approved |
| `rejected` | Rejected |
| `skipped` | Skipped |
| `error` | Error |

## Outgoing references from `sn_devops_step_execution` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `change_request` | `change_request` | `change_request.number` |
| `orchestration_task` | `sn_devops_orchestration_task` | `orchestration_task.?` |
| `pipeline_execution` | `sn_devops_pipeline_execution` | `pipeline_execution.number` |
| `step` | `sn_devops_step` | `step.name` |
| `task_execution` | `sn_devops_task_execution` | `task_execution.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `change_request` — via sn_devops_step_execution.change_request -> change_request. Change of the step run
- `sn_devops_pipeline_execution` — via sn_devops_step_execution.pipeline_execution -> sn_devops_pipeline_execution. Pipeline run
- `sn_devops_step` — via sn_devops_step_execution.step -> sn_devops_step. Type, service, change settings
- `sn_devops_task_execution` — via sn_devops_step_execution.task_execution -> sn_devops_task_execution. Job run with the result

## Notes for models

- Successful production deployments: step.type = prod_deploy and state = completed. The documented deployment frequency uses the same rule.
- From change to commits: match change_request, follow task_execution, then use sn_devops_m2m_commit_execution to reach the commits seen by that job. Other commits of the change can come from the artifact versions.
- The approval flows update state after the change decision, so approved and rejected are about the change, not about the technical result. See sn_devops_task_execution.result for that.
- change_request is empty for steps without change control. Use a left join.
- Archive rules move old rows out of this table (9 months by default), so long-term trends can miss rows. The archive table has the prefix ar_.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-insights-standard.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/using-dev-ops-model-change-flow.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
