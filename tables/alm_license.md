---
table: alm_license
label: "Software License"
extends: alm_asset
ancestors: [alm_asset]
group: asset
display_field: display_name
release: brazil
kind: table
sources:
---

# Software License [`alm_license`]

**TL;DR:** Subclass found on the instance export (no docs page curated). Columns in this reference point at it; it inherits every column of its parent classes.

- Table name: `alm_license`  |  Label: Software License  |  Release: Brazil
- Class chain: `alm_license` → `alm_asset`
- Display field: `display_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `alm_license`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `assigned_condition` | Assigned condition | conditions |  | instance |  |
| `entitlement_condition` | Allocated condition | conditions |  | instance |  |
| `is_merged_license` | Is merged license | boolean |  | instance |  |
| `license_key` | License Key | string |  | instance |  |
| `merged_into` | Merged into | reference | `alm_license` | instance |  |
| `rights` | Rights | integer |  | instance |  |

## Inherited columns available on `alm_license`

These come from parent classes (or are platform system fields) and can be queried directly on `alm_license`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `asset_tag` | string |  | `alm_asset` |
| `display_name` | string |  | `alm_asset` |
| `serial_number` | string |  | `alm_asset` |
| `model` | reference | `cmdb_model` | `alm_asset` |
| `model_category` | reference | `cmdb_model_category` | `alm_asset` |
| `ci` | reference | `cmdb_ci` | `alm_asset` |
| `quantity` | integer |  | `alm_asset` |
| `install_status` | integer |  | `alm_asset` |
| `substatus` | string |  | `alm_asset` |
| `assigned_to` | reference | `sys_user` | `alm_asset` |
| `owned_by` | reference | `sys_user` | `alm_asset` |
| `managed_by` | reference | `sys_user` | `alm_asset` |
| `supported_by` | reference | `sys_user` | `alm_asset` |
| `support_group` | reference | `sys_user_group` | `alm_asset` |
| `company` | reference | `core_company` | `alm_asset` |
| `department` | reference | `cmn_department` | `alm_asset` |
| `location` | reference | `cmn_location` | `alm_asset` |
| `stockroom` | reference | `alm_stockroom` | `alm_asset` |
| `cost_center` | reference | `cmn_cost_center` | `alm_asset` |
| `cost` | currency |  | `alm_asset` |
| `gl_account` | string |  | `alm_asset` |
| `po_number` | string |  | `alm_asset` |
| `invoice_number` | string |  | `alm_asset` |
| `vendor` | reference | `core_company` | `alm_asset` |
| `request_line` | reference | `sc_req_item` | `alm_asset` |
| `acquisition_method` | string |  | `alm_asset` |
| `expenditure_type` | string |  | `alm_asset` |
| `purchase_date` | glide_date |  | `alm_asset` |
| `order_date` | glide_date_time |  | `alm_asset` |
| `delivery_date` | glide_date_time |  | `alm_asset` |
| `install_date` | glide_date_time |  | `alm_asset` |
| `assigned` | glide_date_time |  | `alm_asset` |
| `warranty_expiration` | glide_date |  | `alm_asset` |
| `depreciation` | reference | `cmdb_depreciation` | `alm_asset` |
| `salvage_value` | currency |  | `alm_asset` |
| `depreciated_amount` | currency |  | `alm_asset` |
| `residual` | currency |  | `alm_asset` |
| `residual_date` | glide_date |  | `alm_asset` |
| `retirement_date` | glide_date |  | `alm_asset` |
| `retired` | glide_date |  | `alm_asset` |
| `disposal_reason` | string |  | `alm_asset` |
| `resale_price` | price |  | `alm_asset` |
| `beneficiary` | reference | `core_company` | `alm_asset` |
| `parent` | reference | `alm_asset` | `alm_asset` |
| `reserved_for` | reference | `sys_user` | `alm_asset` |
| `pre_allocated` | boolean |  | `alm_asset` |
| `lease_id` | string |  | `alm_asset` |
| `justification` | string |  | `alm_asset` |
| `comments` | string |  | `alm_asset` |
| `work_notes` | journal_input |  | `alm_asset` |
| `mac_addr` | string |  | `alm_asset` |
| `ot_entity` | boolean |  | `alm_asset` |
| `skip_sync` | boolean |  | `alm_asset` |
| `old_status` | string |  | `alm_asset` |
| `old_substatus` | string |  | `alm_asset` |
| `active_to` | boolean |  | `alm_asset` |
| `asset_function` | string |  | `alm_asset` |
| `checked_in` | glide_date_time |  | `alm_asset` |
| `checked_out` | glide_date_time |  | `alm_asset` |
| `depreciation_date` | glide_date_time |  | `alm_asset` |
| `due` | glide_date_time |  | `alm_asset` |
| `due_in` | string |  | `alm_asset` |
| `life_cycle_stage` | reference | `life_cycle_stage` | `alm_asset` |
| `life_cycle_stage_status` | reference | `life_cycle_stage_status` | `alm_asset` |
| `model_component_id` | reference | `cmdb_m2m_model_component` | `alm_asset` |
| `product_instance_id` | string |  | `alm_asset` |
| `resold_value` | currency |  | `alm_asset` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `alm_license` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `merged_into` | `alm_license` | `merged_into.display_name` |
| `model` | `cmdb_model` | `model.display_name` |
| `model_category` | `cmdb_model_category` | `model_category.name` |
| `ci` | `cmdb_ci` | `ci.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `owned_by` | `sys_user` | `owned_by.name` |
| `managed_by` | `sys_user` | `managed_by.name` |
| `supported_by` | `sys_user` | `supported_by.name` |
| `support_group` | `sys_user_group` | `support_group.name` |
| `company` | `core_company` | `company.name` |
| `department` | `cmn_department` | `department.name` |
| `location` | `cmn_location` | `location.name` |
| `stockroom` | `alm_stockroom` | `stockroom.?` |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `vendor` | `core_company` | `vendor.name` |
| `request_line` | `sc_req_item` | `request_line.number` |
| `depreciation` | `cmdb_depreciation` | `depreciation.?` |
| `beneficiary` | `core_company` | `beneficiary.name` |
| `parent` | `alm_asset` | `parent.display_name` |
| `reserved_for` | `sys_user` | `reserved_for.name` |
| `life_cycle_stage` | `life_cycle_stage` | `life_cycle_stage.?` |
| `life_cycle_stage_status` | `life_cycle_stage_status` | `life_cycle_stage_status.?` |
| `model_component_id` | `cmdb_m2m_model_component` | `model_component_id.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `alm_license` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_license` | `merged_into` | `alm_license` |
| `cmdb_ci_business_app` | `software_license` | `alm_license` |
| `alm_asset` | `parent` | `alm_asset` |
| `cmdb_ci` | `asset` | `alm_asset` |

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

