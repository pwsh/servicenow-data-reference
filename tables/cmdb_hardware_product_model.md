---
table: cmdb_hardware_product_model
label: "Hardware Model"
extends: cmdb_model
ancestors: [cmdb_model]
group: asset
display_field: display_name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/product-catalog/r_ModelFormFields.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/foundation-domain.html
---

# Hardware Model [`cmdb_hardware_product_model`]

**TL;DR:** A hardware product of a manufacturer, such as a server or laptop model. Assets and CIs point to it.

- Table name: `cmdb_hardware_product_model`  |  Label: Hardware Model  |  Release: Brazil
- Class chain: `cmdb_hardware_product_model` → `cmdb_model`
- Display field: `display_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_hardware_product_model`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `socket_count` | Socket count | integer |  | instance | Number of processor sockets in the model. |
| `useful_life` | Useful life (months) | integer |  | instance | Expected time in use, in months. Add it to the purchase date to plan replacement. |

## Inherited columns available on `cmdb_hardware_product_model`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_hardware_product_model`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `name` | string |  | `cmdb_model` |
| `display_name` | string |  | `cmdb_model` |
| `manufacturer` | reference | `core_company` | `cmdb_model` |
| `model_number` | string |  | `cmdb_model` |
| `short_description` | string |  | `cmdb_model` |
| `cmdb_model_category` | glide_list | `cmdb_model_category` | `cmdb_model` |
| `status` | string |  | `cmdb_model` |
| `owner` | reference | `sys_user` | `cmdb_model` |
| `cost` | price |  | `cmdb_model` |
| `asset_tracking_strategy` | string |  | `cmdb_model` |
| `acquisition_method` | string |  | `cmdb_model` |
| `barcode` | string |  | `cmdb_model` |
| `certified` | boolean |  | `cmdb_model` |
| `expenditure_type` | string |  | `cmdb_model` |
| `comments` | string |  | `cmdb_model` |
| `asset_tracking_unit` | reference | `cmdb_model_unit` | `cmdb_model` |
| `bundle` | boolean |  | `cmdb_model` |
| `cmdb_ci_class` | string |  | `cmdb_model` |
| `current` | decimal |  | `cmdb_model` |
| `current_unit` | string |  | `cmdb_model` |
| `depreciation` | reference | `cmdb_depreciation` | `cmdb_model` |
| `depth` | decimal |  | `cmdb_model` |
| `description` | translated_html |  | `cmdb_model` |
| `dimensions_unit` | string |  | `cmdb_model` |
| `energy_star` | boolean |  | `cmdb_model` |
| `energy_use` | string |  | `cmdb_model` |
| `eol_emission` | decimal |  | `cmdb_model` |
| `expected_lifespan` | decimal |  | `cmdb_model` |
| `expected_lifetime_co2e` | string |  | `cmdb_model` |
| `flow_rate` | integer |  | `cmdb_model` |
| `full_name` | string |  | `cmdb_model` |
| `height` | decimal |  | `cmdb_model` |
| `length` | decimal |  | `cmdb_model` |
| `life_cycle_stage` | reference | `life_cycle_stage` | `cmdb_model` |
| `life_cycle_stage_status` | reference | `life_cycle_stage_status` | `cmdb_model` |
| `main_component` | reference | `cmdb_m2m_model_component` | `cmdb_model` |
| `manufacturing_emission` | decimal |  | `cmdb_model` |
| `picture` | user_image |  | `cmdb_model` |
| `power_consumption` | integer |  | `cmdb_model` |
| `power_unit` | string |  | `cmdb_model` |
| `product_catalog_item` | reference | `sc_cat_item` | `cmdb_model` |
| `rack_units` | integer |  | `cmdb_model` |
| `rated_power` | decimal |  | `cmdb_model` |
| `salvage_value` | currency |  | `cmdb_model` |
| `sla` | string |  | `cmdb_model` |
| `sound_power` | integer |  | `cmdb_model` |
| `transportation_emission` | decimal |  | `cmdb_model` |
| `type` | string |  | `cmdb_model` |
| `typical_energy_consumption` | decimal |  | `cmdb_model` |
| `unit_of_measure_system` | string |  | `cmdb_model` |
| `usage_emission` | decimal |  | `cmdb_model` |
| `voltage` | decimal |  | `cmdb_model` |
| `voltage_unit` | string |  | `cmdb_model` |
| `volume` | decimal |  | `cmdb_model` |
| `volume_unit` | string |  | `cmdb_model` |
| `weight` | integer |  | `cmdb_model` |
| `weight_decimal` | decimal |  | `cmdb_model` |
| `weight_unit` | string |  | `cmdb_model` |
| `width` | decimal |  | `cmdb_model` |
| `classification_code` | reference | `sn_ent_model_classification` | `cmdb_model` |
| `max_weight_capacity` | decimal |  | `cmdb_model` |
| `max_weight_capacity_unit` | string |  | `cmdb_model` |
| `company` | reference | `core_company` | `cmdb_model` |
| `customer_visible` | boolean |  | `cmdb_model` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `cmdb_hardware_product_model` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `manufacturer` | `core_company` | `manufacturer.name` |
| `cmdb_model_category` | `cmdb_model_category` | comma-separated sys_ids; split then join |
| `owner` | `sys_user` | `owner.name` |
| `asset_tracking_unit` | `cmdb_model_unit` | `asset_tracking_unit.?` |
| `depreciation` | `cmdb_depreciation` | `depreciation.?` |
| `life_cycle_stage` | `life_cycle_stage` | `life_cycle_stage.?` |
| `life_cycle_stage_status` | `life_cycle_stage_status` | `life_cycle_stage_status.?` |
| `main_component` | `cmdb_m2m_model_component` | `main_component.?` |
| `product_catalog_item` | `sc_cat_item` | `product_catalog_item.name` |
| `classification_code` | `sn_ent_model_classification` | `classification_code.?` |
| `company` | `core_company` | `company.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_hardware_product_model` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `model` | `cmdb_model` |
| `asset_task` | `model` | `cmdb_model` |
| `ast_contract` | `contract_model` | `cmdb_model` |
| `cmdb_ci` | `model_id` | `cmdb_model` |
| `dmn_demand` | `model_id` | `cmdb_model` |
| `planned_task` | `model_id` | `cmdb_model` |
| `proc_po_item` | `model` | `cmdb_model` |
| `sc_cat_item` | `model` | `cmdb_model` |
| `sm_order` | `template` | `cmdb_model` |
| `sm_task` | `template` | `cmdb_model` |
| `sn_apm_tpm_discovered_technology` | `hardware_model` | `cmdb_model` |
| `sn_apm_tpm_technology_lifecycle` | `hardware_model` | `cmdb_model` |
| `sn_customerservice_case` | `product` | `cmdb_model` |
| `sn_vul_app_vulnerable_item` | `product_model` | `cmdb_model` |

## Related tables and join paths

- `cmdb_ci` — via cmdb_ci.model_id -> cmdb_hardware_product_model. CIs of the model (the column is typed as cmdb_model)
- `alm_asset` — via alm_asset.model -> cmdb_hardware_product_model. Assets of the model (the column is typed as cmdb_model)
- `sn_apm_tpm_technology_lifecycle` — via sn_apm_tpm_technology_lifecycle.hardware_model -> cmdb_model. Vendor lifecycle dates

## Notes for models

- Extends cmdb_model: name, manufacturer, model number, cost and status are stored there.
- Replacement date: the purchase date of the asset plus useful_life in months. If useful_life is empty, choose your own default.
- For vendor end of life use sn_apm_tpm_technology_lifecycle, not useful_life.
- The checked instance has 80 rows.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/product-catalog/r_ModelFormFields.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/foundation-domain.html
