---
table: sn_disco_firewall_rule_task
label: "Firewall Rule Task"
extends: task
ancestors: [task]
group: cmdb-network
display_field: number
release: brazil
kind: table
availability: plugin (Firewall Audits and Reporting)
sources:
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/firewall-requests.html
---

# Firewall Rule Task [`sn_disco_firewall_rule_task`]

> **Plugin table:** created by the **[Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md)** plugin; not on a base instance.

**TL;DR:** A request for one or more firewall rules, usually from the service catalog. It shows who asked for a rule, for which application and until when.

- Table name: `sn_disco_firewall_rule_task`  |  Label: Firewall Rule Task  |  Release: Brazil
- Class chain: `sn_disco_firewall_rule_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_disco_firewall_rule_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `action` | Action | string (choice) |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Whether the requested rule allows or blocks the traffic. |
| `application` | Application | reference | `cmdb_ci_appl` | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Application that needs the rule. |
| `approval_group` | Approval group | reference | `sys_user_group` | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Group that has to approve the request. |
| `approved_configs` | Approved Configs | integer |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Number of rule configurations below this task that were approved. |
| `approver` | Approver | reference | `sys_user` | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Person who has to approve the request. |
| `days_of_the_week` | Days of the Week | days_of_week |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Days on which the rule should apply. |
| `destination_ip` | Destination IP | string |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Address or range the traffic goes to. |
| `destination_port` | Destination port | string |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Port or port range the traffic goes to. |
| `dmz` | DMZ | boolean |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | True if the request is marked as concerning the DMZ. Stored with the compliance flags. |
| `end_date` | End Date | glide_date |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Last day the rule is needed. Use it to find temporary rules due for removal. |
| `end_time` | End Time | glide_time |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Time of day at which the rule stops applying. |
| `hippa` | HIPAA | boolean |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | True if HIPAA health data rules apply. The column name is misspelled. |
| `nist` | NIST | boolean |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | True if NIST security standards apply. |
| `pci` | PCI | boolean |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | True if PCI payment card rules apply. |
| `previous_firewall_rule_task` | Previous Firewall Rule Task | reference | `sn_disco_firewall_rule_task` | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Earlier request that this one follows or replaces. |
| `protocol` | Protocol | string (choice) |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Network protocol of the traffic. |
| `rejected_configs` | Rejected Configs | integer |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Number of rule configurations below this task that were rejected. |
| `requested_for` | Requested for | reference | `sys_user` | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Person who needs the rule. |
| `schedule` | Schedule | string (choice) |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | How often the rule applies: daily, weekly or once. |
| `service` | Service | glide_list | `cmdb_ci_service` | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Business services affected by the rule. A list. |
| `source_ip` | Source IP | string |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Address or range the traffic comes from. |
| `start_date` | Start Date | glide_date |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | First day the rule is needed. |
| `start_time` | Start Time | glide_time |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Time of day at which the rule starts to apply. |
| `total_configs` | Total Configs | integer |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Number of rule configurations below this task. |
| `traffic` | Traffic | string (choice) |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Whether the traffic comes in or goes out. |
| `vendor` | Vendor | string (choice) |  | instance, plugin: [Firewall Audits and Reporting](../plugins/firewall-audits-and-reporting.md) | Firewall product that the rule is meant for. |

## Inherited columns available on `sn_disco_firewall_rule_task`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_disco_firewall_rule_task`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `number` | string |  | `task` |
| `short_description` | string |  | `task` |
| `description` | string |  | `task` |
| `state` | integer |  | `task` |
| `active` | boolean |  | `task` |
| `priority` | integer |  | `task` |
| `impact` | integer |  | `task` |
| `urgency` | integer |  | `task` |
| `assignment_group` | reference | `sys_user_group` | `task` |
| `assigned_to` | reference | `sys_user` | `task` |
| `opened_by` | reference | `sys_user` | `task` |
| `opened_at` | glide_date_time |  | `task` |
| `closed_by` | reference | `sys_user` | `task` |
| `closed_at` | glide_date_time |  | `task` |
| `close_notes` | string |  | `task` |
| `cmdb_ci` | reference | `cmdb_ci` | `task` |
| `business_service` | reference | `cmdb_ci_service` | `task` |
| `service_offering` | reference | `service_offering` | `task` |
| `company` | reference | `core_company` | `task` |
| `location` | reference | `cmn_location` | `task` |
| `parent` | reference | `task` | `task` |
| `work_notes` | journal_input |  | `task` |
| `comments` | journal_input |  | `task` |
| `work_notes_list` | glide_list | `sys_user` | `task` |
| `watch_list` | glide_list | `sys_user` | `task` |
| `comments_and_work_notes` | journal_list |  | `task` |
| `approval_history` | journal |  | `task` |
| `approval` | string |  | `task` |
| `due_date` | glide_date_time |  | `task` |
| `expected_start` | glide_date_time |  | `task` |
| `work_start` | glide_date_time |  | `task` |
| `work_end` | glide_date_time |  | `task` |
| `follow_up` | glide_date_time |  | `task` |
| `sla_due` | due_date |  | `task` |
| `made_sla` | boolean |  | `task` |
| `escalation` | integer |  | `task` |
| `time_worked` | timer |  | `task` |
| `contact_type` | string |  | `task` |
| `correlation_id` | string |  | `task` |
| `correlation_display` | string |  | `task` |
| `upon_approval` | string |  | `task` |
| `upon_reject` | string |  | `task` |
| `knowledge` | boolean |  | `task` |
| `reassignment_count` | integer |  | `task` |
| `group_list` | glide_list | `sys_user_group` | `task` |
| `additional_assignee_list` | glide_list | `sys_user` | `task` |
| `business_duration` | glide_duration |  | `task` |
| `calendar_duration` | glide_duration |  | `task` |
| `order` | integer |  | `task` |
| `delivery_plan` | reference | `sc_cat_item_delivery_plan` | `task` |
| `delivery_task` | reference | `sc_cat_item_delivery_task` | `task` |
| `activity_due` | due_date |  | `task` |
| `approval_set` | glide_date_time |  | `task` |
| `user_input` | user_input |  | `task` |
| `wf_activity` | reference | `wf_activity` | `task` |
| `rejection_goto` | reference | `task` | `task` |
| `route_reason` | integer |  | `task` |
| `contract` | reference | `ast_contract` | `task` |
| `task_effective_number` | string |  | `task` |
| `universal_request` | reference | `task` | `task` |
| `skills` | glide_list | `cmn_skill` | `task` |
| `sn_esign_document` | reference | `sys_attachment` | `task` |
| `sn_esign_esignature_configuration` | reference | `sn_esign_configuration` | `task` |
| `sn_hr_le_activity` | reference | `sn_hr_le_activity_base` | `task` |
| `cmdb_ci_business_app` | reference | `cmdb_ci_business_app` | `task` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_disco_firewall_rule_task.action`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `allow` | Allow |
| `block` | Block |

### Choice values for `sn_disco_firewall_rule_task.protocol`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `TCP` | TCP |
| `UDP` | UDP |

### Choice values for `sn_disco_firewall_rule_task.schedule`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `daily` | Daily |
| `weekly` | Weekly |
| `non_recurring` | Non-Recurring |

### Choice values for `sn_disco_firewall_rule_task.traffic`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Inbound` | Inbound |
| `Outbound` | Outbound |

### Choice values for `sn_disco_firewall_rule_task.vendor`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `panorama` | Panorama |
| `forti_manager` | FortiManager |

## Outgoing references from `sn_disco_firewall_rule_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `application` | `cmdb_ci_appl` | `application.name` |
| `approval_group` | `sys_user_group` | `approval_group.name` |
| `approver` | `sys_user` | `approver.name` |
| `previous_firewall_rule_task` | `sn_disco_firewall_rule_task` | `previous_firewall_rule_task.number` |
| `requested_for` | `sys_user` | `requested_for.name` |
| `service` | `cmdb_ci_service` | comma-separated sys_ids; split then join |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `business_service` | `cmdb_ci_service` | `business_service.name` |
| `service_offering` | `service_offering` | `service_offering.name` |
| `company` | `core_company` | `company.name` |
| `location` | `cmn_location` | `location.name` |
| `parent` | `task` | `parent.number` |
| `work_notes_list` | `sys_user` | comma-separated sys_ids; split then join |
| `watch_list` | `sys_user` | comma-separated sys_ids; split then join |
| `group_list` | `sys_user_group` | comma-separated sys_ids; split then join |
| `additional_assignee_list` | `sys_user` | comma-separated sys_ids; split then join |
| `delivery_plan` | `sc_cat_item_delivery_plan` | `delivery_plan.?` |
| `delivery_task` | `sc_cat_item_delivery_task` | `delivery_task.?` |
| `wf_activity` | `wf_activity` | `wf_activity.?` |
| `rejection_goto` | `task` | `rejection_goto.number` |
| `contract` | `ast_contract` | `contract.vendor_contract` |
| `universal_request` | `task` | `universal_request.number` |
| `skills` | `cmn_skill` | comma-separated sys_ids; split then join |
| `sn_esign_document` | `sys_attachment` | `sn_esign_document.file_name` |
| `sn_esign_esignature_configuration` | `sn_esign_configuration` | `sn_esign_esignature_configuration.?` |
| `sn_hr_le_activity` | `sn_hr_le_activity_base` | `sn_hr_le_activity.?` |
| `cmdb_ci_business_app` | `cmdb_ci_business_app` | `cmdb_ci_business_app.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_disco_firewall_rule_task` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_disco_firewall_rule_task` | `previous_firewall_rule_task` | `sn_disco_firewall_rule_task` |
| `asmt_assessment_instance` | `task_id` | `task` |
| `cmdb_ci_outage` | `task_number` | `task` |
| `cmdb_health_result` | `additional_tasks` | `task` |
| `cmdb_health_result` | `task` | `task` |
| `comm_plan` | `source` | `task` |
| `dmn_demand` | `related_records` | `task` |
| `fm_expense_line` | `task` | `task` |
| `kb_knowledge` | `source` | `task` |
| `problem` | `first_reported_by_task` | `task` |
| `resource_plan` | `task` | `task` |
| `sm_order` | `initiated_from` | `task` |
| `sm_task` | `initiated_from` | `task` |
| `sn_grc_profile` | `task` | `task` |
| `sn_hr_core_case` | `initiated_from` | `task` |
| `sn_hr_core_case` | `transferred_to` | `task` |
| `sn_hr_core_task` | `depends_on` | `task` |
| `sn_si_m2m_task_affected_user` | `task` | `task` |
| `sn_ti_m2m_task_observable` | `task` | `task` |
| `sysapproval_approver` | `sysapproval` | `task` |
| `task` | `parent` | `task` |
| `task` | `rejection_goto` | `task` |
| `task` | `universal_request` | `task` |
| `task_ci` | `task` | `task` |
| `task_cmdb_ci_business_app` | `task` | `task` |
| `task_cmdb_ci_service` | `task` | `task` |
| `task_outage` | `task` | `task` |
| `task_service_offering` | `task` | `task` |
| `task_sla` | `task` | `task` |
| `time_card` | `task` | `task` |

## Related tables and join paths

- `cmdb_ci_firewall_sec_policy` — via sn_disco_firewall_rule_sec_policy_m2m.firewall_rule_task -> sn_disco_firewall_rule_task. Resulting rules, through the link table
- `cmdb_ci_appl` — via sn_disco_firewall_rule_task.application -> cmdb_ci_appl. Application that needs the rule
- `cmdb_ci_service` — via sn_disco_firewall_rule_task.service -> cmdb_ci_service. Affected services (list)
- `sys_user` — via sn_disco_firewall_rule_task.requested_for / approver -> sys_user. People
- `sys_user_group` — via sn_disco_firewall_rule_task.approval_group -> sys_user_group. Approval group
- `task` — via extends task. Number, state, assignment, dates

## Notes for models

- The checked instance has no rows, so nothing here was tested against data.
- State values: 1 Open, 2 Work in Progress, 3 Closed Complete, 4 Closed Incomplete.
- One request can hold several rules. Each is a row in sn_disco_firewall_rule_config with rule_task pointing here. Read addresses and ports from there when total_configs is above 0.
- Since app version 1.12.0 requests are stored in the vendor child tables sn_disco_firewall_rule_task_panorama and sn_disco_firewall_rule_task_fortinet. Query this parent to get all.
- The resulting rule is linked through sn_disco_firewall_rule_sec_policy_m2m. Discovery fills it when the firewall admin wrote the task or change number into the rule on the firewall.
- When an approved request is closed complete, a change request can be created. No column added by this table holds that change.
- Instance check: plugin: Not on a base instance; created by the Firewall Audits and Reporting plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/discovery/firewall-requests.html
