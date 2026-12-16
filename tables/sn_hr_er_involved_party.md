---
table: sn_hr_er_involved_party
label: "Involved Party"
extends: null
ancestors: []
group: hr
display_field: display_name
release: brazil
kind: table
availability: plugin (Human Resources: Employee Relations)
sources:
---

# Involved Party [`sn_hr_er_involved_party`]

> **Plugin table:** created by the **[Human Resources: Employee Relations](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** A person in an employee relations case: complainant, subject of the allegation, witness or other.

- Table name: `sn_hr_er_involved_party`  |  Label: Involved Party  |  Release: Brazil
- Class chain: `sn_hr_er_involved_party`
- Display field: `display_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_er_involved_party`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `correlation_id` | Correlation ID | string |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Key of the party in an outside system. |
| `display_name` | Display name | string |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Name shown for the party. |
| `hr_case` | HR case | reference | `sn_hr_er_case` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Employee relations case. |
| `name` | Name | string |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Name, typed in for people without a user record. |
| `not_in_system` | Not in system | boolean |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | True if the person has no user record. |
| `type` | Type | string (choice) |  | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | Role in the case: complainant, subject of the allegation (stored as respondent), witness or other. |
| `user` | User | reference | `sys_user` | instance, plugin: [Human Resources: Employee Relations](../plugins/hr-service-delivery.md) | User record of the party. Empty if not_in_system is true. |

## Inherited columns available on `sn_hr_er_involved_party`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_er_involved_party`.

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

### Choice values for `sn_hr_er_involved_party.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `complainant` | Complainant |
| `respondent` | Subject of allegation |
| `witness` | Witness |
| `other` | Other |

## Outgoing references from `sn_hr_er_involved_party` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `hr_case` | `sn_hr_er_case` | `hr_case.number` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_hr_er_involved_party` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_er_corrective_action` | `involved_party` | `sn_hr_er_involved_party` |

## Related tables and join paths

- `sn_hr_er_case` — via sn_hr_er_involved_party.hr_case -> sn_hr_er_case. The case
- `sys_user` — via sn_hr_er_involved_party.user -> sys_user. The person

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Employee Relations plugin.
- The subject of an allegation is stored as type = respondent.
- HR data is confidential. According to the docs, even a system administrator without an HR role sees only part of it, so an export can lack rows or values. Check who may see a report before you build it.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

