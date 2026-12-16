---
table: sn_grc_m2m_issue_base
label: "Issue to base object"
extends: null
ancestors: []
group: grc
display_field: null
release: brazil
kind: table
availability: plugin (GRC: Profiles)
sources:
---

# Issue to base object [`sn_grc_m2m_issue_base`]

> **Plugin table:** created by the **[GRC: Profiles](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** Parent class for links between a GRC issue and other GRC records. The child table says what the issue is linked to.

- Table name: `sn_grc_m2m_issue_base`  |  Label: Issue to base object  |  Release: Brazil
- Class chain: `sn_grc_m2m_issue_base`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_grc_m2m_issue_item`

## Columns defined on `sn_grc_m2m_issue_base`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `is_derived` | Is derived | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if the link was derived from another link instead of being set directly. |
| `is_originator` | Originator | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True for the record the issue was generated from. |
| `sn_grc_issue` | Issue | reference | `sn_grc_issue` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The issue. |
| `source` | Source | glide_list | `sn_grc_m2m_issue_base` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Links this one was derived from. |

## Inherited columns available on `sn_grc_m2m_issue_base`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_grc_m2m_issue_base`.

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

## Outgoing references from `sn_grc_m2m_issue_base` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sn_grc_issue` | `sn_grc_issue` | `sn_grc_issue.number` |
| `source` | `sn_grc_m2m_issue_base` | comma-separated sys_ids; split then join |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_grc_m2m_issue_base` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_grc_m2m_issue_base` | `source` | `sn_grc_m2m_issue_base` |

## Related tables and join paths

- `sn_grc_issue` — via sn_grc_m2m_issue_base.sn_grc_issue -> sn_grc_issue. The issue

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Profiles plugin.
- sn_grc_m2m_issue_item links controls and risks. Other children link entities (sn_grc_m2m_issue_to_entity) and content (not curated).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

