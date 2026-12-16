---
table: cmdb_software_instance
label: "Software Instance"
extends: null
ancestors: []
group: cmdb-app
display_field: software
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-server.html
---

# Software Instance [`cmdb_software_instance`]

**TL;DR:** One install of a software package on a server CI.

- Table name: `cmdb_software_instance`  |  Label: Software Instance  |  Release: Brazil
- Class chain: `cmdb_software_instance`
- Display field: `software` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_software_instance`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `installed_on` | Installed on | reference | `cmdb_ci` | instance | Server CI the software is installed on. |
| `software` | Product Name | reference | `cmdb_ci_spkg` | instance | The software package (label Product Name in docs). |
| `install_date` | Install date | glide_date |  | instance |  |
| `name` | Name | string |  | instance |  |
| `uninstall_string` | Uninstall string | string |  | instance |  |
| `sccm_group_id` | Sccm group ID | string |  | instance, plugin: [Service Graph Connector for Microsoft SCCM](../plugins/service-graph-connectors.md) | Group identifier from Microsoft SCCM. |
| `sccm_timestamp` | SCCM TimeStamp | glide_date_time |  | instance, plugin: [Service Graph Connector for Microsoft SCCM](../plugins/service-graph-connectors.md) | Timestamp from Microsoft SCCM. |

## Inherited columns available on `cmdb_software_instance`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_software_instance`.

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

## Outgoing references from `cmdb_software_instance` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `installed_on` | `cmdb_ci` | `installed_on.name` |
| `software` | `cmdb_ci_spkg` | `software.package_name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_server` — via installed_on -> cmdb_ci_server. Host
- `cmdb_ci_spkg` — via software -> cmdb_ci_spkg. Package

## Notes for models

- Docs: one-to-one reference to the server ('Installed on') and many-to-one to the Software class ('Product Name').
- Replaced by cmdb_sam_sw_install when SAM plugins are active. Column names inferred.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-server.html
