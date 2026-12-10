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
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_location`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | crosscheck | Location name. |
| `full_name` | Full name | string |  | crosscheck | Hierarchical path name. |
| `parent` | Parent | reference | `cmn_location` | crosscheck | Parent location. |
| `company` | Company | reference | `core_company` | crosscheck | Company at the location. |
| `street` | Street | string |  | crosscheck | Street address. |
| `city` | City | string |  | crosscheck | City. |
| `state` | State / Province | string |  | crosscheck | State or province. |
| `zip` | Zip / Postal code | string |  | crosscheck | Postal code. |
| `country` | Country | string |  | crosscheck | Country. |
| `latitude` | Latitude | float |  | crosscheck | Latitude coordinate. |
| `longitude` | Longitude | float |  | crosscheck | Longitude coordinate. |
| `lat_long_error` | Lat Long error | string |  | crosscheck | Last geocoding error text. |
| `phone` | Phone | phone_number_e164 |  | crosscheck | Phone number. |
| `fax_phone` | Fax phone | phone_number_e164 |  | crosscheck | Fax number. |
| `phone_territory` | Phone territory | string |  | crosscheck | Phone territory. |
| `contact` | Contact | reference | `sys_user` | crosscheck | Contact person. |
| `stock_room` | Stock room | boolean |  | crosscheck | Whether the location is a stockroom. |
| `time_zone` | Time zone | string |  | crosscheck | Time zone of the location. |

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

## Outgoing references from `cmn_location` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `parent` | `cmn_location` | `parent.name` |
| `company` | `core_company` | `company.name` |
| `contact` | `sys_user` | `contact.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_location` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `location` | `cmn_location` |
| `cmdb_ci` | `location` | `cmn_location` |
| `cmn_cost_center` | `location` | `cmn_location` |
| `cmn_location` | `parent` | `cmn_location` |
| `sc_cat_item` | `location` | `cmn_location` |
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

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/asset-record-fields.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/asset-fields-eam.html
