---
table: sn_devops_pipeline
label: "Pipeline"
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

# Pipeline [`sn_devops_pipeline`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** A build or deployment pipeline known from an outside tool. This is the definition. Each run is a row in sn_devops_pipeline_execution.

- Table name: `sn_devops_pipeline`  |  Label: Pipeline  |  Release: Brazil
- Class chain: `sn_devops_pipeline`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_pipeline`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `app` | App | reference | `sn_devops_app` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | DevOps app the pipeline belongs to. Use it to group pipelines by application. |
| `auto_close_change` | Auto close change | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Whether a finished run only updates its change request or also closes it. |
| `description` | Description | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Free text about the pipeline. |
| `name` | Name | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Name of the pipeline. |
| `native_id` | Native ID | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Identifier of the pipeline in the outside tool. |
| `orch_pipeline` | Orchestration pipeline | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Name of the pipeline in the outside tool, used to match incoming runs. |
| `pipeline_url` | Pipeline URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Link to the pipeline in the outside tool. |
| `project` | Project | reference | `sn_devops_project` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Project in the tool that holds the pipeline. |
| `record_type` | Record type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Technical type marker of the record. |
| `tool` | Tool | reference | `sn_devops_tool` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Tool that runs the pipeline. |
| `track` | Track | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if data of this pipeline is collected. False is the starting value. |

## Inherited columns available on `sn_devops_pipeline`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_pipeline`.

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

### Choice values for `sn_devops_pipeline.auto_close_change`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `update_only` | Update Change Only |
| `update_close` | Update and Close Change |

## Outgoing references from `sn_devops_pipeline` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `app` | `sn_devops_app` | `app.name` |
| `project` | `sn_devops_project` | `project.?` |
| `tool` | `sn_devops_tool` | `tool.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_pipeline` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_pipeline_execution` | `pipeline` | `sn_devops_pipeline` |
| `sn_devops_step` | `pipeline` | `sn_devops_pipeline` |

## Related tables and join paths

- `sn_devops_app` — via sn_devops_pipeline.app -> sn_devops_app. Application
- `sn_devops_tool` — via sn_devops_pipeline.tool -> sn_devops_tool. Tool that runs it
- `sn_devops_step` — via sn_devops_step.pipeline -> sn_devops_pipeline. Steps
- `sn_devops_pipeline_execution` — via sn_devops_pipeline_execution.pipeline -> sn_devops_pipeline. Runs

## Notes for models

- Pipelines with track set to false can have missing runs (inferred from the label).
- A pipeline has steps (sn_devops_step). Change control is set on the step, not here.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
