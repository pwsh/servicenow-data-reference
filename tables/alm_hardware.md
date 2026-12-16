---
table: alm_hardware
label: "Hardware"
extends: alm_asset
ancestors: [alm_asset]
group: asset
display_field: display_name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/asset-record-fields.html
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/c_ManagingAssets.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/asset-fields-eam.html
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIHardwareStatusMapping.html
---

# Hardware [`alm_hardware`]

**TL;DR:** Asset subclass for physical hardware; most queried columns (tag, serial, assigned_to, cost center) live on alm_asset.

- Table name: `alm_hardware`  |  Label: Hardware  |  Release: Brazil
- Class chain: `alm_hardware` → `alm_asset`
- Display field: `display_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `alm_hardware`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `mac_address` | MAC address | string |  | documented, NOT on base instance | Deprecated MAC column on hardware assets; superseded by alm_asset.mac_addr. |
| `eligible_for_refresh` | Eligible for refresh | boolean |  | instance |  |

## Inherited columns available on `alm_hardware`

These come from parent classes (or are platform system fields) and can be queried directly on `alm_hardware`.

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
| `account` | reference | `customer_account` | `alm_asset` |
| `consumer` | reference | `csm_consumer` | `alm_asset` |
| `primary_contact` | reference | `customer_contact` | `alm_asset` |
| `purchase_line` | reference | `proc_po_item` | `alm_asset` |
| `receiving_line` | reference | `proc_rec_slip_item` | `alm_asset` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `alm_hardware` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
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
| `account` | `customer_account` | `account.?` |
| `consumer` | `csm_consumer` | `consumer.?` |
| `primary_contact` | `customer_contact` | `primary_contact.?` |
| `purchase_line` | `proc_po_item` | `purchase_line.number` |
| `receiving_line` | `proc_rec_slip_item` | `receiving_line.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `alm_hardware` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `parent` | `alm_asset` |
| `asset_task` | `asset` | `alm_asset` |
| `clm_m2m_contract_asset` | `asset` | `alm_asset` |
| `clm_m2m_contract_asset` | `cmn_like_kind_returned_asset` | `alm_asset` |
| `cmdb_ci` | `asset` | `alm_asset` |
| `fm_expense_line` | `asset` | `alm_asset` |
| `sm_order` | `asset` | `alm_asset` |
| `sm_task` | `asset` | `alm_asset` |
| `sn_customerservice_case` | `asset` | `alm_asset` |
| `sn_grc_profile` | `alm_asset` | `alm_asset` |

## Related tables and join paths

- `alm_asset` — via extends. Parent asset table
- `cmdb_ci_hardware` — via alm_asset.ci -> cmdb_ci hardware class. Hardware CI

## Notes for models

- Inherits everything from alm_asset; query alm_hardware for hardware only, alm_asset for all classes.
- Hardware asset State maps to CI Hardware Status + substatus (not Install Status); Install Status sync for hardware is asset -> CI only.
- The mac_address column here is deprecated; the MAC on hardware assets now comes from alm_asset.mac_addr.
- A mapping cannot be created for a value present only on alm_hardware and not on alm_asset.
- Only mac_address is sourced as an own column; the third-party listing flattens alm_asset columns and does not show which are own.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/asset-record-fields.html
- https://www.servicenow.com/docs/r/it-asset-management/asset-management/c_ManagingAssets.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/asset-fields-eam.html
- https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIHardwareStatusMapping.html
