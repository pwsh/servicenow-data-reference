---
table: sys_object_source
label: "Source"
extends: null
ancestors: []
group: cmdb-core
display_field: null
release: brazil
kind: table
availability: plugin (CI Identification)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/ire.html
---

# Source [`sys_object_source`]

> **Plugin table:** created by the **[CI Identification](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** Shows which source reported a CI and when: one row per CI, source and key in that source. Use it to see all sources of a CI.

- Table name: `sys_object_source`  |  Label: Source  |  Release: Brazil
- Class chain: `sys_object_source`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_object_source`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `id` | ID | string |  | instance, plugin: [CI Identification](../plugins/features-active-by-default.md) | Key of the CI in the source system. Use it to match records with that system. |
| `last_scan` | Last scan | glide_date_time |  | instance, plugin: [CI Identification](../plugins/features-active-by-default.md) | Last time this source reported the CI. Old dates show a source that no longer sees it. |
| `name` | Name | string |  | instance, plugin: [CI Identification](../plugins/features-active-by-default.md) | Name of the discovery source, such as an inventory tool or a connector. |
| `source_feed` | Source feed | string |  | instance, plugin: [CI Identification](../plugins/features-active-by-default.md) | Part or feed of the source that sent the CI. |
| `target_sys_id` | Target sys ID | document_id |  | instance, plugin: [CI Identification](../plugins/features-active-by-default.md) | sys_id of the record the source reported. Equals cmdb_ci.sys_id for CIs. |
| `target_table` | Target table | table_name |  | instance, plugin: [CI Identification](../plugins/features-active-by-default.md) | Table of the reported record. Add it to the filter when joining. |

## Inherited columns available on `sys_object_source`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_object_source`.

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

## Outgoing references from `sys_object_source` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci` — via sys_object_source.target_sys_id -> cmdb_ci. CI that was reported

## Notes for models

- Join: target_sys_id = cmdb_ci.sys_id. target_table names the class, which may be a child class of cmdb_ci.
- cmdb_ci.discovery_source holds only one source, the latest one. This table keeps one row for each.
- A CI can have several rows, so joining multiplies CIs. Group by CI and collect the names.
- A CI without a row was probably not loaded through identification with a source key, for example entered by hand (inferred).
- Compare last_scan per source to find CIs that one tool still sees and another no longer does.
- target_sys_id is a document ID, not a normal reference, so join it yourself. Rows of deleted CIs may remain (not checked).
- The checked instance has 12 rows.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/ire.html
