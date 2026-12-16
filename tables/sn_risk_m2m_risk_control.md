---
table: sn_risk_m2m_risk_control
label: "Risk to Control"
extends: null
ancestors: []
group: grc
display_field: null
release: brazil
kind: table
availability: plugin (GRC: Risk Management)
sources:
---

# Risk to Control [`sn_risk_m2m_risk_control`]

> **Plugin table:** created by the **[GRC: Risk Management](../plugins/grc-risk-management.md)** plugin; not on a base instance.

**TL;DR:** Link between a risk and a control that helps to reduce it.

- Table name: `sn_risk_m2m_risk_control`  |  Label: Risk to Control  |  Release: Brazil
- Class chain: `sn_risk_m2m_risk_control`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_risk_m2m_risk_control`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `sn_compliance_control` | Control | reference | `sn_compliance_control` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | The control linked to the risk. |
| `sn_risk_risk` | Risk | reference | `sn_risk_risk` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | The risk. |

## Inherited columns available on `sn_risk_m2m_risk_control`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_risk_m2m_risk_control`.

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

## Outgoing references from `sn_risk_m2m_risk_control` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sn_compliance_control` | `sn_compliance_control` | `sn_compliance_control.name` |
| `sn_risk_risk` | `sn_risk_risk` | `sn_risk_risk.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_risk_risk` — via .sn_risk_risk -> sn_risk_risk. Risk
- `sn_compliance_control` — via .sn_compliance_control -> sn_compliance_control. Control

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Risk Management plugin.
- A risk can have many controls and a control can serve many risks. Aggregate before joining both sides to other tables.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

