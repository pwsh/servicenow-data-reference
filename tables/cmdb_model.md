---
table: cmdb_model
label: "Product Model"
extends: null
ancestors: []
group: asset
display_field: display_name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/hardware-model-fields.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/eam-model-fields.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/model-hierarchy.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/enterprise-model-asset-classes.html
---

# Product Model [`cmdb_model`]

**TL;DR:** Product model: catalogue definition (manufacturer plus model) from which assets and CIs are created. Hardware and enterprise models are subclasses.

- Table name: `cmdb_model`  |  Label: Product Model  |  Release: Brazil
- Class chain: `cmdb_model`
- Display field: `display_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `cmdb_application_product_model`, `cmdb_hardware_product_model`, `cmdb_software_product_model`

## Columns defined on `cmdb_model`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Model name. |
| `display_name` | Display name | string |  | instance | Generated from manufacturer and name. |
| `manufacturer` | Manufacturer | reference | `core_company` | instance | Company that makes the model. |
| `model_number` | Model number | string |  | instance | Manufacturer or internal model number. |
| `short_description` | Short description | string |  | instance | Short description. |
| `cmdb_model_category` | Model categories | glide_list | `cmdb_model_category` | instance | Categories the model can belong to; drive CI/asset creation. |
| `status` | Status | string (choice) |  | instance | Model status; EAM options Build, In Production, Retired, Sold. |
| `owner` | Owner | reference | `sys_user` | instance | Person responsible. |
| `cost` | Cost | price |  | instance | Cost of one unit. |
| `asset_tracking_strategy` | Asset tracking strategy | string (choice) |  | instance | Whether and how assets are created for the model. |
| `acquisition_method` | Acquisition method | string (choice) |  | instance | Buy, lease or both (EAM). |
| `barcode` | Barcode | string |  | instance | Manufacturer barcode. |
| `certified` | Certified | boolean |  | instance | Whether the model is approved for use. |
| `expenditure_type` | Expenditure type | string (choice) |  | instance | Capex or Opex. |
| `comments` | Comments | string |  | instance | Comments. |
| `asset_tracking_unit` | Asset tracking unit | reference | `cmdb_model_unit` | instance |  |
| `bundle` | Bundle | boolean |  | instance |  |
| `cmdb_ci_class` | CMDB CI class | string |  | instance |  |
| `current` | Current | decimal |  | instance |  |
| `current_unit` | Current Unit | string (choice) |  | instance |  |
| `depreciation` | Depreciation | reference | `cmdb_depreciation` | instance |  |
| `depth` | Depth | decimal |  | instance |  |
| `description` | Description | translated_html |  | instance |  |
| `dimensions_unit` | Dimensions Unit | string (choice) |  | instance |  |
| `energy_star` | Energy Star | boolean |  | instance |  |
| `energy_use` | Energy use | string |  | instance |  |
| `eol_emission` | End-of-life emission (kgCO2e) | decimal |  | instance |  |
| `expected_lifespan` | Expected lifespan | decimal |  | instance |  |
| `expected_lifetime_co2e` | Expected lifetime CO2e | string |  | instance |  |
| `flow_rate` | Flow Rate (cfm) | integer |  | instance |  |
| `full_name` | Full name | string |  | instance |  |
| `height` | Height | decimal |  | instance |  |
| `length` | Length | decimal |  | instance |  |
| `life_cycle_stage` | Life Cycle Stage | reference | `life_cycle_stage` | instance |  |
| `life_cycle_stage_status` | Life Cycle Stage Status | reference | `life_cycle_stage_status` | instance |  |
| `main_component` | Main component | reference | `cmdb_m2m_model_component` | instance |  |
| `manufacturing_emission` | Manufacturing emission (kgCO2e) | decimal |  | instance |  |
| `picture` | Picture | user_image |  | instance |  |
| `power_consumption` | Power (watts) | integer |  | instance |  |
| `power_unit` | Power unit | string (choice) |  | instance |  |
| `product_catalog_item` | Catalog Item | reference | `sc_cat_item` | instance |  |
| `rack_units` | Height (U) | integer |  | instance |  |
| `rated_power` | Rated Power | decimal |  | instance |  |
| `salvage_value` | Salvage value | currency |  | instance |  |
| `sla` | SLA | string |  | instance |  |
| `sound_power` | Sound Power (bels) | integer |  | instance |  |
| `transportation_emission` | Transportation emission (kgCO2e) | decimal |  | instance |  |
| `type` | Type | string (choice) |  | instance |  |
| `typical_energy_consumption` | Typical energy consumption (kWh) | decimal |  | instance |  |
| `unit_of_measure_system` | Unit of Measure System | string (choice) |  | instance |  |
| `usage_emission` | Usage emission (kgCO2e) | decimal |  | instance |  |
| `voltage` | Voltage | decimal |  | instance |  |
| `voltage_unit` | Voltage unit | string (choice) |  | instance |  |
| `volume` | Volume | decimal |  | instance |  |
| `volume_unit` | Volume unit | string (choice) |  | instance |  |
| `weight` | Weight (lbs) | integer |  | instance |  |
| `weight_decimal` | Weight | decimal |  | instance |  |
| `weight_unit` | Weight unit | string (choice) |  | instance |  |
| `width` | Width | decimal |  | instance |  |
| `classification_code` | Classification | reference | `sn_ent_model_classification` | instance, plugin: [Expanded Model and Asset Classes](../plugins/discovery.md) | Classification record assigned to the model. |
| `max_weight_capacity` | Max weight capacity | decimal |  | instance, plugin: [Expanded Model and Asset Classes](../plugins/discovery.md) | Maximum weight the model can carry. Read it with max_weight_capacity_unit. |
| `max_weight_capacity_unit` | Max weight capacity unit | string (choice) |  | instance, plugin: [Expanded Model and Asset Classes](../plugins/discovery.md) | Unit for max_weight_capacity. |
| `company` | Company | reference | `core_company` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Company the model record belongs to. |
| `customer_visible` | Customer Visible | boolean |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | If true, the model is visible to customers. |

## Inherited columns available on `cmdb_model`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_model`.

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

### Choice values for `cmdb_model.status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Build` | Build |
| `In Production` | In Production |
| `Retired` | Retired |
| `Sold` | Sold |

### Choice values for `cmdb_model.asset_tracking_strategy`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `leave_to_category` | Leave to category |
| `track_as_consumable` | Create consumable asset |
| `do_not_track` | Don't create assets |

### Choice values for `cmdb_model.acquisition_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Both` | Both |
| `Buy` | Buy |
| `Lease` | Lease |

### Choice values for `cmdb_model.expenditure_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `capex` | Capex |
| `opex` | Opex |

### Choice values for `cmdb_model.current_unit`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `mA` | Milliamperes (mA) |
| `A` | Amperes (A) |

### Choice values for `cmdb_model.power_unit`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `W` | Watts (W) |
| `kW` | Kilowatts (kW) |
| `mW` | Megawatts (mW) |
| `HP` | Horsepower (HP) |

### Choice values for `cmdb_model.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Generic` | Generic |
| `Product` | Product |

### Choice values for `cmdb_model.unit_of_measure_system`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `metric` | Metric |
| `us imperial` | US Imperial |

### Choice values for `cmdb_model.voltage_unit`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `V` | Volts (V) |
| `kV` | Kilovolts (kV) |
| `mV` | Megavolts (mV) |

## Outgoing references from `cmdb_model` (resolve these to display values)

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

## Incoming references (tables that point at `cmdb_model` or its parents)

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

- `core_company` — via this.manufacturer -> core_company. Manufacturer
- `cmdb_model_category` — via this.cmdb_model_category -> cmdb_model_category. Categories
- `alm_asset` — via alm_asset.model -> this. Assets of the model

## Notes for models

- Docs call it Product model [cmdb_model]; enterprise classes (sn_ent_model and others) extend it. Model categories decide which CI and asset class are created.
- Docs list form labels only, so column names here are derived from labels (name_basis inferred).
- display_name is generated from manufacturer and name.
- cmdb_hardware_product_model is not documented in the sources; no file written.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/hardware-model-fields.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/eam-model-fields.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/model-hierarchy.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/enterprise-model-asset-classes.html
