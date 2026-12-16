---
plugin: firewall-audits-and-reporting
title: "Firewall Audits and Reporting"
plugin_id: "sn_disco_firewall"
kind: store_app
labels: ["Firewall Audits and Reporting"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Firewall Audits and Reporting: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [firewall-audits-and-reporting.md](firewall-audits-and-reporting.md).

## Firewall Audits and Reporting

22 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_disco_firewall_audit_req_sec_pol_m2m` | Firewall Audit Request Security Policy M2M |  | 7 | `firewall_audit_request`→[`sn_disco_firewall_audit_request`](../tables/sn_disco_firewall_audit_request.md), `firewall_sec_policy`→[`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) | Connects an audit request with the rules in scope. |
| [`sn_disco_firewall_audit_request`](../tables/sn_disco_firewall_audit_request.md) | Firewall Audit Request | [`task`](../tables/task.md) | 4 | `approver`→[`sys_user`](../tables/sys_user.md) | A request to review firewall rules for a period. |
| `sn_disco_firewall_audit_response_task` | Firewall Audit Response Task | [`task`](../tables/task.md) | 3 |  | Review task for the people who check the rules. |
| `sn_disco_firewall_audit_task_sec_pol_m2m` | Firewall Audit Task Security Policy M2M |  | 9 | `firewall_audit_task`→`sn_disco_firewall_audit_response_task`, `firewall_sec_policy`→[`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) | Decision per rule: 1 retain without changes, 2 retain with changes, 3 delete. |
| `sn_disco_firewall_fortinet_address_object` | Fortinet Firewall Address Object | `sn_disco_firewall_fortinet_object` | 7 |  |  |
| `sn_disco_firewall_fortinet_addrgrp_object` | Fortinet Firewall Address Group Object | `sn_disco_firewall_fortinet_object` | 3 |  |  |
| `sn_disco_firewall_fortinet_isdb_object` | Fortinet Firewall ISDB Object | `sn_disco_firewall_fortinet_object` | 1 |  |  |
| `sn_disco_firewall_fortinet_object` | Fortinet Firewall Object | `sn_disco_firewall_object` | 2 | `fortimanager`→`cmdb_ci_fortimanager_network_manager`, `parent_adom`→`cmdb_ci_firewall_device_group_fortinet` |  |
| `sn_disco_firewall_fortinet_service_object` | Fortinet Firewall Service Object | `sn_disco_firewall_fortinet_object` | 6 |  |  |
| `sn_disco_firewall_fortinet_servicegrp_object` | Fortinet Firewall Service Group Object | `sn_disco_firewall_fortinet_object` | 3 |  |  |
| `sn_disco_firewall_fortinet_vip_object` | Fortinet Firewall VIP Object | `sn_disco_firewall_fortinet_object` | 7 |  |  |
| `sn_disco_firewall_fortinet_vipgrp_object` | Fortinet Firewall VIP Group Object | `sn_disco_firewall_fortinet_object` | 3 |  |  |
| `sn_disco_firewall_object` | Firewall Object |  | 10 |  | Parent of the Fortinet address and service objects. |
| `sn_disco_firewall_panorama_address_object` | Panorama Firewall Address Object |  | 13 | `device_group`→`cmdb_ci_firewall_device_group_panorama`, `firewall_manager`→`cmdb_ci_firewall_manager_panorama` | Named address in Panorama. Use it to turn object names into IP addresses. |
| `sn_disco_firewall_panorama_service_object` | Panorama Firewall Service Object |  | 14 | `device_group`→`cmdb_ci_firewall_device_group_panorama`, `firewall_manager`→`cmdb_ci_firewall_manager_panorama` | Named service in Panorama. |
| `sn_disco_firewall_panorama_zones` | Panorama Firewall Zone |  | 8 | `firewall_manager`→`cmdb_ci_firewall_manager_panorama` | Security zones in Panorama. |
| `sn_disco_firewall_policy_object_m2m` | Firewall Policy Object M2M |  | 9 | `firewall_object`→`sn_disco_firewall_object`, `firewall_policy`→[`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) | Connects a rule with the objects it uses. |
| `sn_disco_firewall_rule_config` | Firewall Rule Config | [`task`](../tables/task.md) | 14 | `rule_task`→[`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md) | One requested rule with addresses, ports, risk level and compliance result. rule_task points to the request. |
| `sn_disco_firewall_rule_sec_policy_m2m` | Firewall Rule Task Security Policy M2M |  | 7 | `firewall_rule_task`→[`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md), `firewall_sec_policy`→[`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) | Connects a rule request with the rule on the firewall. |
| [`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md) | Firewall Rule Task | [`task`](../tables/task.md) | 26 | `application`→[`cmdb_ci_appl`](../tables/cmdb_ci_appl.md), `approval_group`→[`sys_user_group`](../tables/sys_user_group.md), `approver`→[`sys_user`](../tables/sys_user.md), `previous_firewall_rule_task`→[`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md), `requested_for`→[`sys_user`](../tables/sys_user.md), `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) | A request for one or more firewall rules, usually from the service catalog. |
| `sn_disco_firewall_rule_task_fortinet` | Firewall Rule Task - Fortinet | [`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md) | 5 | `adom`→`cmdb_ci_firewall_device_group_fortinet`, `policy_package`→`cmdb_ci_fortinet_firewall_policy_pkg`, `service_object`→`sn_disco_firewall_fortinet_service_object` | Rule requests for Fortinet, with interfaces and policy package. |
| `sn_disco_firewall_rule_task_panorama` | Firewall Rule Task - Panorama | [`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md) | 3 | `destination_zone`→`sn_disco_firewall_panorama_zones`, `device_group`→`cmdb_ci_firewall_device_group`, `source_zone`→`sn_disco_firewall_panorama_zones` | Rule requests for Palo Alto Panorama, with zones and device group. |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
