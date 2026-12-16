---
table: task_sla
label: "Task SLA"
extends: null
ancestors: []
group: task
display_field: sla
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_TaskSLATable.html
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_LegacySLAFields.html
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_SLATransitions.html
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_SLAConditions.html
---

# Task SLA [`task_sla`]

**TL;DR:** One SLA instance attached to a task; each task can have several. Use it to report on timers and breaches of incidents, requested items, catalog tasks and other tasks.

- Table name: `task_sla`  |  Label: Task SLA  |  Release: Brazil
- Class chain: `task_sla`
- Display field: `sla` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `task_sla`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `task` | Task | reference | `task` | instance | Task the SLA is attached to. |
| `sla` | SLA definition | reference | `contract_sla` | instance | SLA definition being tracked. |
| `stage` | Stage | string (choice) |  | instance | Where the SLA is in its life. |
| `has_breached` | Has breached | boolean |  | instance | True if the SLA has breached. |
| `start_time` | Start time | glide_date_time |  | instance | When the SLA started. |
| `end_time` | Stop time | glide_date_time |  | instance | When the SLA ended. |
| `planned_end_time` | Breach time | glide_date_time |  | instance | When the SLA will breach (planned end time), pause-adjusted. |
| `original_breach_time` | Original breach time | glide_date_time |  | instance | Breach time computed at first attachment. |
| `duration` | Actual elapsed time | glide_duration |  | instance | Elapsed time excluding pauses. |
| `percentage` | Actual elapsed percentage | percent_complete |  | instance | Percent of the SLA used. |
| `time_left` | Actual time left | glide_duration |  | instance | Time until breach. |
| `business_duration` | Business elapsed time | glide_duration |  | instance | Elapsed time within the schedule. |
| `business_percentage` | Business elapsed percentage | percent_complete |  | instance | Percent used within the schedule. |
| `business_time_left` | Business time left | glide_duration |  | instance | Schedule time remaining until breach. |
| `active` | Active | boolean |  | instance |  |
| `business_pause_duration` | Business pause duration | glide_duration |  | instance |  |
| `pause_duration` | Pause duration | glide_duration |  | instance |  |
| `pause_time` | Pause time | glide_date_time |  | instance |  |
| `schedule` | Schedule | reference | `cmn_schedule` | instance |  |
| `timezone` | Timezone | string (choice) |  | instance |  |

## Inherited columns available on `task_sla`

These come from parent classes (or are platform system fields) and can be queried directly on `task_sla`.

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

### Choice values for `task_sla.stage`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `in_progress` | In progress |
| `achieved` | Achieved |
| `breached` | Breached |
| `cancelled` | Cancelled |
| `paused` | Paused |
| `completed` | Completed |

## Outgoing references from `task_sla` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `task` | `task` | `task.number` |
| `sla` | `contract_sla` | `sla.name` |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `task` — via task_sla.task -> task. Task the SLA is attached to
- `contract_sla` — via task_sla.sla -> contract_sla. SLA definition

## Notes for models

- Stage choices (documented labels): In progress, Cancelled, Paused, Completed; Breached also exists with the 2010 SLA engine or compatibility mode. Stored values are inferred.
- has_breached is the reporting flag: true when the SLA has breached. It replaces the legacy made_sla on the task (opposite meaning) and sla_due; the task-level SLA fields are legacy and not updated by the SLA engine.
- Breach time is the same as planned end time and is adjusted for pauses (business pause when a schedule is used). Percentage fields are elapsed percent, so over 100 means breached.
- Lifecycle transitions: Attach, Pause, Resume, Complete, Reattach, Cancel, driven by the SLA definition's start/pause/resume/stop/reset/cancel conditions.
- To list a task's SLAs filter task = <sys_id>. SLA rows for any task table (incident, sc_req_item, sc_task, change) live here; the sla column points to the definition.
- Extending task is inferred (task_sla rows carry their own number); column names come from field labels in the docs and are inferred.
- active is inherited from task and is true while the SLA is running or paused.
- task_sla is a standalone table (it does not extend task); it links to its task via the task reference column (general platform knowledge — verify on instance).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_TaskSLATable.html
- https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_LegacySLAFields.html
- https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_SLATransitions.html
- https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_SLAConditions.html
