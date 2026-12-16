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
- Display field: `display_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `alm_hardware`, `alm_license`

## Columns defined on `alm_asset`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `asset_tag` | Asset tag | string |  | instance | Organisation tag used to track the asset. |
| `display_name` | Display name | string |  | instance | Auto-generated from asset tag and model. |
| `serial_number` | Serial number | string |  | instance | Serial number; empty when quantity > 1. |
| `model` | Model | reference | `cmdb_model` | instance | Product model. |
| `model_category` | Model category | reference | `cmdb_model_category` | instance | Grouping that decides asset/CI class mapping. |
| `ci` | Configuration Item | reference | `cmdb_ci` | instance | The linked CI. |
| `quantity` | Quantity | integer |  | instance | Number of items represented; >1 means group-managed. |
| `install_status` | State | integer (choice) |  | instance | Asset state; column name install_status, label State. Third-party listing types it as integer choice. Choice labels per docs: Build, On order, In stock, In transit, In use, In maintenance, Retired, Missing. Stored values not documented. |
| `substatus` | Substate | string (choice) |  | instance | Substate; options depend on state (Retired has Disposed, Sold, Donated, Vendor credit). |
| `assigned_to` | Assigned to | reference | `sys_user` | instance | User who uses the item; shown for In use and cleared on moving to On order/In stock/In transit. |
| `owned_by` | Owned by | reference | `sys_user` | instance | Financial owner. |
| `managed_by` | Managed by | reference | `sys_user` | instance | Person who maintains the asset. |
| `supported_by` | Supported by | reference | `sys_user` | instance | Person managing support/contract. |
| `support_group` | Support group | reference | `sys_user_group` | instance | Group supporting the asset. |
| `company` | Company | reference | `core_company` | instance | Owning company. |
| `department` | Department | reference | `cmn_department` | instance | Owning department. |
| `location` | Location | reference | `cmn_location` | instance | Current physical location (place, floor, building or campus). |
| `stockroom` | Stockroom | reference | `alm_stockroom` | instance | Stockroom holding the asset when in stock or build. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | instance | Cost center financially responsible; synced with the CI. |
| `cost` | Cost | currency |  | instance | Purchase price. |
| `gl_account` | GL account | string |  | instance | General ledger account. |
| `po_number` | PO number | string |  | instance | Purchase order number. |
| `invoice_number` | Invoice number | string |  | instance | Invoice number. |
| `vendor` | Vendor | reference | `core_company` | instance | Vendor the asset was bought from. |
| `request_line` | Request line | reference | `sc_req_item` | instance | Requested item the asset came from. |
| `acquisition_method` | Acquisition method | string (choice) |  | instance | How acquired; base choices Purchase, Lease, Rental, Bring Your Own Asset, Loan (EAM adds RMA Replacement). Choice labels per docs: Purchase, Lease, Rental, Loan. Stored values not documented. |
| `expenditure_type` | Expenditure type | string (choice) |  | instance | Capex or Opex. |
| `purchase_date` | Purchased | glide_date |  | instance | Purchase date. |
| `order_date` | Ordered | glide_date_time |  | instance | Date ordered. |
| `delivery_date` | Order received | glide_date_time |  | instance | Delivery date. |
| `install_date` | Installed | glide_date_time |  | instance | Install date. |
| `assigned` | Assigned | glide_date_time |  | instance | When assigned to a user. |
| `warranty_expiration` | Warranty expiration | glide_date |  | instance | Warranty end date. |
| `depreciation` | Depreciation | reference | `cmdb_depreciation` | instance | Depreciation method (declining balance or straight line in base). |
| `salvage_value` | Salvage value | currency |  | instance | Estimated end-of-life value. |
| `depreciated_amount` | Depreciated amount | currency |  | instance | Amount depreciated. |
| `residual` | Residual value | currency |  | instance | Residual value. |
| `residual_date` | Residual date | glide_date |  | instance | Date residual value computed. |
| `retirement_date` | Scheduled retirement | glide_date |  | instance | Scheduled retirement date. |
| `retired` | Retired date | glide_date |  | instance | Actual retirement date. |
| `disposal_reason` | Disposal reason | string |  | instance | Why retired. |
| `resale_price` | Resale price | price |  | instance | Value on retirement. |
| `beneficiary` | Beneficiary | reference | `core_company` | instance | Receiver of the asset on retirement. |
| `parent` | Parent | reference | `alm_asset` | instance | Parent asset; child assignment/state then follow the parent. |
| `reserved_for` | Reserved for | reference | `sys_user` | instance | User the asset is reserved for. |
| `pre_allocated` | Pre-allocated | boolean |  | instance | Pre-allocated (quantity-based) asset. |
| `lease_id` | Lease contract | string |  | instance | Lease contract id. |
| `justification` | Justification | string (choice) |  | instance | Justification. |
| `comments` | Comments | string |  | instance | Comments. |
| `work_notes` | Work notes | journal_input |  | instance | Work notes. |
| `mac_addr` | MAC address | string |  | instance, plugin: [Expanded Model and Asset Classes](../plugins/discovery.md) | MAC on the asset; used in OT asset/CI sync and the source of the MAC shown on hardware assets. |
| `ot_entity` | OT entity | boolean |  | documented, NOT on base instance | True when the linked CI is an OT entity; irreversible once set. |
| `skip_sync` | Skip sync | boolean |  | instance | Suppresses asset/CI sync for the record. |
| `old_status` | Old status | string |  | instance | Legacy previous status. |
| `old_substatus` | Old substatus | string |  | instance | Legacy previous substatus. |
| `active_to` | Active transfer order | boolean |  | instance | True while an open transfer order is moving the asset between stockrooms. |
| `asset_function` | Asset function | string (choice) |  | instance | How the asset is used, for example as a main device, a second device or a shared one. |
| `checked_in` | Checked in | glide_date_time |  | instance | Last time the asset was returned. |
| `checked_out` | Checked out | glide_date_time |  | instance | Last time the asset was handed out. |
| `depreciation_date` | Depreciation effective date | glide_date_time |  | instance | Date from which depreciation is counted. |
| `due` | Due | glide_date_time |  | instance | When a lent asset must be returned. A past date on an asset still out means overdue. |
| `due_in` | Due in | string (choice) |  | instance | Loan period used to work out the due date. |
| `life_cycle_stage` | Life Cycle Stage | reference | `life_cycle_stage` | instance | Broad CSDM life cycle stage. Read it together with life_cycle_stage_status. |
| `life_cycle_stage_status` | Life Cycle Stage Status | reference | `life_cycle_stage_status` | instance | Detailed CSDM status within the stage. If it is empty, use install_status. |
| `model_component_id` | Model component | reference | `cmdb_m2m_model_component` | instance | Component of a bundled model that this asset stands for (inferred). |
| `product_instance_id` | Product instance identifier | string |  | instance | Identifier of this individual product, as text. |
| `resold_value` | Resold value | currency |  | instance | Money received when the asset was sold on. |
| `account` | Account | reference | `customer_account` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Customer account the asset belongs to. |
| `consumer` | Consumer | reference | `csm_consumer` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Private customer the asset belongs to. |
| `primary_contact` | Primary Contact | reference | `customer_contact` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Main customer contact for the asset. |
| `purchase_line` | Purchase order line | reference | `proc_po_item` | instance, plugin: [Procurement](../plugins/procurement.md) | Order line the asset was bought on. Empty when the asset did not come through Procurement. |
| `receiving_line` | Receiving line | reference | `proc_rec_slip_item` | instance, plugin: [Procurement](../plugins/procurement.md) | Receiving slip line that brought the asset in. Leads to the delivery date and stockroom. |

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

### Choice values for `alm_asset.install_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `2` | On order |
| `6` | In stock |
| `9` | In transit |
| `1` | In use |
| `10` | Consumed |
| `3` | In maintenance |
| `7` | Retired |
| `8` | Missing |
| `11` | Build |

### Choice values for `alm_asset.acquisition_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `purchase` | Purchase |
| `lease` | Lease |
| `rental` | Rental |
| `loan` | Loan |
| `daas` | Device as a Service |

### Choice values for `alm_asset.expenditure_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `capex` | Capex |
| `opex` | Opex |

### Choice values for `alm_asset.justification`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `New employee hire` | New employee hire |
| `Replace in repair` | Replace in repair |
| `Replace stolen` | Replace stolen |
| `Replacement` | Replacement |
| `Stock replenishment` | Stock replenishment |
| `Swap` | Swap |
| `Testing` | Testing |
| `Upgrade` | Upgrade |

### Choice values for `alm_asset.asset_function`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `primary` | Primary |
| `secondary` | Secondary |
| `shared` | Shared |

### Choice values for `alm_asset.due_in`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1 Day` | 1 Day |
| `1 Hour` | 1 Hour |
| `1 Week` | 1 Week |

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
| `depreciation` | `cmdb_depreciation` | `depreciation.?` |
| `beneficiary` | `core_company` | `beneficiary.name` |
| `parent` | `alm_asset` | `parent.display_name` |
| `reserved_for` | `sys_user` | `reserved_for.name` |
| `life_cycle_stage` | `life_cycle_stage` | `life_cycle_stage.?` |
| `life_cycle_stage_status` | `life_cycle_stage_status` | `life_cycle_stage_status.?` |
| `model_component_id` | `cmdb_m2m_model_component` | `model_component_id.?` |
| `account` | `customer_account` | `account.?` |
| `consumer` | `csm_consumer` | `consumer.?` |
| `primary_contact` | `customer_contact` | `primary_contact.?` |
| `purchase_line` | `proc_po_item` | `purchase_line.number` |
| `receiving_line` | `proc_rec_slip_item` | `receiving_line.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `alm_asset` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `parent` | `alm_asset` |
| `asset_task` | `asset` | `alm_asset` |
| `clm_m2m_contract_asset` | `asset` | `alm_asset` |
| `clm_m2m_contract_asset` | `cmn_like_kind_returned_asset` | `alm_asset` |
| `cmdb_ci` | `asset` | `alm_asset` |
| `fm_expense_line` | `asset` | `alm_asset` |
| `sm_order` | `asset` | `alm_asset` |
| `sm_task` | `asset` | `alm_asset` |
| `sn_customerservice_case` | `asset` | `alm_asset` |
| `sn_grc_profile` | `alm_asset` | `alm_asset` |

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

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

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
