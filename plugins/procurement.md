---
plugin: procurement
title: "Procurement"
plugin_id: "com.snc.procurement"
kind: plugin
labels: ["Procurement"]
export: instance-planning
release: brazil
doc_type: plugin
---

# Procurement

Tracks what the company orders from vendors and what arrives. Buyers create purchase orders, often from catalog requests, and stockroom deliveries are booked against them, which creates or updates assets.

## What it adds

- Purchase orders with lines for each product, quantity and price.
- Receiving slips with lines for each delivered quantity.
- Columns on alm_asset that link an asset to its order line and receiving line.
- Columns on sc_request and sc_req_item that show whether items are sourced and received.

## Install and dependencies

- Name: Procurement (`com.snc.procurement`)
- Kind: plugin, version 1.0.0
- Checked in export `instance-planning`.
- Installed with it: Asset Receiving Mobile (com.sn_itam_mobile)
- Packages (`sys_package` names used in `plugin` tags): Procurement
- Requires:
  - Asset Receiving Mobile (com.sn_itam_mobile)

## License

The docs pages used here do not mention a separate license. Check your contract before production use.

## On the developer instance (PDI)

- Installed with demo data on 2026-12-16: 20 orders, 31 order lines, 8 receiving slips and 15 receiving slip lines.
- There are 2828 assets but only 31 order lines, so do not expect most assets to have an order.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`proc_po`](../tables/proc_po.md) | One order to one vendor. | Procurement users, or the ordering process of a catalog request. |
| [`proc_po_item`](../tables/proc_po_item.md) | One product, quantity and price on an order. | Procurement users, or the ordering process of a catalog request. |
| [`proc_rec_slip`](../tables/proc_rec_slip.md) | One delivery into a stockroom. | Created when goods are received, or entered by hand. |
| [`proc_rec_slip_item`](../tables/proc_rec_slip_item.md) | The quantity of an order line that arrived in a delivery. | Created when goods are received, or entered by hand. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`proc_po`](../tables/proc_po.md) | Purchase Order |  | yes | One order placed with one vendor. |
| [`proc_po_item`](../tables/proc_po_item.md) | Purchase order line items |  | yes | One product with its quantity and price on a purchase order. |
| [`proc_rec_slip`](../tables/proc_rec_slip.md) | Receiving Slip |  | yes | One delivery booked into a stockroom for a purchase order. |
| [`proc_rec_slip_item`](../tables/proc_rec_slip_item.md) | Receiving Slip Line |  | yes | A quantity of one purchase order line that arrived in one delivery. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [procurement-catalog.md](procurement-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Procurement | 4 | 91 | [`proc_po`](../tables/proc_po.md), [`proc_po_item`](../tables/proc_po_item.md), [`proc_rec_slip`](../tables/proc_rec_slip.md), [`proc_rec_slip_item`](../tables/proc_rec_slip_item.md) |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`alm_asset`](../tables/alm_asset.md) | `purchase_line` | Purchase order line | reference | [`proc_po_item`](../tables/proc_po_item.md) | Order line the asset was bought on. Empty when the asset did not come through Procurement. |
| [`alm_asset`](../tables/alm_asset.md) | `receiving_line` | Receiving line | reference | [`proc_rec_slip_item`](../tables/proc_rec_slip_item.md) | Receiving slip line that brought the asset in. Leads to the delivery date and stockroom. |
| [`sc_req_item`](../tables/sc_req_item.md) | `quantity_sourced` | Quantity Sourced | integer |  | How many units procurement has already provided for. Added by Procurement. |
| [`sc_req_item`](../tables/sc_req_item.md) | `received` | Received | boolean |  | Whether the ordered goods have arrived. |
| [`sc_req_item`](../tables/sc_req_item.md) | `sourced` | Sourced | boolean |  | Whether procurement has provided for the whole item. |
| [`sc_request`](../tables/sc_request.md) | `sourceable` | Sourceable | boolean |  | Whether procurement can source items of this request. |
| [`sc_request`](../tables/sc_request.md) | `sourced` | Sourced | boolean |  | Whether procurement has provided for the request. |

## Choices added

_None found._

## Columns of the new tables

### [`proc_po`](../tables/proc_po.md) Purchase Order

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `asset_operation` | Asset operation | string |  | Technical marker for an asset action that is currently running on this order. |
| `assigned_to` | Assigned to | reference | [`sys_user`](../tables/sys_user.md) | Procurement person who handles the order, not the person who needs the goods. |
| `bill_to` | Bill to | reference | [`cmn_location`](../tables/cmn_location.md) | Location that pays the bill. It is not a cost center. |
| `budget_number` | Budget number | string |  | Budget number typed as free text, with no link to a budget record. |
| `contract` | Contract | reference | [`ast_contract`](../tables/ast_contract.md) | Vendor contract under which the goods are bought. Prefer it over the text column vendor_contract. |
| `department` | Department | reference | [`cmn_department`](../tables/cmn_department.md) | Department that pays for the order. Use its cost center, because the order has no cost center column. |
| `description` | Description | string |  | Longer text about what is being ordered. |
| `due_by` | Due by | glide_date_time |  | Payment deadline for the order total, not a delivery date. |
| `expected_delivery` | Expected delivery | glide_date_time |  | When the goods should arrive in the stockroom. Each line has its own copy that can differ. |
| `init_request` | Initial request | reference | [`sc_request`](../tables/sc_request.md) | Catalog request that led to this order. Empty for orders not raised from the catalog. |
| `location` | Location | reference | [`cmn_location`](../tables/cmn_location.md) | Location recorded on the order. Use ship_to for the delivery stockroom and bill_to for the payer. |
| `number` | Number | string |  | Purchase order number, the key people quote. |
| `ordered` | Ordered | glide_date_time |  | When the order was placed with the vendor. Empty while the order is only requested. |
| `po_date` | PO date | glide_date_time |  | When the order record was created, set by default to the creation time. |
| `received` | Received | glide_date_time |  | When the whole order reached status Received. Empty while any line is still open. |
| `requested` | Requested | glide_date_time |  | When the requester asked for the goods. Defaults to the creation time of the order. |
| `requested_by` | Requested by | reference | [`sys_user`](../tables/sys_user.md) | Person who asked for the goods. |
| `requested_for` | Requested for | reference | [`sys_user`](../tables/sys_user.md) | Person who should get the goods. Lines can name somebody else, so prefer the line value. |
| `ship_rate` | Ship rate | currency |  | Shipping charge for the order. The docs count it as part of total_cost. |
| `ship_to` | Ship to | reference | `alm_stockroom` | Stockroom where the goods should be delivered. |
| `shipping` | Shipping | string |  | Delivery method chosen for the order. |
| `short_description` | Short description | string |  | One-line summary of the order. |
| `status` | Status | string |  | Order progress, set by the system. Exclude canceled when you sum spend. |
| `terms` | Terms | string |  | Payment terms agreed for this order. |
| `total_cost` | Total cost | currency |  | Order value. The docs include shipping, so it can be higher than the sum of the lines. |
| `vendor` | Vendor | reference | [`core_company`](../tables/core_company.md) | Company that supplies the goods. One order has one vendor. |
| `vendor_account` | Vendor account | string |  | Our account number at the vendor, as text. |
| `vendor_contract` | Contract number | string |  | Contract number as free text. Use contract for a real link to the contract record. |

### [`proc_po_item`](../tables/proc_po_item.md) Purchase order line items

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `asset_operation` | Asset operation | string |  | Technical marker for an asset action that is currently running on this line. |
| `asset_task` | Asset task | reference | [`asset_task`](../tables/asset_task.md) | Asset task connected with this line. |
| `cost` | Cost | currency |  | Price of one unit after discount. |
| `discount` | Discount | decimal |  | Discount on the list price. The export does not show whether it is a percentage or an amount. |
| `expected_delivery` | Expected delivery | glide_date_time |  | When this line should arrive. Filled from the order at first and can then differ. |
| `license_metric` | License metric | reference | `samp_sw_license_metric` | Rule for counting the licenses bought, for software lines only. |
| `list_price` | List price | currency |  | Price of one unit before discount. |
| `metric_group` | Metric group | reference | `samp_sw_metric_group` | Publisher family of license metrics. New lines get a default, so do not use it to find software. |
| `model` | Product Model | reference | [`cmdb_model`](../tables/cmdb_model.md) | Product model being bought. The main join to assets and software models. |
| `number` | Number | string |  | Number of the order line. |
| `number_of_packs` | Number of packs | integer |  | License packs bought, for software sold in packs. |
| `ordered` | Ordered | glide_date_time |  | When this line was ordered. |
| `ordered_quantity` | Ordered quantity | integer |  | Units ordered. |
| `part_number` | Part number | string |  | Part number of the product. |
| `product_catalog` | Product Catalog | reference | [`sc_cat_item`](../tables/sc_cat_item.md) | Catalog item that offers this product. |
| `purchase_order` | Purchase order | reference | [`proc_po`](../tables/proc_po.md) | The order this line belongs to. Join here for vendor, department and contract. |
| `received` | Received | glide_date_time |  | When this line reached status Received. Empty while the line is still open. |
| `received_quantity` | Received quantity | integer |  | Units received so far, over all shipments. It can be higher than the quantity ordered. |
| `remaining_quantity` | Remaining quantity | integer |  | Units still to come. Use it to find open deliveries. |
| `request_line` | Request line | reference | [`sc_req_item`](../tables/sc_req_item.md) | Requested item that this line fulfils. The link back to the catalog request. |
| `requested_for` | Requested for | reference | [`sys_user`](../tables/sys_user.md) | Person who should get the product. Use it to find the receiving user's cost center. |
| `rights_per_license_pack` | Rights per license pack | integer |  | License rights in one pack. Multiply by number_of_packs to get the rights bought. |
| `short_description` | Short description | string |  | One-line summary of what is bought. |
| `status` | Status | string |  | Progress of this line, which can be ahead of or behind the order status. |
| `total_cost` | Total cost | currency |  | Unit cost times quantity. Best column for spend per model or requester. |
| `total_list_price` | Total list price | currency |  | Value of the line at list price. Subtract total_cost to see the saving. |
| `vendor` | Vendor | reference | [`core_company`](../tables/core_company.md) | Supplier of this line, normally the same as on the order. |

### [`proc_rec_slip`](../tables/proc_rec_slip.md) Receiving Slip

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `number` | Number | string |  | Number of the receiving slip. |
| `purchase_order` | Purchase Order | reference | [`proc_po`](../tables/proc_po.md) | Order that the delivery belongs to. One order can have several slips. |
| `received` | Received | glide_date_time |  | When the delivery was booked in. |
| `stockroom` | Receiving stockroom | reference | `alm_stockroom` | Stockroom that took in the goods. It can differ from ship_to on the order. |

### [`proc_rec_slip_item`](../tables/proc_rec_slip_item.md) Receiving Slip Line

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cost` | Unit cost | currency |  | Cost of one unit as recorded at receipt. It can be edited and differ from the order line. |
| `number` | Number | string |  | Number of the receiving slip line. |
| `purchase_line` | Purchase Order Line | reference | [`proc_po_item`](../tables/proc_po_item.md) | Order line that was delivered. The join back to the model, price and request. |
| `quantity` | Quantity | integer |  | Units taken in with this delivery, not the total ordered. |
| `received` | Received | glide_date_time |  | When these units were booked in. |
| `received_by` | Received by | reference | [`sys_user`](../tables/sys_user.md) | Person who booked the goods in, not the final user. |
| `receiving_slip` | Receiving Slip | reference | [`proc_rec_slip`](../tables/proc_rec_slip.md) | The slip this line belongs to. Join here for the stockroom. |
| `requested_for` | Requested for | reference | [`sys_user`](../tables/sys_user.md) | Person who should get the goods. |

## Notes for models

- Path from request to cost center: sc_req_item, then proc_po_item.request_line, proc_rec_slip_item.purchase_line, alm_asset.receiving_line, alm_asset.cost_center.
- There is no cost center on orders. Use the department of the order, or the cost center of the assets.
- Moves between our own stockrooms are transfer orders, which are separate from purchase orders.
- The price of one purchase can appear on the order line, the receiving line, the asset and an expense line. Choose one source for a spend report.
- This plugin adds no invoice table. Asset records only hold an invoice number as text.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/procurement/c_Procurement.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_ActivateProcurement.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/r_InstalledWithProcurement.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/r_TablesProcurement.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAPurchaseOrder.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAPurchaseOrderLineItem.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/r_FollowAPurchaseOrderStatus.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/c_ReceiveAssets.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAReceivingSlip.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAReceivingSlipLine.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
