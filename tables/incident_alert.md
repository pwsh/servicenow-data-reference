---
table: incident_alert
label: "Incident Communication Plan"
extends: comm_plan
ancestors: [comm_plan]
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Incident Communications Management)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/explore-inci-comm-mngmt.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/incident-comm-plan-new-state-model.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/c_IncidentAlertContact.html
---

# Incident Communication Plan [`incident_alert`]

> **Plugin table:** created by the **[Incident Communications Management](../plugins/major-incident-management.md)** plugin; not on a base instance.

**TL;DR:** Communication plan of an incident, with facts about the disruption and its resolution. The label is Incident Communication Plan; the old name was incident alert.

- Table name: `incident_alert`  |  Label: Incident Communication Plan  |  Release: Brazil
- Class chain: `incident_alert` → `comm_plan`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `incident_alert`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `actual_disruption_time` | Actual disruption time | glide_duration |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | How long the disruption really took. |
| `affected_users` | Affected users | string (choice) |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Size band of the affected audience, not a number. |
| `background` | Background | string |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Background text about the event. |
| `bs_impact` | Business/Service impact | string (choice) |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Yes or no: is the business or a service affected. Text, not a boolean. |
| `estd_disruption_time` | Estimated disruption time | glide_duration |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | How long the disruption was expected to take. |
| `event_type` | Event type | string (choice) |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Nature of the event: outage, degradation, capacity, delay or fail-over. |
| `lessons_learned` | Lessons learned | string |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | What was learned from the event. |
| `resolution_code` | Resolution code | string (choice) |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Outcome of the plan. Set to complete by default, so check the state too. |
| `resolution_notes` | Resolution notes | string |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Text about how it was resolved. |
| `resolved_at` | Resolved | glide_date_time |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | When the plan was marked resolved. |
| `resolved_by` | Resolved by | reference | `sys_user` | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Person who marked it resolved. |
| `severity` | Severity | string (choice) |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Severity in words. Separate from incident.severity and priority. |
| `source_ci` | Source CI | reference | `cmdb_ci` | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | CI that the event started from. |
| `source_incident` | Source incident | reference | `incident` | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Incident this plan communicates about. Main join to incident. |
| `summary` | Summary | string |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Short account of the event. |
| `type` | Type | string (choice) |  | instance, plugin: [Incident Communications Management](../plugins/major-incident-management.md) | Audience: business or technical. |

## Inherited columns available on `incident_alert`

These come from parent classes (or are platform system fields) and can be queried directly on `incident_alert`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `assigned_to` | reference | `sys_user` | `comm_plan` |
| `assignment_group` | reference | `sys_user_group` | `comm_plan` |
| `closed_at` | glide_date_time |  | `comm_plan` |
| `closed_by` | reference | `sys_user` | `comm_plan` |
| `comm_plan_definition` | reference | `comm_plan_definition` | `comm_plan` |
| `comm_plan_type` | reference | `comm_plan_type_lookup` | `comm_plan` |
| `comments` | journal_input |  | `comm_plan` |
| `description` | string |  | `comm_plan` |
| `number` | string |  | `comm_plan` |
| `opened_at` | glide_date_time |  | `comm_plan` |
| `opened_by` | reference | `sys_user` | `comm_plan` |
| `order` | integer |  | `comm_plan` |
| `short_description` | string |  | `comm_plan` |
| `source` | reference | `task` | `comm_plan` |
| `state` | string |  | `comm_plan` |
| `work_notes` | journal_input |  | `comm_plan` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `incident_alert.affected_users`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0_25` | 0-25 |
| `25_100` | 25-100 |
| `100_250` | 100-250 |
| `250` | 250+ |

### Choice values for `incident_alert.bs_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `incident_alert.event_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `outage` | Outage |
| `degradation` | Degradation |
| `capacity` | Capacity |
| `sla_delay` | SLA/Delay |
| `fail_over` | Fail-Over |

### Choice values for `incident_alert.resolution_code`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `complete` | Complete |
| `complete_with_actions` | Complete with actions |
| `not_complete` | Not Complete |

### Choice values for `incident_alert.severity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `major` | Major |
| `high` | High |
| `medium` | Medium |
| `low` | Low |

### Choice values for `incident_alert.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `business` | Business Communication |
| `technical` | Technical Communication |

## Outgoing references from `incident_alert` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `resolved_by` | `sys_user` | `resolved_by.name` |
| `source_ci` | `cmdb_ci` | `source_ci.name` |
| `source_incident` | `incident` | `source_incident.number` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `comm_plan_definition` | `comm_plan_definition` | `comm_plan_definition.?` |
| `comm_plan_type` | `comm_plan_type_lookup` | `comm_plan_type.?` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `source` | `task` | `source.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `incident_alert` or its parents)

| From table | Column | Points at |
|---|---|---|
| `incident_alert_task` | `incident_alert` | `incident_alert` |
| `comm_task` | `comm_plan` | `comm_plan` |

## Related tables and join paths

- `incident` — via incident_alert.source_incident -> incident. The incident.
- `cmdb_ci` — via incident_alert.source_ci -> cmdb_ci. CI where it started.
- `incident_alert_task` — via incident_alert_task.incident_alert -> incident_alert. Messages of the plan.

## Notes for models

- Join to the incident with source_incident. The inherited source should point to the same task; compare both if one is empty (not checked).
- One incident can have several plans, for example business and technical. Count distinct source_incident for incidents.
- A closed incident can still have an open plan. Closing them together is a property that is off by default.
- Contacts are in the contact table: document holds the plan's sys_id and table its table name, user or group the recipient (inferred from the columns).
- bs_impact, severity, resolution_code and type have default values, so a filled column is no proof that somebody judged it.
- Durations are stored as a date-time counted from 1970-01-01 00:00:00. Convert to seconds before you average or compare.
- Instance check: plugin: Not on a base instance; created by the Incident Communications Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/explore-inci-comm-mngmt.html
- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/incident-comm-plan-new-state-model.html
- https://www.servicenow.com/docs/r/it-service-management/incident-communications-management/c_IncidentAlertContact.html
