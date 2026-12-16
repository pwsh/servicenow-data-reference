---
table: proc_po
label: "Purchase Order"
extends: null
ancestors: []
group: asset
display_field: number
release: brazil
kind: table
availability: plugin (Procurement)
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAPurchaseOrder.html
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/r_FollowAPurchaseOrderStatus.html
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/r_TablesProcurement.html
  - https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
---

# Purchase Order [`proc_po`]

> **Plugin table:** created by the **[Procurement](../plugins/procurement.md)** plugin; not on a base instance.

**TL;DR:** One order placed with one vendor. Use it for order status, vendor and payment terms; what was bought is on the lines in proc_po_item.

- Table name: `proc_po`  |  Label: Purchase Order  |  Release: Brazil
- Class chain: `proc_po`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `proc_po`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `asset_operation` | Asset operation | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Technical marker for an asset action that is currently running on this order. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance, plugin: [Procurement](../plugins/procurement.md) | Procurement person who handles the order, not the person who needs the goods. |
| `bill_to` | Bill to | reference | `cmn_location` | instance, plugin: [Procurement](../plugins/procurement.md) | Location that pays the bill. It is not a cost center. |
| `budget_number` | Budget number | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Budget number typed as free text, with no link to a budget record. |
| `contract` | Contract | reference | `ast_contract` | instance, plugin: [Procurement](../plugins/procurement.md) | Vendor contract under which the goods are bought. Prefer it over the text column vendor_contract. |
| `department` | Department | reference | `cmn_department` | instance, plugin: [Procurement](../plugins/procurement.md) | Department that pays for the order. Use its cost center, because the order has no cost center column. |
| `description` | Description | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Longer text about what is being ordered. |
| `due_by` | Due by | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | Payment deadline for the order total, not a delivery date. |
| `expected_delivery` | Expected delivery | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When the goods should arrive in the stockroom. Each line has its own copy that can differ. |
| `init_request` | Initial request | reference | `sc_request` | instance, plugin: [Procurement](../plugins/procurement.md) | Catalog request that led to this order. Empty for orders not raised from the catalog. |
| `location` | Location | reference | `cmn_location` | instance, plugin: [Procurement](../plugins/procurement.md) | Location recorded on the order. Use ship_to for the delivery stockroom and bill_to for the payer. |
| `number` | Number | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Purchase order number, the key people quote. |
| `ordered` | Ordered | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When the order was placed with the vendor. Empty while the order is only requested. |
| `po_date` | PO date | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When the order record was created, set by default to the creation time. |
| `received` | Received | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When the whole order reached status Received. Empty while any line is still open. |
| `requested` | Requested | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When the requester asked for the goods. Defaults to the creation time of the order. |
| `requested_by` | Requested by | reference | `sys_user` | instance, plugin: [Procurement](../plugins/procurement.md) | Person who asked for the goods. |
| `requested_for` | Requested for | reference | `sys_user` | instance, plugin: [Procurement](../plugins/procurement.md) | Person who should get the goods. Lines can name somebody else, so prefer the line value. |
| `ship_rate` | Ship rate | currency |  | instance, plugin: [Procurement](../plugins/procurement.md) | Shipping charge for the order. The docs count it as part of total_cost. |
| `ship_to` | Ship to | reference | `alm_stockroom` | instance, plugin: [Procurement](../plugins/procurement.md) | Stockroom where the goods should be delivered. |
| `shipping` | Shipping | string (choice) |  | instance, plugin: [Procurement](../plugins/procurement.md) | Delivery method chosen for the order. |
| `short_description` | Short description | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | One-line summary of the order. |
| `status` | Status | string (choice) |  | instance, plugin: [Procurement](../plugins/procurement.md) | Order progress, set by the system. Exclude canceled when you sum spend. |
| `terms` | Terms | string (choice) |  | instance, plugin: [Procurement](../plugins/procurement.md) | Payment terms agreed for this order. |
| `total_cost` | Total cost | currency |  | instance, plugin: [Procurement](../plugins/procurement.md) | Order value. The docs include shipping, so it can be higher than the sum of the lines. |
| `vendor` | Vendor | reference | `core_company` | instance, plugin: [Procurement](../plugins/procurement.md) | Company that supplies the goods. One order has one vendor. |
| `vendor_account` | Vendor account | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Our account number at the vendor, as text. |
| `vendor_contract` | Contract number | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Contract number as free text. Use contract for a real link to the contract record. |

## Inherited columns available on `proc_po`

These come from parent classes (or are platform system fields) and can be queried directly on `proc_po`.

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

### Choice values for `proc_po.shipping`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `15_days_ground` | 15 Days Ground |
| `2_days_ground` | 2 Day Ground |
| `ground` | Ground |
| `next_day_ground` | Next Day Ground |

### Choice values for `proc_po.status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `canceled` | Canceled |
| `ordered` | Ordered |
| `pending` | Pending Delivery |
| `received` | Received |
| `requested` | Requested |
| `suspended` | Suspended |

### Choice values for `proc_po.terms`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `credit` | Credit |
| `net_30` | Net 30 Days |
| `net_90` | Net 90 Days |

## Outgoing references from `proc_po` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `bill_to` | `cmn_location` | `bill_to.name` |
| `contract` | `ast_contract` | `contract.vendor_contract` |
| `department` | `cmn_department` | `department.name` |
| `init_request` | `sc_request` | `init_request.number` |
| `location` | `cmn_location` | `location.name` |
| `requested_by` | `sys_user` | `requested_by.name` |
| `requested_for` | `sys_user` | `requested_for.name` |
| `ship_to` | `alm_stockroom` | `ship_to.?` |
| `vendor` | `core_company` | `vendor.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `proc_po` or its parents)

| From table | Column | Points at |
|---|---|---|
| `proc_po_item` | `purchase_order` | `proc_po` |
| `proc_rec_slip` | `purchase_order` | `proc_po` |

## Related tables and join paths

- `proc_po_item` — via proc_po_item.purchase_order -> proc_po. Lines: model, quantity and price
- `proc_rec_slip` — via proc_rec_slip.purchase_order -> proc_po. Deliveries for the order
- `sc_request` — via proc_po.init_request -> sc_request. Request that started the order
- `ast_contract` — via proc_po.contract -> ast_contract. Contract the order falls under
- `cmn_department` — via proc_po.department -> cmn_department. Paying department and its cost center
- `core_company` — via proc_po.vendor -> core_company. Supplier
- `alm_stockroom` — via proc_po.ship_to -> alm_stockroom. Where the goods go

## Notes for models

- Path from request to cost center: sc_req_item <- proc_po_item.request_line; proc_po_item <- proc_rec_slip_item.purchase_line; proc_rec_slip_item <- alm_asset.receiving_line; then alm_asset.cost_center.
- Shorter path that skips the delivery: proc_po_item <- alm_asset.purchase_line. alm_asset.po_number is plain text and only a fallback.
- The order has no cost center. Use department -> cost_center for the payer, or the cost center of the received assets. The two can differ.
- After a join to the lines the order total repeats for every line. Sum proc_po_item.total_cost, or sum orders without the join.
- The order becomes Received only when all lines are received. For partly delivered orders look at remaining_quantity on the lines.
- Pending Delivery means that assets were created before the goods arrived. The docs do not explain the choice Suspended.
- Money columns are standard currency fields. Each stores the amount as entered, its currency code and a converted value in the system's reference currency. Reports and exports normally show the session currency of the user, so run them as one user and state the currency. The conversion is made when the value is saved, so old values keep their old rate (inferred).
- The checked instance has 20 orders, installed with demo data.
- Instance check: plugin: Not on a base instance; created by the Procurement plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAPurchaseOrder.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/r_FollowAPurchaseOrderStatus.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/r_TablesProcurement.html
- https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
