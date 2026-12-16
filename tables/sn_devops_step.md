---
table: sn_devops_step
label: "Step"
extends: null
ancestors: []
group: devops
display_field: name
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/devops-change-multimodel.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/associate-artifacts-jfrog.html
---

# Step [`sn_devops_step`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** A stage of a pipeline as it is modelled on the platform, with its type and its change control settings. This is the definition, not a run.

- Table name: `sn_devops_step`  |  Label: Step  |  Release: Brazil
- Class chain: `sn_devops_step`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_step`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `branches` | Change controlled branches | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Branches that need a change request, separated by commas. Only for multibranch pipelines with change_control on. |
| `business_service` | Service | reference | `cmdb_ci_service` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Service the step deploys to. Use it to connect deployments with services. |
| `change_approval_group` | Change assignment group | reference | `sys_user_group` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Group that change requests from this step are assigned to. |
| `change_control` | Change control | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if the step needs a change request before the pipeline goes on. |
| `change_model` | Change model | reference | `chg_model` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Change model for the change requests this step creates. |
| `change_receipt` | Change receipt | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if the change is only recorded and the pipeline does not wait for approval (inferred). |
| `change_type` | Change type | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Change type used when no change model applies. The starting value is normal. |
| `configuration_item` | Configuration item | reference | `cmdb_ci` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | CI that the step affects. |
| `impact_threshold` | Impact threshold | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Impact limit used in change decisions (inferred). |
| `name` | Name | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Name of the step. |
| `order` | Order | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Position of the step within the pipeline. |
| `pipeline` | Pipeline | reference | `sn_devops_pipeline` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Pipeline that contains the step. |
| `pipeline_stage` | Orchestration stage | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Name of the stage or job in the outside tool, used for matching. |
| `record_type` | Record type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Technical type marker of the record. |
| `risk_threshold` | Risk threshold | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Risk limit used in change decisions (inferred). |
| `standard_change_template` | Standard change template | reference | `std_change_record_producer` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Standard change template for the change requests of this step. |
| `template` | Template | reference | `sys_template` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Template that fills in fields of the change request. |
| `type` | Type | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | What the step does. Filter on prod_deploy to count production deployments. |

## Inherited columns available on `sn_devops_step`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_step`.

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

### Choice values for `sn_devops_step.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `build_test` | Build and Test |
| `test` | Test |
| `deploy` | Deploy |
| `deploy_test` | Deploy and Test |
| `manual` | Manual |
| `prod_deploy` | Prod Deploy |

## Outgoing references from `sn_devops_step` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `business_service` | `cmdb_ci_service` | `business_service.name` |
| `change_approval_group` | `sys_user_group` | `change_approval_group.name` |
| `change_model` | `chg_model` | `change_model.?` |
| `configuration_item` | `cmdb_ci` | `configuration_item.name` |
| `pipeline` | `sn_devops_pipeline` | `pipeline.name` |
| `standard_change_template` | `std_change_record_producer` | `standard_change_template.name` |
| `template` | `sys_template` | `template.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_step` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_step_execution` | `step` | `sn_devops_step` |

## Related tables and join paths

- `sn_devops_pipeline` — via sn_devops_step.pipeline -> sn_devops_pipeline. Pipeline
- `sn_devops_step_execution` — via sn_devops_step_execution.step -> sn_devops_step. Runs of the step
- `cmdb_ci_service` — via sn_devops_step.business_service -> cmdb_ci_service. Service that is deployed
- `cmdb_ci` — via sn_devops_step.configuration_item -> cmdb_ci. Affected CI
- `sys_user_group` — via sn_devops_step.change_approval_group -> sys_user_group. Group for the change

## Notes for models

- Three levels are easy to mix up. A step is the modelled stage. An orchestration task (sn_devops_orchestration_task) is the job in the outside tool and points to its step. An execution is one run of either.
- type = prod_deploy marks production deployments. The delivery metrics in the docs depend on it.
- change_control tells whether the step needs a change request at all.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/devops-change-multimodel.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/associate-artifacts-jfrog.html
