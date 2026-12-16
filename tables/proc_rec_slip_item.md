---
table: proc_rec_slip_item
label: "Receiving Slip Line"
extends: null
ancestors: []
group: asset
display_field: number
release: brazil
kind: table
availability: plugin (Procurement)
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAReceivingSlipLine.html
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/c_ReceiveAssets.html
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/r_TablesProcurement.html
  - https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
---

# Receiving Slip Line [`proc_rec_slip_item`]

> **Plugin table:** created by the **[Procurement](../plugins/procurement.md)** plugin; not on a base instance.

**TL;DR:** A quantity of one purchase order line that arrived in one delivery. It links the order to the assets that were created or updated on receipt.

- Table name: `proc_rec_slip_item`  |  Label: Receiving Slip Line  |  Release: Brazil
- Class chain: `proc_rec_slip_item`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `proc_rec_slip_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cost` | Unit cost | currency |  | instance, plugin: [Procurement](../plugins/procurement.md) | Cost of one unit as recorded at receipt. It can be edited and differ from the order line. |
| `number` | Number | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Number of the receiving slip line. |
| `purchase_line` | Purchase Order Line | reference | `proc_po_item` | instance, plugin: [Procurement](../plugins/procurement.md) | Order line that was delivered. The join back to the model, price and request. |
| `quantity` | Quantity | integer |  | instance, plugin: [Procurement](../plugins/procurement.md) | Units taken in with this delivery, not the total ordered. |
| `received` | Received | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When these units were booked in. |
| `received_by` | Received by | reference | `sys_user` | instance, plugin: [Procurement](../plugins/procurement.md) | Person who booked the goods in, not the final user. |
| `receiving_slip` | Receiving Slip | reference | `proc_rec_slip` | instance, plugin: [Procurement](../plugins/procurement.md) | The slip this line belongs to. Join here for the stockroom. |
| `requested_for` | Requested for | reference | `sys_user` | instance, plugin: [Procurement](../plugins/procurement.md) | Person who should get the goods. |

## Inherited columns available on `proc_rec_slip_item`

These come from parent classes (or are platform system fields) and can be queried directly on `proc_rec_slip_item`.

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

## Outgoing references from `proc_rec_slip_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `purchase_line` | `proc_po_item` | `purchase_line.number` |
| `received_by` | `sys_user` | `received_by.name` |
| `receiving_slip` | `proc_rec_slip` | `receiving_slip.number` |
| `requested_for` | `sys_user` | `requested_for.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `proc_rec_slip_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `receiving_line` | `proc_rec_slip_item` |

## Related tables and join paths

- `proc_rec_slip` — via proc_rec_slip_item.receiving_slip -> proc_rec_slip. Delivery and stockroom
- `proc_po_item` — via proc_rec_slip_item.purchase_line -> proc_po_item. Order line
- `alm_asset` — via alm_asset.receiving_line -> proc_rec_slip_item. Assets received
- `sys_user` — via proc_rec_slip_item.received_by -> sys_user. Who booked it in

## Notes for models

- To get from a delivery to its assets, use alm_asset.receiving_line. One line can have many assets.
- Several deliveries can belong to one order line, so sum quantity per purchase_line and compare it with ordered_quantity.
- Consumables are merged into an existing asset record when there is one, so that asset can show only one of its deliveries (inferred).
- Value received is cost times quantity. There is no total column.
- Money columns are standard currency fields. Each stores the amount as entered, its currency code and a converted value in the system's reference currency. Reports and exports normally show the session currency of the user, so run them as one user and state the currency. The conversion is made when the value is saved, so old values keep their old rate (inferred).
- The checked instance has 15 lines, installed with demo data.
- Instance check: plugin: Not on a base instance; created by the Procurement plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAReceivingSlipLine.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/c_ReceiveAssets.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/r_TablesProcurement.html
- https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
