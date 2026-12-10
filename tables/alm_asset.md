---
table: alm_asset
label: "Asset"
extends: null
ancestors: []
group: asset
display_field: display_name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/asset-record-fields.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/asset-fields-eam.html
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/c_ManagingAssets.html
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIFieldsMapping.html
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIHardwareStatusMapping.html
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIInstallStatusMapping.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/asset-ci-sync-ot-assets.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/cmdb-asset-CI-IBI-sync-options.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecycle-map-csdm-to-asset.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-life-cycle-standard-values.html
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/model-hierarchy.html
---

# Asset [`alm_asset`]

**TL;DR:** Financial and ownership record for a tracked item (hardware, license, consumable, facility, and so on). Each asset is paired with a separate CMDB CI record; subclasses such as alm_hardware add class-specific columns.

- Table name: `alm_asset`  |  Label: Asset  |  Release: Brazil
- Class chain: `alm_asset`
- Display field: `display_name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `alm_hardware`

## Columns defined on `alm_asset`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `asset_tag` | Asset tag | string |  | documented | Organisation tag used to track the asset. |
| `display_name` | Display name | string |  | documented | Auto-generated from asset tag and model. |
| `serial_number` | Serial number | string |  | documented | Serial number; empty when quantity > 1. |
| `model` | Model | reference | `cmdb_model` | documented | Product model. |
| `model_category` | Model category | reference | `cmdb_model_category` | documented | Grouping that decides asset/CI class mapping. |
| `ci` | Configuration item | reference | `cmdb_ci` | documented | The linked CI. |
| `quantity` | Quantity | integer |  | documented | Number of items represented; >1 means group-managed. |
| `install_status` | State | integer (choice) |  | documented | Asset state; column name install_status, label State. Third-party listing types it as integer choice. Choice labels per docs: Build, On order, In stock, In transit, In use, In maintenance, Retired, Missing. Stored values not documented. |
| `substatus` | Substate | string (choice) |  | documented | Substate; options depend on state (Retired has Disposed, Sold, Donated, Vendor credit). |
| `assigned_to` | Assigned to | reference | `sys_user` | documented | User who uses the item; shown for In use and cleared on moving to On order/In stock/In transit. |
| `owned_by` | Owned by | reference | `sys_user` | documented | Financial owner. |
| `managed_by` | Managed by | reference | `sys_user` | documented | Person who maintains the asset. |
| `supported_by` | Supported by | reference | `sys_user` | documented | Person managing support/contract. |
| `support_group` | Support group | reference | `sys_user_group` | documented | Group supporting the asset. |
| `company` | Company | reference | `core_company` | documented | Owning company. |
| `department` | Department | reference | `cmn_department` | documented | Owning department. |
| `location` | Location | reference | `cmn_location` | documented | Current physical location (place, floor, building or campus). |
| `stockroom` | Stockroom | reference | `alm_stockroom` | documented | Stockroom holding the asset when in stock or build. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | documented | Cost center financially responsible; synced with the CI. |
| `cost` | Cost | currency |  | documented | Purchase price. |
| `gl_account` | GL account | string |  | documented | General ledger account. |
| `po_number` | PO number | string |  | documented | Purchase order number. |
| `invoice_number` | Invoice number | string |  | documented | Invoice number. |
| `vendor` | Vendor | reference | `core_company` | documented | Vendor the asset was bought from. |
| `request_line` | Request line | reference | `sc_req_item` | documented | Requested item the asset came from. |
| `acquisition_method` | Acquisition method | string (choice) |  | documented | How acquired; base choices Purchase, Lease, Rental, Bring Your Own Asset, Loan (EAM adds RMA Replacement). Choice labels per docs: Purchase, Lease, Rental, Loan. Stored values not documented. |
| `expenditure_type` | Expenditure type | string (choice) |  | documented | Capex or Opex. |
| `purchase_date` | Purchased | glide_date |  | documented | Purchase date. |
| `order_date` | Ordered | glide_date_time |  | documented | Date ordered. |
| `delivery_date` | Delivery date | glide_date_time |  | documented | Delivery date. |
| `install_date` | Installed | glide_date_time |  | documented | Install date. |
| `assigned` | Assigned | glide_date_time |  | documented | When assigned to a user. |
| `warranty_expiration` | Warranty expiration | glide_date |  | documented | Warranty end date. |
| `depreciation` | Depreciation | reference | `cmn_depreciation` | documented | Depreciation method (declining balance or straight line in base). |
| `salvage_value` | Salvage value | currency |  | documented | Estimated end-of-life value. |
| `depreciated_amount` | Depreciated amount | currency |  | documented | Amount depreciated. |
| `residual` | Residual value | currency |  | documented | Residual value. |
| `residual_date` | Residual date | glide_date |  | documented | Date residual value computed. |
| `retirement_date` | Scheduled retirement | glide_date |  | documented | Scheduled retirement date. |
| `retired` | Retired date | glide_date |  | documented | Actual retirement date. |
| `disposal_reason` | Disposal reason | string |  | documented | Why retired. |
| `resale_price` | Resale price | currency |  | documented | Value on retirement. |
| `beneficiary` | Beneficiary | string |  | documented | Receiver of the asset on retirement. |
| `parent` | Parent | reference | `alm_asset` | documented | Parent asset; child assignment/state then follow the parent. |
| `reserved_for` | Reserved for | reference | `sys_user` | documented | User the asset is reserved for. |
| `pre_allocated` | Pre-allocated | boolean |  | documented | Pre-allocated (quantity-based) asset. |
| `lease_id` | Lease ID | string |  | documented | Lease contract id. |
| `justification` | Justification | string |  | documented | Justification. |
| `comments` | Comments | string |  | documented | Comments. |
| `work_notes` | Work notes | journal_input |  | documented | Work notes. |
| `mac_addr` | MAC address | string |  | documented | MAC on the asset; used in OT asset/CI sync and the source of the MAC shown on hardware assets. |
| `ot_entity` | OT entity | boolean |  | documented | True when the linked CI is an OT entity; irreversible once set. |
| `skip_sync` | Skip sync | boolean |  | crosscheck | Suppresses asset/CI sync for the record. |
| `old_status` | Old status | string |  | crosscheck | Legacy previous status. |
| `old_substatus` | Old substatus | string |  | crosscheck | Legacy previous substatus. |

## Inherited columns available on `alm_asset`

These come from parent classes (or are platform system fields) and can be queried directly on `alm_asset`.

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

## Outgoing references from `alm_asset` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `model` | `cmdb_model` | `model.display_name` |
| `model_category` | `cmdb_model_category` | `model_category.name` |
| `ci` | `cmdb_ci` | `ci.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `owned_by` | `sys_user` | `owned_by.name` |
| `managed_by` | `sys_user` | `managed_by.name` |
| `supported_by` | `sys_user` | `supported_by.name` |
| `support_group` | `sys_user_group` | `support_group.name` |
| `company` | `core_company` | `company.name` |
| `department` | `cmn_department` | `department.name` |
| `location` | `cmn_location` | `location.name` |
| `stockroom` | `alm_stockroom` | `stockroom.?` |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `vendor` | `core_company` | `vendor.name` |
| `request_line` | `sc_req_item` | `request_line.number` |
| `depreciation` | `cmn_depreciation` | `depreciation.?` |
| `parent` | `alm_asset` | `parent.display_name` |
| `reserved_for` | `sys_user` | `reserved_for.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `alm_asset` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `parent` | `alm_asset` |
| `cmdb_ci` | `asset` | `alm_asset` |

## Related tables and join paths

- `cmdb_ci` — via this.ci -> cmdb_ci. Linked CI (CI.asset points back)
- `cmdb_model` — via this.model -> cmdb_model. Product model
- `cmdb_model_category` — via this.model_category -> cmdb_model_category. Class mapping
- `sys_user` — via assigned_to / owned_by / managed_by / supported_by -> sys_user. People
- `cmn_cost_center` — via this.cost_center -> cmn_cost_center. Financial owner
- `alm_hardware` — via alm_hardware extends this. Hardware assets

## Notes for models

- Asset and CI are TWO records. alm_asset.ci points to the cmdb_ci row and the CI points back through its asset reference. Creating an asset normally creates the CI (CI value based on model, and on serial number when the model category maps to a CI class) and vice versa.
- Fields synchronised both ways between asset and CI (docs, Asset and CI management): asset tag, assigned, assigned to, checked in/out, company, cost center, delivery date, department, due, due in, GL account, install date, invoice number, justification, lease id, location, managed by, model (model_id on the CI), order date, order received, ordered, owned by, PO number, purchase date, purchased, serial number, support group, supported by, vendor, warranty expiration. Cost is asset -> CI only (informational on the CI). Custom mappings: Asset > Administration > Asset-CI Field Mapping; fields that exist only on a subclass such as alm_hardware cannot be mapped.
- State sync: the asset State/Substate (columns install_status/substatus) map to the CI Install Status (non-hardware CIs) or CI Hardware Status + substatus (hardware CIs). Mapping is logical, not one-to-one; docs example: hardware asset In stock / Pending disposal -> CI In Disposition with no substatus. Mapping tables per the CSDM docs: alm_asset_ci_state_mapping and alm_hardware_state_mapping (admin UI: Asset-CI Install Status Mapping / Hardware Status Mapping; out-of-the-box rows are hidden by default).
- CI Install Status and Hardware Status are independent; if both change on a hardware CI the Hardware Status change drives the asset. Install-status sync for hardware is asset -> CI only; non-hardware CI classes sync both ways. Do not use CI substatus on hardware CIs.
- Retired is kept consistent between CI Operational Status and CI Status/Hardware Status in the base system.
- With CSDM lifecycle migration on (csdm.lifecycle.migration.activated), sync uses legacy state/substatus when csdm.lifecycle.sync.between.ci.and.asset.activated is false (default) and the lifecycle stage/status pair directly when true. Docs mapping: Ordered -> Plan/Design; In Stock to In Use -> Build/Deploy; In Use/In Maintenance -> Consume/Operate; Pending Disposal/Disposed -> Retire. Example: asset In use -> stage Operational / status In use; CI Installed / In use.
- People fields differ: assigned_to = user (cleared when state leaves In use), owned_by = financial owner, managed_by = maintainer, supported_by = support contact.
- Cost center authority: the asset cost_center is the financial owner of the asset and syncs with the CI cost_center; user/group/department cost centers are separate and not synced to assets (inferred).
- Quantity > 1 means a group-managed asset (consumables, pre-allocated): asset tag and serial number stay empty.
- display_name is built from asset tag and model. For OT assets sync also uses mac_addr and ot_entity; CI name from an asset is "<serial or MAC> - <model name>".
- State labels (Build, On order, In stock, In transit, In use, In maintenance, Retired, Missing) come from the Enterprise Asset docs; stored values are not in any source, so choices carry labels only. Third-party listing types install_status as integer.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/asset-record-fields.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/asset-fields-eam.html
- https://www.servicenow.com/docs/r/it-asset-management/asset-management/c_ManagingAssets.html
- https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIFieldsMapping.html
- https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIHardwareStatusMapping.html
- https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIInstallStatusMapping.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/asset-ci-sync-ot-assets.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/cmdb-asset-CI-IBI-sync-options.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecycle-map-csdm-to-asset.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-life-cycle-standard-values.html
- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/model-hierarchy.html
