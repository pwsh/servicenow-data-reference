---
table: sn_devops_task_execution
label: "Task Execution"
extends: null
ancestors: []
group: devops
display_field: number
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/commits-and-task-executions-in-devops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
---

# Task Execution [`sn_devops_task_execution`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** One run of a job in the outside tool. It holds the technical result and is the point where commits are attached to a run.

- Table name: `sn_devops_task_execution`  |  Label: Task Execution  |  Release: Brazil
- Class chain: `sn_devops_task_execution`
- Display field: `number` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_task_execution`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `build_number` | Build number | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Build number given by the outside tool. |
| `downstream_executions` | Downstream executions | glide_list | `sn_devops_task_execution` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Job runs that came after this one. A list of references. |
| `duration` | Duration | glide_duration |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | How long the job ran. |
| `end_time` | End time | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the job ended. Empty while it is running. |
| `environment` | Environment | reference | `sn_devops_environment` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Environment the job deployed to or ran in. |
| `execution_url` | Task Execution URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Link to the job run in the outside tool. |
| `has_child` | Has Child Execution | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if other job runs sit below this one. |
| `imported` | Imported | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if the run was loaded by an import rather than received as a live event (inferred). |
| `log` | Log | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Log text of the job run. Can be long, leave out of exports. |
| `log_url` | Log URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Link to the log in the outside tool. |
| `native_id` | Native ID | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Identifier of the run in the outside tool. |
| `number` | Number | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of the job run record. |
| `orchestration_task` | Orchestration task | reference | `sn_devops_orchestration_task` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Job that was run. |
| `parent_execution` | Parent execution | reference | `sn_devops_task_execution` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Job run directly above this one. |
| `post_processing_complete` | Post processing complete | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True once the platform has finished handling the run's data. |
| `previous_attempt_execution` | Previous attempt execution | reference | `sn_devops_task_execution` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Earlier attempt of the same run. Filled in on a retry, so check it before counting. |
| `processing_errors` | Processing errors | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Errors met while handling the run's data. |
| `processing_status` | Processing status | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Whether the run's data was handled. This is not the result of the job. |
| `result` | Result | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Outcome of the job in the tool. Use this for success and failure rates. |
| `start_time` | Start time | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the job began. |
| `trigger_type` | Trigger type | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | What started the job: an earlier job, a person or a source code change. |
| `upstream_executions` | Upstream executions | glide_list | `sn_devops_task_execution` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Job runs that came before this one. A list of references. |

## Inherited columns available on `sn_devops_task_execution`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_task_execution`.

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

### Choice values for `sn_devops_task_execution.processing_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `not_yet_processed` | Not yet processed |
| `processed_with_errors` | Processed with errors |
| `processed` | Processed |

### Choice values for `sn_devops_task_execution.result`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `pending` | Pending |
| `building` | Building |
| `validating` | Validating |
| `successful` | Successful |
| `failed` | Failed |
| `cancelled` | Cancelled |
| `skipped` | Skipped |

### Choice values for `sn_devops_task_execution.trigger_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `upstream` | Upstream |
| `user` | User |
| `scm` | SCM |

## Outgoing references from `sn_devops_task_execution` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `downstream_executions` | `sn_devops_task_execution` | comma-separated sys_ids; split then join |
| `environment` | `sn_devops_environment` | `environment.?` |
| `orchestration_task` | `sn_devops_orchestration_task` | `orchestration_task.?` |
| `parent_execution` | `sn_devops_task_execution` | `parent_execution.number` |
| `previous_attempt_execution` | `sn_devops_task_execution` | `previous_attempt_execution.number` |
| `upstream_executions` | `sn_devops_task_execution` | comma-separated sys_ids; split then join |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_task_execution` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_artifact_version` | `task_execution` | `sn_devops_task_execution` |
| `sn_devops_package` | `task_execution` | `sn_devops_task_execution` |
| `sn_devops_step_execution` | `task_execution` | `sn_devops_task_execution` |
| `sn_devops_task_execution` | `downstream_executions` | `sn_devops_task_execution` |
| `sn_devops_task_execution` | `parent_execution` | `sn_devops_task_execution` |
| `sn_devops_task_execution` | `previous_attempt_execution` | `sn_devops_task_execution` |
| `sn_devops_task_execution` | `upstream_executions` | `sn_devops_task_execution` |

## Related tables and join paths

- `sn_devops_step_execution` — via sn_devops_step_execution.task_execution -> sn_devops_task_execution. Step and pipeline run
- `sn_devops_commit` — via sn_devops_m2m_commit_execution.task_execution -> sn_devops_task_execution. Commits, through the link table
- `sn_devops_artifact_version` — via sn_devops_artifact_version.task_execution -> sn_devops_task_execution. Versions built by the job

## Notes for models

- There is no column for the pipeline run. Go through sn_devops_step_execution, which points to both.
- Commits are attached through sn_devops_m2m_commit_execution (Run Commit). One job run can have many commits and one commit can have many job runs.
- When a job is rerun on the same commit, GitLab and Jenkins show only the last commit and Azure DevOps shows none. Low commit counts are not always real.
- result is the outcome. processing_status only tells whether the platform handled the data.
- sn_devops_m2m_artifact_execution is meant to list deployed artifacts per job run. It has no rows on the checked instance.
- Archive rules move old rows out of this table (9 months by default), so long-term trends can miss rows. The archive table has the prefix ar_.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/commits-and-task-executions-in-devops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
