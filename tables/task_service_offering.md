---
table: task_service_offering
label: "Service Offerings"
extends: null
ancestors: []
group: task-link
display_field: service_offering
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
---

# Service Offerings [`task_service_offering`]

**TL;DR:** Link between a task and a service offering; backs the Service Offerings related list on tasks.

- Table name: `task_service_offering`  |  Label: Service Offerings  |  Release: Brazil
- Class chain: `task_service_offering`
- Display field: `service_offering` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `task_service_offering`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `task` | Task | reference | `task` | instance | The task. |
| `service_offering` | Service offering | reference | `service_offering` | instance | The linked service offering. |
| `manually_added` | Manually added | boolean |  | instance |  |

## Inherited columns available on `task_service_offering`

These come from parent classes (or are platform system fields) and can be queried directly on `task_service_offering`.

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

## Outgoing references from `task_service_offering` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `task` | `task` | `task.number` |
| `service_offering` | `service_offering` | `service_offering.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `service_offering` — via task_service_offering.service_offering. The offering

## Notes for models

- Named in docs only as a supported related table (Service Offerings) for copying related lists; no columns documented. All three link tables must be checked to find every task touching a CI: task.cmdb_ci (single primary CI), task_ci (many affected CIs), task_cmdb_ci_service (impacted services/CIs); for requested items (sc_req_item) also check cmdb_ci. Related-list tables copied by 'copy incident' and change copy properties: task_ci, task_cmdb_ci_service, task_service_offering, task_cmdb_ci_business_app.
- Columns inferred.
- Instance check: label: The docs call this table "Task Service Offering"; the instance label is "Service Offerings".

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
