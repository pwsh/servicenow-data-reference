---
table: task_cmdb_ci_business_app
label: "Task Business Application"
extends: null
ancestors: []
group: task-link
display_field: business_application
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
---

# Task Business Application [`task_cmdb_ci_business_app`]

**TL;DR:** Link between a task and a business application; one of the related lists copyable from an originating incident or change.

- Table name: `task_cmdb_ci_business_app`  |  Label: Task Business Application  |  Release: Brazil
- Class chain: `task_cmdb_ci_business_app`
- Display field: `business_application` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `task_cmdb_ci_business_app`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `task` | Task | reference | `task` | inferred (name inferred) | The task. |
| `business_application` | Business application | reference | `cmdb_ci_business_app` | inferred (name inferred) | The linked business application. |

## Inherited columns available on `task_cmdb_ci_business_app`

These come from parent classes (or are platform system fields) and can be queried directly on `task_cmdb_ci_business_app`.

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

## Outgoing references from `task_cmdb_ci_business_app` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `task` | `task` | `task.number` |
| `business_application` | `cmdb_ci_business_app` | `business_application.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `task` — via task_cmdb_ci_business_app.task. The task

## Notes for models

- Named in docs only (Business Applications related list, copy-related-list property); no columns documented. Business application CIs are also in cmdb_ci, so also consider task_ci. All three link tables must be checked to find every task touching a CI: task.cmdb_ci (single primary CI), task_ci (many affected CIs), task_cmdb_ci_service (impacted services/CIs); for requested items (sc_req_item) also check cmdb_ci. Related-list tables copied by 'copy incident' and change copy properties: task_ci, task_cmdb_ci_service, task_service_offering, task_cmdb_ci_business_app.
- Columns inferred, target table name uncertain (cmdb_ci_business_app likely).

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
