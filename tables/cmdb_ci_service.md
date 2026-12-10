---
table: cmdb_ci_service
label: "Service"
extends: cmdb_ci
ancestors: [cmdb_ci]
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
- Class chain: `cmdb_ci_service` → `cmdb_ci`
- Display field: `name` (reference fields pointing here show this value) — documented
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_ci_service_auto`, `cmdb_ci_query_based_service`, `cmdb_ci_service_by_tags`, `cmdb_ci_service_calculated`, `cmdb_ci_service_discovered`, `cmdb_ci_service_business`, `cmdb_ci_service_technical`, `service_offering`

## Columns defined on `cmdb_ci_service`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `used_for` | Used for | string (choice) |  | documented | Environment/purpose choice such as Production, Staging, QA; also reused on servers. |
| `service_classification` | Service classification | string (choice) |  | inferred (name inferred) | Classifies the service as Business Service, Technical Service, Application Service etc. |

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
| `cost` | currency |  | `cmdb_ci` |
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
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `cmdb_ci_service` (resolve these to display values)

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

## Incoming references (tables that point at `cmdb_ci_service` or its parents)

| From table | Column | Points at |
|---|---|---|
| `service_offering` | `parent` | `cmdb_ci_service` |
| `svc_ci_assoc` | `service_id` | `cmdb_ci_service` |
| `task` | `business_service` | `cmdb_ci_service` |
| `task_cmdb_ci_service` | `cmdb_ci_service` | `cmdb_ci_service` |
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

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-server.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/sell-consume-domain.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/manage-tech-servs-domain.html
