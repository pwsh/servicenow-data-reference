---
table: comm_plan
label: "Communication Plan"
extends: null
ancestors: []
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Task Communications Management)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/communication-plan-definition.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/incident-comm-plan-new-state-model.html
---

# Communication Plan [`comm_plan`]

> **Plugin table:** created by the **[Task Communications Management](../plugins/major-incident-management.md)** plugin; not on a base instance.

**TL;DR:** General plan for keeping people informed about a task. For incidents the rows are in the child table incident_alert.

- Table name: `comm_plan`  |  Label: Communication Plan  |  Release: Brazil
- Class chain: `comm_plan`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `incident_alert`

## Columns defined on `comm_plan`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `assigned_to` | Assigned to | reference | `sys_user` | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Person responsible for the communication. |
| `assignment_group` | Assignment group | reference | `sys_user_group` | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Group responsible for the communication. |
| `closed_at` | Closed | glide_date_time |  | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | When the plan was closed. Empty while it is open. |
| `closed_by` | Closed by | reference | `sys_user` | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Person who closed the plan. |
| `comm_plan_definition` | Communication plan definition | reference | `comm_plan_definition` | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Template the plan was made from. Empty for a plan made by hand. |
| `comm_plan_type` | Type | reference | `comm_plan_type_lookup` | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Kind of communication, from a lookup table. |
| `comments` | Comments | journal_input |  | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Entries visible to others. Journal text is kept in sys_journal_field. |
| `description` | Description | string |  | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Longer text about the plan. |
| `number` | Number | string |  | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Readable ID of the plan. |
| `opened_at` | Opened | glide_date_time |  | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | When the plan was created. |
| `opened_by` | Opened by | reference | `sys_user` | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Person who created the plan. |
| `order` | Order | integer |  | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Sort position among plans. |
| `short_description` | Short description | string |  | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Title of the plan. |
| `source` | Source | reference | `task` | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Task the plan is about, for example the major incident. |
| `state` | State | string (choice) |  | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Open, canceled or closed. Text values, not task numbers. |
| `work_notes` | Work notes | journal_input |  | instance, plugin: [Task Communications Management](../plugins/major-incident-management.md) | Internal entries. Journal text is kept in sys_journal_field. |

## Inherited columns available on `comm_plan`

These come from parent classes (or are platform system fields) and can be queried directly on `comm_plan`.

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

### Choice values for `comm_plan.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `open` | Open |
| `cancelled` | Canceled |
| `closed` | Closed |

## Outgoing references from `comm_plan` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `comm_plan_definition` | `comm_plan_definition` | `comm_plan_definition.?` |
| `comm_plan_type` | `comm_plan_type_lookup` | `comm_plan_type.?` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `source` | `task` | `source.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `comm_plan` or its parents)

| From table | Column | Points at |
|---|---|---|
| `comm_task` | `comm_plan` | `comm_plan` |

## Related tables and join paths

- `task` — via comm_plan.source -> task. Task the plan is about.
- `comm_task` — via comm_task.comm_plan -> comm_plan. Messages to send.
- `incident_alert` — via incident_alert.source_incident -> incident. Child table for incidents.

## Notes for models

- Not a task: no priority or SLA columns, and state holds text (open, closed, cancelled).
- All 13 plans on the checked instance are incident plans. Query incident_alert to get the incident fields.
- source points to the task. Incident plans also have source_incident.
- Instance check: plugin: Not on a base instance; created by the Task Communications Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/communication-plan-definition.html
- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/incident-comm-plan-new-state-model.html
