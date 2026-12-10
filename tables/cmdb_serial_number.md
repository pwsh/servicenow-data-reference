---
table: cmdb_serial_number
label: "Serial Number"
extends: null
ancestors: []
group: cmdb-core
display_field: serial_number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-hardware.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/r_SerialNumberTypes.html
  - https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/c_LoadBalancerCitrixNetscaler.html
---

# Serial Number [`cmdb_serial_number`]

**TL;DR:** Typed serial numbers of a hardware CI (many rows per CI).

- Table name: `cmdb_serial_number`  |  Label: Serial Number  |  Release: Brazil
- Class chain: `cmdb_serial_number`
- Display field: `serial_number` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_serial_number`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cmdb_ci` | Configuration Item | reference | `cmdb_ci` | instance | The hardware CI the serial belongs to. |
| `serial_number` | Serial Number | string |  | instance | The serial value. |
| `serial_number_type` | Serial Number Type | string (choice) |  | instance | Kind of serial: system, uuid, chassis, bios, baseboard; SNMP discovery adds others such as cisco_stack, cisco_chassis, foundry, apc_pdu. |
| `valid` | Valid | boolean |  | instance | Whether the serial is considered valid. |
| `absent` | Absent | boolean |  | instance |  |

## Inherited columns available on `cmdb_serial_number`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_serial_number`.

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

### Choice values for `cmdb_serial_number.serial_number_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `system` | system |
| `uuid` | uuid |
| `chassis` | chassis |
| `bios` | bios |
| `baseboard` | baseboard |

## Outgoing references from `cmdb_serial_number` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Notes for models

- Standalone table (not a CI class). The first identification step looks here before the CI serial_number column.
- Only the system serial is duplicated on the CI; other types live only here.
- Do not alter serial syntax (no custom prefixes); it breaks asset tracking.
- NetScaler page shows the reference as generic Configuration Item; hardware docs say Hardware. Modelled as cmdb_ci_hardware.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-hardware.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/r_SerialNumberTypes.html
- https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/c_LoadBalancerCitrixNetscaler.html
