---
table: sn_devops_commit
label: "Commit"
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
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/associating-multiple-work-items-to-a-commit-in-devops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/commits-and-task-executions-in-devops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
---

# Commit [`sn_devops_commit`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** One code commit received from a source code tool. Use it for development activity and to show which code went into a change.

- Table name: `sn_devops_commit`  |  Label: Commit  |  Release: Brazil
- Class chain: `sn_devops_commit`
- Display field: `number` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_commit`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `additions` | Additions | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of lines added. |
| `commit_api_url` | Commit API URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Address of the commit in the tool's API. Technical. |
| `commit_id` | Commit ID | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Hash of the commit in the source code tool. Match outside data on this. |
| `commit_reverted` | Commit reverted | reference | `sn_devops_commit` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Earlier commit that this one undoes. |
| `commit_url` | Commit URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Link to the commit in the outside tool. |
| `committed_at` | Committed at | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the code was committed. Use this date, not the date the record was created. |
| `committer_email` | Committer email | email |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Email address of the author. Personal data. |
| `deletions` | Deletions | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of lines removed. |
| `invalid_app` | Invalid app | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if the app could not be matched correctly (inferred from the label). |
| `merge` | Merge | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True for a merge commit. Consider leaving these out when you measure individual work. |
| `message` | Message | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Commit message. Work item keys in it create the link to the work item. |
| `number` | Number | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of the commit record here. The hash is in commit_id. |
| `record_type` | Record type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Technical type marker of the record. |
| `repository` | Repository | reference | `sn_devops_repository` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Repository the commit was made in. Leads to the app and the tool. |
| `revert` | Revert | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if this commit undoes an earlier one. Such commits are left out of change requests. |
| `total_changes` | Total changes | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of lines changed, added and removed together. |
| `total_files` | Total files | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of files touched. |
| `user` | Committer | reference | `sn_devops_committer` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Author as a committer record, not a sys_user. Reach the person through the participant. |
| `work_item` | Work item | reference | `sn_devops_work_item` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | A single work item of the commit. Several are linked through sn_devops_m2m_commit_work_item. |

## Inherited columns available on `sn_devops_commit`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_commit`.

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

## Outgoing references from `sn_devops_commit` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `commit_reverted` | `sn_devops_commit` | `commit_reverted.number` |
| `repository` | `sn_devops_repository` | `repository.name` |
| `user` | `sn_devops_committer` | `user.?` |
| `work_item` | `sn_devops_work_item` | `work_item.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_commit` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_commit` | `commit_reverted` | `sn_devops_commit` |

## Related tables and join paths

- `sn_devops_repository` — via sn_devops_commit.repository -> sn_devops_repository. Repository and app
- `sn_devops_work_item` — via sn_devops_commit.work_item -> sn_devops_work_item. Why the code was changed
- `sn_devops_artifact_version` — via sn_devops_m2m_artifact_version_commit.commit -> sn_devops_commit. Versions that contain the commit, through the link table
- `sn_devops_task_execution` — via sn_devops_m2m_commit_execution.commit -> sn_devops_commit. Job runs, through the link table

## Notes for models

- Path to production: commit, sn_devops_m2m_artifact_version_commit, sn_devops_artifact_version, sn_devops_m2m_artifact_version_package, sn_devops_package, sn_devops_pipeline_execution (package_ref), sn_devops_step_execution, change_request.
- Short path without artifacts: commit, sn_devops_m2m_commit_execution, sn_devops_task_execution, sn_devops_step_execution, change_request.
- user is a committer, not a person. Go from user to participant and then to its user column to reach sys_user. That last link can be empty.
- Revert commits, and the commits they undo, are left out of change requests. Commits of patch and hotfix versions are left out too, so counts on a change can be lower than in the repository.
- Branches are in sn_devops_m2m_branch_commit. Work items are in work_item or sn_devops_m2m_commit_work_item (the latter has no rows on the checked instance).
- Archive rules move old rows out of this table (9 months by default), so long-term trends can miss rows. The archive table has the prefix ar_.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/associating-multiple-work-items-to-a-commit-in-devops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/commits-and-task-executions-in-devops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
