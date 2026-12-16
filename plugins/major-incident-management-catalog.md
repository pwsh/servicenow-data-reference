---
plugin: major-incident-management
title: "Major Incident Management"
plugin_id: "com.snc.incident.mim"
kind: plugin
labels: ["Major Incident Management", "Incident Communications Management", "Task Communications Management", "Contact Management", "Universal Task", "Incident Management for Service Operations Workspace"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Major Incident Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [major-incident-management.md](major-incident-management.md).

## Incident Communications Management

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`incident_alert`](../tables/incident_alert.md) | Incident Communication Plan | [`comm_plan`](../tables/comm_plan.md) | 16 | `resolved_by`→[`sys_user`](../tables/sys_user.md), `source_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `source_incident`→[`incident`](../tables/incident.md) | Communication plan of an incident, with facts about the disruption and its resolution. |
| [`incident_alert_task`](../tables/incident_alert_task.md) | Incident Communication Task | [`comm_task`](../tables/comm_task.md) | 2 | `incident_alert`→[`incident_alert`](../tables/incident_alert.md) | One communication step for an incident, such as the first message or a conference call. |

## Major Incident Management

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `major_incident_trigger_rule` | Major Incident Trigger Rule | [`sys_metadata`](../tables/sys_metadata.md) | 7 |  | Rules that mark an incident as a candidate. |

## Task Communications Management

13 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `comm_channel` | Communication Channel |  | 12 | `comm_channel_config`→`comm_channel_config`, `comm_channel_definition`→`comm_channel_definition`, `comm_task`→[`comm_task`](../tables/comm_task.md) | Channel used by a task, with state and last send time. |
| `comm_channel_config` | Communication Channel Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `config_script`→`sys_script_include` |  |
| `comm_channel_def_email` | Communication Channel Definition - Email | `comm_channel_definition` | 2 | `email_client_template`→`sys_email_client_template` |  |
| `comm_channel_definition` | Communication Channel Definition | [`sys_metadata`](../tables/sys_metadata.md) | 2 | `channel`→`comm_channel_config`, `comm_task_definition`→`comm_task_definition` | Templates for channels. |
| `comm_channel_email` | Communication Channel - Email | `comm_channel` | 2 | `email_client_template`→`sys_email_client_template` | Email channel of a task. |
| `comm_contact_definition` | Communication Contact Definition |  | 12 | `comm_plan_definition`→`comm_plan_definition`, `contact_responsibility`→`contact_responsibility`, `csm_consumer`→`csm_consumer`, `recipients_list`→`sn_publications_recipients_list`, `sys_user`→[`sys_user`](../tables/sys_user.md), `sys_user_group`→[`sys_user_group`](../tables/sys_user_group.md) | Recipients set in a template. |
| [`comm_plan`](../tables/comm_plan.md) | Communication Plan |  | 23 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `closed_by`→[`sys_user`](../tables/sys_user.md), `comm_plan_definition`→`comm_plan_definition`, `comm_plan_type`→`comm_plan_type_lookup`, `opened_by`→[`sys_user`](../tables/sys_user.md), `source`→[`task`](../tables/task.md) | General plan for keeping people informed about a task. |
| `comm_plan_definition` | Communication Plan Definition | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `comm_plan_type`→`comm_plan_type_lookup` | Templates for communication plans, with the condition for use. |
| `comm_plan_type_lookup` | Communication Plan Type Lookup | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  | List of plan types. |
| [`comm_task`](../tables/comm_task.md) | Communication Task | [`task`](../tables/task.md) | 7 | `comm_plan`→[`comm_plan`](../tables/comm_plan.md), `comm_task_definition`→`comm_task_definition`, `comm_task_type`→`comm_task_type_lookup` | One piece of communication in a plan, such as the hourly update to managers. |
| `comm_task_definition` | Communication Task Definition | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `comm_plan_definition`→`comm_plan_definition`, `comm_task_type`→`comm_task_type_lookup` | Templates for the tasks in a plan. |
| `comm_task_handler` | Communication Task Handler | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `handler_si`→`sys_script_include` |  |
| `comm_task_type_lookup` | Communication Task Type Lookup | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  | List of communication task types. |

## Universal Task

8 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_uni_task_base_task_config` | Base Task Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `sys_overrides`→`sn_uni_task_base_task_config` |  |
| `sn_uni_task_catalog_task_config` | Catalog Task Configuration | `sn_uni_task_base_task_config` | 1 |  |  |
| `sn_uni_task_config` | Universal Task Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `portal`→`sp_portal`, `sys_overrides`→`sn_uni_task_config` | Settings for universal tasks. |
| `sn_uni_task_dynamic_template_mapping` | Universal Task Dynamic Template Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `template_reference`→`sn_uni_task_template` |  |
| `sn_uni_task_emp_input_task_config` | Employee Input Task Configuration | `sn_uni_task_base_task_config` | 0 |  |  |
| `sn_uni_task_employee_form` | Employee Form | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `survey_form`→[`asmt_metric_type`](../tables/asmt_metric_type.md) |  |
| `sn_uni_task_template` | Universal Task Template | `sys_template` | 1 |  | Templates for universal tasks. |
| `sn_uni_task_universal_task` | Universal Task | [`task`](../tables/task.md) | 9 | `catalog_item`→[`sc_cat_item`](../tables/sc_cat_item.md), `employee_form`→`sn_uni_task_employee_form`, `survey_instance`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `template`→`sn_uni_task_template` | General task for employees. Empty on the checked instance. |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
