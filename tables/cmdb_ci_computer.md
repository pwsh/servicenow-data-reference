---
table: cmdb_ci_computer
label: "Computer"
extends: cmdb_ci_hardware
ancestors: [cmdb_ci_hardware, cmdb_ci, cmdb]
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
- Class chain: `cmdb_ci_computer` → `cmdb_ci_hardware` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_server`, `cmdb_ci_lb`, `cmdb_ci_lb_a10`, `cmdb_ci_lb_ace`, `cmdb_ci_lb_alteon`, `cmdb_ci_lb_bigip`, `cmdb_ci_lb_cisco_csm`, `cmdb_ci_lb_cisco_css`, `cmdb_ci_lb_cisco_gss`, `cmdb_ci_lb_f5_gtm`, `cmdb_ci_lb_f5_ltm`, `cmdb_ci_lb_isa`, `cmdb_ci_lb_netscaler`, `cmdb_ci_lb_network`, `cmdb_ci_lb_radware`, `cmdb_ci_nsx_lb`, `cmdb_ci_linux_server`, `cmdb_ci_mainframe`, `cmdb_ci_unix_server`, `cmdb_ci_aix_server`, `cmdb_ci_hpux_server`, `cmdb_ci_solaris_server`, `cmdb_ci_virtualization_server`, `cmdb_ci_vcenter_server_obj`, `cmdb_ci_esx_server`, `cmdb_ci_win_server`

## Columns defined on `cmdb_ci_computer`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cd_rom` | CD | boolean |  | instance | Whether a CD-ROM drive exists. |
| `cd_speed` | CD Speed | integer |  | instance | Speed of the CD-ROM drive. |
| `chassis_type` | Chassis type | string (choice) |  | instance | Type of computer chassis. |
| `cpu_core_count` | CPU core count | integer |  | instance | Cores per CPU. |
| `cpu_core_thread` | CPU core thread | integer |  | instance | Threads per core. |
| `cpu_count` | CPU count | integer |  | instance | Number of CPUs. |
| `cpu_name` | CPU name | string |  | instance | Name of the CPU. |
| `cpu_speed` | CPU speed (MHz) | decimal |  | instance | CPU speed in MHz. |
| `cpu_type` | CPU type | string |  | instance | CPU type. |
| `cpu_manufacturer` | CPU manufacturer | reference | `core_company` | instance | Company that makes the CPU. |
| `disk_space` | Disk space (GB) | decimal |  | instance | Total non-removable disk capacity in GB. |
| `floppy` | Floppy | string (choice) |  | instance | Type of floppy drive. |
| `form_factor` | Form factor | string (choice) |  | instance | Form factor of the computer. |
| `object_id` | Object ID | string |  | instance | Identifier of the computer in its source, for example a VM id. |
| `os` | Operating System | string (choice) |  | instance | Operating system name. |
| `os_address_width` | OS Address Width (bits) | integer (choice) |  | instance | 32 or 64. |
| `os_domain` | OS Domain | string |  | instance | OS domain (Windows domain). |
| `os_service_pack` | OS Service Pack | string |  | instance | Installed service pack. |
| `os_version` | OS Version | string |  | instance | Operating system version. |
| `ram` | RAM (MB) | integer |  | instance | Memory in MB. |
| `virtual` | Is Virtual | boolean |  | instance | True when the computer runs as a virtual machine (docs label: IsVirtual). |

## Inherited columns available on `cmdb_ci_computer`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_computer`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `hardware_status` | string |  | `cmdb_ci_hardware` |
| `hardware_substatus` | string |  | `cmdb_ci_hardware` |
| `default_gateway` | string |  | `cmdb_ci_hardware` |
| `internet_facing` | boolean |  | `cmdb_ci_hardware` |
| `most_frequent_user` | reference | `sys_user` | `cmdb_ci_hardware` |
| `processor_name` | reference | `samp_processor_definition` | `cmdb_ci_hardware` |
| `allotted_electric_power` | decimal |  | `cmdb_ci_hardware` |
| `allotted_electric_power_unit` | string |  | `cmdb_ci_hardware` |
| `frame_identification_code` | string |  | `cmdb_ci_hardware` |
| `os_install` | reference | `cmdb_sam_sw_install` | `cmdb_ci_hardware` |
| `service_tag` | string |  | `cmdb_ci_hardware` |
| `cmdb_ci_vm_object` | reference | `cmdb_ci_vm_object` | `cmdb_ci_hardware` |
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
| `cost` | float |  | `cmdb_ci` |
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
| `attestation_score` | integer |  | `cmdb_ci` |
| `attestation_status` | string |  | `cmdb_ci` |
| `attested` | boolean |  | `cmdb_ci` |
| `attested_by` | reference | `sys_user` | `cmdb_ci` |
| `attested_date` | glide_date_time |  | `cmdb_ci` |
| `business_unit` | reference | `business_unit` | `cmdb_ci` |
| `environment` | string |  | `cmdb_ci` |
| `life_cycle_stage` | reference | `life_cycle_stage` | `cmdb_ci` |
| `life_cycle_stage_status` | reference | `life_cycle_stage_status` | `cmdb_ci` |
| `managed_by_group` | reference | `sys_user_group` | `cmdb_ci` |
| `product_instance_id` | string |  | `cmdb_ci` |
| `cmdb_ot_entity` | reference | `cmdb_ot_entity` | `cmdb_ci` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `cmdb_ci_computer.chassis_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `All in One` | All in One |
| `Bus Expansion Chassis` | Bus Expansion Chassis |
| `Desktop` | Desktop |
| `Docking Station` | Docking Station |
| `Expansion Chassis` | Expansion Chassis |
| `Hand Held` | Hand Held |
| `Laptop` | Laptop |
| `Low Profile Desktop` | Low Profile Desktop |
| `Lunch Box` | Lunch Box |
| `Main System Chassis` | Main System Chassis |
| `Mini Tower` | Mini Tower |
| `Notebook` | Notebook |
| `Other` | Other |
| `Peripheral Chassis` | Peripheral Chassis |
| `Pizza Box` | Pizza Box |
| `Portable` | Portable |
| `Rack Mount Chassis` | Rack Mount Chassis |
| `Sealed-Case PC` | Sealed-Case PC |
| `Space-Saving` | Space-Saving |
| `Storage Chassis` | Storage Chassis |
| `Sub Notebook` | Sub Notebook |
| `SubChassis` | SubChassis |
| `Tower` | Tower |
| `Unknown` | Unknown |

### Choice values for `cmdb_ci_computer.floppy`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `3.5 inch` | 3.5 inch |
| `5.25 inch` | 5.25 inch |
| `None` | None |

### Choice values for `cmdb_ci_computer.form_factor`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Blade` | Blade |
| `Desktop` | Desktop |
| `Hand Held` | Hand Held |
| `Laptop` | Laptop |
| `Rack Mount` | Rack Mount |
| `Stand Alone` | Stand Alone |

### Choice values for `cmdb_ci_computer.os`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `AIX` | AIX |
| `EMC` | OneFS |
| `ESX` | ESX |
| `GNU/Linux` | GNU/Linux |
| `HP/UX` | HP/UX |
| `Hyper-V` | Hyper-V |
| `Hyper-V 2012` | Hyper-V 2012 |
| `Linux Fedora` | Linux Fedora |
| `Linux Oracle` | Linux Oracle |
| `Linux Red Hat` | Linux Red Hat |
| `Linux SuSE` | Linux SuSE |
| `Mac OS 10 (OS/X)` | Mac OS 10 (OS/X) |
| `Mac OS 8` | Mac OS 8 |
| `Mac OS 9` | Mac OS 9 |
| `Mac OS/X` | Mac OS/X |
| `OS/400` | OS/400 |
| `Solaris` | Solaris |
| `SunOS` | SunOS |
| `Windows` | Windows |
| `Windows 2000` | Windows 2000 |
| `Windows 2000 Advanced Server` | Windows 2000 Advanced Server |
| `Windows 2000 Datacenter Server` | Windows 2000 Datacenter Server |
| `Windows 2000 Professional` | Windows 2000 Professional |
| `Windows 2000 Server` | Windows 2000 Server |
| `Windows 2003 Datacenter` | Windows 2003 Datacenter |
| `Windows 2003 Enterprise` | Windows 2003 Enterprise |
| `Windows 2003 Standard` | Windows 2003 Standard |
| `Windows 2003 Web` | Windows 2003 Web |
| `Windows 2008 R2 Datacenter` | Windows 2008 R2 Datacenter |
| `Windows 95` | Windows 95 |
| `Windows 98` | Windows 98 |
| `Windows ME` | Windows ME |
| `Windows NT 4.0` | Windows NT 4.0 |
| `Windows XP` | Windows XP |
| `Windows XP Home` | Windows XP Home |
| `Windows XP Professional` | Windows XP Professional |

### Choice values for `cmdb_ci_computer.os_address_width`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `32` | 32 |
| `64` | 64 |

## Outgoing references from `cmdb_ci_computer` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cpu_manufacturer` | `core_company` | `cpu_manufacturer.name` |
| `most_frequent_user` | `sys_user` | `most_frequent_user.name` |
| `processor_name` | `samp_processor_definition` | `processor_name.?` |
| `os_install` | `cmdb_sam_sw_install` | `os_install.display_name` |
| `cmdb_ci_vm_object` | `cmdb_ci_vm_object` | `cmdb_ci_vm_object.name` |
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
| `maintenance_schedule` | `cmn_schedule` | `maintenance_schedule.name` |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `duplicate_of` | `cmdb_ci` | `duplicate_of.name` |
| `attested_by` | `sys_user` | `attested_by.name` |
| `business_unit` | `business_unit` | `business_unit.name` |
| `life_cycle_stage` | `life_cycle_stage` | `life_cycle_stage.?` |
| `life_cycle_stage_status` | `life_cycle_stage_status` | `life_cycle_stage_status.?` |
| `managed_by_group` | `sys_user_group` | `managed_by_group.name` |
| `cmdb_ot_entity` | `cmdb_ot_entity` | `cmdb_ot_entity.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_ci_computer` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_infra_service` | `provided_by` | `cmdb_ci_computer` |
| `alm_asset` | `ci` | `cmdb_ci` |
| `alm_entitlement` | `allocated_to` | `cmdb_ci` |
| `apm_app_indicator_score` | `cmdb_ci_business_app` | `cmdb_ci` |
| `apm_app_score` | `cmdb_ci_business_app` | `cmdb_ci` |
| `cmdb_ci` | `duplicate_of` | `cmdb_ci` |
| `cmdb_ci_db_catalog` | `database_instance` | `cmdb_ci` |
| `cmdb_ci_ip_address` | `owned_by_cmdb_ci` | `cmdb_ci` |
| `cmdb_ci_lb_interface` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_pool` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_pool_member` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_service` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_vlan` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_network_adapter` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_ci_outage` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_health_result` | `ci` | `cmdb_ci` |
| `cmdb_key_value` | `configuration_item` | `cmdb_ci` |
| `cmdb_outage_ci_mtom` | `ci_item` | `cmdb_ci` |
| `cmdb_rel_ci` | `child` | `cmdb_ci` |
| `cmdb_rel_ci` | `parent` | `cmdb_ci` |
| `cmdb_sam_sw_install` | `installed_on` | `cmdb_ci` |
| `cmdb_serial_number` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_software_instance` | `installed_on` | `cmdb_ci` |
| `contract_rel_ci` | `ci_item` | `cmdb_ci` |
| `fm_expense_line` | `ci` | `cmdb_ci` |
| `incident_alert` | `source_ci` | `cmdb_ci` |
| `kb_knowledge` | `cmdb_ci` | `cmdb_ci` |
| `sc_req_item` | `configuration_item` | `cmdb_ci` |
| `sn_apm_tpm_discovered_technology` | `installed_on` | `cmdb_ci` |
| `sn_bia_dependency` | `configuration_item` | `cmdb_ci` |
| `sn_devops_step` | `configuration_item` | `cmdb_ci` |
| `sn_grc_profile` | `cmdb_ci` | `cmdb_ci` |
| `sn_vul_app_vulnerable_item` | `cmdb_ci` | `cmdb_ci` |
| `sn_vul_detection` | `cmdb_ci` | `cmdb_ci` |
| `sn_vul_remediation_task` | `cmdb_ci` | `cmdb_ci` |
| `sn_vul_vulnerable_item` | `cmdb_ci` | `cmdb_ci` |
| `sn_vulc_result` | `cmdb_ci` | `cmdb_ci` |
| `svc_ci_assoc` | `ci_id` | `cmdb_ci` |
| `task` | `cmdb_ci` | `cmdb_ci` |
| `task_ci` | `ci_item` | `cmdb_ci` |
| `task_ci` | `swapped_ci` | `cmdb_ci` |
| `task_cmdb_ci_service` | `cmdb_ci_service` | `cmdb_ci` |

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

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-computer.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
