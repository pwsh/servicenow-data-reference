---
plugin: procurement
title: "Procurement"
plugin_id: "com.snc.procurement"
kind: plugin
labels: ["Procurement"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Procurement: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [procurement.md](procurement.md).

## Procurement

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`proc_po`](../tables/proc_po.md) | Purchase Order |  | 34 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `bill_to`→[`cmn_location`](../tables/cmn_location.md), `contract`→[`ast_contract`](../tables/ast_contract.md), `department`→[`cmn_department`](../tables/cmn_department.md), `init_request`→[`sc_request`](../tables/sc_request.md), `location`→[`cmn_location`](../tables/cmn_location.md), `requested_by`→[`sys_user`](../tables/sys_user.md), `requested_for`→[`sys_user`](../tables/sys_user.md), `ship_to`→`alm_stockroom`, `vendor`→[`core_company`](../tables/core_company.md) | One order placed with one vendor. |
| [`proc_po_item`](../tables/proc_po_item.md) | Purchase order line items |  | 33 | `asset_task`→[`asset_task`](../tables/asset_task.md), `license_metric`→`samp_sw_license_metric`, `metric_group`→`samp_sw_metric_group`, `model`→[`cmdb_model`](../tables/cmdb_model.md), `product_catalog`→[`sc_cat_item`](../tables/sc_cat_item.md), `purchase_order`→[`proc_po`](../tables/proc_po.md), `request_line`→[`sc_req_item`](../tables/sc_req_item.md), `requested_for`→[`sys_user`](../tables/sys_user.md), `vendor`→[`core_company`](../tables/core_company.md) | One product with its quantity and price on a purchase order. |
| [`proc_rec_slip`](../tables/proc_rec_slip.md) | Receiving Slip |  | 10 | `purchase_order`→[`proc_po`](../tables/proc_po.md), `stockroom`→`alm_stockroom` | One delivery booked into a stockroom for a purchase order. |
| [`proc_rec_slip_item`](../tables/proc_rec_slip_item.md) | Receiving Slip Line |  | 14 | `purchase_line`→[`proc_po_item`](../tables/proc_po_item.md), `received_by`→[`sys_user`](../tables/sys_user.md), `receiving_slip`→[`proc_rec_slip`](../tables/proc_rec_slip.md), `requested_for`→[`sys_user`](../tables/sys_user.md) | A quantity of one purchase order line that arrived in one delivery. |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
