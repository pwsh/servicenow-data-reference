---
table: vm_vdr_contact
label: "Vendor Contact"
extends: sys_user
ancestors: [sys_user]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (Vendor Core)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/tprm-data-model.html
---

# Vendor Contact [`vm_vdr_contact`]

> **Plugin table:** created by the **[Vendor Core](../plugins/third-party-risk-management.md)** plugin; not on a base instance.

**TL;DR:** A person at a vendor or other third party, stored as a kind of user. Use it to find whom to contact at a company.

- Table name: `vm_vdr_contact`  |  Label: Vendor Contact  |  Release: Brazil
- Class chain: `vm_vdr_contact` → `sys_user`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `vm_vdr_contact`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `assistant_name` | Assistant name | string |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Name of the contact's assistant. |
| `assistant_phone` | Assistant phone | ph_number |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Phone number of the contact's assistant. |
| `country_str` | Country | string |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Country of the contact as free text. |
| `department_str` | Department | string |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Department at the vendor as text. Not linked to our own departments. |
| `division` | Division | string |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Division at the vendor, as text. |
| `notes` | Notes | string |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Free notes about the contact. |
| `other_phone` | Other phone | ph_number |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Another phone number for the contact. |
| `primary_contact` | Primary contact | boolean |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | True for the main contact of the vendor. Nothing proves there is only one. |
| `registration_status` | Registration status | string (choice) |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Whether the registration invitation was sent and completed (inferred). |
| `role` | Role | string (choice) |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | What the person handles at the vendor. Not a ServiceNow access role. |

## Inherited columns available on `vm_vdr_contact`

These come from parent classes (or are platform system fields) and can be queried directly on `vm_vdr_contact`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `user_name` | string |  | `sys_user` |
| `first_name` | string |  | `sys_user` |
| `middle_name` | string |  | `sys_user` |
| `last_name` | string |  | `sys_user` |
| `name` | string |  | `sys_user` |
| `email` | email |  | `sys_user` |
| `employee_number` | string |  | `sys_user` |
| `title` | string |  | `sys_user` |
| `manager` | reference | `sys_user` | `sys_user` |
| `department` | reference | `cmn_department` | `sys_user` |
| `cost_center` | reference | `cmn_cost_center` | `sys_user` |
| `company` | reference | `core_company` | `sys_user` |
| `location` | reference | `cmn_location` | `sys_user` |
| `building` | reference | `cmn_building` | `sys_user` |
| `active` | boolean |  | `sys_user` |
| `locked_out` | boolean |  | `sys_user` |
| `failed_attempts` | integer |  | `sys_user` |
| `last_login` | glide_date |  | `sys_user` |
| `last_login_time` | glide_date_time |  | `sys_user` |
| `phone` | ph_number |  | `sys_user` |
| `mobile_phone` | ph_number |  | `sys_user` |
| `home_phone` | ph_number |  | `sys_user` |
| `vip` | boolean |  | `sys_user` |
| `source` | string |  | `sys_user` |
| `ldap_server` | reference | `ldap_server_config` | `sys_user` |
| `sso_source` | string |  | `sys_user` |
| `time_zone` | string |  | `sys_user` |
| `date_format` | string |  | `sys_user` |
| `time_format` | string |  | `sys_user` |
| `preferred_language` | string |  | `sys_user` |
| `country` | string |  | `sys_user` |
| `city` | string |  | `sys_user` |
| `state` | string |  | `sys_user` |
| `street` | multi_two_lines |  | `sys_user` |
| `zip` | string |  | `sys_user` |
| `gender` | string |  | `sys_user` |
| `schedule` | reference | `cmn_schedule` | `sys_user` |
| `roles` | user_roles |  | `sys_user` |
| `password_needs_reset` | boolean |  | `sys_user` |
| `web_service_access_only` | boolean |  | `sys_user` |
| `internal_integration_user` | boolean |  | `sys_user` |
| `user_password` | password |  | `sys_user` |
| `calendar_integration` | integer |  | `sys_user` |
| `notification` | integer |  | `sys_user` |
| `introduction` | string |  | `sys_user` |
| `photo` | user_image |  | `sys_user` |
| `accumulated_roles` | string |  | `sys_user` |
| `avatar` | user_image |  | `sys_user` |
| `default_perspective` | reference | `sys_perspective` | `sys_user` |
| `enable_multifactor_authn` | boolean |  | `sys_user` |
| `fax` | phone_number_e164 |  | `sys_user` |
| `federated_id` | string |  | `sys_user` |
| `hashed_user_id` | string |  | `sys_user` |
| `identity_type` | string |  | `sys_user` |
| `manager_hp1` | record_hierarchy_path |  | `sys_user` |
| `agent_status` | string |  | `sys_user` |
| `geolocation_tracked` | boolean |  | `sys_user` |
| `last_position_update` | glide_date_time |  | `sys_user` |
| `latitude` | float |  | `sys_user` |
| `longitude` | float |  | `sys_user` |
| `on_schedule` | string |  | `sys_user` |
| `business_criticality` | integer |  | `sys_user` |
| `average_daily_fte` | decimal |  | `sys_user` |
| `time_sheet_policy` | reference | `time_sheet_policy` | `sys_user` |
| `correlation_id` | string |  | `sys_user` |
| `hr_integration_source` | reference | `sn_hr_integrations_source` | `sys_user` |
| `transaction_log` | string |  | `sys_user` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `vm_vdr_contact.registration_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `not_sent` | Not sent |
| `sent` | Sent |
| `complete` | Complete |

### Choice values for `vm_vdr_contact.role`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `business_continuity` | Business Continuity |
| `compliance` | Compliance |
| `finance` | Finance |
| `information_security` | Information Security |
| `legal` | Legal |
| `quality` | Quality |
| `sales` | Sales |
| `other` | Other |

## Outgoing references from `vm_vdr_contact` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `manager` | `sys_user` | `manager.name` |
| `department` | `cmn_department` | `department.name` |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `company` | `core_company` | `company.name` |
| `location` | `cmn_location` | `location.name` |
| `building` | `cmn_building` | `building.?` |
| `ldap_server` | `ldap_server_config` | `ldap_server.?` |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `default_perspective` | `sys_perspective` | `default_perspective.?` |
| `time_sheet_policy` | `time_sheet_policy` | `time_sheet_policy.?` |
| `hr_integration_source` | `sn_hr_integrations_source` | `hr_integration_source.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `vm_vdr_contact` or its parents)

| From table | Column | Points at |
|---|---|---|
| `asmt_assessment_instance` | `sn_vdr_risk_asmt_additional_assignees` | `vm_vdr_contact` |
| `alm_asset` | `assigned_to` | `sys_user` |
| `alm_asset` | `managed_by` | `sys_user` |
| `alm_asset` | `owned_by` | `sys_user` |
| `alm_asset` | `reserved_for` | `sys_user` |
| `alm_asset` | `supported_by` | `sys_user` |
| `alm_entitlement` | `assigned_to` | `sys_user` |
| `asmt_assessment_instance` | `user` | `sys_user` |
| `asmt_metric_result` | `user` | `sys_user` |
| `asmt_metric_type` | `overdue_notify_user` | `sys_user` |
| `asmt_metric_type` | `survey_owners` | `sys_user` |
| `asset_task` | `requested_for` | `sys_user` |
| `ast_contract` | `approver` | `sys_user` |
| `ast_contract` | `business_owner` | `sys_user` |
| `ast_contract` | `contract_administrator` | `sys_user` |
| `ast_contract` | `contract_notification_participants` | `sys_user` |
| `ast_contract` | `renewal_contact` | `sys_user` |
| `business_unit` | `bu_head` | `sys_user` |
| `change_request` | `cab_delegate` | `sys_user` |
| `change_request` | `change_manager` | `sys_user` |
| `change_request` | `requested_by` | `sys_user` |
| `cmdb_ci` | `assigned_to` | `sys_user` |
| `cmdb_ci` | `attested_by` | `sys_user` |
| `cmdb_ci` | `managed_by` | `sys_user` |
| `cmdb_ci` | `owned_by` | `sys_user` |
| `cmdb_ci` | `supported_by` | `sys_user` |
| `cmdb_ci_business_app` | `application_manager` | `sys_user` |
| `cmdb_ci_business_app` | `it_application_owner` | `sys_user` |
| `cmdb_ci_firewall_sec_policy` | `last_audited_by` | `sys_user` |
| `cmdb_ci_hardware` | `most_frequent_user` | `sys_user` |
| `cmdb_ci_service` | `business_contact` | `sys_user` |
| `cmdb_ci_service` | `business_relation_manager` | `sys_user` |
| `cmdb_ci_service` | `delivery_manager` | `sys_user` |
| `cmdb_ci_service` | `service_owner_delegate` | `sys_user` |
| `cmdb_ci_service` | `stakeholders` | `sys_user` |
| `cmdb_model` | `owner` | `sys_user` |
| `cmdb_sam_sw_install` | `assigned_to` | `sys_user` |
| `cmn_cost_center` | `manager` | `sys_user` |
| `cmn_department` | `dept_head` | `sys_user` |
| `cmn_department` | `primary_contact` | `sys_user` |
| `cmn_location` | `contact` | `sys_user` |
| `cmn_rota` | `catch_all_member` | `sys_user` |
| `cmn_rota_esc_step_def` | `sys_users` | `sys_user` |
| `cmn_rota_member` | `member` | `sys_user` |
| `cmn_schedule_span` | `user` | `sys_user` |
| `comm_plan` | `assigned_to` | `sys_user` |
| `comm_plan` | `closed_by` | `sys_user` |
| `comm_plan` | `opened_by` | `sys_user` |
| `core_company` | `business_owners` | `sys_user` |
| `core_company` | `contact` | `sys_user` |
| `core_company` | `vendor_manager` | `sys_user` |
| `dmn_demand` | `collaborators` | `sys_user` |
| `dmn_demand` | `demand_manager` | `sys_user` |
| `dmn_demand` | `project_manager` | `sys_user` |
| `dmn_demand` | `submitter` | `sys_user` |
| `fm_expense_line` | `user` | `sys_user` |
| `incident` | `caller_id` | `sys_user` |
| `incident` | `promoted_by` | `sys_user` |
| `incident` | `proposed_by` | `sys_user` |
| `incident` | `reopened_by` | `sys_user` |
| … | 143 more in graph/references.json | |

## Related tables and join paths

- `sys_user` — via vm_vdr_contact.sys_id -> sys_user. Parent table
- `core_company` — via vm_vdr_contact.company -> core_company. Vendor the person works for

## Notes for models

- Rows are also rows of sys_user. Leave out sys_class_name = vm_vdr_contact when you count your own employees.
- The vendor is in company, inherited from sys_user. Name, email and phone come from there too.
- country_str and department_str are text and do not join to our own organization tables.
- The docs data model page once spells the table vm_dr_contact. The real name is vm_vdr_contact.
- The checked instance has 25 rows.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/tprm-data-model.html
