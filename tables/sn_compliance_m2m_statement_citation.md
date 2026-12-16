---
table: sn_compliance_m2m_statement_citation
label: "Control Objective to Citation"
extends: null
ancestors: []
group: grc
display_field: null
release: brazil
kind: table
availability: plugin (GRC: Policy and Compliance Management)
sources:
---

# Control Objective to Citation [`sn_compliance_m2m_statement_citation`]

> **Plugin table:** created by the **[GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** Link between a control objective and a citation. It shows which regulations a control objective helps to meet.

- Table name: `sn_compliance_m2m_statement_citation`  |  Label: Control Objective to Citation  |  Release: Brazil
- Class chain: `sn_compliance_m2m_statement_citation`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_compliance_m2m_statement_citation`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `has_imported` | Imported | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if the link came from an import. |
| `sn_compliance_citation` | Citation | reference | `sn_compliance_citation` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | The citation (requirement). |
| `sn_compliance_policy_statement` | Control objective | reference | `sn_compliance_policy_statement` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | The control objective linked to it. |

## Inherited columns available on `sn_compliance_m2m_statement_citation`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_compliance_m2m_statement_citation`.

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

## Outgoing references from `sn_compliance_m2m_statement_citation` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sn_compliance_citation` | `sn_compliance_citation` | `sn_compliance_citation.name` |
| `sn_compliance_policy_statement` | `sn_compliance_policy_statement` | `sn_compliance_policy_statement.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_compliance_policy_statement` — via .sn_compliance_policy_statement -> sn_compliance_policy_statement. Control objective
- `sn_compliance_citation` — via .sn_compliance_citation -> sn_compliance_citation. Citation

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Policy and Compliance Management plugin.
- Grouping controls through this table counts a control once per citation. Use COUNT(DISTINCT control.sys_id).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

