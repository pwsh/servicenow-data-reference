---
table: proc_po_item
label: "Purchase order line items"
extends: null
ancestors: []
group: asset
display_field: number
release: brazil
kind: table
availability: plugin (Procurement)
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAPurchaseOrderLineItem.html
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAPurchaseOrder.html
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/r_TablesProcurement.html
  - https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
---

# Purchase order line items [`proc_po_item`]

> **Plugin table:** created by the **[Procurement](../plugins/procurement.md)** plugin; not on a base instance.

**TL;DR:** One product with its quantity and price on a purchase order. The best table for spend by model, and the link between a requested item and the assets that were bought.

- Table name: `proc_po_item`  |  Label: Purchase order line items  |  Release: Brazil
- Class chain: `proc_po_item`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `proc_po_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `asset_operation` | Asset operation | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Technical marker for an asset action that is currently running on this line. |
| `asset_task` | Asset task | reference | `asset_task` | instance, plugin: [Procurement](../plugins/procurement.md) | Asset task connected with this line. |
| `cost` | Cost | currency |  | instance, plugin: [Procurement](../plugins/procurement.md) | Price of one unit after discount. |
| `discount` | Discount | decimal |  | instance, plugin: [Procurement](../plugins/procurement.md) | Discount on the list price. The export does not show whether it is a percentage or an amount. |
| `expected_delivery` | Expected delivery | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When this line should arrive. Filled from the order at first and can then differ. |
| `license_metric` | License metric | reference (choice) | `samp_sw_license_metric` | instance, plugin: [Procurement](../plugins/procurement.md) | Rule for counting the licenses bought, for software lines only. |
| `list_price` | List price | currency |  | instance, plugin: [Procurement](../plugins/procurement.md) | Price of one unit before discount. |
| `metric_group` | Metric group | reference (choice) | `samp_sw_metric_group` | instance, plugin: [Procurement](../plugins/procurement.md) | Publisher family of license metrics. New lines get a default, so do not use it to find software. |
| `model` | Product Model | reference | `cmdb_model` | instance, plugin: [Procurement](../plugins/procurement.md) | Product model being bought. The main join to assets and software models. |
| `number` | Number | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Number of the order line. |
| `number_of_packs` | Number of packs | integer |  | instance, plugin: [Procurement](../plugins/procurement.md) | License packs bought, for software sold in packs. |
| `ordered` | Ordered | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When this line was ordered. |
| `ordered_quantity` | Ordered quantity | integer |  | instance, plugin: [Procurement](../plugins/procurement.md) | Units ordered. |
| `part_number` | Part number | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Part number of the product. |
| `product_catalog` | Product Catalog | reference | `sc_cat_item` | instance, plugin: [Procurement](../plugins/procurement.md) | Catalog item that offers this product. |
| `purchase_order` | Purchase order | reference | `proc_po` | instance, plugin: [Procurement](../plugins/procurement.md) | The order this line belongs to. Join here for vendor, department and contract. |
| `received` | Received | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When this line reached status Received. Empty while the line is still open. |
| `received_quantity` | Received quantity | integer |  | instance, plugin: [Procurement](../plugins/procurement.md) | Units received so far, over all shipments. It can be higher than the quantity ordered. |
| `remaining_quantity` | Remaining quantity | integer |  | instance, plugin: [Procurement](../plugins/procurement.md) | Units still to come. Use it to find open deliveries. |
| `request_line` | Request line | reference | `sc_req_item` | instance, plugin: [Procurement](../plugins/procurement.md) | Requested item that this line fulfils. The link back to the catalog request. |
| `requested_for` | Requested for | reference | `sys_user` | instance, plugin: [Procurement](../plugins/procurement.md) | Person who should get the product. Use it to find the receiving user's cost center. |
| `rights_per_license_pack` | Rights per license pack | integer |  | instance, plugin: [Procurement](../plugins/procurement.md) | License rights in one pack. Multiply by number_of_packs to get the rights bought. |
| `short_description` | Short description | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | One-line summary of what is bought. |
| `status` | Status | string (choice) |  | instance, plugin: [Procurement](../plugins/procurement.md) | Progress of this line, which can be ahead of or behind the order status. |
| `total_cost` | Total cost | currency |  | instance, plugin: [Procurement](../plugins/procurement.md) | Unit cost times quantity. Best column for spend per model or requester. |
| `total_list_price` | Total list price | currency |  | instance, plugin: [Procurement](../plugins/procurement.md) | Value of the line at list price. Subtract total_cost to see the saving. |
| `vendor` | Vendor | reference | `core_company` | instance, plugin: [Procurement](../plugins/procurement.md) | Supplier of this line, normally the same as on the order. |

## Inherited columns available on `proc_po_item`

These come from parent classes (or are platform system fields) and can be queried directly on `proc_po_item`.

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

### Choice values for `proc_po_item.status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `canceled` | Canceled |
| `ordered` | Ordered |
| `pending` | Pending Delivery |
| `received` | Received |
| `requested` | Requested |
| `suspended` | Suspended |

## Outgoing references from `proc_po_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `asset_task` | `asset_task` | `asset_task.number` |
| `license_metric` | `samp_sw_license_metric` | `license_metric.?` |
| `metric_group` | `samp_sw_metric_group` | `metric_group.?` |
| `model` | `cmdb_model` | `model.display_name` |
| `product_catalog` | `sc_cat_item` | `product_catalog.name` |
| `purchase_order` | `proc_po` | `purchase_order.number` |
| `request_line` | `sc_req_item` | `request_line.number` |
| `requested_for` | `sys_user` | `requested_for.name` |
| `vendor` | `core_company` | `vendor.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `proc_po_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `purchase_line` | `proc_po_item` |
| `proc_rec_slip_item` | `purchase_line` | `proc_po_item` |

## Related tables and join paths

- `proc_po` — via proc_po_item.purchase_order -> proc_po. Order, vendor, department
- `sc_req_item` — via proc_po_item.request_line -> sc_req_item. Requested item behind the line
- `proc_rec_slip_item` — via proc_rec_slip_item.purchase_line -> proc_po_item. Deliveries of this line
- `alm_asset` — via alm_asset.purchase_line -> proc_po_item. Assets bought on this line
- `cmdb_model` — via proc_po_item.model -> cmdb_model. Product
- `sys_user` — via proc_po_item.requested_for -> sys_user. Person who gets the product
- `asset_task` — via proc_po_item.asset_task -> asset_task. Related asset work

## Notes for models

- For spend, sum total_cost and leave out status canceled. Shipping is only on the order (proc_po.ship_rate).
- One line can lead to many assets, so a join to alm_asset repeats the line. Do not sum the line cost after that join.
- Received quantity can be higher than ordered quantity when the vendor sends too many.
- To count software rights bought in packs, multiply rights_per_license_pack by number_of_packs, or read the rights on alm_license.
- Money columns are standard currency fields. Each stores the amount as entered, its currency code and a converted value in the system's reference currency. Reports and exports normally show the session currency of the user, so run them as one user and state the currency. The conversion is made when the value is saved, so old values keep their old rate (inferred).
- The checked instance has 31 lines, installed with demo data.
- Instance check: plugin: Not on a base instance; created by the Procurement plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAPurchaseOrderLineItem.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAPurchaseOrder.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/r_TablesProcurement.html
- https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
