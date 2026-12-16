---
plugin: firewall-audits-and-reporting
title: "Firewall Audits and Reporting"
plugin_id: "sn_disco_firewall"
kind: store_app
labels: ["Firewall Audits and Reporting"]
export: instance-planning
release: brazil
doc_type: plugin
---

# Firewall Audits and Reporting

Reads firewall devices and rules from Palo Alto Panorama and Fortinet FortiManager, and handles requests for new rules and regular rule reviews. Network security teams and auditors use it.

## What it adds

- Rule requests with one configuration record per requested rule, and child tables per vendor.
- Audit requests, audit response tasks and a decision per rule.
- Link tables that connect rules with requests and audits.
- Address, service and zone objects from the firewall managers.

## Install and dependencies

- Name: Firewall Audits and Reporting (`sn_disco_firewall`)
- Kind: store_app, version 3.0.0
- Checked in export `instance-planning`.
- Packages (`sys_package` names used in `plugin` tags): Firewall Audits and Reporting
- Requires:
  - CMDB CI Class Models, which owns the firewall classes
  - Discovery, to read the firewall managers

## License

A store app. A paid subscription is normally needed in production (inferred, not checked in the docs). It installed on the developer instance.

## On the developer instance (PDI)

- Installed with the demo data option on 2026-12-16, but all its tables and the firewall CI classes are empty.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md) | One request for firewall rules. | Users in the service catalog. |
| `sn_disco_firewall_rule_config` | One requested rule within a request. | Created with the request. |
| [`sn_disco_firewall_audit_request`](../tables/sn_disco_firewall_audit_request.md) | One review of firewall rules for a period. | Firewall administrators. |
| `sn_disco_firewall_audit_response_task` | One review task for a reviewer. | Created from the audit request. |
| [`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) | One firewall rule. The class belongs to the CMDB CI Class Models app. | Discovery, through the firewall manager. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_disco_firewall_audit_request`](../tables/sn_disco_firewall_audit_request.md) | Firewall Audit Request | [`task`](../tables/task.md) | yes | A request to review firewall rules for a period. |
| [`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md) | Firewall Rule Task | [`task`](../tables/task.md) | yes | A request for one or more firewall rules, usually from the service catalog. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [firewall-audits-and-reporting-catalog.md](firewall-audits-and-reporting-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Firewall Audits and Reporting | 22 | 164 | [`sn_disco_firewall_audit_request`](../tables/sn_disco_firewall_audit_request.md), [`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md) |

## Columns added to existing tables

_None found._

## Choices added

_None found._

## Columns of the new tables

### [`sn_disco_firewall_audit_request`](../tables/sn_disco_firewall_audit_request.md) Firewall Audit Request

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `approver` | Request approver | reference | [`sys_user`](../tables/sys_user.md) | Person who approves or rejects the audit before its tasks are created. |
| `period` | Audit period | string |  | Quarter, half year or full year that the audit covers. Read it together with year. |
| `tags` | Tags | related_tags |  | Tags of the audit request. |
| `year` | Audit year | integer |  | Year of the audit. Whether it is a calendar or fiscal year is not documented here. |

### [`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md) Firewall Rule Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `action` | Action | string |  | Whether the requested rule allows or blocks the traffic. |
| `application` | Application | reference | [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md) | Application that needs the rule. |
| `approval_group` | Approval group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that has to approve the request. |
| `approved_configs` | Approved Configs | integer |  | Number of rule configurations below this task that were approved. |
| `approver` | Approver | reference | [`sys_user`](../tables/sys_user.md) | Person who has to approve the request. |
| `days_of_the_week` | Days of the Week | days_of_week |  | Days on which the rule should apply. |
| `destination_ip` | Destination IP | string |  | Address or range the traffic goes to. |
| `destination_port` | Destination port | string |  | Port or port range the traffic goes to. |
| `dmz` | DMZ | boolean |  | True if the request is marked as concerning the DMZ. Stored with the compliance flags. |
| `end_date` | End Date | glide_date |  | Last day the rule is needed. Use it to find temporary rules due for removal. |
| `end_time` | End Time | glide_time |  | Time of day at which the rule stops applying. |
| `hippa` | HIPAA | boolean |  | True if HIPAA health data rules apply. The column name is misspelled. |
| `nist` | NIST | boolean |  | True if NIST security standards apply. |
| `pci` | PCI | boolean |  | True if PCI payment card rules apply. |
| `previous_firewall_rule_task` | Previous Firewall Rule Task | reference | [`sn_disco_firewall_rule_task`](../tables/sn_disco_firewall_rule_task.md) | Earlier request that this one follows or replaces. |
| `protocol` | Protocol | string |  | Network protocol of the traffic. |
| `rejected_configs` | Rejected Configs | integer |  | Number of rule configurations below this task that were rejected. |
| `requested_for` | Requested for | reference | [`sys_user`](../tables/sys_user.md) | Person who needs the rule. |
| `schedule` | Schedule | string |  | How often the rule applies: daily, weekly or once. |
| `service` | Service | glide_list | [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Business services affected by the rule. A list. |
| `source_ip` | Source IP | string |  | Address or range the traffic comes from. |
| `start_date` | Start Date | glide_date |  | First day the rule is needed. |
| `start_time` | Start Time | glide_time |  | Time of day at which the rule starts to apply. |
| `total_configs` | Total Configs | integer |  | Number of rule configurations below this task. |
| `traffic` | Traffic | string |  | Whether the traffic comes in or goes out. |
| `vendor` | Vendor | string |  | Firewall product that the rule is meant for. |

## Notes for models

- Devices, device groups and rules share the key firewall_manager. A rule has no direct column for a device.
- A rule request and a discovered rule are different records. The link table is filled when the task or change number is written into the rule on the firewall.
- Requests opened before app version 1.12.0 are read-only.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/discovery/firewall-audit-reporting.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/firewall-audit-report-explore.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/firewall-audit-report-config.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/disco-firewall-policies.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/Firewall-audits.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/firewall-requests.html
- https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-fw.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
