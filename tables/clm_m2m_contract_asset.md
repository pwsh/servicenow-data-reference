---
table: clm_m2m_contract_asset
label: "Asset Covered"
extends: null
ancestors: []
group: asset
display_field: null
release: brazil
kind: table
availability: plugin (Contract Management)
sources:
---

# Asset Covered [`clm_m2m_contract_asset`]

> **Plugin table:** created by the **[Contract Management](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** Links a contract to an asset it covers, with the dates on which the asset was added and removed. Used for leases, warranties and maintenance.

- Table name: `clm_m2m_contract_asset`  |  Label: Asset Covered  |  Release: Brazil
- Class chain: `clm_m2m_contract_asset`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `clm_m2m_contract_asset`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `added` | Date added | glide_date |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Day the asset came under the contract. |
| `asset` | Asset | reference | `alm_asset` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Covered asset. |
| `cmn_buyout_amount` | Buyout amount | currency |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Price for buying the leased asset. |
| `cmn_buyout_confirmation` | Buyout confirmation | string |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Reference for the confirmed buyout, as text. |
| `cmn_buyout_date` | Buyout date | glide_date |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Day the leased asset was bought. |
| `cmn_extension_confirmation` | Extension confirmation | string |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Reference for the confirmed lease extension, as text. |
| `cmn_extension_cost` | Extension cost | currency |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Cost of extending the lease for this asset. |
| `cmn_extension_end_date` | Extension end date | glide_date |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Last day of the lease extension. |
| `cmn_extension_start_date` | Extension start date | glide_date |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | First day of the lease extension. |
| `cmn_flow_context` | Flow context | reference | `sys_flow_context` | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Technical link to the automation that handles the row. |
| `cmn_lease_action` | Lease action | string |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | What is done with the asset when the lease ends. |
| `cmn_lease_extension_contract` | Extension contract | reference | `ast_contract` | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Contract that covers the extension. |
| `cmn_lease_settlement` | Settlement | string |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | How the lease was settled. |
| `cmn_lease_settlement_amount` | Settlement amount | currency |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Amount paid to settle the lease. |
| `cmn_like_kind_returned_asset` | Like-kind returned asset | reference | `alm_asset` | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Similar asset returned in place of this one (inferred from the label). |
| `cmn_return_confirmation` | Return confirmation | string |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Reference for the confirmed return, as text. |
| `contract` | Contract | reference | `ast_contract` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Contract that covers the asset. |
| `current_task` | Current task | reference | `asset_task` | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Asset task now open for this link. |
| `removed` | Date removed | glide_date |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Day the asset left the contract. Empty while it is covered. |
| `renewal_cost` | Renewal cost | currency |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Cost of renewing the contract for this asset. |
| `return_confirmation_number` | Return confirmation number | string |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Number that confirms the return. |
| `stage` | Stage | workflow |  | instance, inactive, plugin: [Asset Management Common](../plugins/software-asset-management.md) | Technical step in the process for this asset. |

## Inherited columns available on `clm_m2m_contract_asset`

These come from parent classes (or are platform system fields) and can be queried directly on `clm_m2m_contract_asset`.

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

## Outgoing references from `clm_m2m_contract_asset` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `asset` | `alm_asset` | `asset.display_name` |
| `cmn_flow_context` | `sys_flow_context` | `cmn_flow_context.?` |
| `cmn_lease_extension_contract` | `ast_contract` | `cmn_lease_extension_contract.vendor_contract` |
| `cmn_like_kind_returned_asset` | `alm_asset` | `cmn_like_kind_returned_asset.display_name` |
| `contract` | `ast_contract` | `contract.vendor_contract` |
| `current_task` | `asset_task` | `current_task.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `ast_contract` — via clm_m2m_contract_asset.contract -> ast_contract. Contract
- `alm_asset` — via clm_m2m_contract_asset.asset -> alm_asset. Covered asset
- `contract_rel_ci` — via contract_rel_ci.contract -> ast_contract. The same idea for CIs

## Notes for models

- Assets covered today: removed is empty or in the future (inferred).
- One asset can be under several contracts, and one contract can cover many assets. Total the contract value before this join.
- To reach the CI go from asset to alm_asset.ci.
- Columns that start with cmn_ describe what happens to a leased asset at the end of the lease: buyout, extension or return. They are empty for other contracts (inferred).
- CIs can also be linked directly in contract_rel_ci.
- No docs page about this table was read. The text rests on names, types and references.
- The row count was not read on the checked instance.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

