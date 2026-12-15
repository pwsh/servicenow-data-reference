---
table: task_cmdb_ci_service
label: "Impacted Services"
extends: null
ancestors: []
group: task-link
display_field: cmdb_ci_service
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/change-management/t_ExtendMultipleCIAssociation.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
---

# Impacted Services [`task_cmdb_ci_service`]

**TL;DR:** Link between a task and an impacted service or CI. Backs the Impacted Services/CIs related list; often populated automatically from CI relationships.

- Table name: `task_cmdb_ci_service`  |  Label: Impacted Services  |  Release: Brazil
- Class chain: `task_cmdb_ci_service`
- Display field: `cmdb_ci_service` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `task_cmdb_ci_service`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `task` | Task | reference | `task` | instance | The task the service is impacted by. |
| `cmdb_ci_service` | Configuration Item | reference | `cmdb_ci` | instance | The impacted service or CI. |
| `manually_added` | Manually added | boolean |  | instance | True if a user added the row rather than impact calculation. |
| `discovery` | TD Discovery | reference | `discovery_status` | instance, plugin: [Discovery](../plugins/discovery.md) | Discovery run (status record) launched for this task's service CI. Set by the platform. |
| `discovery_last_updated` | TD Discovery Last Updated | glide_date_time |  | instance, plugin: [Discovery](../plugins/discovery.md) | When the linked discovery last reported progress for the service CI. |
| `discovery_state` | TD Discovery State | string |  | instance, plugin: [Discovery](../plugins/discovery.md) | State of the discovery for the service CI on the task. Updated by Discovery. |

## Inherited columns available on `task_cmdb_ci_service`

These come from parent classes (or are platform system fields) and can be queried directly on `task_cmdb_ci_service`.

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

## Outgoing references from `task_cmdb_ci_service` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `task` | `task` | `task.number` |
| `cmdb_ci_service` | `cmdb_ci` | `cmdb_ci_service.name` |
| `discovery` | `discovery_status` | `discovery.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `task_ci` — via same task. Affected CIs
- `cmdb_ci_service` — via task_cmdb_ci_service.cmdb_ci_service. The service

## Notes for models

- task.cmdb_ci = single primary CI; task_ci = affected CIs; task_cmdb_ci_service = impacted business/technical services, often auto-populated from CI relationships (see 'Refresh impacted services and CIs' pages). All three link tables must be checked to find every task touching a CI: task.cmdb_ci (single primary CI), task_ci (many affected CIs), task_cmdb_ci_service (impacted services/CIs); for requested items (sc_req_item) also check cmdb_ci. Related-list tables copied by 'copy incident' and change copy properties: task_ci, task_cmdb_ci_service, task_service_offering, task_cmdb_ci_business_app.
- Docs name the table and the related list 'Impacted Services/CIs' (list-control entry task_cmdb_ci_service.task) but no columns. Despite the name, the target column may reference any cmdb_ci, not only services.
- Column names task, cmdb_ci_service and manually_added are inferred and not cross-checked (CData redirected).
- Instance check: label: The docs call this table "Task Affected Service"; the instance label is "Impacted Services".

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/change-management/t_ExtendMultipleCIAssociation.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
