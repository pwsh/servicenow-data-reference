---
table: business_unit
label: "Business Unit"
extends: null
ancestors: []
group: org
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-create-a-new-business-unit-form.html
---

# Business Unit [`business_unit`]

**TL;DR:** A part of the organisation with its own objectives that usually contains departments; used in the Enterprise Architecture Workspace to link business processes and capabilities.

- Table name: `business_unit`  |  Label: Business Unit  |  Release: Brazil
- Class chain: `business_unit`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `business_unit`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Business unit name. |
| `company` | Company | reference | `core_company` | instance | Related company. |
| `bu_head` | Business Unit Head | reference | `sys_user` | instance | Person heading the unit. |
| `description` | Description | wide_text |  | instance | Description. |
| `parent` | Parent | reference | `business_unit` | instance | Parent business unit. |
| `hierarchy_level` | Hierarchy level | integer |  | instance |  |

## Inherited columns available on `business_unit`

These come from parent classes (or are platform system fields) and can be queried directly on `business_unit`.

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

## Outgoing references from `business_unit` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `company` | `core_company` | `company.name` |
| `bu_head` | `sys_user` | `bu_head.name` |
| `parent` | `business_unit` | `parent.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `business_unit` or its parents)

| From table | Column | Points at |
|---|---|---|
| `business_unit` | `parent` | `business_unit` |
| `cmdb_ci` | `business_unit` | `business_unit` |
| `cmdb_ci_business_app` | `business_unit` | `business_unit` |
| `cmn_department` | `business_unit` | `business_unit` |
| `dmn_demand` | `business_unit` | `business_unit` |
| `dmn_demand` | `impacted_business_units` | `business_unit` |
| `pm_portfolio` | `business_unit` | `business_unit` |
| `pm_project` | `business_unit` | `business_unit` |
| `pm_project` | `impacted_business_units` | `business_unit` |
| `sn_bia_analysis` | `business_unit` | `business_unit` |

## Related tables and join paths

- `cmn_department` — via departments belong to business units. Child departments

## Notes for models

- Hierarchical via parent. Departments are subsets of business units but the docs give no department-side column, so none is listed.
- Docs pages describe the form only and do not print the table or column names; the table name comes from the brief and column names are derived from form labels (inferred).
- Before Australia Patch 5 processes/capabilities carried a single Business Unit field; newer releases use a related list.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-create-a-new-business-unit-form.html
