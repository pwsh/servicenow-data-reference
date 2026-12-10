---
table: sc_cat_item
label: "Catalog Item"
extends: null
ancestors: []
group: catalog
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/service-catalog/catalog-item-form.html
  - https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
  - https://www.servicenow.com/docs/r/servicenow-platform/service-catalog/r_UpgradToMultpleServiceCats.html
  - https://cdn.cdata.com/help/BNN/cis/pg_table-sccatitem.htm
---

# Catalog Item [`sc_cat_item`]

**TL;DR:** Definition of something orderable in the Service Catalog. Ordering one creates a requested item (sc_req_item) under a request.

- Table name: `sc_cat_item`  |  Label: Catalog Item  |  Release: Brazil
- Class chain: `sc_cat_item`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sc_cat_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | crosscheck | Name shown in the catalog. |
| `short_description` | Short description | string |  | crosscheck | Short text on the catalog home, search results and order form title. |
| `description` | Description | html |  | crosscheck | Full description shown when the item is opened. |
| `category` | Category | reference | `sc_category` | crosscheck | Main category of the item; categories require catalogs to be set first. CData lists it as plain text; reference target is inferred. |
| `sc_catalogs` | Catalogs | glide_list | `sc_catalog` | crosscheck | Catalogs the item appears in (one item can be in many; see also sc_cat_item_catalog). |
| `active` | Active | boolean |  | crosscheck | Whether the item can be ordered. |
| `model` | Model | reference | `cmdb_model` | crosscheck | Product model the item is linked to; mainly set for items created by publishing models. |
| `workflow` | Workflow | reference | `wf_workflow` | crosscheck | Classic workflow that fulfils the item. Only one of flow, workflow, execution plan should be set. |
| `delivery_plan` | Execution plan | reference | `sc_cat_item_delivery_plan` | crosscheck | Execution plan (formerly delivery plan) that fulfils the item. (target table: general platform knowledge — verify on instance) |
| `price` | Price | price |  | crosscheck | One-time price of the item. |
| `recurring_price` | Recurring price | price |  | crosscheck | Recurring price, with recurring_frequency. |
| `recurring_frequency` | Recurring frequency | string |  | crosscheck | How often the recurring price is charged. |
| `list_price` | List price | price |  | crosscheck | Reference list price. |
| `cost` | Cost | price |  | crosscheck | Internal cost of the item. |
| `billable` | Billable | boolean |  | crosscheck | Whether the item is billable. |
| `meta` | Meta | string |  | crosscheck | Comma-separated search keywords. |
| `roles` | Roles | string |  | crosscheck | Roles allowed to see the item (legacy; user criteria is preferred). |
| `group` | Group | reference | `sys_user_group` | crosscheck | Fulfillment group associated with the item. |
| `vendor` | Vendor | reference | `core_company` | crosscheck | Vendor of the item. |
| `location` | Location | reference | `cmn_location` | crosscheck | Location associated with the item. |
| `template` | Template | reference | `sys_template` | crosscheck | Template the item was created from. (target table: general platform knowledge — verify on instance) |
| `availability` | Availability | string |  | crosscheck | Devices the item is shown on (desktop / mobile). |
| `delivery_time` | Delivery time | glide_duration |  | crosscheck | Typical delivery time. |
| `visible_standalone` | Visible standalone | boolean |  | crosscheck | Item can be ordered on its own. |
| `visible_guide` | Visible on guide | boolean |  | crosscheck | Item appears inside order guides. |
| `visible_bundle` | Visible bundle | boolean |  | crosscheck | Item appears inside bundles. |
| `no_cart` | No cart | boolean |  | crosscheck | Hides add-to-cart; order directly. |
| `no_quantity` | No quantity | boolean |  | crosscheck | Hides the quantity selector. |
| `owner` | Owner | reference | `sys_user` | documented (name inferred) | Owner of the item with edit access (shown on the form; name inferred, not in CData). |

## Inherited columns available on `sc_cat_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sc_cat_item`.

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

## Outgoing references from `sc_cat_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `category` | `sc_category` | `category.?` |
| `sc_catalogs` | `sc_catalog` | comma-separated sys_ids; split then join |
| `model` | `cmdb_model` | `model.display_name` |
| `workflow` | `wf_workflow` | `workflow.?` |
| `delivery_plan` | `sc_cat_item_delivery_plan` | `delivery_plan.?` |
| `group` | `sys_user_group` | `group.name` |
| `vendor` | `core_company` | `vendor.name` |
| `location` | `cmn_location` | `location.name` |
| `template` | `sys_template` | `template.?` |
| `owner` | `sys_user` | `owner.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sc_cat_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sc_req_item` | `cat_item` | `sc_cat_item` |

## Related tables and join paths

- `sc_req_item` — via sc_req_item.cat_item -> sc_cat_item. Orders of this item
- `sc_cat_item_category` — via sc_cat_item_category.sc_cat_item -> sc_cat_item (inferred). Categories the item is in
- `sc_cat_item_catalog` — via sc_cat_item_catalog.sc_cat_item -> sc_cat_item (inferred). Catalogs the item is in

## Notes for models

- Many catalog item types extend this table (for example record producers, order guides, hardware/software items); sys_class_name tells which.
- Category and catalogs are many-to-many through sc_cat_item_category and sc_cat_item_catalog (documented tables), in addition to the category / sc_catalogs columns.
- The fulfillment engine is flow, workflow or execution plan; only one should be set. The flow column name is not confirmed, so it is not listed.
- Item variables are separate records (item_option_new, inferred) attached to the item; user answers end up in sc_item_option, not here.
- Access is governed by user criteria, replacing the old per-user/group/department sc_cat_item_*_mtom tables (documented as unsupported legacy).
- CData reports all columns as strings; types here are platform-knowledge assumptions.
- sc_category and sc_catalog are referenced but not curated here (no Brazil docs page for their columns).

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/service-catalog/catalog-item-form.html
- https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
- https://www.servicenow.com/docs/r/servicenow-platform/service-catalog/r_UpgradToMultpleServiceCats.html
- https://cdn.cdata.com/help/BNN/cis/pg_table-sccatitem.htm
