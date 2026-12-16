---
table: contract_rel_ci
label: "Contract CI"
extends: null
ancestors: []
group: asset
display_field: null
release: brazil
kind: table
availability: plugin (Service Level Management - Contract Management Integration)
sources:
---

# Contract CI [`contract_rel_ci`]

> **Plugin table:** created by the **[Service Level Management - Contract Management Integration](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** Links a contract to a CI that it covers. Part of the integration between contracts and SLAs.

- Table name: `contract_rel_ci`  |  Label: Contract CI  |  Release: Brazil
- Class chain: `contract_rel_ci`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `contract_rel_ci`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `ci_item` | Configuration Item | reference | `cmdb_ci` | instance, plugin: [Service Level Management - Contract Management Integration](../plugins/features-active-by-default.md) | CI covered by the contract. |
| `contract` | Contract | reference | `ast_contract` | instance, plugin: [Service Level Management - Contract Management Integration](../plugins/features-active-by-default.md) | Contract that covers the CI. |

## Inherited columns available on `contract_rel_ci`

These come from parent classes (or are platform system fields) and can be queried directly on `contract_rel_ci`.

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

## Outgoing references from `contract_rel_ci` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `ci_item` | `cmdb_ci` | `ci_item.name` |
| `contract` | `ast_contract` | `contract.vendor_contract` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `ast_contract` — via contract_rel_ci.contract -> ast_contract. Contract
- `cmdb_ci` — via contract_rel_ci.ci_item -> cmdb_ci. Covered CI
- `clm_m2m_contract_asset` — via clm_m2m_contract_asset.contract -> ast_contract. The same idea for assets

## Notes for models

- Two contracts can cover the same CI, and one contract can cover many CIs, so joins can repeat rows on both sides.
- This is only one way to link contracts and CIs. Contracts can also be linked to assets in clm_m2m_contract_asset; from there use alm_asset.ci.
- The table has no dates of its own. Use the state and dates of the contract.
- The checked instance has no rows. An empty result does not prove that CIs have no contract.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

