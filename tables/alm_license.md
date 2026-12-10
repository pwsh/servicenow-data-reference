---
table: alm_license
label: "Software Entitlement"
extends: alm_asset
ancestors: [alm_asset]
group: asset
display_field: display_name
release: brazil
kind: table
sources:
---

# Software Entitlement [`alm_license`]

**TL;DR:** Subclass found on the instance export (no docs page curated). Columns in this reference point at it; it inherits every column of its parent classes.

- Table name: `alm_license`  |  Label: Software Entitlement  |  Release: Brazil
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
| `rights` | Active rights | integer |  | instance |  |
| `agreement_type` | Agreement type | string (choice) |  | instance, plugin: Software Asset Management Foundation |  |
| `allocations_available` | Allocations available | integer |  | instance, plugin: Software Asset Management Foundation |  |
| `data_source` | Data source | string (choice) |  | instance, plugin: Software Asset Management Professional Core |  |
| `end_date` | End date | glide_date |  | instance, plugin: Software Asset Management Foundation |  |
| `license_duration` | License duration | string (choice) |  | instance, plugin: Software Asset Management Professional Core |  |
| `license_metric` | License metric | reference (choice) | `samp_sw_license_metric` | instance, plugin: Software Asset Management Foundation |  |
| `license_metric_result` | License metric result | reference | `samp_license_metric_result` | instance, plugin: Software Asset Management Foundation |  |
| `license_yearly_cost` | Yearly cost | currency |  | instance, plugin: Software Asset Management Foundation |  |
| `maintenance` | Active maintenance | boolean |  | instance, plugin: Software Asset Management Foundation |  |
| `maintenance_expiration_date` | Maintenance expiration date | glide_date |  | instance, plugin: Software Asset Management Professional Core |  |
| `metric_group` | Metric group | reference (choice) | `samp_sw_metric_group` | instance, plugin: Software Asset Management Foundation |  |
| `number_of_packs` | Number of packs | integer |  | instance, plugin: Software Asset Management Professional Core |  |
| `product_type` | License type | string (choice) |  | instance, plugin: Software Asset Management Professional Core |  |
| `publisher_part_number` | Publisher part number | reference | `samp_sw_product_definition` | instance, plugin: Software Asset Management Foundation |  |
| `purchased_rights` | Purchased rights | integer |  | instance, plugin: Software Asset Management Foundation |  |
| `reservation_number` | Reservation number | string |  | instance, plugin: Software Asset Management Professional Core |  |
| `reserve_entitlement` | Reserve entitlement | boolean |  | instance, plugin: Software Asset Management Professional Core |  |
| `rights_per_license_pack` | Rights per license pack | integer |  | instance, plugin: Software Asset Management Professional Core |  |
| `software_model` | Software model | reference | `cmdb_software_product_model` | instance, plugin: Software Asset Management Foundation |  |
| `source_entitlement` | Source entitlement | reference | `alm_license` | instance, plugin: Software Asset Management Professional Core |  |
| `specific_version_updated` | Updated to specific version | boolean |  | instance, plugin: Software Asset Management Professional Core |  |
| `start_date` | Start date | glide_date |  | instance, plugin: Software Asset Management Foundation |  |
| `subscription_period` | Subscription period | string (choice) |  | instance, plugin: Software Asset Management Foundation |  |
| `unit_cost` | Unit cost | currency |  | instance, plugin: Software Asset Management Foundation |  |
| `unlimited_license` | Unlimited license | boolean |  | instance, plugin: Software Asset Management Foundation |  |
| `unrestricted_consumption` | Unrestricted consumption | boolean |  | instance, plugin: Software Asset Management Foundation |  |
| `upgrade_entitlement` | Upgraded Entitlements | reference | `samp_upgraded_entitlement` | instance, plugin: Software Asset Management Foundation |  |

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

### Choice values for `alm_license.data_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `manual` | Manual |
| `custom` | Standard Import Document |

### Choice values for `alm_license.license_duration`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Perpetual |
| `2` | Subscription |
| `3` | Contractual |

### Choice values for `alm_license.product_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `full` | Perpetual |
| `subscription` | Subscription |
| `upgrade` | Upgrade |
| `perpetual_maintenance` | Perpetual + Maintenance |
| `perpetual_software_assurance` | Perpetual + Software Assurance |
| `maintenance` | Maintenance |
| `software_assurance` | Software Assurance |
| `step_up` | Step-up |
| `subscription_step_up` | Subscription Step-up |
| `add_on` | Add-on |
| `from_sa` | From SA |

### Choice values for `alm_license.subscription_period`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `annually` | Annually |
| `entire_subscription_period` | Entire Subscription Period |

## Outgoing references from `alm_license` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `merged_into` | `alm_license` | `merged_into.display_name` |
| `license_metric` | `samp_sw_license_metric` | `license_metric.?` |
| `license_metric_result` | `samp_license_metric_result` | `license_metric_result.?` |
| `metric_group` | `samp_sw_metric_group` | `metric_group.?` |
| `publisher_part_number` | `samp_sw_product_definition` | `publisher_part_number.?` |
| `software_model` | `cmdb_software_product_model` | `software_model.display_name` |
| `source_entitlement` | `alm_license` | `source_entitlement.display_name` |
| `upgrade_entitlement` | `samp_upgraded_entitlement` | `upgrade_entitlement.?` |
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
| `alm_license` | `source_entitlement` | `alm_license` |
| `cmdb_ci_business_app` | `software_license` | `alm_license` |
| `alm_asset` | `parent` | `alm_asset` |
| `cmdb_ci` | `asset` | `alm_asset` |

## Notes for models

- Instance check: label: The docs call this table "Software License"; the instance label is "Software Entitlement".

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

