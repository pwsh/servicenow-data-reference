---
plugin: grc-profile-dependencies
title: "GRC: GRC Profile Dependencies"
plugin_id: "com.snc.grc_profile_dep"
kind: plugin
labels: ["Planned Task", "Planned Task_v2", "GRC Profile Dependencies"]
export: instance-grc
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# GRC: GRC Profile Dependencies: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [grc-profile-dependencies.md](grc-profile-dependencies.md).

## Planned Task

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`planned_task`](../tables/planned_task.md) | Planned Task | [`task`](../tables/task.md) | 57 | `end_date_derived_from`→[`planned_task`](../tables/planned_task.md), `model_id`→[`cmdb_model`](../tables/cmdb_model.md), `orig_sys_id`→[`planned_task`](../tables/planned_task.md), `orig_top_task_id`→[`planned_task`](../tables/planned_task.md), `relation_applied`→`planned_task_rel_planned_task`, `software_model`→[`cmdb_software_product_model`](../tables/cmdb_software_product_model.md), `start_date_derived_from`→[`planned_task`](../tables/planned_task.md), `sub_tree_root`→[`planned_task`](../tables/planned_task.md), `top_portfolio`→[`pm_portfolio`](../tables/pm_portfolio.md), `top_program`→`pm_program`, `top_task`→[`planned_task`](../tables/planned_task.md) | Planned Task, extends task. Adds time, effort, cost, WBS, milestone, critical-path and dependency fields for planned work arranged in a tree. Dates and percent complete of a parent are rolled up from its children by business rules. |
| `planned_task_baseline` | Baseline |  | 15 | `partition`→`sn_spm_ewd_partition`, `plan`→`itfm_plan_versions`, `top_task`→[`planned_task`](../tables/planned_task.md) |  |
| `planned_task_baseline_item` | Schedule Baseline |  | 11 | `baseline`→`planned_task_baseline`, `partition`→`sn_spm_ewd_partition`, `task`→[`planned_task`](../tables/planned_task.md) |  |
| `planned_task_rel_planned_task` | Planned Task Relationship | `task_rel_task` | 10 | `child_top_task`→[`planned_task`](../tables/planned_task.md), `orig_sys_id`→`planned_task_rel_planned_task`, `parent_top_task`→[`planned_task`](../tables/planned_task.md) |  |

## Planned Task_v2

11 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `planned_task_custom_console` | Portal board |  | 27 | `owner`→[`sys_user`](../tables/sys_user.md), `pinned_by`→[`sys_user`](../tables/sys_user.md), `widget_pref`→`planned_task_custom_console_widget` |  |
| `planned_task_custom_console_widget` | Portal board widget | [`sys_metadata`](../tables/sys_metadata.md) | 20 | `parent`→`planned_task_custom_console_widget` |  |
| `planned_task_notification` | Planned Task Notification |  | 17 | `relation_applied`→`planned_task_rel_planned_task`, `shadow_task`→[`planned_task`](../tables/planned_task.md), `source`→[`planned_task`](../tables/planned_task.md), `task`→[`planned_task`](../tables/planned_task.md), `task_top_task`→[`planned_task`](../tables/planned_task.md) |  |
| `planned_task_recalculation_exclusions` | Planned Task Recalculation Exclusions | [`sys_metadata`](../tables/sys_metadata.md) | 1 |  |  |
| `planned_task_rollup` | Planned Task Rollup | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `pm_console` | Planning Console | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `child_tables`→[`sys_db_object`](../tables/sys_db_object.md) |  |
| `pm_console_column` | Planning Console Column | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `pm_console_display_column`→`pm_console_display_column`, `pm_console_table`→`pm_console_table`, `sys_overrides`→`pm_console_column` |  |
| `pm_console_column_advanced` | Planning Console Column Advanced | [`sys_metadata`](../tables/sys_metadata.md) | 14 | `pm_console_column`→`pm_console_column`, `sys_overrides`→`pm_console_column_advanced` |  |
| `pm_console_dependencies` | Planning Console Dependency | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `pm_console_display_column`→`pm_console_display_column`, `pm_console_table`→`pm_console_table` |  |
| `pm_console_display_column` | Planning Console Display Column | [`sys_metadata`](../tables/sys_metadata.md) | 17 | `header`→`pm_console_display_column`, `pm_console`→`pm_console`, `sys_overrides`→`pm_console_display_column` |  |
| `pm_console_table` | Planning Console Table | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `pm_console`→`pm_console`, `sys_overrides`→`pm_console_table` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
