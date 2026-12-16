---
table: cmdb_ci
label: "Configuration Item"
extends: cmdb
ancestors: [cmdb]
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
- Class chain: `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_appl`, `cmdb_ci_app_server`, `cmdb_ci_app_server_jboss`, `cmdb_ci_app_server_tomcat`, `cmdb_ci_app_server_weblogic`, `cmdb_ci_app_server_websphere`, `cmdb_ci_db_instance`, `cmdb_ci_db_mssql_instance`, `cmdb_ci_db_mysql_instance`, `cmdb_ci_db_ora_instance`, `cmdb_ci_db_postgresql_instance`, `cmdb_ci_rubrik_db_ora_rac`, `cmdb_ci_infra_service`, `cmdb_ci_web_server`, `cmdb_ci_apache_web_server`, `cmdb_ci_lb_appl`, `cmdb_ci_lb_haproxy`, `cmdb_ci_lb_modjk`, `cmdb_ci_lb_modproxy`, `cmdb_ci_lb_nginx`, `cmdb_ci_vcenter`, `cmdb_ci_business_app`, `cmdb_ci_business_capability`, `cmdb_ci_business_process`, `cmdb_ci_certificate`, `cmdb_ci_db_catalog`, `cmdb_ci_firewall_manager`, `cmdb_ci_firewall_sec_policy`, `cmdb_ci_group`, `cmdb_ci_hardware`, `cmdb_ci_computer`, `cmdb_ci_server`, `cmdb_ci_lb`, `cmdb_ci_lb_a10`, `cmdb_ci_lb_ace`, `cmdb_ci_lb_alteon`, `cmdb_ci_lb_bigip`, `cmdb_ci_lb_cisco_csm`, `cmdb_ci_lb_cisco_css`, `cmdb_ci_lb_cisco_gss`, `cmdb_ci_lb_f5_gtm`, `cmdb_ci_lb_f5_ltm`, `cmdb_ci_lb_isa`, `cmdb_ci_lb_netscaler`, `cmdb_ci_lb_network`, `cmdb_ci_lb_radware`, `cmdb_ci_nsx_lb`, `cmdb_ci_linux_server`, `cmdb_ci_mainframe`, `cmdb_ci_unix_server`, `cmdb_ci_aix_server`, `cmdb_ci_hpux_server`, `cmdb_ci_solaris_server`, `cmdb_ci_virtualization_server`, `cmdb_ci_vcenter_server_obj`, `cmdb_ci_esx_server`, `cmdb_ci_win_server`, `cmdb_ci_netgear`, `cmdb_ci_ip_firewall`, `cmdb_ci_firewall_device`, `cmdb_ci_ip_router`, `cmdb_ci_ip_switch`, `cmdb_ci_information_object`, `cmdb_ci_ip_address`, `cmdb_ci_lb_a10_partition`, `cmdb_ci_lb_interface`, `cmdb_ci_lb_pool`, `cmdb_ci_lb_pool_member`, `cmdb_ci_lb_service`, `cmdb_ci_lb_vlan`, `cmdb_ci_network_adapter`, `cmdb_ci_rubrik_sla_domain`, `cmdb_ci_sdlc_component`, `cmdb_ci_service`, `cmdb_ci_service_auto`, `cmdb_ci_query_based_service`, `cmdb_ci_service_discovered`, `cmdb_ci_service_calculated`, `cmdb_ci_service_by_tags`, `cmdb_ci_service_business`, `cmdb_ci_service_technical`, `service_offering`, `cmdb_ci_spkg`, `cmdb_ci_vm_object`, `cmdb_ci_avi_controller`, `cmdb_ci_avi_controller_cluster`, `cmdb_ci_avi_service_engine`, `cmdb_ci_avi_tenant`, `cmdb_ci_cloud_service_account`, `cmdb_ci_lb_backend_server`, `cmdb_ci_lb_health_service`, `cmdb_ci_lb_listener`, `cmdb_ci_vm_instance`, `cmdb_ci_vmware_instance`, `sn_devops_package`

## Columns defined on `cmdb_ci`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Name of the CI; for servers this is the hostname. |
| `asset_tag` | Asset tag | string |  | instance | Asset or service tag of the CI. |
| `serial_number` | Serial number | string |  | instance | System serial number. Other serial types belong in cmdb_serial_number. |
| `model_number` | Model number | string |  | instance | Manufacturer model number. |
| `model_id` | Model ID | reference | `cmdb_model` | instance | Product model of the CI. |
| `manufacturer` | Manufacturer | reference | `core_company` | instance | Company that makes the CI. |
| `vendor` | Vendor | reference | `core_company` | instance | Company the CI was acquired from. |
| `company` | Company | reference | `core_company` | instance | Company the CI belongs to. |
| `owned_by` | Owned by | reference | `sys_user` | instance | User who owns the CI. |
| `managed_by` | Managed by | reference | `sys_user` | instance | User who manages the CI. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance | User the CI is assigned to. |
| `supported_by` | Supported by | reference | `sys_user` | instance | User who supports the CI. |
| `support_group` | Support group | reference | `sys_user_group` | instance | Group that supports the CI. |
| `assignment_group` | Change group | reference | `sys_user_group` | instance | Group used for approvals / default task assignment (docs label it Approval Group). |
| `change_control` | Approval group | reference | `sys_user_group` | instance | Group that handles changes to the CI (docs label: Change Group). |
| `cost_center` | Cost center | reference | `cmn_cost_center` | instance | Cost center charged for the CI. |
| `department` | Department | reference | `cmn_department` | instance | Department that uses the CI. |
| `location` | Location | reference | `cmn_location` | instance | Physical location of the CI. |
| `asset` | Asset | reference | `alm_asset` | instance | Linked asset record; kept in sync with the CI unless skip_sync is set. |
| `maintenance_schedule` | Maintenance schedule | reference | `cmn_schedule` | instance | Schedule of maintenance windows for the CI. |
| `schedule` | Schedule | reference | `cmn_schedule` | instance | Schedule used for normal processing. |
| `install_status` | Install Status | integer (choice) |  | instance | Install/lifecycle status (for example installed, retired, absent). Service Mapping ignores hosts with status absent (100). |
| `operational_status` | Operational status | integer (choice) |  | instance | Current operational state; 1 means Operational. Service Mapping ignores hosts that are not 1. |
| `category` | Category | string (choice) |  | instance | Category of the CI. |
| `subcategory` | Subcategory | string (choice) |  | instance | Subcategory of the CI. |
| `short_description` | Description | string |  | instance | Short free-text description (Discovery often stores the uname/process description here). |
| `comments` | Comments | string |  | instance | Free-text comments. |
| `attributes` | Attributes | string |  | instance | Free-text notes about how the CI attributes are used. |
| `ip_address` | IP Address | ip_addr |  | instance | Primary IP address of the CI. Per-interface addresses live in cmdb_ci_ip_address / cmdb_ci_network_adapter. |
| `mac_address` | MAC Address | string |  | instance | MAC address of the CI. For computers/servers use cmdb_ci_network_adapter instead. |
| `fqdn` | Fully qualified domain name | string |  | instance | Fully qualified domain name. |
| `dns_domain` | DNS Domain | string |  | instance | DNS domain the CI belongs to. |
| `discovery_source` | Discovery source | string (choice) |  | instance | Most trusted source that discovered/populated the CI. |
| `first_discovered` | First discovered | glide_date_time |  | instance | When the CI was first discovered. |
| `last_discovered` | Most recent discovery | glide_date_time |  | instance | When the CI was last discovered; used for staleness. |
| `correlation_id` | Correlation ID | string |  | instance | ID of the CI in another data source. |
| `start_date` | Start date | glide_date_time |  | instance | When the CI was last started (Discovery fills it from uptime). |
| `install_date` | Installed | glide_date_time |  | instance | When the CI was installed. |
| `assigned` | Assigned | glide_date_time |  | instance | When the CI was assigned to the user. |
| `checked_in` | Checked in | glide_date_time |  | instance | When the CI was checked in. |
| `checked_out` | Checked out | glide_date_time |  | instance | When the CI was checked out. |
| `due` | Due | glide_date_time |  | instance | Date the CI is due back. |
| `due_in` | Due in | string (choice) |  | instance | Textual description of when the CI is due. |
| `order_date` | Ordered | glide_date_time |  | instance | When the CI was ordered. |
| `delivery_date` | Order received | glide_date_time |  | instance | When the ordered CI was received. |
| `purchase_date` | Purchased | glide_date |  | instance | Purchase date. |
| `warranty_expiration` | Warranty expiration | glide_date |  | instance | Date the warranty ends. |
| `cost` | Cost | float |  | instance | Cost in the currency given by cost_cc. |
| `cost_cc` | Cost currency | string (choice) |  | instance | Currency code for cost. |
| `gl_account` | GL account | string |  | instance | General ledger account. |
| `po_number` | PO number | string |  | instance | Purchase order number. |
| `invoice_number` | Invoice number | string |  | instance | Invoice number for the purchase. |
| `lease_id` | Lease contract | string |  | instance | Lease contract number. |
| `justification` | Justification | string (choice) |  | instance | Why the CI exists. |
| `fault_count` | Fault count | integer |  | instance | Number of faults recorded against the CI. |
| `can_print` | Can Print | boolean |  | instance | Whether the CI can print. |
| `monitor` | Monitor | boolean |  | instance | Whether the CI is monitored. |
| `skip_sync` | Skip sync | boolean |  | instance | If true, asset/CI synchronisation is skipped. |
| `unverified` | Requires verification | boolean |  | instance | Flags CIs that need verification. |
| `duplicate_of` | Duplicate Of | reference | `cmdb_ci` | instance | Points at the CI this record duplicates (used by duplicate remediation). |
| `attestation_score` | Attestation Score | integer |  | instance |  |
| `attestation_status` | Attestation Status | string (choice) |  | instance |  |
| `attested` | Attested | boolean |  | instance |  |
| `attested_by` | Attested By | reference | `sys_user` | instance |  |
| `attested_date` | Attested Date | glide_date_time |  | instance |  |
| `business_unit` | Business Unit | reference | `business_unit` | instance |  |
| `environment` | Environment | string (choice) |  | instance |  |
| `life_cycle_stage` | Life Cycle Stage | reference | `life_cycle_stage` | instance |  |
| `life_cycle_stage_status` | Life Cycle Stage Status | reference | `life_cycle_stage_status` | instance |  |
| `managed_by_group` | Managed by group | reference | `sys_user_group` | instance |  |
| `product_instance_id` | Product instance identifier | string |  | instance |  |
| `cmdb_ot_entity` | OT device details | reference | `cmdb_ot_entity` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Operational technology (OT) details record for the CI, when it is an industrial device. |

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

### Choice values for `cmdb_ci.install_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Installed |
| `100` | Absent |
| `2` | On Order |
| `3` | In Maintenance |
| `4` | Pending Install |
| `5` | Pending Repair |
| `6` | In Stock |
| `7` | Retired |
| `8` | Stolen |

### Choice values for `cmdb_ci.operational_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Operational |
| `2` | Non-Operational |
| `3` | Repair in Progress |
| `4` | DR Standby |
| `5` | Ready |
| `6` | Retired |

### Choice values for `cmdb_ci.discovery_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label | Added by |
|---|---|---|
| `ACC-Visibility` | ACC-Visibility | base |
| `AgentClientCollector` | AgentClientCollector | base |
| `Altiris` | Altiris | base |
| `Cloud Insights Billing` | Cloud Insights Billing | base |
| `CredentiallessDiscovery` | CredentiallessDiscovery | base |
| `EventManagement` | EventManagement | base |
| `Health Log Analytics` | Health Log Analytics | base |
| `ImportSet` | ImportSet | base |
| `LANDesk` | LANDesk | base |
| `MS SMS` | MS SMS | base |
| `Manual Entry` | Manual Entry | base |
| `Manual via IRE` | Manual via IRE | base |
| `ManualStagingTable` | ManualStagingTable | base |
| `OpenView` | OpenView | base |
| `Other Automated` | Other Automated | base |
| `PatternDesigner` | PatternDesigner | base |
| `SG-AWS` | SG-AWS | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-AmazonBedrock` | SG-AmazonBedrock | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-AmazonBedrockAgentCore` | SG-AmazonBedrockAgentCore | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-AmazonQuick` | SG-AmazonQuick | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-AmazonSageMaker` | SG-AmazonSageMaker | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-Azure` | SG-Azure | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-BlueCat` | SG-BlueCat | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-Intune` | SG-Intune | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-Jamf` | SG-Jamf | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-Rapid7` | SG-Rapid7 | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-SCCM` | SG-SCCM | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-Splunk` | SG-Splunk | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-TaniumAtlas` | SG-TaniumAtlas | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-TaniumAtlasEndpoint` | SG-TaniumAtlasEndpoint | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SG-TaniumSN` | SG-TaniumSN | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SGC-AD` | SGC-AD | [Service Graph Connectors](../plugins/service-graph-connectors.md) |
| `SNAssetManagement` | SNAssetManagement | base |
| `ServiceNow` | ServiceNow | base |
| `ServiceWatch` | ServiceWatch | base |
| `Tivoli` | Tivoli | base |
| `VR-Manual` | VR-Manual | [Vulnerability Response](../plugins/vulnerability-response.md) |
| `VR-Unknown` | VR-Unknown | [Vulnerability Response](../plugins/vulnerability-response.md) |

### Choice values for `cmdb_ci.due_in`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1 Day` | 1 Day |
| `1 Hour` | 1 Hour |
| `1 Week` | 1 Week |

### Choice values for `cmdb_ci.cost_cc`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `EUR` | EUR |
| `GBP` | GBP |
| `USD` | USD |

### Choice values for `cmdb_ci.justification`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `New employee hire` | New employee hire |
| `Replace in repair` | Replace in repair |
| `Replace stolen` | Replace stolen |
| `Replacement` | Replacement |
| `Stock replenishment` | Stock replenishment |
| `Swap` | Swap |
| `Testing` | Testing |
| `Upgrade` | Upgrade |

### Choice values for `cmdb_ci.attestation_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Not Yet Reviewed` | Not Yet Reviewed |
| `Attested` | Attested |
| `Rejected` | Rejected |

### Choice values for `cmdb_ci.environment`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Development` | Development |
| `Production` | Production |
| `Test` | Test |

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

## Incoming references (tables that point at `cmdb_ci` or its parents)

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

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-table-property-descriptions.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://cdn.cdata.com/help/BNN/cis/pg_table-cmdbci.htm
