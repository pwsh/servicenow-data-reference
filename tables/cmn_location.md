---
table: cmn_location
label: "Location"
extends: null
ancestors: []
group: org
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/asset-record-fields.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/asset-fields-eam.html
---

# Location [`cmn_location`]

**TL;DR:** A physical place: campus, building, floor or room, hierarchical via parent. Used on users, assets, CIs and tasks.

- Table name: `cmn_location`  |  Label: Location  |  Release: Brazil
- Class chain: `cmn_location`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_location`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Location name. |
| `full_name` | Full name | string |  | instance | Hierarchical path name. |
| `parent` | Parent | reference | `cmn_location` | instance | Parent location. |
| `company` | Company | reference | `core_company` | instance | Company at the location. |
| `street` | Street | multi_two_lines |  | instance | Street address. |
| `city` | City | string |  | instance | City. |
| `state` | State / Province | string |  | instance | State or province. |
| `zip` | Zip / Postal Code | string |  | instance | Postal code. |
| `country` | Country | string (choice) |  | instance | Country. |
| `latitude` | Latitude | float |  | instance | Latitude coordinate. |
| `longitude` | Longitude | float |  | instance | Longitude coordinate. |
| `lat_long_error` | Lat long error | string |  | instance | Last geocoding error text. |
| `phone` | Phone | string |  | instance | Phone number. |
| `fax_phone` | Fax phone | string |  | instance | Fax number. |
| `phone_territory` | Phone territory | reference | `sys_phone_territory` | instance | Phone territory. |
| `contact` | Contact | reference | `sys_user` | instance | Contact person. |
| `stock_room` | Stock room | boolean |  | instance | Whether the location is a stockroom. |
| `time_zone` | Time zone | string (choice) |  | instance | Time zone of the location. |
| `cmn_location_source` | Location source | string (choice) |  | instance |  |
| `cmn_location_type` | Location type | string (choice) |  | instance |  |
| `coordinates_retrieved_on` | Coordinates retrieved on | glide_date_time |  | instance |  |
| `duplicate` | Duplicate | boolean |  | instance |  |
| `life_cycle_stage` | Life Cycle Stage | reference | `life_cycle_stage` | instance |  |
| `life_cycle_stage_status` | Life Cycle Stage Status | reference | `life_cycle_stage_status` | instance |  |
| `managed_by_group` | Managed by group | reference | `sys_user_group` | instance |  |
| `parent_hp1` | Parent HP1 | record_hierarchy_path |  | instance |  |
| `primary_location` | Primary location | reference | `cmn_location` | instance |  |
| `consumer` | Consumer | reference | `csm_consumer` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Private customer the location belongs to. |
| `primary` | Primary | boolean |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | True for a main location. |
| `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | instance, plugin: [Enterprise Service Management Integrations Framework](../plugins/hr-service-delivery.md) | Integration source of the record. |
| `type` | Type | glide_list | `cmn_location_type` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Types assigned to the location. |
| `correlation_id` | Correlation ID | string |  | instance, plugin: [Human Resources: Integrations](../plugins/hr-service-delivery.md) | Key of the location in the outside HR system it was imported from. |
| `source` | Source | reference | `sn_hr_integrations_source` | instance, plugin: [Human Resources: Integrations](../plugins/hr-service-delivery.md) | HR integration that supplied the location. |

## Inherited columns available on `cmn_location`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_location`.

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

### Choice values for `cmn_location.country`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Belgium` | Belgium |
| `Canada` | Canada |
| `France` | France |
| `Germany` | Germany |
| `Italy` | Italy |
| `Japan` | Japan |
| `Mexico` | Mexico |
| `USA` | USA |
| `United Kingdom` | United Kingdom |

### Choice values for `cmn_location.cmn_location_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `ldap` | LDAP |
| `workday` | Workday |
| `azure` | Azure |

### Choice values for `cmn_location.cmn_location_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `region` | Region |
| `country` | Country |
| `state/province` | State/Province |
| `city` | City |
| `site` | Site |
| `campus` | Campus |
| `building/structure` | Building/Structure |
| `floor` | Floor |
| `place` | Place |
| `room` | Room |
| `zone` | Zone |
| `geolocation` | Geolocation |

## Outgoing references from `cmn_location` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `parent` | `cmn_location` | `parent.name` |
| `company` | `core_company` | `company.name` |
| `phone_territory` | `sys_phone_territory` | `phone_territory.?` |
| `contact` | `sys_user` | `contact.name` |
| `life_cycle_stage` | `life_cycle_stage` | `life_cycle_stage.?` |
| `life_cycle_stage_status` | `life_cycle_stage_status` | `life_cycle_stage_status.?` |
| `managed_by_group` | `sys_user_group` | `managed_by_group.name` |
| `primary_location` | `cmn_location` | `primary_location.name` |
| `consumer` | `csm_consumer` | `consumer.?` |
| `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source.?` |
| `type` | `cmn_location_type` | comma-separated sys_ids; split then join |
| `source` | `sn_hr_integrations_source` | `source.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_location` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `location` | `cmn_location` |
| `ast_contract` | `location` | `cmn_location` |
| `cmdb_ci` | `location` | `cmn_location` |
| `cmn_cost_center` | `location` | `cmn_location` |
| `cmn_location` | `parent` | `cmn_location` |
| `cmn_location` | `primary_location` | `cmn_location` |
| `interaction` | `location` | `cmn_location` |
| `proc_po` | `bill_to` | `cmn_location` |
| `proc_po` | `location` | `cmn_location` |
| `sc_cat_item` | `location` | `cmn_location` |
| `sn_grc_profile` | `cmn_location` | `cmn_location` |
| `sn_hr_core_job` | `location` | `cmn_location` |
| `sn_hr_core_profile` | `location` | `cmn_location` |
| `sys_user` | `location` | `cmn_location` |
| `task` | `location` | `cmn_location` |

## Related tables and join paths

- `cmn_location` — via this.parent -> cmn_location. Hierarchy
- `alm_asset` — via alm_asset.location -> this. Assets
- `sys_user` — via sys_user.location -> this. People

## Notes for models

- name is short; full_name shows the hierarchy path. Walk parent for floor/building/campus (asset docs: a location can be a place, floor, building or campus).
- latitude/longitude may be filled by a geocoding rule; lat_long_error records failures.
- Location is among the fields synchronised both ways between asset and CI.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/asset-record-fields.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/asset-fields-eam.html
