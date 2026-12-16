---
plugin: software-asset-management
title: "Software Asset Management"
plugin_id: "com.sn_samp_master"
kind: plugin
labels: ["Software Asset Management Foundation", "Software Asset Management Professional Core", "Software Asset Management Professional", "Software Asset Management Core", "Software Asset Management", "Asset Management Common"]
export: instance-discovery
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Software Asset Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [software-asset-management.md](software-asset-management.md).

## Asset Management Common

19 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_itam_common_asset_attestation` | Asset attestation |  | 17 | `model_categories`→[`cmdb_model_category`](../tables/cmdb_model_category.md), `requested_by`→[`sys_user`](../tables/sys_user.md), `schedule`→`sn_itam_common_attestation_schedule` |  |
| `sn_itam_common_asset_onboarding_task` | Asset Onboarding Task | [`asset_task`](../tables/asset_task.md) | 10 | `manufacturer`→[`core_company`](../tables/core_company.md), `model_category`→[`cmdb_model_category`](../tables/cmdb_model_category.md) |  |
| `sn_itam_common_asset_order` | Asset order |  | 31 | `asset`→[`alm_asset`](../tables/alm_asset.md), `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `current_task`→[`task`](../tables/task.md), `flow_context`→`sys_flow_context`, `location`→[`cmn_location`](../tables/cmn_location.md), `model`→[`cmdb_model`](../tables/cmdb_model.md), `model_classes`→[`sys_db_object`](../tables/sys_db_object.md), `opened_by`→[`sys_user`](../tables/sys_user.md), `parent`→`sn_itam_common_asset_order`, `requested_for`→[`sys_user`](../tables/sys_user.md), `stockroom`→`alm_stockroom` |  |
| `sn_itam_common_asset_orderline` | Asset order line |  | 29 | `asset`→[`alm_asset`](../tables/alm_asset.md), `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `current_task`→[`task`](../tables/task.md), `flow_context`→`sys_flow_context`, `location`→[`cmn_location`](../tables/cmn_location.md), `model`→[`cmdb_model`](../tables/cmdb_model.md), `opened_by`→[`sys_user`](../tables/sys_user.md), `parent`→`sn_itam_common_asset_order`, `stockroom`→`alm_stockroom` |  |
| `sn_itam_common_asset_rmdt_task` | Asset remediation task | [`asset_task`](../tables/asset_task.md) | 0 |  |  |
| `sn_itam_common_attestation_asset_m2m` | Attestations for asset |  | 12 | `asset`→[`alm_asset`](../tables/alm_asset.md), `attestation`→`sn_itam_common_asset_attestation`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_itam_common_attestation_schedule` | Asset attestation schedule |  | 21 | `model_categories`→[`cmdb_model_category`](../tables/cmdb_model_category.md), `requested_by`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_itam_common_disposal_order` | Disposal Order |  | 22 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `carrier`→`sn_itam_common_shipping_carrier`, `location`→[`cmn_location`](../tables/cmn_location.md), `shipped_to`→[`cmn_location`](../tables/cmn_location.md), `stockroom`→`alm_stockroom`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_itam_common_loaner_asset_order` | Loaner Asset Order | [`task`](../tables/task.md) | 18 | `asset`→[`alm_asset`](../tables/alm_asset.md), `asset_stockroom`→`alm_stockroom`, `flow_context`→`sys_flow_context`, `model`→[`cmdb_model`](../tables/cmdb_model.md), `requested_for`→[`sys_user`](../tables/sys_user.md) | Order for a loaner asset; created by users in the asset workspace. |
| `sn_itam_common_m2m_shipment_asset` | Shipment line |  | 7 |  |  |
| `sn_itam_common_recall_m2m_order_asset` | Recalled Asset |  | 13 | `asset`→[`alm_asset`](../tables/alm_asset.md), `flow_context`→`sys_flow_context`, `recall_order`→`sn_itam_common_recall_order`, `replacement_asset`→[`alm_asset`](../tables/alm_asset.md) |  |
| `sn_itam_common_recall_order` | Recall Order |  | 24 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `location`→[`cmn_location`](../tables/cmn_location.md), `model`→[`cmdb_model`](../tables/cmdb_model.md), `model_classes`→[`sys_db_object`](../tables/sys_db_object.md), `models`→[`cmdb_model`](../tables/cmdb_model.md), `recall_source`→[`core_company`](../tables/core_company.md) |  |
| `sn_itam_common_reclaim_line` | Asset Reclamation Line |  | 12 | `asset`→[`alm_asset`](../tables/alm_asset.md), `asset_reclaim_request`→`asset_reclamation_request`, `flow_context`→`sys_flow_context` |  |
| `sn_itam_common_refresh_line` | Asset Refresh Line |  | 17 | `asset`→[`alm_asset`](../tables/alm_asset.md), `flow_context`→`sys_flow_context`, `location`→[`cmn_location`](../tables/cmn_location.md), `replacement_asset`→[`alm_asset`](../tables/alm_asset.md), `replacement_model`→[`cmdb_model`](../tables/cmdb_model.md), `request_item`→[`sc_req_item`](../tables/sc_req_item.md) |  |
| `sn_itam_common_resource_cat` | License Resource Category |  | 10 | `schedule_item`→`sys_trigger` |  |
| `sn_itam_common_rma_order` | RMA Order |  | 12 | `flow_context`→`sys_flow_context` |  |
| `sn_itam_common_rma_order_line` | RMA Order Line |  | 31 | `asset`→[`alm_asset`](../tables/alm_asset.md), `flow_context`→`sys_flow_context`, `model`→[`cmdb_model`](../tables/cmdb_model.md), `replacement_asset`→[`alm_asset`](../tables/alm_asset.md), `replacement_asset_stockroom`→`alm_stockroom`, `replacement_model`→[`cmdb_model`](../tables/cmdb_model.md), `rma_order`→`sn_itam_common_rma_order`, `shipping_carrier`→`sn_itam_common_shipping_carrier`, `stockroom`→`alm_stockroom`, `vendor`→[`core_company`](../tables/core_company.md), `vendor_shipping_carrier`→`sn_itam_common_shipping_carrier` |  |
| `sn_itam_common_shipment` | Shipment |  | 8 |  |  |
| `sn_itam_eccn` | Export Control Classification Number (ECCN) |  | 10 |  |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
