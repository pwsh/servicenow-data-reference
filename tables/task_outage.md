---
table: task_outage
label: "Outages Tasks Link"
extends: null
ancestors: []
group: task-link
display_field: null
release: brazil
kind: table
availability: plugin (Task-Outage Relationship)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/task-outage/components-instld-with-task-outage.html
  - https://www.servicenow.com/docs/r/it-service-management/task-outage/task-outage.html
  - https://www.servicenow.com/docs/r/it-service-management/task-outage/t_AssociateATaskToAnOutage.html
---

# Outages Tasks Link [`task_outage`]

> **Plugin table:** created by the **[Task-Outage Relationship](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** Link between an outage and a task, such as the incident it caused.

- Table name: `task_outage`  |  Label: Outages Tasks Link  |  Release: Brazil
- Class chain: `task_outage`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `task_outage`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `outage` | Outage | reference | `cmdb_ci_outage` | instance, plugin: [Task-Outage Relationship](../plugins/features-active-by-default.md) | The outage in this link. |
| `task` | Task | reference | `task` | instance, plugin: [Task-Outage Relationship](../plugins/features-active-by-default.md) | The incident, problem or change in this link. |

## Inherited columns available on `task_outage`

These come from parent classes (or are platform system fields) and can be queried directly on `task_outage`.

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

## Outgoing references from `task_outage` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `outage` | `cmdb_ci_outage` | `outage.short_description` |
| `task` | `task` | `task.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_outage` — via task_outage.outage -> cmdb_ci_outage. The outage.
- `task` — via task_outage.task -> task. The incident, problem or change.

## Notes for models

- Many-to-many. Adding outage durations after this join counts an outage once per linked task, so deduplicate first.
- The link does not say whether the task caused the outage or fixed it. Look at the task class and the dates.
- Only 4 links for 407 outages on the checked instance. Most outages have no task here.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/task-outage/components-instld-with-task-outage.html
- https://www.servicenow.com/docs/r/it-service-management/task-outage/task-outage.html
- https://www.servicenow.com/docs/r/it-service-management/task-outage/t_AssociateATaskToAnOutage.html
