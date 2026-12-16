---
table: cmdb_ci_firewall_device
label: "Firewall Device"
extends: cmdb_ci_ip_firewall
ancestors: [cmdb_ci_ip_firewall, cmdb_ci_netgear, cmdb_ci_hardware, cmdb_ci, cmdb]
group: cmdb-network
display_field: name
release: brazil
kind: table
availability: plugin (CMDB CI Class Models)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-fw.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/disco-firewall-policies.html
---

# Firewall Device [`cmdb_ci_firewall_device`]

> **Plugin table:** created by the **[CMDB CI Class Models](../plugins/discovery.md)** plugin; not on a base instance.

**TL;DR:** A firewall device, usually found through its central manager. Child tables exist per vendor, such as Palo Alto, Fortinet, Cisco and Juniper.

- Table name: `cmdb_ci_firewall_device`  |  Label: Firewall Device  |  Release: Brazil
- Class chain: `cmdb_ci_firewall_device` → `cmdb_ci_ip_firewall` → `cmdb_ci_netgear` → `cmdb_ci_hardware` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_ci_firewall_device`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `app_version` | Application version | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Version of the application package on the device (inferred), not of the operating system. |
| `family` | Family | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Product family of the device. |
| `firewall_manager` | Firewall Manager | reference | `cmdb_ci_firewall_manager` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Central manager that controls the device. Empty if none is known. |
| `ha_role` | High Availability Role | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Role in a high availability pair: standalone, primary or secondary. |
| `hostname` | Hostname | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Host name of the device. |
| `ipv6_address` | IPv6 address | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | IPv6 address of the device. The inherited ip_address normally holds the IPv4 one. |
| `ipv6_default_gateway` | IPV6 default gateway | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Gateway the device uses for IPv6 traffic. |
| `ipv6_link_local_address` | IPv6 link local address | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | IPv6 address valid only on the local network segment. |
| `is_connected` | Is connected | boolean |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | True if the device was connected to its manager at the last discovery (inferred). |
| `is_deactivated` | Is deactivated | boolean |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | True if the device has been deactivated. |
| `netmask` | Netmask | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Network mask that belongs to the device address. |
| `platform_family` | Platform family | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Hardware or virtual platform the device belongs to. |
| `uptime` | Uptime | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Time since the last restart, stored as text. |

## Inherited columns available on `cmdb_ci_firewall_device`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_firewall_device`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `hardware_os` | string |  | `cmdb_ci_ip_firewall` |
| `hardware_os_version` | string |  | `cmdb_ci_ip_firewall` |
| `can_route` | boolean |  | `cmdb_ci_netgear` |
| `can_switch` | boolean |  | `cmdb_ci_netgear` |
| `can_hub` | boolean |  | `cmdb_ci_netgear` |
| `can_partitionvlans` | boolean |  | `cmdb_ci_netgear` |
| `bandwidth` | integer |  | `cmdb_ci_netgear` |
| `channels` | integer |  | `cmdb_ci_netgear` |
| `cpu_count` | integer |  | `cmdb_ci_netgear` |
| `cpu_manufacturer` | reference | `core_company` | `cmdb_ci_netgear` |
| `cpu_speed` | decimal |  | `cmdb_ci_netgear` |
| `cpu_type` | string |  | `cmdb_ci_netgear` |
| `device_type` | string |  | `cmdb_ci_netgear` |
| `discovery_proto_id` | string |  | `cmdb_ci_netgear` |
| `discovery_proto_type` | string |  | `cmdb_ci_netgear` |
| `disk_space` | decimal |  | `cmdb_ci_netgear` |
| `firmware_manufacturer` | reference | `core_company` | `cmdb_ci_netgear` |
| `firmware_version` | string |  | `cmdb_ci_netgear` |
| `physical_interface_count` | integer |  | `cmdb_ci_netgear` |
| `ports` | integer |  | `cmdb_ci_netgear` |
| `ram` | integer |  | `cmdb_ci_netgear` |
| `range` | integer |  | `cmdb_ci_netgear` |
| `snmp_sys_location` | string |  | `cmdb_ci_netgear` |
| `virtual` | boolean |  | `cmdb_ci_netgear` |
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

## Outgoing references from `cmdb_ci_firewall_device` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `firewall_manager` | `cmdb_ci_firewall_manager` | `firewall_manager.name` |
| `cpu_manufacturer` | `core_company` | `cpu_manufacturer.name` |
| `firmware_manufacturer` | `core_company` | `firmware_manufacturer.name` |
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

## Incoming references (tables that point at `cmdb_ci_firewall_device` or its parents)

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

- `cmdb_ci_firewall_manager` — via cmdb_ci_firewall_device.firewall_manager -> cmdb_ci_firewall_manager. Central manager
- `cmdb_ci_firewall_sec_policy` — via cmdb_ci_firewall_sec_policy.firewall_manager -> cmdb_ci_firewall_manager. Policies of the same manager
- `cmdb_rel_ci` — via cmdb_rel_ci.parent / child -> cmdb_ci. CI relationships
- `cmdb_ci_ip_firewall` — via extends cmdb_ci_ip_firewall. Operating system

## Notes for models

- The checked instance has no rows, so nothing here was tested against data.
- firewall_manager leads to the manager. Device groups (cmdb_ci_firewall_device_group) point to the same manager.
- Policies have no column for the device. Both devices and policies point to the manager. For an exact match look in cmdb_rel_ci (not checked).
- Contact people come from the inherited columns support_group, managed_by and owned_by.
- hardware_os_version is the operating system. app_version is something else.
- Instance check: plugin: Not on a base instance; created by the CMDB CI Class Models plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-fw.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/disco-firewall-policies.html
