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
- Display field: `display_name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_model`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | documented (name inferred) | Model name. |
| `display_name` | Display name | string |  | documented (name inferred) | Generated from manufacturer and name. |
| `manufacturer` | Manufacturer | reference | `core_company` | documented (name inferred) | Company that makes the model. |
| `model_number` | Model number | string |  | documented (name inferred) | Manufacturer or internal model number. |
| `short_description` | Short description | string |  | documented (name inferred) | Short description. |
| `cmdb_model_category` | Model categories | glide_list | `cmdb_model_category` | documented (name inferred) | Categories the model can belong to; drive CI/asset creation. |
| `status` | Status | string (choice) |  | documented (name inferred) | Model status; EAM options Build, In Production, Retired, Sold. |
| `owner` | Owner | reference | `sys_user` | documented (name inferred) | Person responsible. |
| `cost` | Cost | currency |  | documented (name inferred) | Cost of one unit. |
| `asset_tracking_strategy` | Asset tracking strategy | string (choice) |  | documented (name inferred) | Whether and how assets are created for the model. |
| `acquisition_method` | Acquisition method | string (choice) |  | documented (name inferred) | Buy, lease or both (EAM). |
| `barcode` | Barcode | string |  | documented (name inferred) | Manufacturer barcode. |
| `certified` | Certified | boolean |  | documented (name inferred) | Whether the model is approved for use. |
| `expenditure_type` | Expenditure type | string (choice) |  | documented (name inferred) | Capex or Opex. |
| `comments` | Comments | string |  | documented (name inferred) | Comments. |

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

## Outgoing references from `cmdb_model` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `manufacturer` | `core_company` | `manufacturer.name` |
| `cmdb_model_category` | `cmdb_model_category` | comma-separated sys_ids; split then join |
| `owner` | `sys_user` | `owner.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_model` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `model` | `cmdb_model` |
| `cmdb_ci` | `model_id` | `cmdb_model` |
| `sc_cat_item` | `model` | `cmdb_model` |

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

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/hardware-model-fields.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/eam-model-fields.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/model-hierarchy.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/enterprise-model-asset-classes.html
