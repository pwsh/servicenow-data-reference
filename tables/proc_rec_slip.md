---
table: proc_rec_slip
label: "Receiving Slip"
extends: null
ancestors: []
group: asset
display_field: number
release: brazil
kind: table
availability: plugin (Procurement)
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAReceivingSlip.html
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/c_ReceiveAssets.html
  - https://www.servicenow.com/docs/r/it-asset-management/procurement/r_TablesProcurement.html
---

# Receiving Slip [`proc_rec_slip`]

> **Plugin table:** created by the **[Procurement](../plugins/procurement.md)** plugin; not on a base instance.

**TL;DR:** One delivery booked into a stockroom for a purchase order. What arrived is on the lines in proc_rec_slip_item.

- Table name: `proc_rec_slip`  |  Label: Receiving Slip  |  Release: Brazil
- Class chain: `proc_rec_slip`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `proc_rec_slip`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `number` | Number | string |  | instance, plugin: [Procurement](../plugins/procurement.md) | Number of the receiving slip. |
| `purchase_order` | Purchase Order | reference | `proc_po` | instance, plugin: [Procurement](../plugins/procurement.md) | Order that the delivery belongs to. One order can have several slips. |
| `received` | Received | glide_date_time |  | instance, plugin: [Procurement](../plugins/procurement.md) | When the delivery was booked in. |
| `stockroom` | Receiving stockroom | reference | `alm_stockroom` | instance, plugin: [Procurement](../plugins/procurement.md) | Stockroom that took in the goods. It can differ from ship_to on the order. |

## Inherited columns available on `proc_rec_slip`

These come from parent classes (or are platform system fields) and can be queried directly on `proc_rec_slip`.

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

## Outgoing references from `proc_rec_slip` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `purchase_order` | `proc_po` | `purchase_order.number` |
| `stockroom` | `alm_stockroom` | `stockroom.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `proc_rec_slip` or its parents)

| From table | Column | Points at |
|---|---|---|
| `proc_rec_slip_item` | `receiving_slip` | `proc_rec_slip` |

## Related tables and join paths

- `proc_po` — via proc_rec_slip.purchase_order -> proc_po. Order being delivered
- `proc_rec_slip_item` — via proc_rec_slip_item.receiving_slip -> proc_rec_slip. What arrived
- `alm_stockroom` — via proc_rec_slip.stockroom -> alm_stockroom. Where it arrived

## Notes for models

- One order can have several slips, so delivery time per order needs the first or last received date, not a plain join.
- Slips are normally created by the receive action. They can also be entered by hand.
- Once an order has a slip, the order itself can no longer be edited.
- The checked instance has 8 slips, installed with demo data.
- Instance check: plugin: Not on a base instance; created by the Procurement plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/procurement/t_CreateAReceivingSlip.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/c_ReceiveAssets.html
- https://www.servicenow.com/docs/r/it-asset-management/procurement/r_TablesProcurement.html
