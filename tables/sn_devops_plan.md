---
table: sn_devops_plan
label: "Plan"
extends: sn_devops_base_planning_item
ancestors: [sn_devops_base_planning_item]
group: devops
display_field: name
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-overview.html
---

# Plan [`sn_devops_plan`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** A plan, board or project in a planning tool such as Jira or Azure Boards. Work items belong to it.

- Table name: `sn_devops_plan`  |  Label: Plan  |  Release: Brazil
- Class chain: `sn_devops_plan` → `sn_devops_base_planning_item`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_plan`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True while the plan is in use. |
| `discovered` | Discovered | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the plan was first found in the tool. |
| `last_import` | Last import | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When data of the plan was last imported. |
| `record_type` | Record type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Technical type marker of the record. |
| `team` | Team | reference | `sys_user_group` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Group responsible for the plan. |
| `track` | Track | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if work items of this plan are collected. |

## Inherited columns available on `sn_devops_plan`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_plan`.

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

## Outgoing references from `sn_devops_plan` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `team` | `sys_user_group` | `team.name` |
| `previous_native_id` | `sn_devops_base_planning_item` | comma-separated sys_ids; split then join |
| `project` | `sn_devops_project` | `project.?` |
| `tool` | `sn_devops_tool` | `tool.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_plan` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_work_item` | `plan` | `sn_devops_plan` |
| `sn_devops_base_planning_item` | `previous_native_id` | `sn_devops_base_planning_item` |

## Related tables and join paths

- `sn_devops_work_item` — via sn_devops_work_item.plan -> sn_devops_plan. Work items
- `sn_devops_app` — via sn_devops_m2m_app_plan.plan -> sn_devops_plan. Apps, through the link table
- `sys_user_group` — via sn_devops_plan.team -> sys_user_group. Team
- `sn_devops_base_planning_item` — via extends sn_devops_base_planning_item. Name, dates, tool

## Notes for models

- Plans and apps are linked through sn_devops_m2m_app_plan, so one plan can serve several apps.
- Plans with track set to false can have missing work items (inferred from the label).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-overview.html
