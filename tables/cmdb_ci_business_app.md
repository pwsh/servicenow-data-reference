---
table: cmdb_ci_business_app
label: "Business Application"
extends: cmdb_ci
ancestors: [cmdb_ci, cmdb]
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
- Class chain: `cmdb_ci_business_app` → `cmdb_ci` → `cmdb`
- Display field: `name` (reference fields pointing here show this value) — documented
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_ci_business_app`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `business_unit` | Business Unit | reference | `business_unit` | instance | Business unit associated with the application. |
| `department` | Department | reference | `cmn_department` | instance | Owning department. |
| `vendor` | Vendor | reference | `core_company` | instance | Vendor of the application. |
| `number` | Number | string |  | instance | Auto-generated identification number. |
| `apm_business_process` | Business process | reference | `cmdb_ci_business_process` | instance | Business process the application supports. (Docs/older name: `business_process`.) |
| `install_type` | Install type | string (choice) |  | instance | Hosting type: on premise, cloud, hybrid or third party hosted. |
| `architecture_type` | Architecture type | string (choice) |  | instance | Architecture such as client server, n-tier, web-based. (Docs/older name: `architecture`.) |
| `application_type` | Application type | string (choice) |  | instance | Homegrown, COTS or SaaS. |
| `platform_host` | Platform Host | reference | `cmdb_ci_business_app` | instance | Host for platform applications. |
| `user_base` | User base | string (choice) |  | instance | Number of users. |
| `active_user_count` | Active user count | integer |  | instance | Active users out of the user base. |
| `technology_stack` | Technology stack | string (choice) |  | instance | Technology stack the application is built on. |
| `application_category` | Application category | string |  | inferred, NOT on base instance (name inferred) | Purpose or function category for rationalization. |
| `application_family` | Application family | string |  | inferred, NOT on base instance (name inferred) | Set of related applications. |
| `planned_disposition` | Planned disposition | string |  | inferred, NOT on base instance (name inferred) | Invest, sustain, migrate, retire style decision. |
| `support_vendor` | Support vendor | reference | `core_company` | instance | Vendor currently supporting the app. |
| `contract_end_date` | Contract end date | glide_date |  | instance | Expiry of subscription or support contract. |
| `active` | Active | boolean |  | instance |  |
| `age_in_month` | Age in months | string |  | instance |  |
| `application_manager` | Application portfolio manager | reference | `sys_user` | instance |  |
| `appraisal_fiscal_type` | Score trend frequency | string (choice) |  | instance |  |
| `audience_type` | Audience type | string (choice) |  | instance |  |
| `business_criticality` | Business criticality | string (choice) |  | instance |  |
| `certified` | Certified | boolean |  | instance |  |
| `cmdb_software_product_model` | Software model | reference | `cmdb_software_product_model` | instance |  |
| `currency` | Currency | string (choice) |  | instance |  |
| `data_classification` | Data classification | string (choice) |  | instance |  |
| `emergency_tier` | Emergency tier | string (choice) |  | instance |  |
| `it_application_owner` | IT Application owner | reference | `sys_user` | instance |  |
| `last_change_date` | Last change applied date | glide_date |  | instance |  |
| `next_assessment_date` | Next assessment date | glide_date |  | instance |  |
| `organization_unit_count` | Organization unit count | integer |  | instance |  |
| `platform` | Platform | string (choice) |  | instance |  |
| `product_support_status` | Product support status | string (choice) |  | instance |  |
| `software_license` | License | reference | `alm_license` | instance |  |
| `url` | Application URL | url |  | instance |  |
| `work_notes` | Work notes | journal_input |  | instance |  |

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

### Choice values for `cmdb_ci_business_app.install_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `on_premise` | On Premise |
| `cloud` | Cloud |
| `hybrid` | Hybrid |
| `third_party_hosted` | Third Party Hosted |

### Choice values for `cmdb_ci_business_app.architecture_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `client_server` | Client Server |
| `n_tier` | N-Tier |
| `web` | Web Based |
| `other` | Other |
| `platform_host` | Platform Host |
| `platform_application` | Platform Application |

### Choice values for `cmdb_ci_business_app.application_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `cots` | COTS |
| `euc` | End-user computing (EUC) |
| `homegrown` | Homegrown |
| `saas` | SaaS |

### Choice values for `cmdb_ci_business_app.user_base`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `49` | 0-49 |
| `99` | 50-99 |
| `499` | 100-499 |
| `999` | 500-999 |
| `1000` | 1000+ |

### Choice values for `cmdb_ci_business_app.technology_stack`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `.net` | .net |
| `Apex` | Apex |
| `Cobol` | Cobol |
| `java` | Java |
| `Netweaver` | Netweaver |
| `open_source` | Open Source |
| `plsql` | PL/SQL |
| `SQL` | SQL |
| `lamp` | LAMP |
| `mean` | MEAN |
| `mern` | MERN |
| `mevn` | MEVN |
| `ruby` | Ruby on Rails |
| `python` | Python |
| `serverless` | Serverless |
| `flutter` | Flutter |

### Choice values for `cmdb_ci_business_app.appraisal_fiscal_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `month` | Month |
| `445period` | Period |
| `quadweek` | Period |
| `445quarter` | Quarter |
| `quarter` | Quarter |
| `week` | Week |
| `year` | Year |

### Choice values for `cmdb_ci_business_app.audience_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `b2b` | Business to Business |
| `b2c` | Business to Consumer |
| `b2g` | Business to Government |
| `c2c` | Consumer to Consumer |
| `d2d` | Department to Department |

### Choice values for `cmdb_ci_business_app.business_criticality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `high` | High |
| `medium` | Medium |
| `low` | Low |

### Choice values for `cmdb_ci_business_app.currency`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `current` | Current |
| `one_version_behind` | 1 Version behind |
| `one_two_versions_behind` | 1-2 Versions behind |
| `two_versions_behind` | 2 Versions behind |
| `three_plus_versions_behind` | 3+ Versions behind |

### Choice values for `cmdb_ci_business_app.data_classification`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `confidential` | Confidential |
| `highly_sensitive` | Highly Sensitive |
| `internal` | Internal |
| `public` | Public |

### Choice values for `cmdb_ci_business_app.emergency_tier`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `business_critical` | Business critical |
| `mission_critical` | Mission critical |
| `non_critical` | Non critical |

### Choice values for `cmdb_ci_business_app.platform`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `android` | Android |
| `as400` | AS400 |
| `aws` | AWS |
| `ios` | iOS |
| `mainframe` | Mainframe |
| `microsoft_azure` | Microsoft Azure |
| `unix` | Unix |
| `windows` | Windows |
| `sap` | SAP |
| `oracle` | Oracle |
| `servicenow` | ServiceNow |
| `google` | Google Cloud Platform |

## Outgoing references from `cmdb_ci_business_app` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `business_unit` | `business_unit` | `business_unit.name` |
| `department` | `cmn_department` | `department.name` |
| `vendor` | `core_company` | `vendor.name` |
| `apm_business_process` | `cmdb_ci_business_process` | `apm_business_process.name` |
| `platform_host` | `cmdb_ci_business_app` | `platform_host.name` |
| `support_vendor` | `core_company` | `support_vendor.name` |
| `application_manager` | `sys_user` | `application_manager.name` |
| `cmdb_software_product_model` | `cmdb_software_product_model` | `cmdb_software_product_model.display_name` |
| `it_application_owner` | `sys_user` | `it_application_owner.name` |
| `software_license` | `alm_license` | `software_license.display_name` |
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
| `attested_by` | `sys_user` | `attested_by.name` |
| `life_cycle_stage` | `life_cycle_stage` | `life_cycle_stage.?` |
| `life_cycle_stage_status` | `life_cycle_stage_status` | `life_cycle_stage_status.?` |
| `managed_by_group` | `sys_user_group` | `managed_by_group.name` |
| `cmdb_ot_entity` | `cmdb_ot_entity` | `cmdb_ot_entity.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_ci_business_app` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_business_app` | `platform_host` | `cmdb_ci_business_app` |
| `sn_vul_app_vulnerable_item` | `business_application` | `cmdb_ci_business_app` |
| `sn_vul_entry` | `business_application` | `cmdb_ci_business_app` |
| `sn_vul_entry` | `business_applications` | `cmdb_ci_business_app` |
| `sn_vulc_test` | `business_application` | `cmdb_ci_business_app` |
| `sn_vulc_test` | `business_applications` | `cmdb_ci_business_app` |
| `task_cmdb_ci_business_app` | `business_application` | `cmdb_ci_business_app` |
| `alm_asset` | `ci` | `cmdb_ci` |
| `cmdb_ci` | `duplicate_of` | `cmdb_ci` |
| `cmdb_ci_db_catalog` | `database_instance` | `cmdb_ci` |
| `cmdb_ci_ip_address` | `owned_by_cmdb_ci` | `cmdb_ci` |
| `cmdb_ci_lb_interface` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_pool` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_pool_member` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_service` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_vlan` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_network_adapter` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_rel_ci` | `child` | `cmdb_ci` |
| `cmdb_rel_ci` | `parent` | `cmdb_ci` |
| `cmdb_serial_number` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_software_instance` | `installed_on` | `cmdb_ci` |
| `kb_knowledge` | `cmdb_ci` | `cmdb_ci` |
| `sc_req_item` | `configuration_item` | `cmdb_ci` |
| `sn_bia_dependency` | `configuration_item` | `cmdb_ci` |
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

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-tables-details.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-to-cmdb-mapping.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/ci-relationships.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-application-form.html
