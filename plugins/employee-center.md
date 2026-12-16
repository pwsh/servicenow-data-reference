---
plugin: employee-center
title: "Employee Center Pro and Content Publishing"
plugin_id: "com.sn_ex_employee_center_pro"
kind: plugin
labels: ["Employee Center Pro", "Employee Center", "Employee Center Core", "Content Publishing", "Content Experiences", "Content Engagement for Employee Center Pro"]
export: instance-hr
release: brazil
doc_type: plugin
---

# Employee Center Pro and Content Publishing

The employee portal and the tools for publishing news, campaigns and events in it. It came with HR Lifecycle Events. Listed here by table only.

## What it adds

- Portal content, audiences and schedules.
- Campaigns, views, reactions and comments.
- Content and feedback tasks (children of task).

## Install and dependencies

- Name: Employee Center Pro and Content Publishing (`com.sn_ex_employee_center_pro`)
- Kind: plugin
- Checked in export `instance-hr`. The installer recorded: HR Service Delivery (core, Employee Relations, Lifecycle Events), Performance Analytics Premium, CSDM Activation, AIOps Experience and Cloud Discovery Workspace.
- Packages (`sys_package` names used in `plugin` tags): Employee Center Pro, Employee Center, Employee Center Core, Content Publishing, Content Experiences, Content Engagement for Employee Center Pro

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- 28 content records are present. There are no campaigns, views or comments.

> **Inventory caveat for `instance-hr`:** Several plugins and store apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| `sn_cd_task` | Content Task | [`task`](../tables/task.md) | no | Work on a piece of content. |
| `sn_ex_sp_pro_feedback_task` | Feedback Task | [`task`](../tables/task.md) | no | Follow-up on employee feedback. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [employee-center-catalog.md](employee-center-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Content Engagement for Employee Center Pro | 6 | 59 |  |
| Content Experiences | 9 | 172 |  |
| Content Publishing | 39 | 422 |  |
| Employee Center | 4 | 30 |  |
| Employee Center Core | 11 | 77 |  |
| Employee Center Pro | 9 | 117 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_ex_sp_pro_feedback_record_id` | Feedback record | string |  | Sys_id of the record that received portal feedback. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_ex_sp_pro_feedback_table` | Feedback table | table_name |  | Table name of the record that received portal feedback. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_ex_sp_pro_portal` | Portal | reference | `sp_portal` | Portal where the feedback was given. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_ex_sp_pro_portal_page` | Portal page | reference | `sp_page` | Portal page where the feedback was given. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_ex_sp_pro_portal_page_params` | Portal page params | simple_name_values |  | Technical page parameters of the feedback. |
| [`asmt_metric_result`](../tables/asmt_metric_result.md) | `sn_ex_sp_pro_feedback_comment` | Feedback comment | string |  | Comment given with portal feedback. |
| [`asmt_metric_result`](../tables/asmt_metric_result.md) | `sn_ex_sp_pro_scaled_value` | Scaled value | decimal |  | Scaled value for portal feedback only. Otherwise use scaled_value. |
| [`asmt_metric_result`](../tables/asmt_metric_result.md) | `sn_ex_sp_pro_topic` | Topic | reference | `topic` | Topic the portal feedback is about. |

## Choices added

### `sn_ex_sp_pro_feedback_task.state`

| Value | Label |
|---|---|
| `1` | Open |
| `2` | Skipped |
| `3` | Completed |

## Columns of the new tables

### `sn_cd_task` Content Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `campaign_item_user` | Targeted content | reference | `sn_ca_campaign_item_user` | Targeted content |
| `content_todo` | To-do content | reference | `sn_cd_content_todo` | To-do content |
| `created_from_campaign_content` | Created from campaign content | reference | `sn_ca_campaign_item` | Created from campaign content |
| `created_from_scheduled_content` | Created from scheduled content | reference | `sn_cd_content_visibility` | Created from scheduled content |

### `sn_ex_sp_pro_feedback_task` Feedback Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `assessment_response` | Assessment response | reference | `asmt_assessment_instance_question` | Assessment response |
| `feedback_definition` | Feedback definition | reference | `sn_ex_sp_pro_feedback_definition` | Feedback definition |
| `feedback_provided_by` | Feedback provided by | reference | [`sys_user`](../tables/sys_user.md) | Feedback provided by |
| `resolution_note` | Resolution note | string |  | Resolution note |

## Notes for models

- These tables describe portal content. Requests that employees submit are in sc_req_item, incident or sn_hr_core_case.

## Sources

- none listed
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
