---
table: cmdb_software_product_model
label: "Software Model"
extends: cmdb_model
ancestors: [cmdb_model]
group: asset
display_field: display_name
release: brazil
kind: table
sources:
---

# Software Model [`cmdb_software_product_model`]

**TL;DR:** Subclass found on the instance export (no docs page curated). Columns in this reference point at it; it inherits every column of its parent classes.

- Table name: `cmdb_software_product_model`  |  Label: Software Model  |  Release: Brazil
- Class chain: `cmdb_software_product_model` → `cmdb_model`
- Display field: `display_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_software_product_model`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `activation_status` | Activation status | string (choice) |  | instance |  |
| `application_model` | Application model | reference | `cmdb_application_product_model` | instance |  |
| `build_version` | Build | string |  | instance |  |
| `edition` | Edition | string |  | instance |  |
| `end_of_life_date` | End of life date | glide_date |  | instance |  |
| `ga_release_date` | GA release date | glide_date |  | instance |  |
| `id` | ISO id | string |  | instance |  |
| `inference` | Inference percent | integer |  | instance |  |
| `is_option` | Is an option | boolean |  | instance |  |
| `license_type` | License type | reference | `cmdb_sw_license_calculation` | instance |  |
| `major_version` | Major | string |  | instance |  |
| `max_sockets` | Maximum socket count | string |  | instance |  |
| `max_users` | Maximum users | string |  | instance |  |
| `min_users` | Minimum users | string |  | instance |  |
| `minor_version` | Minor | string |  | instance |  |
| `next_version` | Next version | reference | `cmdb_software_product_model` | instance |  |
| `review_version` | Review | string |  | instance |  |
| `rights` | Rights | integer |  | instance |  |
| `serial_number` | ISO serial number | string |  | instance |  |
| `single` | Single or multi license | string (choice) |  | instance |  |
| `software_category` | Software category | string |  | instance |  |
| `title` | Title | string |  | instance |  |
| `track` | Track | boolean |  | instance |  |
| `version` | Version | string |  | instance |  |

## Inherited columns available on `cmdb_software_product_model`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_software_product_model`.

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
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `cmdb_software_product_model.activation_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `activated` | Activated |

### Choice values for `cmdb_software_product_model.single`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Multiple` | Multiple |
| `single` | Single |

## Outgoing references from `cmdb_software_product_model` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `application_model` | `cmdb_application_product_model` | `application_model.display_name` |
| `license_type` | `cmdb_sw_license_calculation` | `license_type.?` |
| `next_version` | `cmdb_software_product_model` | `next_version.display_name` |
| `manufacturer` | `core_company` | `manufacturer.name` |
| `cmdb_model_category` | `cmdb_model_category` | comma-separated sys_ids; split then join |
| `owner` | `sys_user` | `owner.name` |
| `asset_tracking_unit` | `cmdb_model_unit` | `asset_tracking_unit.?` |
| `depreciation` | `cmdb_depreciation` | `depreciation.?` |
| `life_cycle_stage` | `life_cycle_stage` | `life_cycle_stage.?` |
| `life_cycle_stage_status` | `life_cycle_stage_status` | `life_cycle_stage_status.?` |
| `main_component` | `cmdb_m2m_model_component` | `main_component.?` |
| `product_catalog_item` | `sc_cat_item` | `product_catalog_item.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_software_product_model` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_business_app` | `cmdb_software_product_model` | `cmdb_software_product_model` |
| `cmdb_software_product_model` | `next_version` | `cmdb_software_product_model` |
| `alm_asset` | `model` | `cmdb_model` |
| `cmdb_ci` | `model_id` | `cmdb_model` |
| `sc_cat_item` | `model` | `cmdb_model` |

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

