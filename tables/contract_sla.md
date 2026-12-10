---
table: contract_sla
label: "SLA Definition"
extends: null
ancestors: []
group: task
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_SLAConditions.html
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_SLATransitions.html
---

# SLA Definition [`contract_sla`]

**TL;DR:** Definition of an SLA: the target duration and the conditions that start, pause, stop and cancel it on a table of tasks.

- Table name: `contract_sla`  |  Label: SLA Definition  |  Release: Brazil
- Class chain: `contract_sla`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `contract_sla`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | inferred (name inferred) | SLA name. |
| `collection` | Table | table_name |  | inferred (name inferred) | Task table the SLA applies to. |
| `duration` | Duration | glide_duration |  | inferred (name inferred) | Target duration. |
| `schedule` | Schedule | reference | `cmn_schedule` | inferred (name inferred) | Business schedule for the timer. |
| `start_condition` | Start condition | conditions |  | inferred (name inferred) | Attach when these match. |
| `pause_condition` | Pause condition | conditions |  | inferred (name inferred) | Pause the timer while these match. |
| `stop_condition` | Stop condition | conditions |  | inferred (name inferred) | Complete the SLA when these match. |
| `cancel_condition` | Cancel condition | conditions |  | inferred (name inferred) | Cancel the SLA when these match. |

## Inherited columns available on `contract_sla`

These come from parent classes (or are platform system fields) and can be queried directly on `contract_sla`.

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

## Outgoing references from `contract_sla` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `schedule` | `cmn_schedule` | `schedule.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `contract_sla` or its parents)

| From table | Column | Points at |
|---|---|---|
| `task_sla` | `sla` | `contract_sla` |

## Related tables and join paths

- `task_sla` — via task_sla.sla -> contract_sla. Instances of this definition

## Notes for models

- Names and types here come from platform knowledge; the Brazil docs describe the conditions conceptually only.
- Conditions (start, pause, resume, stop, reset, cancel) decide the transitions Attach, Pause, Resume, Complete, Reattach, Cancel on task_sla.
- Actual SLA instances are in task_sla; report there, not here.
- The Table column on the form is the collection column.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_SLAConditions.html
- https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_SLATransitions.html
