---
table: sn_devops_work_item
label: "Work Item"
extends: sn_devops_base_planning_item
ancestors: [sn_devops_base_planning_item]
group: devops
display_field: name
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/associating-multiple-work-items-to-a-commit-in-devops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-overview.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
---

# Work Item [`sn_devops_work_item`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** A story, bug, task or similar item from a planning tool. Use it to explain why code was changed.

- Table name: `sn_devops_work_item`  |  Label: Work Item  |  Release: Brazil
- Class chain: `sn_devops_work_item` → `sn_devops_base_planning_item`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_work_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True while the work item is open. |
| `assignee` | Assignee | reference | `sys_user` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Person working on the item, as a platform user. Can be empty if no user matches. |
| `assignees` | Assignees | glide_list | `sn_devops_participant` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | All people on the item, as participant records from the tool. A list. |
| `description` | Description | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Full text of the item. |
| `native_state` | Native State | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | State exactly as named in the planning tool. |
| `native_type` | Native Type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Type exactly as named in the planning tool. |
| `number` | Number | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of the work item record here, not the key used in the planning tool. |
| `owner` | Owner | reference | `sys_user` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Person who owns the item, as a platform user. |
| `parent` | Parent | reference | `sn_devops_work_item` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Work item above this one, for example the epic of a story. |
| `plan` | Plan | reference | `sn_devops_plan` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Plan the item belongs to. Leads to the app. |
| `record_type` | Record type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Technical type marker of the record. |
| `state` | State | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | State translated to common values. Use it to compare items from different tools. |
| `type` | Type | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Kind of item translated to common values, such as story or bug. |
| `unique_key` | Unique Key | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Technical key that prevents duplicate items (inferred). |

## Inherited columns available on `sn_devops_work_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_work_item`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `closed_date` | glide_date_time |  | `sn_devops_base_planning_item` |
| `external_created_date` | glide_date_time |  | `sn_devops_base_planning_item` |
| `external_updated_date` | glide_date_time |  | `sn_devops_base_planning_item` |
| `id` | string |  | `sn_devops_base_planning_item` |
| `name` | string |  | `sn_devops_base_planning_item` |
| `native_id` | string |  | `sn_devops_base_planning_item` |
| `previous_native_id` | glide_list | `sn_devops_base_planning_item` | `sn_devops_base_planning_item` |
| `project` | reference | `sn_devops_project` | `sn_devops_base_planning_item` |
| `start_date` | glide_date_time |  | `sn_devops_base_planning_item` |
| `tool` | reference | `sn_devops_tool` | `sn_devops_base_planning_item` |
| `tool_id` | string |  | `sn_devops_base_planning_item` |
| `url` | url |  | `sn_devops_base_planning_item` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_devops_work_item.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `created` | Created |
| `planned` | Planned |
| `wip` | Work in Progress |
| `complete` | Complete |
| `cancelled` | Cancelled |
| `deleted` | Deleted |
| `proposed` | Proposed |
| `active` | Active |
| `design` | Design |
| `closed` | Closed |
| `resolved` | Resolved |
| `ready` | Ready |
| `other` | Other |
| `opened` | Opened |
| `transferred` | Transferred |

### Choice values for `sn_devops_work_item.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `bug` | Bug |
| `change_request` | Change Request |
| `epic` | Epic |
| `feature` | Feature |
| `issue` | Issue |
| `other` | Other |
| `requirement` | Requirement |
| `review` | Review |
| `risk` | Risk |
| `story` | Story |
| `task` | Task |
| `test_case` | Test Case |

## Outgoing references from `sn_devops_work_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assignee` | `sys_user` | `assignee.name` |
| `assignees` | `sn_devops_participant` | comma-separated sys_ids; split then join |
| `owner` | `sys_user` | `owner.name` |
| `parent` | `sn_devops_work_item` | `parent.name` |
| `plan` | `sn_devops_plan` | `plan.name` |
| `previous_native_id` | `sn_devops_base_planning_item` | comma-separated sys_ids; split then join |
| `project` | `sn_devops_project` | `project.?` |
| `tool` | `sn_devops_tool` | `tool.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_work_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_commit` | `work_item` | `sn_devops_work_item` |
| `sn_devops_work_item` | `parent` | `sn_devops_work_item` |
| `sn_devops_base_planning_item` | `previous_native_id` | `sn_devops_base_planning_item` |

## Related tables and join paths

- `sn_devops_plan` — via sn_devops_work_item.plan -> sn_devops_plan. Plan and app
- `sn_devops_commit` — via sn_devops_commit.work_item -> sn_devops_work_item. Commits
- `sys_user` — via sn_devops_work_item.assignee / owner -> sys_user. People
- `sn_devops_base_planning_item` — via extends sn_devops_base_planning_item. Title, key, dates, tool

## Notes for models

- This is not a child of task, so reports on task do not include it.
- state and type are translated to common values. native_state and native_type keep the words of the tool.
- To find the code, use sn_devops_commit.work_item or sn_devops_m2m_commit_work_item. The link usually depends on the item key being in the commit message.
- assignee and owner are sys_user. assignees are participants, which carry their own link to sys_user.
- Archive rules move old rows out of this table (9 months by default), so long-term trends can miss rows. The archive table has the prefix ar_.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/associating-multiple-work-items-to-a-commit-in-devops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-overview.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
