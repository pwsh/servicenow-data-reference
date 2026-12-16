---
table: cmdb_ci_lb_service
label: "Load Balancer Service"
extends: cmdb_ci
ancestors: [cmdb_ci, cmdb]
group: cmdb-lb
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
  - https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/r_DataCollDiscoA10LoadBalancers.html
  - https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/c_LoadBalancerF5BIGIP.html
  - https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/c_LoadBalancerCitrixNetscaler.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/haproxy-lb-discovery-pattern.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/vmware-nsx-lb-discovery.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/avi-load-balancer-discovery.html
---

# Load Balancer Service [`cmdb_ci_lb_service`]

**TL;DR:** Virtual service (VIP/listener/virtual server) that the balancer exposes and forwards to a pool.

- Table name: `cmdb_ci_lb_service`  |  Label: Load Balancer Service  |  Release: Brazil
- Class chain: `cmdb_ci_lb_service` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_ci_lb_service`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `load_balancer` | Load balancer | reference | `cmdb_ci` | instance | Load balancer device this record belongs to. |
| `ip_address` | IP Address | ip_addr |  | instance | IP of the virtual service. |
| `port` | Port | integer |  | instance | Listening port. |
| `service_port` | Service port | integer |  | documented, NOT on base instance | Listening port (the AWS pattern fills both). |
| `server_protocol` | Server Protocol | string (choice) |  | instance | Routing protocol: HTTP, HTTPS, TCP or SSL (AWS). (Docs/older name: `service_protocol`.) |
| `listener_protocol` | Listener Protocol | string |  | instance | Listener protocol, e.g. HTTP/HTTPS (NSX, GCP). |
| `service_type` | Service Type | string (choice) |  | instance, plugin: [Discovery and Service Mapping Patterns](../plugins/discovery.md) | Frontend or Backend (GCP). |
| `hit_count` | Hit Count | integer |  | instance | Connections received. |
| `pool` | Pool | reference | `cmdb_ci_lb_pool` | instance | Pool the service forwards to (filled by some patterns only). |
| `last_port` | Last port | integer |  | instance | Highest port of a port range (HAProxy). |
| `input_url` | Input URL | string |  | instance | Input URL seen by probe discovery. |
| `object_id` | Object ID | string |  | instance | Platform-assigned unique id (cloud/NSX/Avi patterns). |
| `back_end_port` | Back End Port | string |  | instance |  |
| `front_end_port` | Front End Port | string |  | instance |  |
| `host_name` | Host Name | string |  | instance |  |
| `server_port` | Server Port | integer |  | instance |  |
| `ssl_certificate_id` | SSL Certificate ID | string |  | instance |  |
| `traffic_domain` | Traffic Domain | string |  | instance |  |
| `avi_domain_names` | AVI Domains | string |  | instance, plugin: [Discovery and Service Mapping Patterns](../plugins/discovery.md) | Domain names of an AVI load balancer service. |
| `avi_tenant` | AVI Tenant | reference | `cmdb_ci_avi_tenant` | instance, plugin: [Discovery and Service Mapping Patterns](../plugins/discovery.md) | AVI tenant the service belongs to. |

## Inherited columns available on `cmdb_ci_lb_service`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_lb_service`.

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

## Outgoing references from `cmdb_ci_lb_service` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `load_balancer` | `cmdb_ci` | `load_balancer.name` |
| `pool` | `cmdb_ci_lb_pool` | `pool.name` |
| `avi_tenant` | `cmdb_ci_avi_tenant` | `avi_tenant.name` |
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

## Incoming references (tables that point at `cmdb_ci_lb_service` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_lb_pool` | `service` | `cmdb_ci_lb_service` |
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

- `cmdb_ci_lb_pool` — via cmdb_rel_ci Uses::Used by / pool column. Backend pool
- `cmdb_ci_lb` — via load_balancer / cmdb_rel_ci Runs on. Device

## Notes for models

- name is often <LB name>:<port>. operational_status and install_status are inherited.
- Relationships in cmdb_rel_ci vary by pattern, so query both directions: service Uses::Used by pool (NSX, GCP, Avi, A10); HAProxy writes pool Allocated to::Allocated from service; some patterns only set the pool reference column.
- Service Runs on::Runs the device (NSX, NetScaler); cloud services Hosted on::Hosts cmdb_ci_cloud_load_balancer.
- Parent not shown in docs; modelled as cmdb_ci. Probe-era pages list input_url/last_port on an unlabelled table; attribution to the service is a best reading.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/r_DataCollDiscoA10LoadBalancers.html
- https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/c_LoadBalancerF5BIGIP.html
- https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/c_LoadBalancerCitrixNetscaler.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/haproxy-lb-discovery-pattern.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/vmware-nsx-lb-discovery.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/avi-load-balancer-discovery.html
