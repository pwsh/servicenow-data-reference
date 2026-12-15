---
table: sn_ti_m2m_task_observable
label: "Task Observable"
extends: null
ancestors: []
group: security
display_field: null
release: brazil
kind: table
availability: plugin (Threat Intelligence Support Common)
sources:
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/sec-inc-observables.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/show-related-items-for-si.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/sir-records.html
---

# Task Observable [`sn_ti_m2m_task_observable`]

> **Plugin table:** created by the **[Threat Intelligence Support Common](../plugins/security-incident-response.md)** plugin; not on a base instance.

**TL;DR:** Link table between a task (usually a security incident, also response tasks and security cases) and an observable, with the role (context) the observable plays in that task.

- Table name: `sn_ti_m2m_task_observable`  |  Label: Task Observable  |  Release: Brazil
- Class chain: `sn_ti_m2m_task_observable`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_ti_m2m_task_observable`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `context` | Context | reference | `sn_ti_observable_context_type` | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Role of the observable in this task (sn_ti_observable_context_type), for example source or destination. |
| `lookup_requested` | Lookup requested | boolean |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | True once a threat lookup was requested for this observable from this task. |
| `observable` | Observable | reference | `sn_ti_observable` | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | The observable (sn_ti_observable). |
| `task` | Task | reference | `task` | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | The task the observable belongs to: usually a security incident, also a response task or security case. |

## Inherited columns available on `sn_ti_m2m_task_observable`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_ti_m2m_task_observable`.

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

## Outgoing references from `sn_ti_m2m_task_observable` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `context` | `sn_ti_observable_context_type` | `context.?` |
| `observable` | `sn_ti_observable` | `observable.value` |
| `task` | `task` | `task.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_si_incident` — via sn_ti_m2m_task_observable.task -> sn_si_incident. The security incident (task is a task reference)
- `sn_ti_observable` — via sn_ti_m2m_task_observable.observable -> sn_ti_observable. The observable
- `sn_ti_observable_context_type` — via sn_ti_m2m_task_observable.context -> sn_ti_observable_context_type. Role of the observable in the task

## Notes for models

- No column is flagged as display value in sys_dictionary, so references to this table show a fallback value; show observable.value instead.
- task references task, so filter on task.sys_class_name (sn_si_incident, sn_si_task, sn_ti_case) when only security incidents are wanted.
- context references sn_ti_observable_context_type (3 rows on the checked PDI; not curated). A Destination context is excluded by default from the Related Users and Related Configuration Items lists (property sn_si.link_dest_ip).
- Similar security incidents are incidents that share an observable through this table.
- Lookup and sandbox results can point back at the link row (sn_ti_sandbox_submission_results.task_observable).
- Instance check: plugin: Not on a base instance; created by the Threat Intelligence Support Common plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/security-incident-response/sec-inc-observables.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/show-related-items-for-si.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/sir-records.html
