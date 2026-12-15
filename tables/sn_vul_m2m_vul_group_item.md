---
table: sn_vul_m2m_vul_group_item
label: "Remediation Task Item"
extends: null
ancestors: []
group: security
display_field: null
release: brazil
kind: table
availability: plugin (Vulnerability Response)
sources:
---

# Remediation Task Item [`sn_vul_m2m_vul_group_item`]

> **Plugin table:** created by the **[Vulnerability Response](../plugins/vulnerability-response.md)** plugin; not on a base instance.

**TL;DR:** Link table: one row puts one vulnerable item into one remediation task (sn_vul_vulnerability). It is the only path between the two.

- Table name: `sn_vul_m2m_vul_group_item`  |  Label: Remediation Task Item  |  Release: Brazil
- Class chain: `sn_vul_m2m_vul_group_item`
- Display field: `None` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vul_m2m_vul_group_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `group_risk_accepted_on_add` | Remediation task risk accepted | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | By its label, records whether the remediation task's risk was already accepted when the item was added (inferred). |
| `override_remediation_fields` | Override remediation fields | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | By its label, marks a link that overrides the remediation fields (inferred; which side wins is not verified). |
| `sn_vul_is_manual` | Manual | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True when the vulnerable item was added to the task by hand rather than by a rule or filter. |
| `sn_vul_vulnerability` | Remediation task | reference | `sn_vul_vulnerability` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | The remediation task side of the link. |
| `sn_vul_vulnerable_item` | Vulnerable item | reference | `sn_vul_vulnerable_item` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | The vulnerable item side of the link. |

## Inherited columns available on `sn_vul_m2m_vul_group_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vul_m2m_vul_group_item`.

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

## Outgoing references from `sn_vul_m2m_vul_group_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sn_vul_vulnerability` | `sn_vul_vulnerability` | `sn_vul_vulnerability.number` |
| `sn_vul_vulnerable_item` | `sn_vul_vulnerable_item` | `sn_vul_vulnerable_item.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_vul_vulnerable_item` — via sn_vul_m2m_vul_group_item.sn_vul_vulnerable_item -> sn_vul_vulnerable_item. The finding on one CI
- `sn_vul_vulnerability` — via sn_vul_m2m_vul_group_item.sn_vul_vulnerability -> sn_vul_vulnerability. The remediation task it is grouped into

## Notes for models

- One vulnerable item can be in zero, one or several remediation tasks, so joining through this table can multiply rows. sn_vul_vulnerable_item.is_in_group says whether an active link exists.
- Instance check: plugin: Not on a base instance; created by the Vulnerability Response plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

