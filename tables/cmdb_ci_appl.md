---
table: cmdb_ci_appl
label: "Application"
extends: cmdb_ci
ancestors: [cmdb_ci, cmdb]
group: cmdb-app
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-term-definitions.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-to-cmdb-mapping.html
---

# Application [`cmdb_ci_appl`]

**TL;DR:** A deployed, discoverable software application or middleware running on infrastructure, such as a web server, app server or database instance. This is the operational CI class, not the business-level application.

- Table name: `cmdb_ci_appl`  |  Label: Application  |  Release: Brazil
- Class chain: `cmdb_ci_appl` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — documented
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_app_server`, `cmdb_ci_app_server_jboss`, `cmdb_ci_app_server_tomcat`, `cmdb_ci_app_server_weblogic`, `cmdb_ci_app_server_websphere`, `cmdb_ci_db_instance`, `cmdb_ci_db_mssql_instance`, `cmdb_ci_db_mysql_instance`, `cmdb_ci_db_ora_instance`, `cmdb_ci_db_postgresql_instance`, `cmdb_ci_rubrik_db_ora_rac`, `cmdb_ci_infra_service`, `cmdb_ci_web_server`, `cmdb_ci_apache_web_server`, `cmdb_ci_lb_appl`, `cmdb_ci_lb_haproxy`, `cmdb_ci_lb_modjk`, `cmdb_ci_lb_modproxy`, `cmdb_ci_lb_nginx`, `cmdb_ci_vcenter`

## Columns defined on `cmdb_ci_appl`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `version` | Version | string |  | instance | Product version string of the application. |
| `install_directory` | Installation directory | string |  | instance | Directory the application is installed in. |
| `running_process_command` | Running process command | string |  | instance | Command line used to start the running process. |
| `running_process_key_parameters` | Running process key parameters | string |  | instance | Key parameters taken from the process command line. |
| `tcp_port` | TCP port(s) | string |  | instance | Port or ports the application listens on. |
| `cl_port` | Credentialless Discovery Port | integer |  | instance |  |
| `config_directory` | Configuration directory | string |  | instance |  |
| `config_file` | Configuration file | string |  | instance |  |
| `edition` | Edition | string |  | instance |  |
| `is_clustered` | Is clustered | boolean |  | instance |  |
| `pid` | PID | integer |  | instance |  |
| `rp_command_hash` | Running process command hash | string |  | instance |  |
| `rp_key_parameters_hash` | Running process key parameters hash | string |  | instance |  |
| `used_for` | Used for | string (choice) |  | instance |  |
| `classifier` | Classifier | reference | `discovery_classy_proc` | instance, plugin: [Discovery - IP Based](../plugins/discovery.md) | Discovery classification rule (process classifier) that matched the running process and so created this application CI. Set by Discovery. |
| `running_process` | Running process | reference | `cmdb_running_process` | instance, plugin: [Discovery - IP Based](../plugins/discovery.md) | The running-process record Discovery saw on the host that led to this application CI. Set by Discovery; follow it to see the command line and process id. |
| `software_install` | Software Install | reference | `cmdb_sam_sw_install` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | The software installation record (cmdb_sam_sw_install) this application CI corresponds to. Set by SAM, linking an application CI to its installed software. |

## Inherited columns available on `cmdb_ci_appl`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_appl`.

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

## Outgoing references from `cmdb_ci_appl` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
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

## Incoming references (tables that point at `cmdb_ci_appl` or its parents)

| From table | Column | Points at |
|---|---|---|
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

- `cmdb_rel_ci` — via cmdb_rel_ci.parent -> this; cmdb_rel_ci.child -> cmdb_ci_server. Host the application runs on (Runs on::Runs)
- `cmdb_ci_service_auto` — via cmdb_rel_ci parent = service instance, child = this. Service instances using this application (Depends on::Used by)

## Notes for models

- CSDM: 'Application' is the discovered software (for example Apache); it is NOT the business application. Business application data belongs in cmdb_ci_business_app, not here.
- Most software-specific classes extend this table (cmdb_ci_app_server, cmdb_ci_web_server, cmdb_ci_db_instance, cmdb_ci_lb_appl and many cmdb_ci_appl_* classes). Query the specific subclass when you know the product.
- Applications link to hosts via cmdb_rel_ci type 'Runs on::Runs' (parent=application, child=server). Service instances relate to applications with 'Depends on::Used by' (parent=service instance, child=application).
- Do not confuse with cmdb_software_instance / cmdb_ci_spkg, which record installed software packages (inventory), not running application CIs.
- Column placement note: docs list version, install directory, running process and similar fields on subclass tables; they are assumed defined here (inferred) and inherited by subclasses.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-term-definitions.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-to-cmdb-mapping.html
