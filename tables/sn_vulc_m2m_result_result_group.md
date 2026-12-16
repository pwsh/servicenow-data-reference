---
table: sn_vulc_m2m_result_result_group
label: "Remediation Tasks"
extends: null
ancestors: []
group: security
display_field: null
release: brazil
kind: table
availability: plugin (Configuration Compliance)
sources:
---

# Remediation Tasks [`sn_vulc_m2m_result_result_group`]

> **Plugin table:** created by the **[Configuration Compliance](../plugins/configuration-compliance.md)** plugin; not on a base instance.

**TL;DR:** Link between a configuration test result and a remediation task.

- Table name: `sn_vulc_m2m_result_result_group`  |  Label: Remediation Tasks  |  Release: Brazil
- Class chain: `sn_vulc_m2m_result_result_group`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vulc_m2m_result_result_group`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `assess_state` | Assess State | boolean |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | Internal flag for assessing the state. |
| `group` | Group | reference | `sn_vulc_result_group` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | The remediation task. |
| `override_remediation_fields` | Override remediation fields | boolean |  | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | If true, remediation fields are overridden. |
| `result` | Result | reference | `sn_vulc_result` | instance, plugin: [Configuration Compliance](../plugins/configuration-compliance.md) | The test result. |

## Inherited columns available on `sn_vulc_m2m_result_result_group`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vulc_m2m_result_result_group`.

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

## Outgoing references from `sn_vulc_m2m_result_result_group` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `group` | `sn_vulc_result_group` | `group.number` |
| `result` | `sn_vulc_result` | `result.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_vulc_result` — via .result -> sn_vulc_result. Test result
- `sn_vulc_result_group` — via .group -> sn_vulc_result_group. Remediation task

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Configuration Compliance plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

