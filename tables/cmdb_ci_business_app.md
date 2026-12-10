---
table: cmdb_ci_business_app
label: "Business Application"
extends: cmdb_ci
ancestors: [cmdb_ci]
group: cmdb-app
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-to-cmdb-mapping.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/ci-relationships.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-application-form.html
---

# Business Application [`cmdb_ci_business_app`]

**TL;DR:** CSDM Business Application: a logical, business-level view of software across all its environments (dev, test, prod), used for portfolio, cost and lifecycle management.

- Table name: `cmdb_ci_business_app`  |  Label: Business Application  |  Release: Brazil
- Class chain: `cmdb_ci_business_app` → `cmdb_ci`
- Display field: `name` (reference fields pointing here show this value) — documented
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_ci_business_app`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `business_unit` | Business unit | reference | `business_unit` | inferred (name inferred) | Business unit associated with the application. |
| `department` | Department | reference | `cmn_department` | inferred (name inferred) | Owning department. |
| `vendor` | Vendor | reference | `core_company` | inferred (name inferred) | Vendor of the application. |
| `number` | Number | string |  | inferred (name inferred) | Auto-generated identification number. |
| `business_process` | Business process | string |  | inferred (name inferred) | Business process the application supports. |
| `install_type` | Install type | string |  | inferred (name inferred) | Hosting type: on premise, cloud, hybrid or third party hosted. |
| `architecture` | Architecture type | string |  | inferred (name inferred) | Architecture such as client server, n-tier, web-based. |
| `application_type` | Application type | string |  | inferred (name inferred) | Homegrown, COTS or SaaS. |
| `platform_host` | Platform host | reference | `cmdb_ci_business_app` | inferred (name inferred) | Host for platform applications. |
| `user_base` | User base | integer |  | inferred (name inferred) | Number of users. |
| `active_user_count` | Active user count | integer |  | inferred (name inferred) | Active users out of the user base. |
| `technology_stack` | Technology stack | string |  | inferred (name inferred) | Technology stack the application is built on. |
| `application_category` | Application category | string |  | inferred (name inferred) | Purpose or function category for rationalization. |
| `application_family` | Application family | string |  | inferred (name inferred) | Set of related applications. |
| `planned_disposition` | Planned disposition | string |  | inferred (name inferred) | Invest, sustain, migrate, retire style decision. |
| `support_vendor` | Support vendor | reference | `core_company` | inferred (name inferred) | Vendor currently supporting the app. |
| `contract_end_date` | Contract end date | glide_date |  | inferred (name inferred) | Expiry of subscription or support contract. |

## Inherited columns available on `cmdb_ci_business_app`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_business_app`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `name` | string |  | `cmdb_ci` |
| `asset_tag` | string |  | `cmdb_ci` |
| `serial_number` | string |  | `cmdb_ci` |
| `model_number` | string |  | `cmdb_ci` |
| `model_id` | reference | `cmdb_model` | `cmdb_ci` |
| `manufacturer` | reference | `core_company` | `cmdb_ci` |
| `company` | reference | `core_company` | `cmdb_ci` |
| `owned_by` | reference | `sys_user` | `cmdb_ci` |
| `managed_by` | reference | `sys_user` | `cmdb_ci` |
| `assigned_to` | reference | `sys_user` | `cmdb_ci` |
| `supported_by` | reference | `sys_user` | `cmdb_ci` |
| `support_group` | reference | `sys_user_group` | `cmdb_ci` |
| `assignment_group` | reference | `sys_user_group` | `cmdb_ci` |
| `change_control` | reference | `sys_user_group` | `cmdb_ci` |
| `cost_center` | reference | `cmn_cost_center` | `cmdb_ci` |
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

## Outgoing references from `cmdb_ci_business_app` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `business_unit` | `business_unit` | `business_unit.name` |
| `department` | `cmn_department` | `department.name` |
| `vendor` | `core_company` | `vendor.name` |
| `platform_host` | `cmdb_ci_business_app` | `platform_host.name` |
| `support_vendor` | `core_company` | `support_vendor.name` |
| `model_id` | `cmdb_model` | `model_id.display_name` |
| `manufacturer` | `core_company` | `manufacturer.name` |
| `company` | `core_company` | `company.name` |
| `owned_by` | `sys_user` | `owned_by.name` |
| `managed_by` | `sys_user` | `managed_by.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `supported_by` | `sys_user` | `supported_by.name` |
| `support_group` | `sys_user_group` | `support_group.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `change_control` | `sys_user_group` | `change_control.name` |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `location` | `cmn_location` | `location.name` |
| `asset` | `alm_asset` | `asset.display_name` |
| `maintenance_schedule` | `cmn_schedule` | `maintenance_schedule.?` |
| `schedule` | `cmn_schedule` | `schedule.?` |
| `duplicate_of` | `cmdb_ci` | `duplicate_of.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_ci_business_app` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_business_app` | `platform_host` | `cmdb_ci_business_app` |
| `task_cmdb_ci_business_app` | `business_application` | `cmdb_ci_business_app` |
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

- `cmdb_ci_service_auto` — via cmdb_rel_ci parent=this, child=service instance (Uses::Used by / Consumes::Consumed by). Deployed instances
- `business_unit` — via cmdb_ci_business_app.business_unit -> business_unit. Business unit
- `cmn_department` — via cmdb_ci_business_app.department -> cmn_department. Department
- `sys_user` — via owned_by (inherited) -> sys_user. Owner

## Notes for models

- Use this table for 'applications' in the business/portfolio sense; use cmdb_ci_appl for discovered software and cmdb_ci_service_auto for deployed service instances.
- Link: business app -> service instance via cmdb_rel_ci. CSDM v5: 'Uses::Used by' (parent=business app, child=service instance). Earlier versions and Enterprise Architecture Workspace: 'Consumes::Consumed by'. A business app relates only to Application Service-classified service instances.
- Full chain: business app -[Consumes/Uses]-> service instance (cmdb_ci_service_auto subclass) -[Depends on::Used by]-> application (cmdb_ci_appl) -[Runs on::Runs]-> server/infrastructure CIs.
- A business app is distinct from business service (cmdb_ci_service_business): the former is software, the latter is a consumer-facing service.
- Docs only give form labels; all column names here are inferred from labels. Ownership uses inherited cmdb_ci columns (owned_by -> sys_user, support_group -> sys_user_group, managed_by_group -> sys_user_group). Life cycle stage values for business apps are restricted (e.g. Ideation, Design, Operational, End of Life) via life_cycle_control.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-to-cmdb-mapping.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/ci-relationships.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-application-form.html
