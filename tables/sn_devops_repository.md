---
table: sn_devops_repository
label: "Repository"
extends: null
ancestors: []
group: devops
display_field: name
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
---

# Repository [`sn_devops_repository`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** A source code repository known from an outside tool. Use it to group commits by application.

- Table name: `sn_devops_repository`  |  Label: Repository  |  Release: Brazil
- Class chain: `sn_devops_repository`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_repository`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `app` | App | reference | `sn_devops_app` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | DevOps app that the repository belongs to. |
| `avg_files_per_commit` | Average files per commit | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Average number of files touched by a commit. |
| `avg_lines_per_commit` | Average lines per commit | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Average number of lines changed by a commit. |
| `avg_no_committers` | Average number of committers | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Average number of people committing. The period is not documented here. |
| `configure_status` | Configure status | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Whether the webhook of the repository has been set up (inferred). |
| `external_created_date` | External created date | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the repository was created in the outside tool. |
| `fork` | Fork | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if the repository is a copy of another one. |
| `name` | Name | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Name of the repository. |
| `native_id` | Native ID | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Identifier of the repository in the outside tool. |
| `project` | Project | reference | `sn_devops_project` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Project in the tool that holds the repository. |
| `record_type` | Record type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Technical type marker of the record. |
| `repository_score` | Repository score | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Calculated score of the repository. The formula is not documented here. |
| `repository_url` | Repository URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Link to the repository in the outside tool. |
| `tool` | Tool | reference | `sn_devops_tool` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Source code tool that hosts the repository. |
| `total_commits` | Total commits | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Stored count of commits. Can differ from the rows in sn_devops_commit. |
| `total_merges` | Total merges | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Stored count of merge commits. |
| `total_reverts` | Total reverts | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Stored count of commits that undo earlier ones. |
| `track` | Track | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if data of this repository is collected. |
| `track_file_changes` | Track file changes | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if changes are also recorded per file. |

## Inherited columns available on `sn_devops_repository`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_repository`.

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

### Choice values for `sn_devops_repository.configure_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `unconfigured` | Unconfigured |
| `configured` | Configured |

## Outgoing references from `sn_devops_repository` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `app` | `sn_devops_app` | `app.name` |
| `project` | `sn_devops_project` | `project.?` |
| `tool` | `sn_devops_tool` | `tool.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_repository` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_commit` | `repository` | `sn_devops_repository` |

## Related tables and join paths

- `sn_devops_app` — via sn_devops_repository.app -> sn_devops_app. Application
- `sn_devops_tool` — via sn_devops_repository.tool -> sn_devops_tool. Source code tool
- `sn_devops_commit` — via sn_devops_commit.repository -> sn_devops_repository. Commits

## Notes for models

- The totals and averages are stored numbers. Count sn_devops_commit yourself when you need a date range.
- Repositories with track set to false can have missing commits (inferred from the label).
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
