---
table: cmdb_ci_lb
label: "Load Balancer"
extends: cmdb_ci_server
ancestors: [cmdb_ci_server, cmdb_ci_computer, cmdb_ci_hardware, cmdb_ci, cmdb]
group: cmdb-lb
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-server.html
  - https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/c_LoadBalancers.html
  - https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/r_LoadBalancerFields.html
---

# Load Balancer [`cmdb_ci_lb`]

**TL;DR:** Server functioning as a load balancer device; base for vendor classes.

- Table name: `cmdb_ci_lb`  |  Label: Load Balancer  |  Release: Brazil
- Class chain: `cmdb_ci_lb` → `cmdb_ci_server` → `cmdb_ci_computer` → `cmdb_ci_hardware` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_lb_a10`, `cmdb_ci_lb_ace`, `cmdb_ci_lb_alteon`, `cmdb_ci_lb_bigip`, `cmdb_ci_lb_cisco_csm`, `cmdb_ci_lb_cisco_css`, `cmdb_ci_lb_cisco_gss`, `cmdb_ci_lb_f5_gtm`, `cmdb_ci_lb_f5_ltm`, `cmdb_ci_lb_isa`, `cmdb_ci_lb_netscaler`, `cmdb_ci_lb_network`, `cmdb_ci_lb_radware`, `cmdb_ci_nsx_lb`

## Columns defined on `cmdb_ci_lb`

_No table-specific columns documented; see inherited columns._

## Inherited columns available on `cmdb_ci_lb`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_lb`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `classification` | string |  | `cmdb_ci_server` |
| `firewall_status` | string |  | `cmdb_ci_server` |
| `host_name` | string |  | `cmdb_ci_server` |
| `used_for` | string |  | `cmdb_ci_server` |
| `dr_backup` | reference | `cmdb_ci_server` | `cmdb_ci_server` |
| `cluster_id` | string |  | `cmdb_ci_server` |
| `cluster_name` | reference | `cmdb_ci_rubrik_cluster` | `cmdb_ci_server` |
| `cd_rom` | boolean |  | `cmdb_ci_computer` |
| `cd_speed` | integer |  | `cmdb_ci_computer` |
| `chassis_type` | string |  | `cmdb_ci_computer` |
| `cpu_core_count` | integer |  | `cmdb_ci_computer` |
| `cpu_core_thread` | integer |  | `cmdb_ci_computer` |
| `cpu_count` | integer |  | `cmdb_ci_computer` |
| `cpu_name` | string |  | `cmdb_ci_computer` |
| `cpu_speed` | decimal |  | `cmdb_ci_computer` |
| `cpu_type` | string |  | `cmdb_ci_computer` |
| `cpu_manufacturer` | reference | `core_company` | `cmdb_ci_computer` |
| `disk_space` | decimal |  | `cmdb_ci_computer` |
| `floppy` | string |  | `cmdb_ci_computer` |
| `form_factor` | string |  | `cmdb_ci_computer` |
| `object_id` | string |  | `cmdb_ci_computer` |
| `os` | string |  | `cmdb_ci_computer` |
| `os_address_width` | integer |  | `cmdb_ci_computer` |
| `os_domain` | string |  | `cmdb_ci_computer` |
| `os_service_pack` | string |  | `cmdb_ci_computer` |
| `os_version` | string |  | `cmdb_ci_computer` |
| `ram` | integer |  | `cmdb_ci_computer` |
| `virtual` | boolean |  | `cmdb_ci_computer` |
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

## Outgoing references from `cmdb_ci_lb` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `dr_backup` | `cmdb_ci_server` | `dr_backup.name` |
| `cluster_name` | `cmdb_ci_rubrik_cluster` | `cluster_name.?` |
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

## Incoming references (tables that point at `cmdb_ci_lb` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_aix_server` | `mainframe` | `cmdb_ci_server` |
| `cmdb_ci_db_mssql_instance` | `host` | `cmdb_ci_server` |
| `cmdb_ci_db_ora_instance` | `host` | `cmdb_ci_server` |
| `cmdb_ci_server` | `dr_backup` | `cmdb_ci_server` |
| `cmdb_ci_vm_object` | `server` | `cmdb_ci_server` |
| `sn_disco_certmgmt_cmdb_installed_certificate` | `server` | `cmdb_ci_server` |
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

- `cmdb_ci_lb_service` — via cmdb_ci_lb_service.load_balancer -> this; cmdb_rel_ci Runs on. Virtual servers/VIPs
- `cmdb_ci_lb_pool` — via cmdb_ci_lb_pool.load_balancer -> this. Pools

## Notes for models

- Docs list it as a Server subclass (inherits server columns and identification).
- Probe-based discovery fills serial_number, asset_tag, model_id, manufacturer, ip_address, operational_status.
- Structure: device -> (Owns) interfaces, VLANs, pools; cmdb_ci_lb_service (VIP) -> (Uses) cmdb_ci_lb_pool -> (Owns) cmdb_ci_lb_pool_member. See child tables for relationship types.
- Vendor classes: a10, ace, alteon, bigip (+f5_ltm, f5_gtm), netscaler, radware, cisco_csm/css/gss, isa, network, nsx. Software LBs (haproxy, nginx, modjk, modproxy) hang under cmdb_ci_lb_appl.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-server.html
- https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/c_LoadBalancers.html
- https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/r_LoadBalancerFields.html
