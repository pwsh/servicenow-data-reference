---
table: cmdb_ci
label: "Configuration Item"
extends: null
ancestors: []
group: cmdb-core
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-table-property-descriptions.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
  - https://cdn.cdata.com/help/BNN/cis/pg_table-cmdbci.htm
---

# Configuration Item [`cmdb_ci`]

**TL;DR:** Root of the CMDB class hierarchy; every CI row (server, switch, application, service...) lives here or in a descendant, and sys_class_name tells which class.

- Table name: `cmdb_ci`  |  Label: Configuration Item  |  Release: Brazil
- Class chain: `cmdb_ci`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_appl`, `cmdb_ci_app_server`, `cmdb_ci_app_server_jboss`, `cmdb_ci_app_server_tomcat`, `cmdb_ci_app_server_weblogic`, `cmdb_ci_app_server_websphere`, `cmdb_ci_db_instance`, `cmdb_ci_db_mssql_instance`, `cmdb_ci_db_mysql_instance`, `cmdb_ci_db_ora_instance`, `cmdb_ci_db_postgresql_instance`, `cmdb_ci_lb_appl`, `cmdb_ci_lb_haproxy`, `cmdb_ci_lb_modjk`, `cmdb_ci_lb_modproxy`, `cmdb_ci_lb_nginx`, `cmdb_ci_web_server`, `cmdb_ci_apache_web_server`, `cmdb_ci_avi_tenant`, `cmdb_ci_business_app`, `cmdb_ci_db_catalog`, `cmdb_ci_hardware`, `cmdb_ci_computer`, `cmdb_ci_server`, `cmdb_ci_aix_server`, `cmdb_ci_hpux_server`, `cmdb_ci_lb`, `cmdb_ci_lb_a10`, `cmdb_ci_lb_ace`, `cmdb_ci_lb_alteon`, `cmdb_ci_lb_backend_server`, `cmdb_ci_lb_bigip`, `cmdb_ci_lb_f5_gtm`, `cmdb_ci_lb_f5_ltm`, `cmdb_ci_lb_cisco_csm`, `cmdb_ci_lb_cisco_css`, `cmdb_ci_lb_cisco_gss`, `cmdb_ci_lb_isa`, `cmdb_ci_lb_netscaler`, `cmdb_ci_lb_radware`, `cmdb_ci_nsx_lb`, `cmdb_ci_lb_network`, `cmdb_ci_linux_server`, `cmdb_ci_mainframe`, `cmdb_ci_solaris_server`, `cmdb_ci_unix_server`, `cmdb_ci_virtualization_server`, `cmdb_ci_esx_server`, `cmdb_ci_win_server`, `cmdb_ci_netgear`, `cmdb_ci_ip_router`, `cmdb_ci_ip_switch`, `cmdb_ci_ip_address`, `cmdb_ci_lb_a10_partition`, `cmdb_ci_lb_health_service`, `cmdb_ci_lb_interface`, `cmdb_ci_lb_pool`, `cmdb_ci_lb_pool_member`, `cmdb_ci_lb_service`, `cmdb_ci_lb_vlan`, `cmdb_ci_network_adapter`, `cmdb_ci_service`, `cmdb_ci_service_auto`, `cmdb_ci_query_based_service`, `cmdb_ci_service_by_tags`, `cmdb_ci_service_calculated`, `cmdb_ci_service_discovered`, `cmdb_ci_service_business`, `cmdb_ci_service_technical`, `service_offering`, `cmdb_ci_spkg`, `cmdb_ci_vm_object`, `cmdb_ci_avi_controller`, `cmdb_ci_avi_controller_cluster`, `cmdb_ci_avi_service_engine`, `cmdb_ci_vm_instance`, `cmdb_ci_vmware_instance`

## Columns defined on `cmdb_ci`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | documented | Name of the CI; for servers this is the hostname. |
| `asset_tag` | Asset tag | string |  | documented | Asset or service tag of the CI. |
| `serial_number` | Serial number | string |  | documented | System serial number. Other serial types belong in cmdb_serial_number. |
| `model_number` | Model number | string |  | documented | Manufacturer model number. |
| `model_id` | Model ID | reference | `cmdb_model` | documented | Product model of the CI. |
| `manufacturer` | Manufacturer | reference | `core_company` | documented | Company that makes the CI. |
| `vendor` | Vendor | reference | `core_company` | documented | Company the CI was acquired from. |
| `company` | Company | reference | `core_company` | documented | Company the CI belongs to. |
| `owned_by` | Owned by | reference | `sys_user` | documented | User who owns the CI. |
| `managed_by` | Managed by | reference | `sys_user` | documented | User who manages the CI. |
| `assigned_to` | Assigned to | reference | `sys_user` | documented | User the CI is assigned to. |
| `supported_by` | Supported by | reference | `sys_user` | documented | User who supports the CI. |
| `support_group` | Support group | reference | `sys_user_group` | documented | Group that supports the CI. |
| `assignment_group` | Approval group | reference | `sys_user_group` | documented | Group used for approvals / default task assignment (docs label it Approval Group). |
| `change_control` | Change group | reference | `sys_user_group` | documented | Group that handles changes to the CI (docs label: Change Group). |
| `cost_center` | Cost center | reference | `cmn_cost_center` | documented | Cost center charged for the CI. |
| `department` | Department | reference | `cmn_department` | documented | Department that uses the CI. |
| `location` | Location | reference | `cmn_location` | documented | Physical location of the CI. |
| `asset` | Asset | reference | `alm_asset` | documented | Linked asset record; kept in sync with the CI unless skip_sync is set. |
| `maintenance_schedule` | Maintenance schedule | reference | `cmn_schedule` | documented | Schedule of maintenance windows for the CI. |
| `schedule` | Schedule | reference | `cmn_schedule` | documented | Schedule used for normal processing. |
| `install_status` | Status | integer (choice) |  | documented | Install/lifecycle status (for example installed, retired, absent). Service Mapping ignores hosts with status absent (100). |
| `operational_status` | Operational status | integer (choice) |  | documented | Current operational state; 1 means Operational. Service Mapping ignores hosts that are not 1. |
| `category` | Category | string (choice) |  | documented | Category of the CI. |
| `subcategory` | Subcategory | string (choice) |  | documented | Subcategory of the CI. |
| `short_description` | Description | string |  | documented | Short free-text description (Discovery often stores the uname/process description here). |
| `comments` | Comments | string |  | documented | Free-text comments. |
| `attributes` | Attributes | string |  | documented | Free-text notes about how the CI attributes are used. |
| `ip_address` | IP address | ip_addr |  | documented | Primary IP address of the CI. Per-interface addresses live in cmdb_ci_ip_address / cmdb_ci_network_adapter. |
| `mac_address` | MAC address | string |  | documented | MAC address of the CI. For computers/servers use cmdb_ci_network_adapter instead. |
| `fqdn` | Fully qualified domain name | string |  | documented | Fully qualified domain name. |
| `dns_domain` | DNS domain | string |  | documented | DNS domain the CI belongs to. |
| `discovery_source` | Discovery source | string (choice) |  | documented | Most trusted source that discovered/populated the CI. |
| `first_discovered` | First discovered | glide_date_time |  | documented | When the CI was first discovered. |
| `last_discovered` | Most recent discovery | glide_date_time |  | documented | When the CI was last discovered; used for staleness. |
| `correlation_id` | Correlation ID | string |  | documented | ID of the CI in another data source. |
| `start_date` | Start date | glide_date_time |  | documented | When the CI was last started (Discovery fills it from uptime). |
| `install_date` | Installed | glide_date_time |  | documented | When the CI was installed. |
| `assigned` | Assigned | glide_date_time |  | documented | When the CI was assigned to the user. |
| `checked_in` | Checked in | glide_date_time |  | documented | When the CI was checked in. |
| `checked_out` | Checked out | glide_date_time |  | documented | When the CI was checked out. |
| `due` | Due | glide_date_time |  | documented | Date the CI is due back. |
| `due_in` | Due in | string |  | documented | Textual description of when the CI is due. |
| `order_date` | Ordered | glide_date_time |  | documented | When the CI was ordered. |
| `delivery_date` | Order received | glide_date_time |  | documented | When the ordered CI was received. |
| `purchase_date` | Purchased | glide_date |  | documented | Purchase date. |
| `warranty_expiration` | Warranty expiration | glide_date |  | documented | Date the warranty ends. |
| `cost` | Cost | currency |  | documented | Cost in the currency given by cost_cc. |
| `cost_cc` | Cost currency | string |  | documented | Currency code for cost. |
| `gl_account` | GL account | string |  | documented | General ledger account. |
| `po_number` | PO number | string |  | documented | Purchase order number. |
| `invoice_number` | Invoice number | string |  | documented | Invoice number for the purchase. |
| `lease_id` | Lease contract | string |  | documented | Lease contract number. |
| `justification` | Justification | string |  | documented | Why the CI exists. |
| `fault_count` | Fault count | integer |  | documented | Number of faults recorded against the CI. |
| `can_print` | Can print | boolean |  | documented | Whether the CI can print. |
| `monitor` | Monitor | boolean |  | documented | Whether the CI is monitored. |
| `skip_sync` | Skip sync | boolean |  | documented | If true, asset/CI synchronisation is skipped. |
| `unverified` | Requires verification | boolean |  | documented | Flags CIs that need verification. |
| `duplicate_of` | Duplicate of | reference | `cmdb_ci` | inferred (name inferred) | Points at the CI this record duplicates (used by duplicate remediation). |

## Inherited columns available on `cmdb_ci`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci`.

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

## Outgoing references from `cmdb_ci` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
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
| `maintenance_schedule` | `cmn_schedule` | `maintenance_schedule.?` |
| `schedule` | `cmn_schedule` | `schedule.?` |
| `duplicate_of` | `cmdb_ci` | `duplicate_of.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_ci` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `ci` | `cmdb_ci` |
| `cmdb_ci` | `duplicate_of` | `cmdb_ci` |
| `cmdb_ci_network_adapter` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_rel_ci` | `child` | `cmdb_ci` |
| `cmdb_rel_ci` | `parent` | `cmdb_ci` |
| `sc_req_item` | `configuration_item` | `cmdb_ci` |
| `svc_ci_assoc` | `ci_id` | `cmdb_ci` |
| `task` | `cmdb_ci` | `cmdb_ci` |
| `task_ci` | `ci_item` | `cmdb_ci` |
| `task_ci` | `swapped_ci` | `cmdb_ci` |

## Related tables and join paths

- `cmdb_rel_ci` — via cmdb_rel_ci.parent / cmdb_rel_ci.child -> cmdb_ci. Relationships between CIs
- `alm_asset` — via cmdb_ci.asset -> alm_asset. Asset record for the CI

## Notes for models

- Per the docs this table extends the base [cmdb] class; modelled here as the root.
- Do not modify these dictionary attributes (docs warning).
- Query this table to search all CI types; filter on sys_class_name for one class.
- used_for, environment, life_cycle_stage and life_cycle_stage_status are NOT confirmed by the Brazil docs or CData and are deliberately not listed here. The documented used_for column is on cmdb_ci_server.
- The docs property page gives labels only; column names for non-discovery columns come from the CData cross-check (name_basis crosscheck).
- Store people/groups/companies/locations as references, not text; sys_user is the target of owned_by, managed_by, assigned_to, supported_by.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-table-property-descriptions.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://cdn.cdata.com/help/BNN/cis/pg_table-cmdbci.htm
