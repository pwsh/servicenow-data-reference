---
table: cmdb_ci_outage
label: "Outage"
extends: null
ancestors: []
group: cmdb-service
display_field: short_description
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/service-portfolio-management/create-SPM2-outages.html
  - https://www.servicenow.com/docs/r/it-service-management/task-outage/task-outage.html
---

# Outage [`cmdb_ci_outage`]

**TL;DR:** One period in which a CI or service was down, degraded or in planned downtime. Despite its name it is not a CI class.

- Table name: `cmdb_ci_outage`  |  Label: Outage  |  Release: Brazil
- Class chain: `cmdb_ci_outage`
- Display field: `short_description` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_ci_outage`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `begin` | Begin | glide_date_time |  | instance | When the disruption started. |
| `cmdb_ci` | Configuration Item | reference | `cmdb_ci` | instance | Main CI that was down. Further CIs are in cmdb_outage_ci_mtom. |
| `details` | Details | html |  | instance, plugin: [Service Portal - Service Status](../plugins/features-active-by-default.md) | Longer HTML text for people who follow the service status. |
| `duration` | Duration | glide_duration |  | instance | Length of the outage. Filled from begin and end when left empty. |
| `end` | End | glide_date_time |  | instance | When the disruption ended. Empty while it goes on. |
| `message` | Message | string |  | instance | Short reason shown on the service status display. |
| `number` | Number | string |  | instance, plugin: [Outage Numbering](../plugins/features-active-by-default.md) | Readable ID of the outage. |
| `short_description` | Short description | string |  | instance, plugin: [Task-Outage Relationship](../plugins/features-active-by-default.md) | One-line summary; display name of the row. |
| `task_number` | Task number | reference | `task` | instance, plugin: [Task-Outage Relationship](../plugins/features-active-by-default.md) | Task linked directly to the outage. For all linked tasks use task_outage. |
| `type` | Type | string (choice) |  | instance | Unplanned outage, planned outage or degradation. |

## Inherited columns available on `cmdb_ci_outage`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_outage`.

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

### Choice values for `cmdb_ci_outage.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `degradation` | Degradation |
| `outage` | Outage |
| `planned` | Planned Outage |

## Outgoing references from `cmdb_ci_outage` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `task_number` | `task` | `task_number.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_ci_outage` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_outage_ci_mtom` | `outage` | `cmdb_ci_outage` |
| `task_outage` | `outage` | `cmdb_ci_outage` |

## Related tables and join paths

- `cmdb_ci` — via cmdb_ci_outage.cmdb_ci -> cmdb_ci. CI or service that was down.
- `task_outage` — via task_outage.outage -> cmdb_ci_outage. Related incidents, problems and changes.
- `task` — via cmdb_ci_outage.task_number -> task. Directly linked task.
- `cmdb_outage_ci_mtom` — via cmdb_outage_ci_mtom.outage -> cmdb_ci_outage. Further CIs of the outage

## Notes for models

- duration is filled from begin and end if nobody typed a value, so it can differ from end minus begin. Compute end minus begin when you need the clock time.
- An open outage has an empty end. Use the current time for it or leave it out.
- Durations are stored as a date-time counted from 1970-01-01 00:00:00. Convert to seconds before you average or compare.
- Only type outage counts against availability of an offering. Keep planned and degradation apart.
- cmdb_ci is the main CI. More CIs of the same outage are in cmdb_outage_ci_mtom, so a report by CI needs both.
- Outages of one CI can overlap. Adding durations then counts the same minutes twice.
- An outage on a service can also list its child offerings as affected CIs.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/service-portfolio-management/create-SPM2-outages.html
- https://www.servicenow.com/docs/r/it-service-management/task-outage/task-outage.html
