---
table: cmdb_ci_vmware_instance
label: "VMware Virtual Machine Instance"
extends: cmdb_ci_vm_instance
ancestors: [cmdb_ci_vm_instance, cmdb_ci_vm_object, cmdb_ci, cmdb]
group: cmdb-virtual
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-vmware.html
---

# VMware Virtual Machine Instance [`cmdb_ci_vmware_instance`]

**TL;DR:** VM instance as reported by vCenter on a VMware hypervisor.

- Table name: `cmdb_ci_vmware_instance`  |  Label: VMware Virtual Machine Instance  |  Release: Brazil
- Class chain: `cmdb_ci_vmware_instance` → `cmdb_ci_vm_instance` → `cmdb_ci_vm_object` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_ci_vmware_instance`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `bios_uuid` | BIOS UUID | string |  | instance |  |
| `guest_id` | Guest ID | string |  | instance |  |
| `guest_reconciled` | Guest Reconciled | boolean |  | instance |  |
| `image_path` | Image path | string |  | instance |  |
| `template` | Template | boolean |  | instance |  |
| `vcenter_ref` | vCenter Reference | reference | `cmdb_ci_vcenter` | instance |  |
| `vcenter_uuid` | vCenter Instance UUID | string |  | instance |  |
| `vm_instance_uuid` | VM Instance UUID | string |  | instance |  |
| `cluster_id` | Cluster ID | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Identifier of the Rubrik backup cluster, as text (Rubrik meaning inferred from the sibling cluster_name reference). |
| `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Rubrik backup cluster that this record belongs to. Despite the name it is a reference, not text. |
| `effective_sla_domain` | Effective SLA domain | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Identifier of the backup SLA domain (protection policy) in effect, as text (inferred). |
| `effective_sla_domain_name` | Effective SLA domain name | reference | `cmdb_ci_rubrik_sla_domain` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Rubrik SLA domain (backup protection policy) in effect. A reference, despite the name. |
| `host_id` | Host ID | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Identifier of the host in the source system, as text (inferred). |
| `host_name` | Host name | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Name of the host that runs the virtual machine, as text. |
| `vm_cluster_name` | VM Cluster name | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Name of the VMware cluster, as text. cluster_name is the Rubrik cluster. |

## Inherited columns available on `cmdb_ci_vmware_instance`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_vmware_instance`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `object_id` | string |  | `cmdb_ci_vm_instance` |
| `vm_inst_id` | string |  | `cmdb_ci_vm_instance` |
| `state` | string |  | `cmdb_ci_vm_instance` |
| `memory` | integer |  | `cmdb_ci_vm_instance` |
| `cpus` | integer |  | `cmdb_ci_vm_instance` |
| `disks` | integer |  | `cmdb_ci_vm_instance` |
| `disks_size` | integer |  | `cmdb_ci_vm_instance` |
| `nics` | integer |  | `cmdb_ci_vm_instance` |
| `guest_os_fullname` | string |  | `cmdb_ci_vm_instance` |
| `terminated_on` | glide_date_time |  | `cmdb_ci_vm_instance` |
| `termination_protection` | boolean |  | `cmdb_ci_vm_instance` |
| `placement_group_id` | string |  | `cmdb_ci_vm_instance` |
| `server` | reference | `cmdb_ci_server` | `cmdb_ci_vm_object` |
| `persistence_type` | string |  | `cmdb_ci_vm_object` |
| `cloud_service_account` | reference | `cmdb_ci_cloud_service_account` | `cmdb_ci_vm_object` |
| `logical_datacenter` | reference | `cmdb_ci_logical_datacenter` | `cmdb_ci_vm_object` |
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

## Outgoing references from `cmdb_ci_vmware_instance` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `vcenter_ref` | `cmdb_ci_vcenter` | `vcenter_ref.name` |
| `cluster_name` | `cmdb_ci_rubrik_cluster` | `cluster_name.?` |
| `effective_sla_domain_name` | `cmdb_ci_rubrik_sla_domain` | `effective_sla_domain_name.name` |
| `server` | `cmdb_ci_server` | `server.name` |
| `cloud_service_account` | `cmdb_ci_cloud_service_account` | `cloud_service_account.name` |
| `logical_datacenter` | `cmdb_ci_logical_datacenter` | `logical_datacenter.?` |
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

## Incoming references (tables that point at `cmdb_ci_vmware_instance` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_hardware` | `cmdb_ci_vm_object` | `cmdb_ci_vm_object` |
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

- `cmdb_ci_esx_server` — via cmdb_rel_ci. Host

## Identification rule

IRE uses the vCenter managed-object (MoRef) id as key identifier; the column name is not given in the docs.

## Notes for models

- No VMware-specific columns are documented in Brazil docs.
- Guest server: Instantiates::Instantiated by; ESX host: Virtualizes::Virtualized by and Has registered::Registered on.
- Guest BIOS UUID must be unique; cloned UUIDs break identification.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-vmware.html
