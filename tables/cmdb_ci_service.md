---
table: cmdb_ci_service
label: "Service"
extends: cmdb_ci
ancestors: [cmdb_ci, cmdb]
group: cmdb-service
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-server.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/sell-consume-domain.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/manage-tech-servs-domain.html
---

# Service [`cmdb_ci_service`]

**TL;DR:** Base service table: an IT service that supports a business process. Parent of business, technical and service-instance tables; historically also holds legacy business services.

- Table name: `cmdb_ci_service`  |  Label: Service  |  Release: Brazil
- Class chain: `cmdb_ci_service` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — documented
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_service_auto`, `cmdb_ci_query_based_service`, `cmdb_ci_service_discovered`, `cmdb_ci_service_calculated`, `cmdb_ci_service_by_tags`, `cmdb_ci_service_business`, `cmdb_ci_service_technical`, `service_offering`

## Columns defined on `cmdb_ci_service`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `used_for` | Used for | string (choice) |  | instance | Environment/purpose choice such as Production, Staging, QA; also reused on servers. |
| `service_classification` | Service classification | string (choice) |  | instance | Classifies the service as Business Service, Technical Service, Application Service etc. |
| `aliases` | Aliases | string |  | instance |  |
| `busines_criticality` | Business criticality | string (choice) |  | instance |  |
| `business_contact` | Business contact | reference | `sys_user` | instance |  |
| `business_need` | Business need | string |  | instance |  |
| `business_relation_manager` | Business relation manager | reference | `sys_user` | instance |  |
| `checkout` | Checkout | string (choice) |  | instance |  |
| `compatibility_dependencies` | Compatibility dependencies | string |  | instance |  |
| `consumer_type` | Consumer type | string (choice) |  | instance |  |
| `delivery_manager` | Delivery manager | reference | `sys_user` | instance |  |
| `end_date` | End date | glide_date_time |  | instance |  |
| `last_review_date` | Last review date | glide_date_time |  | instance |  |
| `monitoring_requirements` | Monitoring requirements | string |  | instance |  |
| `number` | Number | string |  | instance |  |
| `parent` | Parent | reference | `cmdb_ci_service` | instance |  |
| `portfolio_status` | Phase | string (choice) |  | instance |  |
| `prerequisites` | Prerequisites | translated_html |  | instance |  |
| `price_model` | Price model | string (choice) |  | instance |  |
| `price_unit` | Price unit | string |  | instance |  |
| `published_ref` | Published Item | reference | `cmdb_ci_service` | instance |  |
| `service_level_requirement` | Service level requirement | translated_html |  | instance |  |
| `service_owner_delegate` | Delegate | reference | `sys_user` | instance |  |
| `service_status` | Status | string (choice) |  | instance |  |
| `sla` | SLA | reference | `sla` | instance |  |
| `spm_service_portfolio` | Service portfolio | reference | `spm_service_portfolio` | instance |  |
| `spm_taxonomy_node` | Taxonomy node | reference | `spm_taxonomy_node` | instance |  |
| `stakeholders` | Stakeholders | glide_list | `sys_user` | instance |  |
| `state` | State | string (choice) |  | instance |  |
| `unit_description` | Unit description | html |  | instance |  |
| `user_group` | Users supported | reference | `sys_user_group` | instance |  |
| `version` | Version | string |  | instance |  |
| `total_vulnerable_items` | Total vulnerable items | integer |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Number of vulnerable items counted for the service (inferred: filled by Vulnerability Response). |
| `vulnerability_risk_score` | Vulnerability risk score | integer |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Vulnerability risk score rolled up to the service (inferred: filled by Vulnerability Response). |

## Inherited columns available on `cmdb_ci_service`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_service`.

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

### Choice values for `cmdb_ci_service.used_for`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Production` | Production |
| `Staging` | Staging |
| `QA` | QA |
| `Test` | Test |
| `Development` | Development |
| `Demonstration` | Demonstration |
| `Training` | Training |
| `Disaster recovery` | Disaster recovery |

### Choice values for `cmdb_ci_service.service_classification`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Business Service` | Business Service |
| `Technical Service` | Technology Management Service |
| `Application Service` | Application Service |

### Choice values for `cmdb_ci_service.busines_criticality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1 - most critical` | 1 - most critical |
| `2 - somewhat critical` | 2 - somewhat critical |
| `3 - less critical` | 3 - less critical |
| `4 - not critical` | 4 - not critical |

### Choice values for `cmdb_ci_service.checkout`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `true` | True |
| `false` | False |

### Choice values for `cmdb_ci_service.consumer_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `internal` | Internal |
| `external` | External |
| `both` | Internal and External |

### Choice values for `cmdb_ci_service.portfolio_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `pipeline` | Pipeline |
| `catalog` | Catalog |
| `retired` | Retired |

### Choice values for `cmdb_ci_service.price_model`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `fixed` | Fixed |
| `per_unit` | Per Unit |

### Choice values for `cmdb_ci_service.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `published` | Published |
| `draft` | Draft |
| `publishing` | Publishing |

## Outgoing references from `cmdb_ci_service` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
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

## Incoming references (tables that point at `cmdb_ci_service` or its parents)

| From table | Column | Points at |
|---|---|---|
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

- `cmdb_ci_service_business` — via extends this. Business services
- `cmdb_ci_service_technical` — via extends this. Technology management services
- `cmdb_ci_service_auto` — via extends this. Service instances
- `service_offering` — via extends this. Offerings
- `svc_ci_assoc` — via svc_ci_assoc.service_id -> this. CI membership

## Notes for models

- CSDM service types: Business service (cmdb_ci_service_business, consumer-facing), Technology management service (cmdb_ci_service_technical, provider-facing, formerly Technical service), Service instance (cmdb_ci_service_auto, formerly Application service).
- Before cmdb_ci_service_business existed all business services lived here; both tables currently behave the same. Filter by service_classification (Business Service, Technical Service, Application Service) when querying the base table.
- To list 'applications' the CSDM way use service instances (cmdb_ci_service_auto/_discovered) or cmdb_ci_business_app; to list 'business services' use cmdb_ci_service_business (and legacy rows in cmdb_ci_service).
- The 'Used for' choice list on servers is defined on this table.
- Relationship direction: in cmdb_rel_ci the parent_descriptor of the type reads from the parent's point of view. 'Runs on::Runs' with parent=Tomcat, child=Linux server means 'Tomcat runs on the server'. Query the child side for 'what does X depend on'.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-server.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/sell-consume-domain.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/manage-tech-servs-domain.html
