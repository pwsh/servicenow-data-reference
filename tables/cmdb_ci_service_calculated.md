---
table: cmdb_ci_service_calculated
label: "Calculated Application Service"
extends: cmdb_ci_service_discovered
ancestors: [cmdb_ci_service_discovered, cmdb_ci_service_auto, cmdb_ci_service, cmdb_ci, cmdb]
group: cmdb-service
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/application-services.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/convert-bus-to-app-svc-intro.html
---

# Calculated Application Service [`cmdb_ci_service_calculated`]

**TL;DR:** Dynamic application service whose members follow cmdb_rel_ci relationships automatically; legacy business services convert into it.

- Table name: `cmdb_ci_service_calculated`  |  Label: Calculated Application Service  |  Release: Brazil
- Class chain: `cmdb_ci_service_calculated` → `cmdb_ci_service_discovered` → `cmdb_ci_service_auto` → `cmdb_ci_service` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — documented
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_service_by_tags`

## Columns defined on `cmdb_ci_service_calculated`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `calculation_mode` | Calculation Mode | string |  | instance |  |
| `calculation_status` | Calculation Status | integer (choice) |  | instance |  |
| `last_calculated` | Last Calculated at | glide_date_time |  | instance |  |
| `metadata` | Metadata | string |  | instance |  |
| `populator_status` | Service Populator Status | integer (choice) |  | instance |  |
| `service_populator` | Service Populator | reference | `sys_script_include` | instance |  |

## Inherited columns available on `cmdb_ci_service_calculated`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_service_calculated`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `discovery_status` | integer |  | `cmdb_ci_service_discovered` |
| `priority` | integer |  | `cmdb_ci_service_discovered` |
| `process_status` | integer |  | `cmdb_ci_service_discovered` |
| `source` | string |  | `cmdb_ci_service_discovered` |
| `traffic_discovery` | boolean |  | `cmdb_ci_service_discovered` |
| `type` | integer |  | `cmdb_ci_service_discovered` |
| `view_map` | glide_action_list |  | `cmdb_ci_service_discovered` |
| `work_notes` | journal_input |  | `cmdb_ci_service_discovered` |
| `bucket` | integer |  | `cmdb_ci_service_auto` |
| `hide_from_dashboard` | boolean |  | `cmdb_ci_service_auto` |
| `layer` | reference | `svc_layer` | `cmdb_ci_service_auto` |
| `severity` | string |  | `cmdb_ci_service_auto` |
| `view_service` | glide_action_list |  | `cmdb_ci_service_auto` |
| `used_for` | string |  | `cmdb_ci_service` |
| `service_classification` | string |  | `cmdb_ci_service` |
| `aliases` | string |  | `cmdb_ci_service` |
| `busines_criticality` | string |  | `cmdb_ci_service` |
| `business_contact` | reference | `sys_user` | `cmdb_ci_service` |
| `business_need` | string |  | `cmdb_ci_service` |
| `business_relation_manager` | reference | `sys_user` | `cmdb_ci_service` |
| `checkout` | string |  | `cmdb_ci_service` |
| `compatibility_dependencies` | string |  | `cmdb_ci_service` |
| `consumer_type` | string |  | `cmdb_ci_service` |
| `delivery_manager` | reference | `sys_user` | `cmdb_ci_service` |
| `end_date` | glide_date_time |  | `cmdb_ci_service` |
| `last_review_date` | glide_date_time |  | `cmdb_ci_service` |
| `monitoring_requirements` | string |  | `cmdb_ci_service` |
| `number` | string |  | `cmdb_ci_service` |
| `parent` | reference | `cmdb_ci_service` | `cmdb_ci_service` |
| `portfolio_status` | string |  | `cmdb_ci_service` |
| `prerequisites` | translated_html |  | `cmdb_ci_service` |
| `price_model` | string |  | `cmdb_ci_service` |
| `price_unit` | string |  | `cmdb_ci_service` |
| `published_ref` | reference | `cmdb_ci_service` | `cmdb_ci_service` |
| `service_level_requirement` | translated_html |  | `cmdb_ci_service` |
| `service_owner_delegate` | reference | `sys_user` | `cmdb_ci_service` |
| `service_status` | string |  | `cmdb_ci_service` |
| `sla` | reference | `sla` | `cmdb_ci_service` |
| `spm_service_portfolio` | reference | `spm_service_portfolio` | `cmdb_ci_service` |
| `spm_taxonomy_node` | reference | `spm_taxonomy_node` | `cmdb_ci_service` |
| `stakeholders` | glide_list | `sys_user` | `cmdb_ci_service` |
| `state` | string |  | `cmdb_ci_service` |
| `unit_description` | html |  | `cmdb_ci_service` |
| `user_group` | reference | `sys_user_group` | `cmdb_ci_service` |
| `version` | string |  | `cmdb_ci_service` |
| `total_vulnerable_items` | integer |  | `cmdb_ci_service` |
| `vulnerability_risk_score` | integer |  | `cmdb_ci_service` |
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

### Choice values for `cmdb_ci_service_calculated.calculation_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Done |
| `1` | Waiting for Calculation |
| `2` | Calculating |

### Choice values for `cmdb_ci_service_calculated.populator_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Draft |
| `1` | Ready |

## Outgoing references from `cmdb_ci_service_calculated` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `service_populator` | `sys_script_include` | `service_populator.?` |
| `layer` | `svc_layer` | `layer.?` |
| `business_contact` | `sys_user` | `business_contact.name` |
| `business_relation_manager` | `sys_user` | `business_relation_manager.name` |
| `delivery_manager` | `sys_user` | `delivery_manager.name` |
| `parent` | `cmdb_ci_service` | `parent.name` |
| `published_ref` | `cmdb_ci_service` | `published_ref.name` |
| `service_owner_delegate` | `sys_user` | `service_owner_delegate.name` |
| `sla` | `sla` | `sla.?` |
| `spm_service_portfolio` | `spm_service_portfolio` | `spm_service_portfolio.?` |
| `spm_taxonomy_node` | `spm_taxonomy_node` | `spm_taxonomy_node.?` |
| `stakeholders` | `sys_user` | comma-separated sys_ids; split then join |
| `user_group` | `sys_user_group` | `user_group.name` |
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

## Incoming references (tables that point at `cmdb_ci_service_calculated` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_disco_certmgmt_task` | `application_services` | `cmdb_ci_service_auto` |
| `cmdb_ci_service` | `parent` | `cmdb_ci_service` |
| `cmdb_ci_service` | `published_ref` | `cmdb_ci_service` |
| `service_offering` | `parent` | `cmdb_ci_service` |
| `sn_apm_tpm_discovered_technology` | `business_service` | `cmdb_ci_service` |
| `sn_apm_tpm_service_software_model` | `business_service` | `cmdb_ci_service` |
| `sn_devops_step` | `business_service` | `cmdb_ci_service` |
| `sn_disco_firewall_rule_task` | `service` | `cmdb_ci_service` |
| `sn_vul_entry` | `service` | `cmdb_ci_service` |
| `sn_vul_entry` | `services` | `cmdb_ci_service` |
| `sn_vulc_test` | `service` | `cmdb_ci_service` |
| `sn_vulc_test` | `services` | `cmdb_ci_service` |
| `svc_ci_assoc` | `service_id` | `cmdb_ci_service` |
| `task` | `business_service` | `cmdb_ci_service` |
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

- `cmdb_rel_ci` — via membership by relationship traversal. Source of members

## Notes for models

- Cannot be edited by adding/removing CIs directly; change relationships instead. Conversion from cmdb_ci_service is irreversible.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/application-services.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/convert-bus-to-app-svc-intro.html
