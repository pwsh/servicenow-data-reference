---
table: cmdb_ci_db_mssql_instance
label: "MSFT SQL Instance"
extends: cmdb_ci_db_instance
ancestors: [cmdb_ci_db_instance, cmdb_ci_appl, cmdb_ci, cmdb]
group: cmdb-app
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
  - https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/mssql-data-collected-pattern.html
---

# MSFT SQL Instance [`cmdb_ci_db_mssql_instance`]

**TL;DR:** A Microsoft SQL Server instance.

- Table name: `cmdb_ci_db_mssql_instance`  |  Label: MSFT SQL Instance  |  Release: Brazil
- Class chain: `cmdb_ci_db_mssql_instance` → `cmdb_ci_db_instance` → `cmdb_ci_appl` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — documented
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_ci_db_mssql_instance`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `instance_name` | Instance Name | string |  | instance | SQL Server instance name, e.g. MSSQLSERVER. |
| `is_clustered` | Is clustered | boolean |  | instance | True when the instance is part of a failover cluster. |
| `version_name` | Version name | string (choice) |  | instance | Release-year style version label. |
| `service_pack` | Service pack | string |  | instance | Service pack level. |
| `edition` | Edition | string |  | instance | Edition such as Enterprise. |
| `tcp_port` | TCP port(s) | string |  | instance | Port accepting connections. |
| `comments` | Comments | string |  | instance | Deployment type of the instance. |
| `cpu_sockets` | Cpu Sockets | string |  | instance |  |
| `database` | DataBase | string |  | instance |  |
| `engine_edition` | Engine edition | string (choice) |  | instance |  |
| `port_dynamic` | Port dynamic | boolean |  | instance |  |
| `cluster_id` | Cluster ID | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Identifier of the Rubrik backup cluster, as text (Rubrik meaning inferred from the sibling cluster_name reference). |
| `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Rubrik backup cluster that this record belongs to. Despite the name it is a reference, not text. |
| `host` | Host | reference | `cmdb_ci_server` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Server that hosts the database instance. |
| `host_id` | Host ID | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Identifier of the host in the source system, as text (inferred). |

## Inherited columns available on `cmdb_ci_db_mssql_instance`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_db_mssql_instance`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `type` | string |  | `cmdb_ci_db_instance` |
| `version` | string |  | `cmdb_ci_db_instance` |
| `listener_name` | string |  | `cmdb_ci_db_instance` |
| `cloud_service_account` | reference | `cmdb_ci_cloud_service_account` | `cmdb_ci_db_instance` |
| `logical_datacenter` | reference | `cmdb_ci_logical_datacenter` | `cmdb_ci_db_instance` |
| `install_directory` | string |  | `cmdb_ci_appl` |
| `running_process_command` | string |  | `cmdb_ci_appl` |
| `running_process_key_parameters` | string |  | `cmdb_ci_appl` |
| `cl_port` | integer |  | `cmdb_ci_appl` |
| `config_directory` | string |  | `cmdb_ci_appl` |
| `config_file` | string |  | `cmdb_ci_appl` |
| `pid` | integer |  | `cmdb_ci_appl` |
| `rp_command_hash` | string |  | `cmdb_ci_appl` |
| `rp_key_parameters_hash` | string |  | `cmdb_ci_appl` |
| `used_for` | string |  | `cmdb_ci_appl` |
| `classifier` | reference | `discovery_classy_proc` | `cmdb_ci_appl` |
| `running_process` | reference | `cmdb_running_process` | `cmdb_ci_appl` |
| `software_install` | reference | `cmdb_sam_sw_install` | `cmdb_ci_appl` |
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

### Choice values for `cmdb_ci_db_mssql_instance.version_name`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label | Added by |
|---|---|---|
| `2022` | 2022 | base |
| `2019` | 2019 | base |
| `2017` | 2017 | base |
| `2016` | 2016 | base |
| `2012` | 2012 | base |
| `2008` | 2008 | base |
| `2005` | 2005 | base |
| `2000` | 2000 | base |
| `2008 R2` | 2008 R2 | [Vulnerability Response](../plugins/vulnerability-response.md) |
| `2014` | 2014 | [Vulnerability Response](../plugins/vulnerability-response.md) |

### Choice values for `cmdb_ci_db_mssql_instance.engine_edition`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label | Added by |
|---|---|---|
| `Enterprise` | Enterprise | [Vulnerability Response](../plugins/vulnerability-response.md) |
| `Standard` | Standard | [Vulnerability Response](../plugins/vulnerability-response.md) |
| `Developer` | Developer | [Vulnerability Response](../plugins/vulnerability-response.md) |
| `Express` | Express | [Vulnerability Response](../plugins/vulnerability-response.md) |
| `Web` | Web | [Vulnerability Response](../plugins/vulnerability-response.md) |

## Outgoing references from `cmdb_ci_db_mssql_instance` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cluster_name` | `cmdb_ci_rubrik_cluster` | `cluster_name.?` |
| `host` | `cmdb_ci_server` | `host.name` |
| `cloud_service_account` | `cmdb_ci_cloud_service_account` | `cloud_service_account.name` |
| `logical_datacenter` | `cmdb_ci_logical_datacenter` | `logical_datacenter.?` |
| `classifier` | `discovery_classy_proc` | `classifier.?` |
| `running_process` | `cmdb_running_process` | `running_process.?` |
| `software_install` | `cmdb_sam_sw_install` | `software_install.display_name` |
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

## Incoming references (tables that point at `cmdb_ci_db_mssql_instance` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_db_catalog` | `instance` | `cmdb_ci_db_instance` |
| `sn_disco_certmgmt_certificate_task` | `application` | `cmdb_ci_appl` |
| `sn_disco_certmgmt_task` | `application` | `cmdb_ci_appl` |
| `sn_disco_firewall_rule_task` | `application` | `cmdb_ci_appl` |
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

- `cmdb_ci_db_mssql_database` — via cmdb_ci_db_mssql_database.instance_name -> this. Databases

## Notes for models

- Name format example: MSSQLSERVER@hostname. comments holds the deployment type (standalone_instance, failover_cluster, always_on).
- MSSQL databases are in cmdb_ci_db_mssql_database (instance_name references this table).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/mssql-data-collected-pattern.html
