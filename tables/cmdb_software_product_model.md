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
| `allow_content_updates` | Allow automated content update | boolean |  | instance, plugin: Software Asset Management Professional Core |  |
| `apply_to_subscriptions` | Apply to subscriptions | boolean |  | instance, plugin: Software Asset Management Professional Core |  |
| `auto_generate_client_access_for_allocations` | Auto-generate client access for allocations | boolean |  | instance, plugin: Software Asset Management Professional Core |  |
| `blacklisted` | Restricted software | boolean |  | instance, plugin: Software Asset Management Professional Core |  |
| `condition_name` | Condition name | string |  | instance, plugin: Software Asset Management Foundation |  |
| `consumption_summary` | Consumption summary | reference | `sam_saas_consumption_summary` | instance, plugin: Software Asset Management Professional Core |  |
| `created_source` | Created source | string (choice) |  | instance, plugin: Software Asset Management Professional Core |  |
| `database_option` | Database option | reference | `samp_oracle_option_set` | instance, plugin: Software Asset Management Foundation |  |
| `database_option_condition` | Database option condition | conditions |  | instance, plugin: Software Asset Management Foundation |  |
| `discovery_map` | Discovery map | reference | `samp_sw_entitlement_definition` | instance, plugin: Software Asset Management Professional Core |  |
| `downgrade_rank` | Downgrade rank | integer |  | instance, plugin: Software Asset Management Foundation |  |
| `edition_operator` | Edition condition | string (choice) |  | instance, plugin: Software Asset Management Foundation |  |
| `inference_number` | Inference number | integer |  | instance, plugin: Software Asset Management Foundation |  |
| `inference_option` | Inference option | string (choice) |  | instance, plugin: Software Asset Management Foundation |  |
| `install_condition` | Software install condition | conditions |  | instance, plugin: Software Asset Management Foundation |  |
| `install_count` | Install count | integer |  | instance, plugin: Software Asset Management Professional Core |  |
| `language` | Language | reference (choice) | `samp_language` | instance, plugin: Software Asset Management Foundation |  |
| `language_operator` | Language condition | string (choice) |  | instance, plugin: Software Asset Management Foundation |  |
| `license_all_installs_accessed_by_clients` | License all installs | boolean |  | instance, plugin: Software Asset Management Professional Core |  |
| `license_under_management` | License under management | boolean |  | instance, plugin: Software Asset Management Professional Core |  |
| `lifecycles_generated` | Lifecycles generated | boolean |  | instance, plugin: Software Asset Management Professional Core |  |
| `missing_downgrade_rights` | Missing downgrade rights | boolean |  | instance, plugin: Software Asset Management Foundation |  |
| `missing_entitlements` | Missing entitlements | boolean |  | instance, plugin: Software Asset Management Foundation |  |
| `named_user_type` | Named user type | reference | `samp_named_user_type` | instance, plugin: Software Asset Management Foundation |  |
| `platform` | Platform | string (choice) |  | instance, plugin: Software Asset Management Foundation |  |
| `platform_operator` | Platform condition | string (choice) |  | instance, plugin: Software Asset Management Foundation |  |
| `product` | Product | reference | `samp_sw_product` | instance, plugin: Software Asset Management Foundation |  |
| `rank` | Rank | integer |  | instance, plugin: Software Asset Management Foundation |  |
| `subscription_condition` | Subscription condition | conditions |  | instance, plugin: Software Asset Management Foundation |  |
| `sw_product_type` | Product type | string (choice) |  | instance, plugin: Software Asset Management Foundation |  |
| `unit_of_consumption` | Unit of consumption | string |  | instance, plugin: Software Asset Management Foundation |  |
| `usage_summary` | Usage summary | reference | `samp_subscription_usage_summary` | instance, plugin: Software Asset Management Professional Core |  |
| `version_operator` | Version condition | string (choice) |  | instance, plugin: Software Asset Management Foundation |  |
| `work_notes` | Work notes | journal_input |  | instance, plugin: Software Asset Management Foundation |  |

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

### Choice values for `cmdb_software_product_model.created_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `system_property` | System property |
| `guided_setup` | Guided setup |
| `entitlement_import` | Entitlement Import |
| `software_model_suites` | Software Model Suites |
| `downgrade_rights` | Downgrade Rights |

### Choice values for `cmdb_software_product_model.edition_operator`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `starts_with` | starts with |
| `is` | is |
| `is_anything` | is anything |
| `is_empty` | is empty |

### Choice values for `cmdb_software_product_model.inference_option`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `number` | Number |
| `percent` | Percent |

### Choice values for `cmdb_software_product_model.language_operator`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `is` | is |
| `is_anything` | is anything |

### Choice values for `cmdb_software_product_model.platform`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `anything` | -- Anything -- |
| `windows` | Windows |
| `mac` | Mac |
| `unix` | Unix |

### Choice values for `cmdb_software_product_model.platform_operator`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `is` | is |
| `is_anything` | is anything |

### Choice values for `cmdb_software_product_model.sw_product_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `child` | Child |
| `driver` | Driver |
| `licensable` | Licensable |
| `not licensable` | Not Licensable |
| `patch` | Patch |
| `unknown` | Unknown |

### Choice values for `cmdb_software_product_model.version_operator`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `starts_with` | starts with |
| `is` | is |
| `is_anything` | is anything |
| `is_empty` | is empty |

## Outgoing references from `cmdb_software_product_model` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `application_model` | `cmdb_application_product_model` | `application_model.display_name` |
| `license_type` | `cmdb_sw_license_calculation` | `license_type.?` |
| `next_version` | `cmdb_software_product_model` | `next_version.display_name` |
| `consumption_summary` | `sam_saas_consumption_summary` | `consumption_summary.?` |
| `database_option` | `samp_oracle_option_set` | `database_option.?` |
| `discovery_map` | `samp_sw_entitlement_definition` | `discovery_map.?` |
| `language` | `samp_language` | `language.?` |
| `named_user_type` | `samp_named_user_type` | `named_user_type.?` |
| `product` | `samp_sw_product` | `product.?` |
| `usage_summary` | `samp_subscription_usage_summary` | `usage_summary.?` |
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
| `alm_license` | `software_model` | `cmdb_software_product_model` |
| `cmdb_ci_business_app` | `cmdb_software_product_model` | `cmdb_software_product_model` |
| `cmdb_software_product_model` | `next_version` | `cmdb_software_product_model` |
| `alm_asset` | `model` | `cmdb_model` |
| `cmdb_ci` | `model_id` | `cmdb_model` |
| `sc_cat_item` | `model` | `cmdb_model` |

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

