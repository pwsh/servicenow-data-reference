---
table: cmdb_model_category
label: "Model Category"
extends: sys_metadata
ancestors: [sys_metadata]
group: asset
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/model-hierarchy.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/enterprise-model-categories.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/enterprise-model-asset-classes.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/cmdb-asset-CI-IBI-sync-options.html
---

# Model Category [`cmdb_model_category`]

**TL;DR:** Maps a model grouping to the CI class, asset class and model class its records use; also links Asset, CI and Install Base Item for sync.

- Table name: `cmdb_model_category`  |  Label: Model Category  |  Release: Brazil
- Class chain: `cmdb_model_category` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_model_category`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | translated_text |  | instance | Category name. |
| `cmdb_ci_class` | CI class | table_name (choice) |  | instance | CI class for this category (optional). |
| `asset_class` | Asset class | table_name (choice) |  | instance | Table storing assets of this category. |
| `model_class` | Model class | table_name |  | documented, NOT on base instance (name inferred) | Table storing models of this category. |
| `parent` | Parent | reference | `cmdb_model_category` | documented, NOT on base instance (name inferred) | Parent model category. |
| `allow_as_master` | Allow as main | boolean |  | instance |  |
| `allow_in_bundle` | Allow in bundle | boolean |  | instance |  |
| `allow_pre_allocation` | Allow pre-allocation | boolean |  | instance |  |
| `bundle` | Bundle | boolean |  | instance |  |
| `code` | UNSPSC code | string |  | instance |  |
| `enforce_verification` | Enforce CI verification | boolean |  | instance |  |
| `is_product_instance` | Is product instance | boolean |  | instance |  |
| `ootb_category` | Out of the box category | string (choice) |  | instance |  |
| `parent_cateogry` | Parent category | reference | `cmdb_model_category` | instance |  |
| `picture` | Picture or icon | user_image |  | instance |  |
| `product_model_class` | Product model class | table_name (choice) |  | instance |  |
| `description` | Description | string |  | instance, plugin: [Expanded Model and Asset Classes](../plugins/discovery.md) | Free-text description of the model category. |

## Inherited columns available on `cmdb_model_category`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_model_category`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_name` | string |  | `sys_metadata` |
| `sys_package` | reference | `sys_package` | `sys_metadata` |
| `sys_policy` | string |  | `sys_metadata` |
| `sys_scope` | reference | `sys_scope` | `sys_metadata` |
| `sys_update_name` | string |  | `sys_metadata` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `cmdb_model_category.ootb_category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `n` | No |
| `y` | Yes |

## Outgoing references from `cmdb_model_category` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `parent` | `cmdb_model_category` | `parent.name` |
| `parent_cateogry` | `cmdb_model_category` | `parent_cateogry.name` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_model_category` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `model_category` | `cmdb_model_category` |
| `cmdb_model` | `cmdb_model_category` | `cmdb_model_category` |
| `cmdb_model_category` | `parent` | `cmdb_model_category` |
| `cmdb_model_category` | `parent_cateogry` | `cmdb_model_category` |

## Related tables and join paths

- `alm_asset` — via alm_asset.model_category -> this. Assets
- `cmdb_model` — via cmdb_model.cmdb_model_category -> this. Models

## Notes for models

- Two tiers: nine seeded top-level parents and child categories carrying class mappings. Add only custom children; new top-level parents are unsupported.
- Several categories may share a model/asset class; a CI class can belong to only one category (optional).
- Docs examples (category -> CI class / asset class / model class): Vehicle -> cmdb_ci_vehicle / sn_ent_transportation_asset / sn_ent_transportation_model; HVAC -> cmdb_ci_hvac / sn_ent_facility_asset / sn_ent_facility_model.
- Column names are not in the docs; names derive from labels (inferred). Table name cmdb_model_category comes from the brief.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/model-hierarchy.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/enterprise-model-categories.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/enterprise-model-asset-classes.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/cmdb-asset-CI-IBI-sync-options.html
