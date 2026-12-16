---
table: cmdb_key_value
label: "Key Value"
extends: null
ancestors: []
group: cmdb-core
display_field: key
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/azure-vm-pattern.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/aws-classic-lb-pattern.html
---

# Key Value [`cmdb_key_value`]

**TL;DR:** Tags of CIs, mostly from cloud resources: one row per CI and tag. Use it to group cloud CIs by tags such as cost center, owner or environment.

- Table name: `cmdb_key_value`  |  Label: Key Value  |  Release: Brazil
- Class chain: `cmdb_key_value`
- Display field: `key` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_key_value`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `configuration_item` | Configuration item | reference | `cmdb_ci` | instance | CI that carries the tag. |
| `key` | Key | string |  | instance | Name of the tag. Spelling and case can differ between clouds and teams. |
| `tag` | Tag | string |  | instance | Technical grouping mark for the key. The tag name itself is in key. |
| `value` | Value | string |  | instance | Value of the tag, as text. |

## Inherited columns available on `cmdb_key_value`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_key_value`.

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

## Outgoing references from `cmdb_key_value` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `configuration_item` | `cmdb_ci` | `configuration_item.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci` — via cmdb_key_value.configuration_item -> cmdb_ci. CI with the tag
- `cmdb_ci_vm_instance` — via cmdb_key_value.configuration_item -> cmdb_ci_vm_instance. Cloud virtual machines

## Notes for models

- Join: configuration_item = cmdb_ci.sys_id, once per tag name, for example with key = owner. Without the filter on key every CI appears once per tag.
- To list untagged CIs use a left join with key in the join condition and look for empty results.
- Tag values are free text. Match them to cost centers or people by text, and expect misses.
- The tag sits on the resource that was tagged, such as the virtual machine instance or the cloud load balancer, not on the server CI that belongs to it.
- Filter on key, not on the column called tag.
- The checked instance has no rows.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/azure-vm-pattern.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/aws-classic-lb-pattern.html
