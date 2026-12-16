---
table: sn_devops_base_planning_item
label: "Base Planning Item"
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

# Base Planning Item [`sn_devops_base_planning_item`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** Parent table of plans, work items and release versions that come from planning tools. Query the child tables unless you need what they share.

- Table name: `sn_devops_base_planning_item`  |  Label: Base Planning Item  |  Release: Brazil
- Class chain: `sn_devops_base_planning_item`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_devops_plan`, `sn_devops_work_item`

## Columns defined on `sn_devops_base_planning_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `closed_date` | Completed date | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the item was completed. Empty while it is open. |
| `external_created_date` | External created date | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the item was created in the planning tool. |
| `external_updated_date` | External updated date | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the item last changed in the planning tool. |
| `id` | ID | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Readable key of the item, such as an issue key (inferred). Compare with native_id. |
| `name` | Name | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Title of the item. |
| `native_id` | Native ID | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Identifier of the item in the planning tool. |
| `previous_native_id` | Previous native IDs | glide_list | `sn_devops_base_planning_item` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Records with identifiers the item had earlier, for example before a move. |
| `project` | Project | reference | `sn_devops_project` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Project in the tool that holds the item. |
| `start_date` | Start date | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When work on the item started. |
| `tool` | Tool | reference | `sn_devops_tool` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Planning tool the item comes from. |
| `tool_id` | Tool ID | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Identifier of the tool as text. Use the tool reference for joins. |
| `url` | URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Link to the item in the planning tool. |

## Inherited columns available on `sn_devops_base_planning_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_base_planning_item`.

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

## Outgoing references from `sn_devops_base_planning_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `previous_native_id` | `sn_devops_base_planning_item` | comma-separated sys_ids; split then join |
| `project` | `sn_devops_project` | `project.?` |
| `tool` | `sn_devops_tool` | `tool.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_base_planning_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_base_planning_item` | `previous_native_id` | `sn_devops_base_planning_item` |

## Related tables and join paths

- `sn_devops_plan` — via sn_devops_plan extends sn_devops_base_planning_item. Plans
- `sn_devops_work_item` — via sn_devops_work_item extends sn_devops_base_planning_item. Work items
- `sn_devops_tool` — via sn_devops_base_planning_item.tool -> sn_devops_tool. Planning tool

## Notes for models

- A query here mixes plans, work items and release versions. Filter on sys_class_name.
- The 60 rows on the checked instance are 23 plans, 36 work items and 1 release version.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
