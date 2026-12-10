---
table: cmdb_ci_computer
label: "Computer"
extends: cmdb_ci_hardware
ancestors: [cmdb_ci_hardware, cmdb_ci]
group: cmdb-hardware
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-computer.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
---

# Computer [`cmdb_ci_computer`]

**TL;DR:** Computer hardware properties (CPU, memory, disk, OS), physical or virtual.

- Table name: `cmdb_ci_computer`  |  Label: Computer  |  Release: Brazil
- Class chain: `cmdb_ci_computer` → `cmdb_ci_hardware` → `cmdb_ci`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_server`, `cmdb_ci_aix_server`, `cmdb_ci_hpux_server`, `cmdb_ci_lb`, `cmdb_ci_lb_a10`, `cmdb_ci_lb_ace`, `cmdb_ci_lb_alteon`, `cmdb_ci_lb_backend_server`, `cmdb_ci_lb_bigip`, `cmdb_ci_lb_f5_gtm`, `cmdb_ci_lb_f5_ltm`, `cmdb_ci_lb_cisco_csm`, `cmdb_ci_lb_cisco_css`, `cmdb_ci_lb_cisco_gss`, `cmdb_ci_lb_isa`, `cmdb_ci_lb_netscaler`, `cmdb_ci_lb_radware`, `cmdb_ci_nsx_lb`, `cmdb_ci_lb_network`, `cmdb_ci_linux_server`, `cmdb_ci_mainframe`, `cmdb_ci_solaris_server`, `cmdb_ci_unix_server`, `cmdb_ci_virtualization_server`, `cmdb_ci_esx_server`, `cmdb_ci_win_server`

## Columns defined on `cmdb_ci_computer`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cd_rom` | CD-ROM | boolean |  | documented (name inferred) | Whether a CD-ROM drive exists. |
| `cd_speed` | CD speed | integer |  | documented (name inferred) | Speed of the CD-ROM drive. |
| `chassis_type` | Chassis type | string (choice) |  | documented | Type of computer chassis. |
| `cpu_core_count` | CPU core count | integer |  | documented | Cores per CPU. |
| `cpu_core_thread` | CPU core thread | integer |  | documented | Threads per core. |
| `cpu_count` | CPU count | integer |  | documented | Number of CPUs. |
| `cpu_name` | CPU name | string |  | documented | Name of the CPU. |
| `cpu_speed` | CPU speed (MHz) | integer |  | documented | CPU speed in MHz. |
| `cpu_type` | CPU type | string |  | documented | CPU type. |
| `cpu_manufacturer` | CPU manufacturer | reference | `core_company` | documented | Company that makes the CPU. |
| `disk_space` | Disk space (GB) | decimal |  | documented | Total non-removable disk capacity in GB. |
| `floppy` | Floppy | string |  | documented (name inferred) | Type of floppy drive. |
| `form_factor` | Form factor | string (choice) |  | documented (name inferred) | Form factor of the computer. |
| `object_id` | Object ID | string |  | documented (name inferred) | Identifier of the computer in its source, for example a VM id. |
| `os` | Operating system | string (choice) |  | documented | Operating system name. |
| `os_address_width` | OS address width (bits) | integer |  | documented (name inferred) | 32 or 64. |
| `os_domain` | OS domain | string |  | documented | OS domain (Windows domain). |
| `os_service_pack` | OS service pack | string |  | documented | Installed service pack. |
| `os_version` | OS version | string |  | documented | Operating system version. |
| `ram` | RAM (MB) | integer |  | documented | Memory in MB. |
| `virtual` | Is virtual | boolean |  | documented (name inferred) | True when the computer runs as a virtual machine (docs label: IsVirtual). |

## Inherited columns available on `cmdb_ci_computer`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_computer`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `hardware_status` | string |  | `cmdb_ci_hardware` |
| `hardware_substatus` | string |  | `cmdb_ci_hardware` |
| `default_gateway` | string |  | `cmdb_ci_hardware` |
| `name` | string |  | `cmdb_ci` |
| `asset_tag` | string |  | `cmdb_ci` |
| `serial_number` | string |  | `cmdb_ci` |
| `model_number` | string |  | `cmdb_ci` |
| `model_id` | reference | `cmdb_model` | `cmdb_ci` |
| `manufacturer` | reference | `core_company` | `cmdb_ci` |
| `vendor` | reference | `core_company` | `cmdb_ci` |
| `company` | reference | `core_company` | `cmdb_ci` |
| `owned_by` | reference | `sys_user` | `cmdb_ci` |
| `managed_by` | reference | `sys_user` | `cmdb_ci` |
| `assigned_to` | reference | `sys_user` | `cmdb_ci` |
| `supported_by` | reference | `sys_user` | `cmdb_ci` |
| `support_group` | reference | `sys_user_group` | `cmdb_ci` |
| `assignment_group` | reference | `sys_user_group` | `cmdb_ci` |
| `change_control` | reference | `sys_user_group` | `cmdb_ci` |
| `cost_center` | reference | `cmn_cost_center` | `cmdb_ci` |
| `department` | reference | `cmn_department` | `cmdb_ci` |
| `location` | reference | `cmn_location` | `cmdb_ci` |
| `asset` | reference | `alm_asset` | `cmdb_ci` |
| `maintenance_schedule` | reference | `cmn_schedule` | `cmdb_ci` |
| `schedule` | reference | `cmn_schedule` | `cmdb_ci` |
| `install_status` | integer |  | `cmdb_ci` |
| `operational_status` | integer |  | `cmdb_ci` |
| `category` | string |  | `cmdb_ci` |
| `subcategory` | string |  | `cmdb_ci` |
| `short_description` | string |  | `cmdb_ci` |
| `comments` | string |  | `cmdb_ci` |
| `attributes` | string |  | `cmdb_ci` |
| `ip_address` | ip_addr |  | `cmdb_ci` |
| `mac_address` | string |  | `cmdb_ci` |
| `fqdn` | string |  | `cmdb_ci` |
| `dns_domain` | string |  | `cmdb_ci` |
| `discovery_source` | string |  | `cmdb_ci` |
| `first_discovered` | glide_date_time |  | `cmdb_ci` |
| `last_discovered` | glide_date_time |  | `cmdb_ci` |
| `correlation_id` | string |  | `cmdb_ci` |
| `start_date` | glide_date_time |  | `cmdb_ci` |
| `install_date` | glide_date_time |  | `cmdb_ci` |
| `assigned` | glide_date_time |  | `cmdb_ci` |
| `checked_in` | glide_date_time |  | `cmdb_ci` |
| `checked_out` | glide_date_time |  | `cmdb_ci` |
| `due` | glide_date_time |  | `cmdb_ci` |
| `due_in` | string |  | `cmdb_ci` |
| `order_date` | glide_date_time |  | `cmdb_ci` |
| `delivery_date` | glide_date_time |  | `cmdb_ci` |
| `purchase_date` | glide_date |  | `cmdb_ci` |
| `warranty_expiration` | glide_date |  | `cmdb_ci` |
| `cost` | currency |  | `cmdb_ci` |
| `cost_cc` | string |  | `cmdb_ci` |
| `gl_account` | string |  | `cmdb_ci` |
| `po_number` | string |  | `cmdb_ci` |
| `invoice_number` | string |  | `cmdb_ci` |
| `lease_id` | string |  | `cmdb_ci` |
| `justification` | string |  | `cmdb_ci` |
| `fault_count` | integer |  | `cmdb_ci` |
| `can_print` | boolean |  | `cmdb_ci` |
| `monitor` | boolean |  | `cmdb_ci` |
| `skip_sync` | boolean |  | `cmdb_ci` |
| `unverified` | boolean |  | `cmdb_ci` |
| `duplicate_of` | reference | `cmdb_ci` | `cmdb_ci` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `cmdb_ci_computer` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cpu_manufacturer` | `core_company` | `cpu_manufacturer.name` |
| `model_id` | `cmdb_model` | `model_id.display_name` |
| `manufacturer` | `core_company` | `manufacturer.name` |
| `vendor` | `core_company` | `vendor.name` |
| `company` | `core_company` | `company.name` |
| `owned_by` | `sys_user` | `owned_by.name` |
| `managed_by` | `sys_user` | `managed_by.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `supported_by` | `sys_user` | `supported_by.name` |
| `support_group` | `sys_user_group` | `support_group.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `change_control` | `sys_user_group` | `change_control.name` |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `department` | `cmn_department` | `department.name` |
| `location` | `cmn_location` | `location.name` |
| `asset` | `alm_asset` | `asset.display_name` |
| `maintenance_schedule` | `cmn_schedule` | `maintenance_schedule.?` |
| `schedule` | `cmn_schedule` | `schedule.?` |
| `duplicate_of` | `cmdb_ci` | `duplicate_of.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_ci_computer` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_serial_number` | `cmdb_ci` | `cmdb_ci_hardware` |
| `alm_asset` | `ci` | `cmdb_ci` |
| `cmdb_ci` | `duplicate_of` | `cmdb_ci` |
| `cmdb_ci_network_adapter` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_rel_ci` | `child` | `cmdb_ci` |
| `cmdb_rel_ci` | `parent` | `cmdb_ci` |
| `sc_req_item` | `configuration_item` | `cmdb_ci` |
| `svc_ci_assoc` | `ci_id` | `cmdb_ci` |
| `task` | `cmdb_ci` | `cmdb_ci` |
| `task_ci` | `ci_item` | `cmdb_ci` |
| `task_ci` | `swapped_ci` | `cmdb_ci` |

## Related tables and join paths

- `cmdb_ci_network_adapter` — via cmdb_ci_network_adapter.cmdb_ci -> this. NICs
- `cmdb_serial_number` — via cmdb_serial_number.cmdb_ci -> this. Serial numbers
- `cmdb_ci_vm_instance` — via cmdb_rel_ci Hosted on / Instantiates. Hypervisor-side VM record

## Identification rule

Checked in priority order: (1) a row in cmdb_serial_number pointing at the CI; (2) the serial_number column on the CI; (3) name (the hostname); (4) MAC/IP on cmdb_ci_network_adapter (weakest; if only MAC is known, use it as the name so the CI is not nameless). Hardware, computer and server share the same rule.

## Notes for models

- The CMDB does not split physical and virtual computers/servers into separate classes; use the virtual (docs label IsVirtual) flag. The column name `virtual` is inferred from the label. To model a VM fully, set it true, create a cmdb_ci_vm_instance keyed on the BIOS UUID and link it (Hosted on).
- Do not put MAC/IP on the computer; use cmdb_ci_network_adapter and cmdb_ci_ip_address.
- Discovery writes os, ram, cpu_* and disk_space here and through subclasses such as cmdb_ci_linux_server.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-computer.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
