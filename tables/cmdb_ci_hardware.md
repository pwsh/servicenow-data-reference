---
table: cmdb_ci_hardware
label: "Hardware"
extends: cmdb_ci
ancestors: [cmdb_ci, cmdb]
group: cmdb-hardware
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-hardware.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
---

# Hardware [`cmdb_ci_hardware`]

**TL;DR:** Base class for physical or virtual hardware CIs such as computers, servers and network gear.

- Table name: `cmdb_ci_hardware`  |  Label: Hardware  |  Release: Brazil
- Class chain: `cmdb_ci_hardware` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_computer`, `cmdb_ci_server`, `cmdb_ci_lb`, `cmdb_ci_lb_a10`, `cmdb_ci_lb_ace`, `cmdb_ci_lb_alteon`, `cmdb_ci_lb_bigip`, `cmdb_ci_lb_cisco_csm`, `cmdb_ci_lb_cisco_css`, `cmdb_ci_lb_cisco_gss`, `cmdb_ci_lb_f5_gtm`, `cmdb_ci_lb_f5_ltm`, `cmdb_ci_lb_isa`, `cmdb_ci_lb_netscaler`, `cmdb_ci_lb_network`, `cmdb_ci_lb_radware`, `cmdb_ci_nsx_lb`, `cmdb_ci_linux_server`, `cmdb_ci_mainframe`, `cmdb_ci_unix_server`, `cmdb_ci_aix_server`, `cmdb_ci_hpux_server`, `cmdb_ci_solaris_server`, `cmdb_ci_virtualization_server`, `cmdb_ci_vcenter_server_obj`, `cmdb_ci_esx_server`, `cmdb_ci_win_server`, `cmdb_ci_netgear`, `cmdb_ci_ip_firewall`, `cmdb_ci_firewall_device`, `cmdb_ci_ip_router`, `cmdb_ci_ip_switch`

## Columns defined on `cmdb_ci_hardware`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `hardware_status` | Hardware status | string (choice) |  | instance | Status of the hardware (for example In Maintenance, Retired); synced to the asset. |
| `hardware_substatus` | Substatus | string (choice) |  | instance | Secondary status; the allowed choices depend on hardware_status. |
| `default_gateway` | Default Gateway | string |  | instance | Default gateway the computer routes through. |
| `internet_facing` | Internet Facing | boolean |  | instance |  |
| `most_frequent_user` | Most frequent logged in user | reference | `sys_user` | instance |  |
| `processor_name` | Processor name | reference | `samp_processor_definition` | instance, plugin: [Software Asset Management Professional Core](../plugins/software-asset-management.md) | Normalized processor definition for the hardware, used by SAM for per-processor and per-core license metrics. Set by SAM normalization of discovered CPU data. |
| `allotted_electric_power` | Allotted Electric Power | decimal |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Electric power allotted to the device. Read it with allotted_electric_power_unit. |
| `allotted_electric_power_unit` | Allotted Electric Power unit | string (choice) |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Unit for allotted_electric_power. |
| `frame_identification_code` | Frame Identification Code | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Identification code of the frame, as text (exact use not verified). |
| `os_install` | OS Install | reference | `cmdb_sam_sw_install` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Software installation record for the operating system on this device. |
| `service_tag` | Service Tag | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Manufacturer's service tag of the device. Compare with serial_number, which is a separate column. |
| `cmdb_ci_vm_object` | Virtual Machine Object | reference | `cmdb_ci_vm_object` | instance, plugin: [Discovery and Service Mapping Patterns](../plugins/discovery.md) | Virtual machine object that corresponds to this hardware record. |

## Inherited columns available on `cmdb_ci_hardware`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_hardware`.

| Column | Type | References | Defined on |
|---|---|---|---|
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

### Choice values for `cmdb_ci_hardware.hardware_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `installed` | Installed |
| `in_maintenance` | In Maintenance |
| `in_stock` | In Stock |
| `out_of_stock` | Out of Stock |
| `in_transit` | In Transit |
| `defective` | Defective |
| `in_disposition` | In Disposition |
| `retired` | Retired |
| `on_order` | On Order |
| `pending_install` | Pending Install |
| `pending_repair` | Pending Repair |
| `pending_transfer` | Pending Transfer |
| `stolen` | Stolen |

### Choice values for `cmdb_ci_hardware.allotted_electric_power_unit`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `W` | Watts (W) |
| `KW` | Kilowatts (KW) |
| `MW` | Megawatts (MW) |
| `HP` | Horsepower (HP) |

## Outgoing references from `cmdb_ci_hardware` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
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

## Incoming references (tables that point at `cmdb_ci_hardware` or its parents)

| From table | Column | Points at |
|---|---|---|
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

- `cmdb_serial_number` — via cmdb_serial_number.cmdb_ci -> cmdb_ci_hardware. Serial numbers by type
- `cmdb_ci_network_adapter` — via cmdb_ci_network_adapter.cmdb_ci -> this. NICs with MAC/IP

## Identification rule

Checked in priority order: (1) a row in cmdb_serial_number pointing at the CI; (2) the serial_number column on the CI; (3) name (the hostname); (4) MAC/IP on cmdb_ci_network_adapter (weakest; if only MAC is known, use it as the name so the CI is not nameless). Hardware, computer and server share the same rule.

## Notes for models

- Hardware, computer and server share one identification rule.
- Serial numbers: store the system serial in both serial_number and cmdb_serial_number; any other type (uuid, chassis, bios, baseboard) only in cmdb_serial_number.
- Network adapters go in cmdb_ci_network_adapter (name = device such as eth0; MAC lower-case, colon separated). IP addresses go in cmdb_ci_ip_address. Link each to the hardware CI with an Owned by::Owns row in cmdb_rel_ci plus the CI reference column.
- Do not rely on MAC/IP stored only on the hardware/server row; identification looks at the adapter table.
- Installed software is related via cmdb_software_instance (or cmdb_sam_sw_install when SAM is active).
- A Brazil Discovery note mentions a Virtual Machine Object reference on this table; its column name is not given in the docs, so it is not listed.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-hardware.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
