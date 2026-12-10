---
table: svc_ci_assoc
label: "Service CI Association"
extends: null
ancestors: []
group: cmdb-service
display_field: ci_id
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
---

# Service CI Association [`svc_ci_assoc`]

**TL;DR:** Binds an application service to a CI to record which CIs belong to the service.

- Table name: `svc_ci_assoc`  |  Label: Service CI Association  |  Release: Brazil
- Class chain: `svc_ci_assoc`
- Display field: `ci_id` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `svc_ci_assoc`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `service_id` | Service | reference | `cmdb_ci_service` | inferred (name inferred) | The application service. |
| `ci_id` | CI | reference | `cmdb_ci` | inferred (name inferred) | The CI that is part of the service. |

## Inherited columns available on `svc_ci_assoc`

These come from parent classes (or are platform system fields) and can be queried directly on `svc_ci_assoc`.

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

## Outgoing references from `svc_ci_assoc` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `service_id` | `cmdb_ci_service` | `service_id.name` |
| `ci_id` | `cmdb_ci` | `ci_id.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_service_auto` — via svc_ci_assoc.service_id -> cmdb_ci_service. Service
- `cmdb_ci` — via svc_ci_assoc.ci_id -> cmdb_ci. Member CI

## Notes for models

- Use with cmdb_ci_service_auto to list membership. Column names are inferred; verify with the dictionary.
- Relationships between members remain in cmdb_rel_ci.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
