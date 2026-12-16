---
table: sn_hr_core_position
label: "Position"
extends: null
ancestors: []
group: hr
display_field: position
release: brazil
kind: table
availability: plugin (Human Resources: Core)
sources:
---

# Position [`sn_hr_core_position`]

> **Plugin table:** created by the **[Human Resources: Core](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** A position in the organisation, such as Payroll Specialist.

- Table name: `sn_hr_core_position`  |  Label: Position  |  Release: Brazil
- Class chain: `sn_hr_core_position`
- Display field: `position` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_core_position`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if the position is in use. |
| `department` | Department | reference | `cmn_department` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Department the position belongs to. |
| `position` | Position | translated_text |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Name of the position. |
| `sn_hr_integr_fw_correlation_id` | Correlation ID | string |  | instance, plugin: [Enterprise Service Management Integrations Framework](../plugins/hr-service-delivery.md) | Key of the position in the outside HR system. |

## Inherited columns available on `sn_hr_core_position`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_core_position`.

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

## Outgoing references from `sn_hr_core_position` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `department` | `cmn_department` | `department.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_hr_core_position` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_core_job` | `position` | `sn_hr_core_position` |
| `sn_hr_core_profile` | `position` | `sn_hr_core_position` |

## Related tables and join paths

- `sn_hr_core_profile` — via sn_hr_core_profile.position -> sn_hr_core_position. People in the position
- `cmn_department` — via sn_hr_core_position.department -> cmn_department. Department

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Core plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

