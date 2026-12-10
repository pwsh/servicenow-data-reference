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
| `name` | Name | string |  | documented | Department name; display value. |
| `id` | ID | string |  | documented | Department identifier (not the sys_id). |
| `description` | Description | string |  | documented | Free-text description. |
| `company` | Company | reference | `core_company` | documented | Company the department belongs to. |
| `dept_head` | Department head | reference | `sys_user` | documented | Person heading the department. |
| `primary_contact` | Primary contact | reference | `sys_user` | documented | Main point of contact. |
| `parent` | Parent | reference | `cmn_department` | crosscheck | Parent department. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | crosscheck | Default cost center. |
| `head_count` | Head count | integer |  | crosscheck | Number of people (listed as text by the cross-check; integer assumed). |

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
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_department` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `department` | `cmn_department` |
| `cmdb_ci` | `department` | `cmn_department` |
| `cmdb_ci_business_app` | `department` | `cmn_department` |
| `cmn_department` | `parent` | `cmn_department` |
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

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddANewDepartment.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-create-new-department-form.html
- https://www.servicenow.com/docs/r/it-asset-management/asset-management/configure-a-cost-center-spend-limit.html
