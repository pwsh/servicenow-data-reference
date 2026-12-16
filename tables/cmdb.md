---
table: cmdb
label: "Base Configuration Item"
extends: null
ancestors: []
group: cmdb-core
display_field: name
release: brazil
kind: table
sources:
---

# Base Configuration Item [`cmdb`]

**TL;DR:** Parent class found on the instance export (no docs page curated). It sits between the classes in this reference; its columns are inherited by every subclass.

- Table name: `cmdb`  |  Label: Base Configuration Item  |  Release: Brazil
- Class chain: `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci`, `cmdb_ci_appl`, `cmdb_ci_app_server`, `cmdb_ci_app_server_jboss`, `cmdb_ci_app_server_tomcat`, `cmdb_ci_app_server_weblogic`, `cmdb_ci_app_server_websphere`, `cmdb_ci_db_instance`, `cmdb_ci_db_mssql_instance`, `cmdb_ci_db_mysql_instance`, `cmdb_ci_db_ora_instance`, `cmdb_ci_db_postgresql_instance`, `cmdb_ci_rubrik_db_ora_rac`, `cmdb_ci_infra_service`, `cmdb_ci_web_server`, `cmdb_ci_apache_web_server`, `cmdb_ci_lb_appl`, `cmdb_ci_lb_haproxy`, `cmdb_ci_lb_modjk`, `cmdb_ci_lb_modproxy`, `cmdb_ci_lb_nginx`, `cmdb_ci_vcenter`, `cmdb_ci_business_app`, `cmdb_ci_business_capability`, `cmdb_ci_business_process`, `cmdb_ci_certificate`, `cmdb_ci_db_catalog`, `cmdb_ci_firewall_manager`, `cmdb_ci_firewall_sec_policy`, `cmdb_ci_group`, `cmdb_ci_hardware`, `cmdb_ci_computer`, `cmdb_ci_server`, `cmdb_ci_lb`, `cmdb_ci_lb_a10`, `cmdb_ci_lb_ace`, `cmdb_ci_lb_alteon`, `cmdb_ci_lb_bigip`, `cmdb_ci_lb_cisco_csm`, `cmdb_ci_lb_cisco_css`, `cmdb_ci_lb_cisco_gss`, `cmdb_ci_lb_f5_gtm`, `cmdb_ci_lb_f5_ltm`, `cmdb_ci_lb_isa`, `cmdb_ci_lb_netscaler`, `cmdb_ci_lb_network`, `cmdb_ci_lb_radware`, `cmdb_ci_nsx_lb`, `cmdb_ci_linux_server`, `cmdb_ci_mainframe`, `cmdb_ci_unix_server`, `cmdb_ci_aix_server`, `cmdb_ci_hpux_server`, `cmdb_ci_solaris_server`, `cmdb_ci_virtualization_server`, `cmdb_ci_vcenter_server_obj`, `cmdb_ci_esx_server`, `cmdb_ci_win_server`, `cmdb_ci_netgear`, `cmdb_ci_ip_firewall`, `cmdb_ci_firewall_device`, `cmdb_ci_ip_router`, `cmdb_ci_ip_switch`, `cmdb_ci_information_object`, `cmdb_ci_ip_address`, `cmdb_ci_lb_a10_partition`, `cmdb_ci_lb_interface`, `cmdb_ci_lb_pool`, `cmdb_ci_lb_pool_member`, `cmdb_ci_lb_service`, `cmdb_ci_lb_vlan`, `cmdb_ci_network_adapter`, `cmdb_ci_rubrik_sla_domain`, `cmdb_ci_sdlc_component`, `cmdb_ci_service`, `cmdb_ci_service_auto`, `cmdb_ci_query_based_service`, `cmdb_ci_service_discovered`, `cmdb_ci_service_calculated`, `cmdb_ci_service_by_tags`, `cmdb_ci_service_business`, `cmdb_ci_service_technical`, `service_offering`, `cmdb_ci_spkg`, `cmdb_ci_vm_object`, `cmdb_ci_avi_controller`, `cmdb_ci_avi_controller_cluster`, `cmdb_ci_avi_service_engine`, `cmdb_ci_avi_tenant`, `cmdb_ci_cloud_service_account`, `cmdb_ci_lb_backend_server`, `cmdb_ci_lb_health_service`, `cmdb_ci_lb_listener`, `cmdb_ci_vm_instance`, `cmdb_ci_vmware_instance`, `sn_devops_package`, `sn_disco_certmgmt_cmdb_installed_certificate`

## Columns defined on `cmdb`

_No table-specific columns documented; see inherited columns._

## Inherited columns available on `cmdb`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `cmdb` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Notes for models

- The instance also defines most base CI columns here (name, asset, owned_by, managed_by, support_group, cost_center and others). This reference documents them on cmdb_ci, which is the table to query for CIs; only columns not documented there are listed on cmdb.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

