---
table: sn_hr_er_allegation
label: "Allegation"
extends: null
ancestors: []
group: hr
display_field: allegation_subtype
release: brazil
kind: table
availability: plugin (Human Resources: Employee Relations)
sources:
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-er-allegation-types.html
---

# Allegation [`sn_hr_er_allegation`]

> **Plugin table:** created by the **[Human Resources: Employee Relations](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** One allegation in an employee relations case.

- Table name: `sn_hr_er_allegation`  |  Label: Allegation  |  Release: Brazil
- Class chain: `sn_hr_er_allegation`
- Display field: `allegation_subtype` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_er_allegation`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `allegation_subtype` | Allegation subtype | reference (choice) | `sn_hr_er_allegation_subtype` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | More exact kind of allegation. |
| `allegation_type` | Allegation type | reference (choice) | `sn_hr_er_allegation_type` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | General kind of allegation, such as fraud or theft. |
| `description` | Description | html |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | What is alleged. Confidential. |
| `hr_case` | HR case | reference | `sn_hr_er_case` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Employee relations case it belongs to. |
| `subjects_of_allegation` | Subjects of allegation | string |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | The people accused, as text. Use sn_hr_er_involved_party for a join. |

## Inherited columns available on `sn_hr_er_allegation`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_er_allegation`.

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

## Outgoing references from `sn_hr_er_allegation` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `allegation_subtype` | `sn_hr_er_allegation_subtype` | `allegation_subtype.?` |
| `allegation_type` | `sn_hr_er_allegation_type` | `allegation_type.?` |
| `hr_case` | `sn_hr_er_case` | `hr_case.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_hr_er_allegation` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_er_corrective_action` | `allegation` | `sn_hr_er_allegation` |

## Related tables and join paths

- `sn_hr_er_case` — via sn_hr_er_allegation.hr_case -> sn_hr_er_case. The case
- `sn_hr_er_corrective_action` — via sn_hr_er_corrective_action.allegation -> sn_hr_er_allegation. Actions

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Employee Relations plugin.
- Types and subtypes are in sn_hr_er_allegation_type and sn_hr_er_allegation_subtype (not curated).
- Which person an allegation is about is in sn_hr_er_m2m_allegation_party (not curated).
- HR data is confidential. According to the docs, even a system administrator without an HR role sees only part of it, so an export can lack rows or values. Check who may see a report before you build it.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-er-allegation-types.html
