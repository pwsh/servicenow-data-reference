---
table: cmn_department
label: "Department"
extends: null
ancestors: []
group: org
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddANewDepartment.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-create-new-department-form.html
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/configure-a-cost-center-spend-limit.html
---

# Department [`cmn_department`]

**TL;DR:** An organisational department. Users and assets can be assigned to one; departments sit under business units.

- Table name: `cmn_department`  |  Label: Department  |  Release: Brazil
- Class chain: `cmn_department`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_department`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Department name; display value. |
| `id` | ID | string |  | instance | Department identifier (not the sys_id). |
| `description` | Description | string |  | instance | Free-text description. |
| `company` | Company | reference | `core_company` | instance | Company the department belongs to. |
| `dept_head` | Department head | reference | `sys_user` | instance | Person heading the department. |
| `primary_contact` | Primary contact | reference | `sys_user` | instance | Main point of contact. |
| `parent` | Parent | reference | `cmn_department` | instance | Parent department. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | instance | Default cost center. |
| `head_count` | Head count | integer |  | instance | Number of people (listed as text by the cross-check; integer assumed). |
| `business_unit` | Business unit | reference | `business_unit` | instance |  |
| `parent_hp1` | Parent HP1 | record_hierarchy_path |  | instance |  |
| `code` | Code | string |  | instance, plugin: [Managed documents](../plugins/security-incident-response-dependencies.md) | Short organisation code for the department, for example a cost-centre or document-routing code, as free text. Added with the Managed documents plugin so documents can be filed or routed by department. Purpose inferred from the plugin name; no docs page names this column. Do not assume it is unique. |
| `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | instance, plugin: [Enterprise Service Management Integrations Framework](../plugins/hr-service-delivery.md) | Integration source of the record. |
| `correlation_id` | Correlation ID | string |  | instance, plugin: [Human Resources: Integrations](../plugins/hr-service-delivery.md) | Key of the department in the outside HR system it was imported from. |
| `source` | Source | reference | `sn_hr_integrations_source` | instance, plugin: [Human Resources: Integrations](../plugins/hr-service-delivery.md) | HR integration that supplied the department. |

## Inherited columns available on `cmn_department`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_department`.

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

## Outgoing references from `cmn_department` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `company` | `core_company` | `company.name` |
| `dept_head` | `sys_user` | `dept_head.name` |
| `primary_contact` | `sys_user` | `primary_contact.name` |
| `parent` | `cmn_department` | `parent.name` |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `business_unit` | `business_unit` | `business_unit.name` |
| `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source.?` |
| `source` | `sn_hr_integrations_source` | `source.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_department` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `department` | `cmn_department` |
| `cmdb_ci` | `department` | `cmn_department` |
| `cmdb_ci_business_app` | `department` | `cmn_department` |
| `cmn_department` | `parent` | `cmn_department` |
| `dmn_demand` | `department` | `cmn_department` |
| `pm_portfolio` | `department` | `cmn_department` |
| `pm_project` | `department` | `cmn_department` |
| `proc_po` | `department` | `cmn_department` |
| `sn_bia_analysis` | `department` | `cmn_department` |
| `sn_grc_profile` | `cmn_department` | `cmn_department` |
| `sn_hr_core_case` | `department` | `cmn_department` |
| `sn_hr_core_job` | `department` | `cmn_department` |
| `sn_hr_core_position` | `department` | `cmn_department` |
| `sn_si_incident` | `department` | `cmn_department` |
| `sys_user` | `department` | `cmn_department` |

## Related tables and join paths

- `sys_user` — via sys_user.department -> this. Members
- `business_unit` — via departments are subsets of business units. Parent organisation
- `alm_asset` — via alm_asset.department -> this. Assets

## Notes for models

- Hierarchy uses parent. Departments are described as subsets of business units, but the docs do not give a business-unit column name, so none is listed.
- cost_center on a department is the default charge target for its people; assets carry their own cost_center.
- dept_head is a reference to sys_user.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddANewDepartment.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-create-new-department-form.html
- https://www.servicenow.com/docs/r/it-asset-management/asset-management/configure-a-cost-center-spend-limit.html
