---
table: sc_cat_item_producer
label: "Record Producer"
extends: sc_cat_item
ancestors: [sc_cat_item, sys_metadata]
group: catalog
display_field: name
release: brazil
kind: table
sources:
---

# Record Producer [`sc_cat_item_producer`]

**TL;DR:** A record producer: a catalog form that creates a record in another table, such as an incident or an HR case, instead of a requested item.

- Table name: `sc_cat_item_producer`  |  Label: Record Producer  |  Release: Brazil
- Class chain: `sc_cat_item_producer` → `sc_cat_item` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `std_change_record_producer`

## Columns defined on `sc_cat_item_producer`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `allow_edit` | Allow edit | boolean |  | instance | True if the generated record can be changed afterwards. |
| `can_cancel` | Can cancel | boolean |  | instance | True if the form shows a cancel button. |
| `post_insert_script` | Post insert script | script_plain |  | instance | Script that runs after the record is created. |
| `redirect_url` | Redirect to | string (choice) |  | instance | Where the user lands after submitting. |
| `save_options` | Save options | string (choice) |  | instance | Settings for saving an unfinished form. |
| `save_script` | Save script | script_plain |  | instance | Script that runs when an unfinished form is saved. |
| `script` | Script | script_plain |  | instance | Script that fills the new record from the answers. |
| `table_name` | Table name | table_name |  | instance | Table in which the record is created, for example incident or sn_hr_core_case. |
| `view` | View | string |  | instance | Form view used for the created record. |

## Inherited columns available on `sc_cat_item_producer`

These come from parent classes (or are platform system fields) and can be queried directly on `sc_cat_item_producer`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `name` | translated_text |  | `sc_cat_item` |
| `short_description` | translated_text |  | `sc_cat_item` |
| `description` | translated_html |  | `sc_cat_item` |
| `category` | reference | `sc_category` | `sc_cat_item` |
| `sc_catalogs` | glide_list | `sc_catalog` | `sc_cat_item` |
| `active` | boolean |  | `sc_cat_item` |
| `model` | reference | `cmdb_model` | `sc_cat_item` |
| `workflow` | reference | `wf_workflow` | `sc_cat_item` |
| `delivery_plan` | reference | `sc_cat_item_delivery_plan` | `sc_cat_item` |
| `price` | price |  | `sc_cat_item` |
| `recurring_price` | price |  | `sc_cat_item` |
| `recurring_frequency` | string |  | `sc_cat_item` |
| `list_price` | currency |  | `sc_cat_item` |
| `cost` | decimal |  | `sc_cat_item` |
| `billable` | boolean |  | `sc_cat_item` |
| `meta` | string |  | `sc_cat_item` |
| `roles` | user_roles |  | `sc_cat_item` |
| `group` | reference | `sys_user_group` | `sc_cat_item` |
| `vendor` | reference | `core_company` | `sc_cat_item` |
| `location` | reference | `cmn_location` | `sc_cat_item` |
| `template` | reference | `sys_template` | `sc_cat_item` |
| `availability` | string |  | `sc_cat_item` |
| `delivery_time` | glide_duration |  | `sc_cat_item` |
| `visible_standalone` | boolean |  | `sc_cat_item` |
| `visible_guide` | boolean |  | `sc_cat_item` |
| `visible_bundle` | boolean |  | `sc_cat_item` |
| `no_cart` | boolean |  | `sc_cat_item` |
| `no_quantity` | boolean |  | `sc_cat_item` |
| `owner` | reference | `sys_user` | `sc_cat_item` |
| `access_type` | string |  | `sc_cat_item` |
| `cc_render_type` | glide_list |  | `sc_cat_item` |
| `checked_out` | string |  | `sc_cat_item` |
| `custom_cart` | reference | `sys_ui_macro` | `sc_cat_item` |
| `delivery_plan_script` | script_plain |  | `sc_cat_item` |
| `display_price_property` | string |  | `sc_cat_item` |
| `entitlement_script` | script_plain |  | `sc_cat_item` |
| `flow_designer_flow` | reference | `sys_hub_flow` | `sc_cat_item` |
| `fulfillment_automation_level` | string |  | `sc_cat_item` |
| `hide_sp` | boolean |  | `sc_cat_item` |
| `icon` | user_image |  | `sc_cat_item` |
| `ignore_price` | boolean |  | `sc_cat_item` |
| `image` | image |  | `sc_cat_item` |
| `legacy` | boolean |  | `sc_cat_item` |
| `make_item_non_conversational` | boolean |  | `sc_cat_item` |
| `mandatory_attachment` | boolean |  | `sc_cat_item` |
| `mobile_hide_price` | boolean |  | `sc_cat_item` |
| `mobile_picture` | user_image |  | `sc_cat_item` |
| `mobile_picture_type` | string |  | `sc_cat_item` |
| `no_attachment_v2` | boolean |  | `sc_cat_item` |
| `no_cart_v2` | boolean |  | `sc_cat_item` |
| `no_delivery_time_v2` | boolean |  | `sc_cat_item` |
| `no_order` | boolean |  | `sc_cat_item` |
| `no_order_now` | boolean |  | `sc_cat_item` |
| `no_proceed_checkout` | boolean |  | `sc_cat_item` |
| `no_quantity_v2` | boolean |  | `sc_cat_item` |
| `no_save_as_draft` | boolean |  | `sc_cat_item` |
| `no_search` | boolean |  | `sc_cat_item` |
| `no_wishlist_v2` | boolean |  | `sc_cat_item` |
| `omit_price` | boolean |  | `sc_cat_item` |
| `order` | integer |  | `sc_cat_item` |
| `ordered_item_link` | reference | `sc_ordered_item_link` | `sc_cat_item` |
| `picture` | user_image |  | `sc_cat_item` |
| `preview` | catalog_preview |  | `sc_cat_item` |
| `published_ref` | reference | `sc_cat_item` | `sc_cat_item` |
| `request_method` | string |  | `sc_cat_item` |
| `sc_ic_item_staging` | reference | `sc_ic_item_staging` | `sc_cat_item` |
| `sc_ic_version` | integer |  | `sc_cat_item` |
| `sc_template` | reference | `sc_template` | `sc_cat_item` |
| `secondary_owners` | glide_list | `user_criteria` | `sc_cat_item` |
| `show_variable_help_on_load` | boolean |  | `sc_cat_item` |
| `start_closed` | boolean |  | `sc_cat_item` |
| `state` | string |  | `sc_cat_item` |
| `taxonomy_topic` | reference | `topic` | `sc_cat_item` |
| `template_manager_roles` | user_roles |  | `sc_cat_item` |
| `type` | string |  | `sc_cat_item` |
| `use_sc_layout` | boolean |  | `sc_cat_item` |
| `version` | integer |  | `sc_cat_item` |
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

### Choice values for `sc_cat_item_producer.redirect_url`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `generated_record` | Generated task record |
| `catalog_home` | Catalog homepage |

### Choice values for `sc_cat_item_producer.save_options`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `destination` | Save in destination |

## Outgoing references from `sc_cat_item_producer` (resolve these to display values)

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

## Incoming references (tables that point at `sc_cat_item_producer` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_core_service` | `producer` | `sc_cat_item_producer` |
| `cmdb_model` | `product_catalog_item` | `sc_cat_item` |
| `proc_po_item` | `product_catalog` | `sc_cat_item` |
| `sc_cat_item` | `published_ref` | `sc_cat_item` |
| `sc_req_item` | `cat_item` | `sc_cat_item` |
| `sc_task` | `cat_item` | `sc_cat_item` |
| `sn_hr_core_task` | `sc_cat_item` | `sc_cat_item` |

## Related tables and join paths

- `sc_cat_item` — via extends sc_cat_item. Name, category, active
- `sn_hr_core_service` — via sn_hr_core_service.producer -> sc_cat_item_producer. HR service requested through the form

## Notes for models

- It is also a row in sc_cat_item with the same sys_id. Name, category and active are there.
- Submitting one creates the target record, not a sc_req_item, so count its use in the target table.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

