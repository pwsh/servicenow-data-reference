---
table: cmdb_ci_firewall_sec_policy
label: "Firewall Security Policy"
extends: cmdb_ci
ancestors: [cmdb_ci, cmdb]
group: cmdb-network
display_field: name
release: brazil
kind: table
availability: plugin (CMDB CI Class Models)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-fw.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/disco-firewall-policies.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/firewall-requests.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/Firewall-audits.html
---

# Firewall Security Policy [`cmdb_ci_firewall_sec_policy`]

> **Plugin table:** created by the **[CMDB CI Class Models](../plugins/discovery.md)** plugin; not on a base instance.

**TL;DR:** One firewall rule as discovered from the firewall manager. Use it to find unused, disabled or unaudited rules.

- Table name: `cmdb_ci_firewall_sec_policy`  |  Label: Firewall Security Policy  |  Release: Brazil
- Class chain: `cmdb_ci_firewall_sec_policy` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_ci_firewall_sec_policy`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `action` | Action | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | What the rule does with matching traffic, such as allow or deny. |
| `destination_address` | Destination address | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Addresses the traffic goes to. Text that can hold several values or object names. |
| `destination_interface` | Destination interface | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Network interface through which the traffic leaves. |
| `destination_zones` | Destination zones | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Security zones the traffic goes to, as text. |
| `firewall_manager` | Firewall Manager | reference | `cmdb_ci_firewall_manager` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Manager the rule was read from. There is no direct link to a device. |
| `first_hit` | First hit | glide_date_time |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | When traffic first matched the rule. Empty can mean never used. |
| `hits` | Hits | integer |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | How often traffic matched the rule. Zero marks a candidate for removal. |
| `last_audited` | Last audited on | glide_date_time |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | When the rule was last reviewed. Empty means no audit is recorded. |
| `last_audited_by` | Last audited by | reference | `sys_user` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Person who did the last review. |
| `last_hit` | Last hit | glide_date_time |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | When traffic last matched the rule. An old date points to an unused rule. |
| `ordinal` | Ordinal | integer |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Position of the rule. Firewalls normally apply the first match, so order matters. |
| `policy_enabled` | Policy Enabled | boolean |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | True if the rule is active. Filter on it before you assess exposure. |
| `policy_schedule_name` | Policy Schedule | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Name of the time schedule during which the rule applies. |
| `policy_tags` | Policy tags | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Labels set on the rule in the firewall tool, as text. |
| `source_address` | Source address | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Addresses the traffic comes from. Text that can hold several values or object names. |
| `source_applications` | Source applications | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Applications the rule applies to, as text. |
| `source_interface` | Source interface | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Network interface through which the traffic enters. |
| `source_services` | Source services | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Services or ports the rule applies to, as text. |
| `source_zones` | Source zones | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Security zones the traffic comes from, as text. |
| `url_categories` | URL categories | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Categories of websites the rule applies to. |
| `uuid` | UUID | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Unique identifier of the rule in the firewall tool. |

## Inherited columns available on `cmdb_ci_firewall_sec_policy`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_firewall_sec_policy`.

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

## Outgoing references from `cmdb_ci_firewall_sec_policy` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `firewall_manager` | `cmdb_ci_firewall_manager` | `firewall_manager.name` |
| `last_audited_by` | `sys_user` | `last_audited_by.name` |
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

## Incoming references (tables that point at `cmdb_ci_firewall_sec_policy` or its parents)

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

- `cmdb_ci_firewall_manager` — via cmdb_ci_firewall_sec_policy.firewall_manager -> cmdb_ci_firewall_manager. Manager
- `sn_disco_firewall_rule_task` — via sn_disco_firewall_rule_sec_policy_m2m.firewall_sec_policy -> cmdb_ci_firewall_sec_policy. Requests, through the link table
- `sn_disco_firewall_audit_request` — via sn_disco_firewall_audit_req_sec_pol_m2m.firewall_sec_policy -> cmdb_ci_firewall_sec_policy. Audits, through the link table
- `sys_user` — via cmdb_ci_firewall_sec_policy.last_audited_by -> sys_user. Last reviewer

## Notes for models

- The checked instance has no rows, so nothing here was tested against data.
- This is the rule that exists on the firewall. The request for a rule is sn_disco_firewall_rule_task. The two are linked through sn_disco_firewall_rule_sec_policy_m2m.
- Audit links are in sn_disco_firewall_audit_req_sec_pol_m2m (request) and sn_disco_firewall_audit_task_sec_pol_m2m (response task, with the decision: 1 retain without changes, 2 retain with changes, 3 delete).
- Joining to the device through firewall_manager gives every device of that manager for every rule. Do not count such a result.
- Addresses, zones and services are text and can hold object names instead of IP addresses.
- Unused rules: policy_enabled = true and last_hit old or empty. Check that hit counts are collected at all before you recommend a removal.
- Instance check: plugin: Not on a base instance; created by the CMDB CI Class Models plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-fw.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/disco-firewall-policies.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/firewall-requests.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/Firewall-audits.html
