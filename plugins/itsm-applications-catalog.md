---
plugin: itsm-applications
title: "SOW ITSM Advanced Applications"
plugin_id: "sn_sow_itsm_adv_ct"
kind: store_app
labels: ["SOW ITSM Advanced Applications", "Skills Management", "Walk-up Experience", "Global"]
export: instance-itsm
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# SOW ITSM Advanced Applications: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [itsm-applications.md](itsm-applications.md).

## Global

8 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_devops_processed_inbound_event0000` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0001` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0002` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0003` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0004` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0005` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0006` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_processed_inbound_event0007` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `event_domain`→[`sys_user_group`](../tables/sys_user_group.md), `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
