---
table: sn_devops_artifact_version
label: "Artifact Version"
extends: null
ancestors: []
group: devops
display_field: name
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/associate-artifacts-jfrog.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
---

# Artifact Version [`sn_devops_artifact_version`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** One built version of an artifact, such as a library or a container image. It connects the build with the commits inside it and with the package that is released.

- Table name: `sn_devops_artifact_version`  |  Label: Artifact Version  |  Release: Brazil
- Class chain: `sn_devops_artifact_version`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_artifact_version`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `artifact` | Artifact | reference | `sn_devops_artifact` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Artifact that this is a version of. |
| `built_on` | Built on | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the version was built. |
| `name` | Name | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Name of the version. Use it as the label. |
| `pipeline_execution` | Pipeline execution | reference | `sn_devops_pipeline_execution` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Pipeline run that built the version. Not the run that deployed it. |
| `semantic_version` | Semantic version | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Version in major.minor.patch form. Decides which commits count for a change. |
| `task_execution` | Built by | reference | `sn_devops_task_execution` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Job run that built the version. |
| `url` | Version URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Link to the version in the outside tool. |
| `version` | Version | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Version as text. Sorting on it puts 10 before 9. |

## Inherited columns available on `sn_devops_artifact_version`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_artifact_version`.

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

## Outgoing references from `sn_devops_artifact_version` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `artifact` | `sn_devops_artifact` | `artifact.?` |
| `pipeline_execution` | `sn_devops_pipeline_execution` | `pipeline_execution.number` |
| `task_execution` | `sn_devops_task_execution` | `task_execution.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_devops_pipeline_execution` — via sn_devops_artifact_version.pipeline_execution -> sn_devops_pipeline_execution. Build run
- `sn_devops_task_execution` — via sn_devops_artifact_version.task_execution -> sn_devops_task_execution. Build job
- `sn_devops_commit` — via sn_devops_m2m_artifact_version_commit.artifact_version -> sn_devops_artifact_version. Commits, through the link table
- `sn_devops_package` — via sn_devops_m2m_artifact_version_package.artifact_version -> sn_devops_artifact_version. Packages, through the link table

## Notes for models

- Commits are in sn_devops_m2m_artifact_version_commit: those made on the same branch since the previous version of the artifact, including commits from failed runs.
- Packages are in sn_devops_m2m_artifact_version_package. A version can be in several packages.
- pipeline_execution is the run that built the version. Find deployments through the package.
- Archive rules move old rows out of this table (9 months by default), so long-term trends can miss rows. The archive table has the prefix ar_.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/associate-artifacts-jfrog.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
