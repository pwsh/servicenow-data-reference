---
table: sn_grc_m2m_issue_item
label: "Issue to Item"
extends: sn_grc_m2m_issue_base
ancestors: [sn_grc_m2m_issue_base]
group: grc
display_field: null
release: brazil
kind: table
availability: plugin (GRC: Profiles)
sources:
---

# Issue to Item [`sn_grc_m2m_issue_item`]

> **Plugin table:** created by the **[GRC: Profiles](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** Link between a GRC issue and a control or risk. Use it to find every control or risk an issue touches.

- Table name: `sn_grc_m2m_issue_item`  |  Label: Issue to Item  |  Release: Brazil
- Class chain: `sn_grc_m2m_issue_item` → `sn_grc_m2m_issue_base`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_grc_m2m_issue_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `sn_grc_item` | Name | reference | `sn_grc_item` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The control or risk related to the issue. |

## Inherited columns available on `sn_grc_m2m_issue_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_grc_m2m_issue_item`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `is_derived` | boolean |  | `sn_grc_m2m_issue_base` |
| `is_originator` | boolean |  | `sn_grc_m2m_issue_base` |
| `sn_grc_issue` | reference | `sn_grc_issue` | `sn_grc_m2m_issue_base` |
| `source` | glide_list | `sn_grc_m2m_issue_base` | `sn_grc_m2m_issue_base` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `sn_grc_m2m_issue_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sn_grc_item` | `sn_grc_item` | `sn_grc_item.name` |
| `sn_grc_issue` | `sn_grc_issue` | `sn_grc_issue.number` |
| `source` | `sn_grc_m2m_issue_base` | comma-separated sys_ids; split then join |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_grc_m2m_issue_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_grc_m2m_issue_base` | `source` | `sn_grc_m2m_issue_base` |

## Related tables and join paths

- `sn_grc_item` — via sn_grc_m2m_issue_item.sn_grc_item -> sn_grc_item. Control or risk
- `sn_grc_issue` — via sn_grc_m2m_issue_item.sn_grc_issue -> sn_grc_issue. The issue

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Profiles plugin.
- The issue column sn_grc_issue is inherited from sn_grc_m2m_issue_base.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

