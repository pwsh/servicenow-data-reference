---
table: cmdb_ci_ip_firewall
label: "IP Firewall"
extends: cmdb_ci_netgear
ancestors: [cmdb_ci_netgear, cmdb_ci_hardware, cmdb_ci, cmdb]
group: cmdb-network
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-fw.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
---

# IP Firewall [`cmdb_ci_ip_firewall`]

**TL;DR:** A network firewall. Parent of the vendor neutral class cmdb_ci_firewall_device.

- Table name: `cmdb_ci_ip_firewall`  |  Label: IP Firewall  |  Release: Brazil
- Class chain: `cmdb_ci_ip_firewall` → `cmdb_ci_netgear` → `cmdb_ci_hardware` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_firewall_device`

## Columns defined on `cmdb_ci_ip_firewall`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `hardware_os` | Hardware OS | string |  | instance | Operating system the firewall runs. |
| `hardware_os_version` | Hardware OS Version | string |  | instance | Version of that operating system. Use it for patch and end of support reports. |

## Inherited columns available on `cmdb_ci_ip_firewall`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_ip_firewall`.

| Column | Type | References | Defined on |
|---|---|---|---|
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

## Outgoing references from `cmdb_ci_ip_firewall` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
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

## Incoming references (tables that point at `cmdb_ci_ip_firewall` or its parents)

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

- `cmdb_ci_firewall_device` — via cmdb_ci_firewall_device extends cmdb_ci_ip_firewall. Devices with manager and status
- `cmdb_ci_netgear` — via extends cmdb_ci_netgear. Network device columns

## Notes for models

- The checked instance has no rows, so nothing here was tested against data.
- Query this class to get all firewalls including the children. Devices from a central manager are in cmdb_ci_firewall_device.
- Clusters are in cmdb_ci_firewall_cluster, which is not a child of this class.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-fw.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
