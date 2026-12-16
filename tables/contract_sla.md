---
table: contract_sla
label: "SLA Definition"
extends: sys_metadata
ancestors: [sys_metadata]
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
- Class chain: `contract_sla` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `contract_sla`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | translated_text |  | instance | SLA name. |
| `collection` | Table | table_name |  | instance | Task table the SLA applies to. |
| `duration` | Duration | glide_duration |  | instance | Target duration. |
| `schedule` | Schedule | reference (choice) | `cmn_schedule` | instance | Business schedule for the timer. |
| `start_condition` | Start condition | conditions |  | instance | Attach when these match. |
| `pause_condition` | Pause condition | conditions |  | instance | Pause the timer while these match. |
| `stop_condition` | Stop condition | conditions |  | instance | Complete the SLA when these match. |
| `cancel_condition` | Cancel condition | conditions |  | instance | Cancel the SLA when these match. |
| `active` | Active | boolean |  | instance |  |
| `condition_class` | Condition type | reference (choice) | `sla_condition_class` | instance |  |
| `duration_type` | Duration type | reference (choice) | `cmn_relative_duration` | instance |  |
| `enable_logging` | Enable logging | boolean |  | instance |  |
| `flow` | Flow | reference | `sys_hub_flow` | instance |  |
| `relative_duration_works_on` | Relative duration works on | string (choice) |  | instance |  |
| `reset_action` | Reset action | string (choice) |  | instance |  |
| `reset_condition` | Reset condition | conditions |  | instance |  |
| `resume_condition` | Resume condition | conditions |  | instance |  |
| `retroactive` | Retroactive start | boolean |  | instance |  |
| `retroactive_pause` | Retroactive pause | boolean |  | instance |  |
| `schedule_source` | Schedule source | string (choice) |  | instance |  |
| `schedule_source_field` | Schedule source field | field_name |  | instance |  |
| `set_start_to` | Set start to | field_name |  | instance |  |
| `sys_overrides` | Overrides | reference | `contract_sla` | instance |  |
| `target` | Target | string (choice) |  | instance |  |
| `timezone` | Timezone | string (choice) |  | instance |  |
| `timezone_source` | Timezone source | string (choice) |  | instance |  |
| `type` | Type | string (choice) |  | instance |  |
| `vendor` | Vendor | reference | `core_company` | instance |  |
| `when_to_cancel` | When to cancel | string (choice) |  | instance |  |
| `when_to_resume` | When to resume | string (choice) |  | instance |  |
| `workflow` | Workflow | reference | `wf_workflow` | instance |  |

## Inherited columns available on `contract_sla`

These come from parent classes (or are platform system fields) and can be queried directly on `contract_sla`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_name` | string |  | `sys_metadata` |
| `sys_package` | reference | `sys_package` | `sys_metadata` |
| `sys_policy` | string |  | `sys_metadata` |
| `sys_scope` | reference | `sys_scope` | `sys_metadata` |
| `sys_update_name` | string |  | `sys_metadata` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `contract_sla.duration_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NULL_OVERRIDE` | User specified duration |

### Choice values for `contract_sla.relative_duration_works_on`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Task record` | Task record |
| `SLA record` | SLA record |

### Choice values for `contract_sla.reset_action`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `cancel` | Cancel existing Task SLA |
| `complete` | Complete existing Task SLA |

### Choice values for `contract_sla.schedule_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_schedule` | No schedule |
| `sla_definition` | SLA definition |
| `task_field` | Task field |

### Choice values for `contract_sla.target`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `response` | Response |
| `resolution` | Resolution |

### Choice values for `contract_sla.timezone_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `task.caller_id.time_zone` | The caller's time zone |
| `sla.timezone` | The SLA definition's time zone |
| `task.cmdb_ci.location.time_zone` | The CI's location's time zone |
| `task.location.time_zone` | The task's location's time zone |
| `task.caller_id.location.time_zone` | The caller's location's time zone |

### Choice values for `contract_sla.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `SLA` | SLA |
| `OLA` | OLA |
| `Underpinning contract` | Underpinning contract |

### Choice values for `contract_sla.when_to_cancel`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_match` | Start conditions are not met |
| `on_condition` | Cancel conditions are met |
| `never` | Never |

### Choice values for `contract_sla.when_to_resume`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_match` | Pause conditions are not met |
| `on_condition` | Resume conditions are met |

## Outgoing references from `contract_sla` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `schedule` | `cmn_schedule` | `schedule.name` |
| `condition_class` | `sla_condition_class` | `condition_class.?` |
| `duration_type` | `cmn_relative_duration` | `duration_type.?` |
| `flow` | `sys_hub_flow` | `flow.?` |
| `sys_overrides` | `contract_sla` | `sys_overrides.name` |
| `vendor` | `core_company` | `vendor.name` |
| `workflow` | `wf_workflow` | `workflow.?` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `contract_sla` or its parents)

| From table | Column | Points at |
|---|---|---|
| `contract_sla` | `sys_overrides` | `contract_sla` |
| `task_sla` | `sla` | `contract_sla` |

## Related tables and join paths

- `task_sla` — via task_sla.sla -> contract_sla. Instances of this definition

## Notes for models

- Names and types here come from platform knowledge; the Brazil docs describe the conditions conceptually only.
- Conditions (start, pause, resume, stop, reset, cancel) decide the transitions Attach, Pause, Resume, Complete, Reattach, Cancel on task_sla.
- Actual SLA instances are in task_sla; report there, not here.
- The Table column on the form is the collection column.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_SLAConditions.html
- https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_SLATransitions.html
