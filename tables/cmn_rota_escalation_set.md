---
table: cmn_rota_escalation_set
label: "Shift Escalation Set"
extends: null
ancestors: []
group: oncall
display_field: name
release: brazil
kind: table
availability: plugin (On-Call Scheduling)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/c_OnCallScheduling.html
---

# Shift Escalation Set [`cmn_rota_escalation_set`]

> **Plugin table:** created by the **[On-Call Scheduling](../plugins/on-call-scheduling.md)** plugin; not on a base instance.

**TL;DR:** A set of custom escalation steps for a shift, used when a record matches its table and condition.

- Table name: `cmn_rota_escalation_set`  |  Label: Shift Escalation Set  |  Release: Brazil
- Class chain: `cmn_rota_escalation_set`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_rota_escalation_set`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Whether the set is in use. |
| `cmn_rota` | Shift | reference | `cmn_rota` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Shift that owns this set. |
| `condition` | Condition | conditions |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Filter on the record that decides whether the set applies. |
| `default` | Default | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | True for the set the shift uses when no other matches. |
| `description` | Description | string |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Free text about the set. |
| `group` | Group | reference | `sys_user_group` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Support group of the set. |
| `group_escalation` | Group escalation | reference | `on_call_group_escalation` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Group-level escalation that this set belongs to, if any. |
| `name` | Name | string |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Name of the set. |
| `order` | Order | integer |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Sequence in which sets are tested; lower first. |
| `override_user_contact_preference` | Override user preference | boolean |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | True when the set's contact settings win over personal ones. |
| `table` | Table | table_name |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Name of the table whose records the set handles, such as incident. |

## Inherited columns available on `cmn_rota_escalation_set`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_rota_escalation_set`.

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

## Outgoing references from `cmn_rota_escalation_set` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cmn_rota` | `cmn_rota` | `cmn_rota.name` |
| `group` | `sys_user_group` | `group.name` |
| `group_escalation` | `on_call_group_escalation` | `group_escalation.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_rota_escalation_set` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmn_rota_esc_step_def` | `escalation_set` | `cmn_rota_escalation_set` |

## Related tables and join paths

- `cmn_rota` — via cmn_rota_escalation_set.cmn_rota -> cmn_rota. Shift that owns the set.
- `cmn_rota_esc_step_def` — via cmn_rota_esc_step_def.escalation_set -> cmn_rota_escalation_set. Steps of the set.
- `sys_user_group` — via cmn_rota_escalation_set.group -> sys_user_group. Group of the set.

## Notes for models

- Only relevant when cmn_rota.use_custom_escalation is true (inferred). Otherwise the order of the rosters decides.
- Sets are tested by order. default marks the fallback set.
- Instance check: plugin: Not on a base instance; created by the On-Call Scheduling plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/c_OnCallScheduling.html
