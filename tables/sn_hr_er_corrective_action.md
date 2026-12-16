---
table: sn_hr_er_corrective_action
label: "Corrective Action"
extends: null
ancestors: []
group: hr
display_field: number
release: brazil
kind: table
availability: plugin (Human Resources: Employee Relations)
sources:
---

# Corrective Action [`sn_hr_er_corrective_action`]

> **Plugin table:** created by the **[Human Resources: Employee Relations](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** A measure taken after an allegation, from a verbal warning to termination.

- Table name: `sn_hr_er_corrective_action`  |  Label: Corrective Action  |  Release: Brazil
- Class chain: `sn_hr_er_corrective_action`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_er_corrective_action`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `allegation` | Allegation | reference | `sn_hr_er_allegation` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Allegation the action answers. |
| `also_present` | Also present | glide_list | `sys_user` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Other people at the discussion. |
| `corrective_action_type` | Corrective action type | string (choice) |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Verbal warning, written warning, suspension or termination. |
| `description` | Description | html |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Details of the action. Confidential. |
| `discussion_date` | Discussion date | glide_date |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Date of the discussion with the employee. |
| `discussion_held_by` | Discussion held by | reference | `sys_user` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Person who held the discussion. |
| `due_date` | Due date | glide_date_time |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | When the action has to be done. |
| `hr_case` | HR case | reference | `sn_hr_er_case` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Employee relations case. |
| `involved_party` | Involved party | reference | `sn_hr_er_involved_party` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Person the action applies to. |
| `number` | Number | string |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Number of the action. |
| `status` | Status | string (choice) |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Draft, ready, in progress or completed. |

## Inherited columns available on `sn_hr_er_corrective_action`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_er_corrective_action`.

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

### Choice values for `sn_hr_er_corrective_action.corrective_action_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `verbal` | Verbal warning |
| `written` | Written warning |
| `suspension` | Suspension |
| `termination` | Termination |

### Choice values for `sn_hr_er_corrective_action.status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `draft` | Draft |
| `ready` | Ready |
| `in_progress` | In progress |
| `completed` | Completed |

## Outgoing references from `sn_hr_er_corrective_action` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `allegation` | `sn_hr_er_allegation` | `allegation.allegation_subtype` |
| `also_present` | `sys_user` | comma-separated sys_ids; split then join |
| `discussion_held_by` | `sys_user` | `discussion_held_by.name` |
| `hr_case` | `sn_hr_er_case` | `hr_case.number` |
| `involved_party` | `sn_hr_er_involved_party` | `involved_party.display_name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_hr_er_case` — via sn_hr_er_corrective_action.hr_case -> sn_hr_er_case. The case
- `sn_hr_er_involved_party` — via sn_hr_er_corrective_action.involved_party -> sn_hr_er_involved_party. Person concerned

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Employee Relations plugin.
- It is not a task: it has its own status column and no assignment group.
- HR data is confidential. According to the docs, even a system administrator without an HR role sees only part of it, so an export can lack rows or values. Check who may see a report before you build it.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

