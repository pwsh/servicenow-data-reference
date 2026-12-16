---
table: cmn_cost_center
label: "Cost Center"
extends: null
ancestors: []
group: org
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/configure-a-cost-center-spend-limit.html
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/c_ManagingAssets.html
  - https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/asset-record-fields.html
---

# Cost Center [`cmn_cost_center`]

**TL;DR:** A financial unit that costs are charged to. Referenced from users, groups, departments, assets and CIs.

- Table name: `cmn_cost_center`  |  Label: Cost Center  |  Release: Brazil
- Class chain: `cmn_cost_center`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_cost_center`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Cost center name; display value. |
| `code` | Code | string |  | instance | Short code of the cost center. |
| `account_number` | Account number | string |  | instance | Finance account number. |
| `manager` | Manager | reference | `sys_user` | instance | Person accountable for the cost center. |
| `parent` | Parent | reference | `cmn_cost_center` | instance | Parent cost center. |
| `location` | Location | reference | `cmn_location` | instance | Associated location. |
| `valid_from` | Valid from | glide_date_time |  | instance | Start of validity. |
| `valid_to` | Valid to | glide_date_time |  | instance | End of validity. |

## Inherited columns available on `cmn_cost_center`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_cost_center`.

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

## Outgoing references from `cmn_cost_center` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `manager` | `sys_user` | `manager.name` |
| `parent` | `cmn_cost_center` | `parent.name` |
| `location` | `cmn_location` | `location.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_cost_center` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `cost_center` | `cmn_cost_center` |
| `ast_contract` | `cost_center` | `cmn_cost_center` |
| `cmdb_ci` | `cost_center` | `cmn_cost_center` |
| `cmn_cost_center` | `parent` | `cmn_cost_center` |
| `cmn_department` | `cost_center` | `cmn_cost_center` |
| `fm_expense_line` | `cost_center` | `cmn_cost_center` |
| `sys_user` | `cost_center` | `cmn_cost_center` |
| `sys_user_group` | `cost_center` | `cmn_cost_center` |

## Related tables and join paths

- `alm_asset` — via alm_asset.cost_center -> this. Assets charged
- `sys_user` — via sys_user.cost_center -> this. Users
- `cmn_department` — via cmn_department.cost_center -> this. Departments

## Notes for models

- Authority: for an asset, the cost_center on alm_asset is the financial owner (docs: group financially responsible for the asset). Cost center is in the set of fields synchronised both ways between asset and CI, so edit it on the asset.
- A user, group or department cost_center says where that person/group is charged; the docs sync list covers asset<->CI only, so these are not copied to assets (inferred).
- Hierarchy via parent; validity via valid_from/valid_to, so filter on dates to find current cost centers.
- AI Cost Management spend limits can be set per cost center or per department.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/asset-management/configure-a-cost-center-spend-limit.html
- https://www.servicenow.com/docs/r/it-asset-management/asset-management/c_ManagingAssets.html
- https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/asset-record-fields.html
