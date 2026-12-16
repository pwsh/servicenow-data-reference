---
table: sc_cat_item
label: "Catalog Item"
extends: sys_metadata
ancestors: [sys_metadata]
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
- Class chain: `sc_cat_item` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sc_cat_item_guide`, `sc_cat_item_producer`, `std_change_record_producer`

## Columns defined on `sc_cat_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | translated_text |  | instance | Name shown in the catalog. |
| `short_description` | Short description | translated_text |  | instance | Short text on the catalog home, search results and order form title. |
| `description` | Description | translated_html |  | instance | Full description shown when the item is opened. |
| `category` | Category | reference | `sc_category` | instance | Main category of the item; categories require catalogs to be set first. CData lists it as plain text; reference target is inferred. |
| `sc_catalogs` | Catalogs | glide_list | `sc_catalog` | instance | Catalogs the item appears in (one item can be in many; see also sc_cat_item_catalog). |
| `active` | Active | boolean |  | instance | Whether the item can be ordered. |
| `model` | Model | reference | `cmdb_model` | instance | Product model the item is linked to; mainly set for items created by publishing models. |
| `workflow` | Workflow | reference | `wf_workflow` | instance | Classic workflow that fulfils the item. Only one of flow, workflow, execution plan should be set. |
| `delivery_plan` | Execution Plan | reference | `sc_cat_item_delivery_plan` | instance | Execution plan (formerly delivery plan) that fulfils the item. (target table: general platform knowledge — verify on instance) |
| `price` | Price | price |  | instance | One-time price of the item. |
| `recurring_price` | Recurring price | price |  | instance | Recurring price, with recurring_frequency. |
| `recurring_frequency` | Recurring price frequency | string (choice) |  | instance | How often the recurring price is charged. |
| `list_price` | List Price | currency |  | instance | Reference list price. |
| `cost` | Cost | decimal |  | instance | Internal cost of the item. |
| `billable` | Billable | boolean |  | instance | Whether the item is billable. |
| `meta` | Meta | string |  | instance | Comma-separated search keywords. |
| `roles` | Roles | user_roles |  | instance | Roles allowed to see the item (legacy; user criteria is preferred). |
| `group` | Fulfillment group | reference | `sys_user_group` | instance | Fulfillment group associated with the item. |
| `vendor` | Vendor | reference | `core_company` | instance | Vendor of the item. |
| `location` | Location | reference | `cmn_location` | instance | Location associated with the item. |
| `template` | Template | reference | `sys_template` | instance | Template the item was created from. (target table: general platform knowledge — verify on instance) |
| `availability` | Availability | string (choice) |  | instance | Devices the item is shown on (desktop / mobile). |
| `delivery_time` | Delivery time | glide_duration |  | instance | Typical delivery time. |
| `visible_standalone` | Visible elsewhere | boolean |  | instance | Item can be ordered on its own. |
| `visible_guide` | Visible on Guides | boolean |  | instance | Item appears inside order guides. |
| `visible_bundle` | Visible on Bundles | boolean |  | instance | Item appears inside bundles. |
| `no_cart` | No cart | boolean |  | instance | Hides add-to-cart; order directly. |
| `no_quantity` | No quantity | boolean |  | instance | Hides the quantity selector. |
| `owner` | Owner | reference | `sys_user` | instance | Owner of the item with edit access (shown on the form; name inferred, not in CData). |
| `access_type` | Access Type | string (choice) |  | instance |  |
| `cc_render_type` | Render Type | glide_list (choice) |  | instance |  |
| `checked_out` | Checked out | string (choice) |  | instance |  |
| `custom_cart` | Cart | reference | `sys_ui_macro` | instance |  |
| `delivery_plan_script` | Delivery plan script | script_plain |  | instance |  |
| `display_price_property` | Display price property | string |  | instance |  |
| `entitlement_script` | Entitlement script | script_plain |  | instance |  |
| `flow_designer_flow` | Flow | reference | `sys_hub_flow` | instance |  |
| `fulfillment_automation_level` | Fulfillment automation level | string (choice) |  | instance |  |
| `hide_sp` | Hide on Service Portal | boolean |  | instance |  |
| `icon` | Icon | user_image |  | instance |  |
| `ignore_price` | Ignore price | boolean |  | instance |  |
| `image` | Image | image |  | instance |  |
| `legacy` | Legacy | boolean |  | instance |  |
| `make_item_non_conversational` | Make the item non-conversational in VA | boolean |  | instance |  |
| `mandatory_attachment` | Mandatory Attachment | boolean |  | instance |  |
| `mobile_hide_price` | Hide price (classic mobile listings) | boolean |  | instance |  |
| `mobile_picture` | Classic Mobile Picture | user_image |  | instance |  |
| `mobile_picture_type` | Classic Mobile Picture Type | string (choice) |  | instance |  |
| `no_attachment_v2` | Hide Attachment | boolean |  | instance |  |
| `no_cart_v2` | Hide 'Add to Cart' | boolean |  | instance |  |
| `no_delivery_time_v2` | Hide Delivery time | boolean |  | instance |  |
| `no_order` | No order | boolean |  | instance |  |
| `no_order_now` | No order now | boolean |  | instance |  |
| `no_proceed_checkout` | No proceed checkout | boolean |  | instance |  |
| `no_quantity_v2` | Hide Quantity | boolean |  | instance |  |
| `no_save_as_draft` | Hide 'Save as Draft' | boolean |  | instance |  |
| `no_search` | No search | boolean |  | instance |  |
| `no_wishlist_v2` | Hide 'Add to Wish List' | boolean |  | instance |  |
| `omit_price` | Omit price in cart | boolean |  | instance |  |
| `order` | Order | integer |  | instance |  |
| `ordered_item_link` | Ordered item link | reference | `sc_ordered_item_link` | instance |  |
| `picture` | Picture | user_image |  | instance |  |
| `preview` | Preview link | catalog_preview |  | instance |  |
| `published_ref` | Published item | reference | `sc_cat_item` | instance |  |
| `request_method` | Request method | string (choice) |  | instance |  |
| `sc_ic_item_staging` | Created from item design | reference | `sc_ic_item_staging` | instance |  |
| `sc_ic_version` | Published version | integer |  | instance |  |
| `sc_template` | Associated template | reference | `sc_template` | instance |  |
| `secondary_owners` | Secondary owners | glide_list | `user_criteria` | instance |  |
| `show_variable_help_on_load` | Expand help for all questions | boolean |  | instance |  |
| `start_closed` | Start closed | boolean |  | instance |  |
| `state` | State | string (choice) |  | instance |  |
| `taxonomy_topic` | Taxonomy topic | reference | `topic` | instance |  |
| `template_manager_roles` | Template Manager roles | user_roles |  | instance |  |
| `type` | Type | string (choice) |  | instance |  |
| `use_sc_layout` | Use cart layout | boolean |  | instance |  |
| `version` | Version | integer |  | instance |  |

## Inherited columns available on `sc_cat_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sc_cat_item`.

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

### Choice values for `sc_cat_item.availability`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `on_both` | Desktop and Classic Mobile |
| `on_desktop` | Desktop Only |
| `on_mobile` | Classic Mobile Only |

### Choice values for `sc_cat_item.access_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `delegated` | Delegated |
| `restricted` | Restricted |

### Choice values for `sc_cat_item.cc_render_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `system` | System |
| `web` | Web |
| `conversational_agentic` | Conversational-agentic |
| `conversational_topic` | Conversational-topic |

### Choice values for `sc_cat_item.checked_out`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `true` | true |
| `false` | false |

### Choice values for `sc_cat_item.fulfillment_automation_level`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `unspecified` | Unspecified |
| `manual` | Manual |
| `semi_automated` | Semi-automated |
| `fully_automated` | Fully automated |

### Choice values for `sc_cat_item.mobile_picture_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `use_desktop_picture` | Desktop |
| `use_mobile_picture` | Classic Mobile |
| `use_no_picture` | None |

### Choice values for `sc_cat_item.request_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NULL_OVERRIDE` | Order |
| `request` | Request |
| `submit` | Submit |

### Choice values for `sc_cat_item.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `published` | Published |
| `draft` | Draft |
| `publishing` | Publishing |
| `in_review` | In review |
| `reviewed` | Reviewed |

### Choice values for `sc_cat_item.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `item` | Item |
| `task` | Task |
| `bundle` | Bundle |
| `template` | Template |
| `package` | Package |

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
| `custom_cart` | `sys_ui_macro` | `custom_cart.?` |
| `flow_designer_flow` | `sys_hub_flow` | `flow_designer_flow.?` |
| `ordered_item_link` | `sc_ordered_item_link` | `ordered_item_link.?` |
| `published_ref` | `sc_cat_item` | `published_ref.name` |
| `sc_ic_item_staging` | `sc_ic_item_staging` | `sc_ic_item_staging.?` |
| `sc_template` | `sc_template` | `sc_template.?` |
| `secondary_owners` | `user_criteria` | comma-separated sys_ids; split then join |
| `taxonomy_topic` | `topic` | `taxonomy_topic.?` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sc_cat_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_model` | `product_catalog_item` | `sc_cat_item` |
| `proc_po_item` | `product_catalog` | `sc_cat_item` |
| `sc_cat_item` | `published_ref` | `sc_cat_item` |
| `sc_req_item` | `cat_item` | `sc_cat_item` |
| `sc_task` | `cat_item` | `sc_cat_item` |
| `sn_hr_core_task` | `sc_cat_item` | `sc_cat_item` |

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

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/service-catalog/catalog-item-form.html
- https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
- https://www.servicenow.com/docs/r/servicenow-platform/service-catalog/r_UpgradToMultpleServiceCats.html
- https://cdn.cdata.com/help/BNN/cis/pg_table-sccatitem.htm
