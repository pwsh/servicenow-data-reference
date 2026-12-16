---
plugin: security-incident-response-dependencies
title: "Security Incident Response Dependencies"
plugin_id: "com.snc.si_dep"
kind: plugin
labels: ["Service Management Core", "Geolocation", "Appointment Booking", "Column Level Encryption", "Managed documents", "Security Incident Response Dependencies", "Security Support Core"]
export: instance-sir
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Security Incident Response Dependencies: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [security-incident-response-dependencies.md](security-incident-response-dependencies.md).

## Managed documents

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `clm_m2m_contract_document` | Contract |  | 7 | `contract`→[`ast_contract`](../tables/ast_contract.md), `document`→`dms_document` |  |

## Security Support Core

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_sec_core_integration_item` | Security Integration Item | [`sys_metadata`](../tables/sys_metadata.md) | 18 | `capabilities`→`sn_sec_cmn_integration_capability`, `categories`→`sn_sec_core_integration_item_category`, `parent`→`sn_sec_core_integration_item` | Security Support Core: one row per security integration item (a configured connection or data feed used by Security Operations apps). Outside the export scope; listed from the catalog. |
| `sn_sec_core_integration_item_category` | Integration Item Category |  | 7 |  | Security Support Core: categories that group integration items. Outside the export scope; listed from the catalog. |
| `sn_sec_core_integration_item_config` | Integration Item Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `integration`→`sn_sec_core_integration_item` | Security Support Core: configuration values for an integration item. Outside the export scope; listed from the catalog. |

## Service Management Core

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sf_sm_flow` | Service Management Flow | `sf_state_flow` | 1 | `derived_from`→`sf_state_flow` |  |
| `sf_sm_order` | Service Order Flow | `sf_sm_flow` | 21 |  |  |
| `sf_sm_task` | Service Task Flow | `sf_sm_flow` | 21 |  |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
