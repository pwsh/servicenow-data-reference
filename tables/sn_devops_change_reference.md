---
table: sn_devops_change_reference
label: "Change Reference"
extends: null
ancestors: []
group: devops
display_field: null
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/retrieve-change-request-data-using-devopschangerelationshiphelper-script.html
---

# Change Reference [`sn_devops_change_reference`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** A link between a change request and the DevOps data it covers, such as a package, a plan or pipeline runs. The docs mention it for changes created by hand.

- Table name: `sn_devops_change_reference`  |  Label: Change Reference  |  Release: Brazil
- Class chain: `sn_devops_change_reference`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_change_reference`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `app` | App | reference | `sn_devops_app` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | DevOps app that the change request concerns. |
| `change_request` | Change request | reference | `change_request` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Change request that the DevOps data is attached to. |
| `data_type` | Data Type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Kind of data attached, for example a plan or a pipeline execution. |
| `data_value` | Data Value | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Identifier of the attached data. Read it together with data_type. |
| `initiated_by` | Initiated by | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Who or what started the link. Stored as text. |
| `package_ref` | Package | reference | `sn_devops_package` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Package that the change releases. |
| `pipeline_executions` | Pipeline executions | glide_list | `sn_devops_pipeline_execution` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Pipeline runs covered by the change. A list of references. |

## Inherited columns available on `sn_devops_change_reference`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_change_reference`.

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

## Outgoing references from `sn_devops_change_reference` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `app` | `sn_devops_app` | `app.name` |
| `change_request` | `change_request` | `change_request.number` |
| `package_ref` | `sn_devops_package` | `package_ref.name` |
| `pipeline_executions` | `sn_devops_pipeline_execution` | comma-separated sys_ids; split then join |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `change_request` — via sn_devops_change_reference.change_request -> change_request. Change
- `sn_devops_package` — via sn_devops_change_reference.package_ref -> sn_devops_package. Package
- `sn_devops_app` — via sn_devops_change_reference.app -> sn_devops_app. App
- `sn_devops_step_execution` — via sn_devops_step_execution.change_request -> change_request. Link for changes created by a pipeline

## Notes for models

- The checked instance has no rows although DevOps demo data is loaded. Do not rely on this table alone. Use sn_devops_step_execution.change_request for changes created by a pipeline.
- pipeline_executions is a list of references. Split it before joining.
- The script include DevOpsChangeRelationshipHelper returns the commits, work items, tests and artifact versions of one change. It is safer than rebuilding the logic.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/retrieve-change-request-data-using-devopschangerelationshiphelper-script.html
