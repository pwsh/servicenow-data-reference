---
table: sn_devops_pipeline_execution
label: "Pipeline Execution"
extends: null
ancestors: []
group: devops
display_field: number
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-insights-standard.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
---

# Pipeline Execution [`sn_devops_pipeline_execution`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** One run of a whole pipeline. It is the center of DevOps reporting: step runs, artifact versions and packages lead back to it.

- Table name: `sn_devops_pipeline_execution`  |  Label: Pipeline Execution  |  Release: Brazil
- Class chain: `sn_devops_pipeline_execution`
- Display field: `number` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_pipeline_execution`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `branch` | Branch | reference | `sn_devops_branch` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Code branch the run was started on. |
| `build_number` | Build number | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Build number given by the outside tool. |
| `build_test_passing_percent` | Build Test Passing % | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Share of build tests that passed in this run, in percent. |
| `committer_score` | Committer score | decimal |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Score of the people whose commits are in the run. A risk signal. |
| `critical_vulnerabilities` | Critical vulnerabilities | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of critical security findings reported for the run. |
| `current_step` | Current step | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Position of the step the run has reached. Compare with total_steps. |
| `duration` | Duration | glide_duration |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | How long the run took. |
| `end_time` | End time | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the run ended. Empty while it is still running. |
| `execution_url` | Pipeline Execution URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Link to the run in the outside tool. |
| `important_vulnerabilities` | Important vulnerabilities | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of security findings rated important. Critical ones have their own column. |
| `lead_time` | Lead time | glide_duration |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Time from the earliest commit until the code reached production. |
| `number` | Number | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of the run record. Use it as the label. |
| `package_ref` | Package | reference | `sn_devops_package` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Package handled by the run. Often the link from a release run to its artifacts. |
| `pipeline` | Pipeline | reference | `sn_devops_pipeline` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Pipeline that was run. Go through it to reach the app and the tool. |
| `pull_request` | Pull request | reference | `sn_devops_pull_request` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Pull request linked to the run. |
| `sequence_number` | Sequence number | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Order of this run among others. |
| `start_time` | Start time | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the run began. Use it to place runs in a month. |
| `testing_passed` | Testing passed | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if testing passed. False is also the starting value, so it can mean not tested. |
| `total_steps` | Total steps | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of steps in the run. |

## Inherited columns available on `sn_devops_pipeline_execution`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_pipeline_execution`.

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

## Outgoing references from `sn_devops_pipeline_execution` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `branch` | `sn_devops_branch` | `branch.?` |
| `package_ref` | `sn_devops_package` | `package_ref.name` |
| `pipeline` | `sn_devops_pipeline` | `pipeline.name` |
| `pull_request` | `sn_devops_pull_request` | `pull_request.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_pipeline_execution` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_artifact_version` | `pipeline_execution` | `sn_devops_pipeline_execution` |
| `sn_devops_change_reference` | `pipeline_executions` | `sn_devops_pipeline_execution` |
| `sn_devops_step_execution` | `pipeline_execution` | `sn_devops_pipeline_execution` |

## Related tables and join paths

- `sn_devops_pipeline` — via sn_devops_pipeline_execution.pipeline -> sn_devops_pipeline. Pipeline, app and tool
- `sn_devops_step_execution` — via sn_devops_step_execution.pipeline_execution -> sn_devops_pipeline_execution. Step runs and change requests
- `sn_devops_artifact_version` — via sn_devops_artifact_version.pipeline_execution -> sn_devops_pipeline_execution. Versions built by the run
- `sn_devops_package` — via sn_devops_pipeline_execution.package_ref -> sn_devops_package. Package that was handled

## Notes for models

- There is no state or result column. Take the outcome from the step runs (sn_devops_step_execution.state) or the job runs (sn_devops_task_execution.result).
- Commits of a run: start at sn_devops_step_execution.pipeline_execution, follow task_execution, then use sn_devops_m2m_commit_execution. Count distinct commits, because one commit can be in several runs.
- A build run and the run that deploys its artifact are often different rows. Connect them through the artifact version and the package (package_ref).
- Archive rules move old rows out of this table (9 months by default), so long-term trends can miss rows. The archive table has the prefix ar_.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-insights-standard.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
