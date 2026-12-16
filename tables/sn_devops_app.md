---
table: sn_devops_app
label: "App"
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

# App [`sn_devops_app`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** An application as the DevOps tools see it. It groups plans, repositories and pipelines, and links them to a business application.

- Table name: `sn_devops_app`  |  Label: App  |  Release: Brazil
- Class chain: `sn_devops_app`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_app`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True while the app is in use. |
| `business_app` | Business app | reference | `cmdb_ci_business_app` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Business application in the CMDB that this DevOps app stands for. Use it to reach owners and departments. |
| `creation_source` | Creation source | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | How the app record came to exist. The values are not documented here. |
| `log_level` | Log Level | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | How much detail is logged for this app. Technical setting. |
| `managed_by_group` | Maintained by | glide_list | `sys_user_group` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Groups that maintain the app. A list, so one row can hold several groups. |
| `name` | Name | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Name of the app. Use it as the label in reports. |
| `owner` | Owner | reference | `sys_user` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Person who owns the app. |
| `record_type` | Record type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Technical type marker of the record. |
| `sdlc_component` | SDLC Component | reference | `cmdb_ci_sdlc_component` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Software component CI linked to this app. |

## Inherited columns available on `sn_devops_app`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_app`.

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

### Choice values for `sn_devops_app.log_level`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Error` | Error |
| `Warning` | Warning |
| `Information` | Information |
| `Debug` | Debug |
| `Trace` | Trace |

## Outgoing references from `sn_devops_app` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `business_app` | `cmdb_ci_business_app` | `business_app.name` |
| `managed_by_group` | `sys_user_group` | comma-separated sys_ids; split then join |
| `owner` | `sys_user` | `owner.name` |
| `sdlc_component` | `cmdb_ci_sdlc_component` | `sdlc_component.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_app` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_change_reference` | `app` | `sn_devops_app` |
| `sn_devops_pipeline` | `app` | `sn_devops_app` |
| `sn_devops_repository` | `app` | `sn_devops_app` |

## Related tables and join paths

- `cmdb_ci_business_app` — via sn_devops_app.business_app -> cmdb_ci_business_app. Business application
- `cmdb_ci_sdlc_component` — via sn_devops_app.sdlc_component -> cmdb_ci_sdlc_component. Software component CI
- `sys_user` — via sn_devops_app.owner -> sys_user. App owner
- `sn_devops_pipeline` — via sn_devops_pipeline.app -> sn_devops_app. Pipelines of the app
- `sn_devops_repository` — via sn_devops_repository.app -> sn_devops_app. Repositories of the app

## Notes for models

- The path to the CMDB is business_app. It can be empty, so use a left join.
- Pipelines and repositories point to the app directly. Plans are linked through sn_devops_m2m_app_plan, artifacts through sn_devops_m2m_app_artifact (no rows on the checked instance).
- managed_by_group is a list. Joining on it multiplies rows.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
