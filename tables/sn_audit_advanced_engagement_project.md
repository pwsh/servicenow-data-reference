---
table: sn_audit_advanced_engagement_project
label: "Engagement Project"
extends: pm_project
ancestors: [pm_project]
group: portfolio
display_field: null
release: brazil
kind: table
availability: plugin (GRC: Advanced Audit)
sources:
---

# Engagement Project [`sn_audit_advanced_engagement_project`]

> **Plugin table:** created by the **[GRC: Advanced Audit](../plugins/grc-audit-management.md)** plugin; not on a base instance.

**TL;DR:** An audit engagement kept as a project. It adds the audit plan and the objectives to the project columns.

- Table name: `sn_audit_advanced_engagement_project`  |  Label: Engagement Project  |  Release: Brazil
- Class chain: `sn_audit_advanced_engagement_project` → `pm_project`
- Display field: `None` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_audit_advanced_engagement_project`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `objectives` | Objectives | string |  | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | What the audit engagement should find out. |
| `plan` | Plan | reference | `sn_audit_advanced_plan` | instance, plugin: [GRC: Advanced Audit](../plugins/grc-audit-management.md) | Audit plan the engagement belongs to. |

## Inherited columns available on `sn_audit_advanced_engagement_project`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_audit_advanced_engagement_project`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `apm_idea_action` | reference | `apm_idea_action` | `pm_project` |
| `approved_end_date` | glide_date_time |  | `pm_project` |
| `approved_start_date` | glide_date_time |  | `pm_project` |
| `assumptions` | html |  | `pm_project` |
| `attr_based_planning` | boolean |  | `pm_project` |
| `auto_save` | boolean |  | `pm_project` |
| `barriers` | html |  | `pm_project` |
| `business_applications` | glide_list | `cmdb_ci_business_app` | `pm_project` |
| `business_capabilities` | glide_list | `cmdb_ci_business_capability` | `pm_project` |
| `business_case` | html |  | `pm_project` |
| `business_unit` | reference | `business_unit` | `pm_project` |
| `capex_estimate_to_completion` | currency |  | `pm_project` |
| `capex_forecast_cost` | currency |  | `pm_project` |
| `demand` | reference | `dmn_demand` | `pm_project` |
| `department` | reference | `cmn_department` | `pm_project` |
| `discount_rate` | decimal |  | `pm_project` |
| `enablers` | html |  | `pm_project` |
| `estimate_to_completion` | currency |  | `pm_project` |
| `execution_type` | string |  | `pm_project` |
| `expense_type` | string |  | `pm_project` |
| `forecast_cost` | currency |  | `pm_project` |
| `goal` | reference | `goal` | `pm_project` |
| `goals` | glide_list | `goal` | `pm_project` |
| `group_resource_assignee` | glide_list | `sys_user_group` | `pm_project` |
| `impacted_business_units` | glide_list | `business_unit` | `pm_project` |
| `in_scope` | html |  | `pm_project` |
| `investment_class` | string |  | `pm_project` |
| `investment_type` | string |  | `pm_project` |
| `irr_value` | decimal |  | `pm_project` |
| `marked_for_delete` | boolean |  | `pm_project` |
| `npv_value` | currency |  | `pm_project` |
| `opex_estimate_to_completion` | currency |  | `pm_project` |
| `opex_forecast_cost` | currency |  | `pm_project` |
| `out_of_scope` | html |  | `pm_project` |
| `partition` | reference | `sn_spm_ewd_partition` | `pm_project` |
| `phase` | string |  | `pm_project` |
| `primary_goal` | reference | `sn_gf_goal` | `pm_project` |
| `primary_portfolio` | reference | `pm_portfolio` | `pm_project` |
| `primary_program` | reference | `pm_program` | `pm_project` |
| `proj_dynamic_category` | reference | `dynamic_category` | `pm_project` |
| `proj_type` | reference | `project_type` | `pm_project` |
| `proj_type_fields` | dynamic_attribute_store |  | `pm_project` |
| `project_manager` | reference | `sys_user` | `pm_project` |
| `project_schedule_date_format` | string |  | `pm_project` |
| `project_type` | string |  | `pm_project` |
| `rate_model` | reference | `rate_model` | `pm_project` |
| `resource_assignee` | glide_list | `sys_user` | `pm_project` |
| `resources_from_resource_plan` | boolean |  | `pm_project` |
| `risk` | string |  | `pm_project` |
| `risk_cost` | currency |  | `pm_project` |
| `risk_of_not_performing` | html |  | `pm_project` |
| `risk_of_performing` | html |  | `pm_project` |
| `roi` | decimal |  | `pm_project` |
| `schedule` | reference | `cmn_schedule` | `pm_project` |
| `score` | decimal |  | `pm_project` |
| `score_risk` | decimal |  | `pm_project` |
| `score_size` | decimal |  | `pm_project` |
| `score_value` | decimal |  | `pm_project` |
| `show_on_program_status_report` | boolean |  | `pm_project` |
| `status_report` | reference | `project_status` | `pm_project` |
| `status_updated_by` | reference | `sys_user` | `pm_project` |
| `status_updated_on` | glide_date_time |  | `pm_project` |
| `strategic_objectives` | glide_list | `strategic_objective` | `pm_project` |
| `time_card_preference` | string |  | `pm_project` |
| `time_component_from_planned` | boolean |  | `pm_project` |
| `title` | string |  | `pm_project` |
| `update_actual_effort_from_time_card` | string |  | `pm_project` |
| `update_score_on_value_change` | string |  | `pm_project` |
| `value` | currency |  | `pm_project` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `sn_audit_advanced_engagement_project` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `plan` | `sn_audit_advanced_plan` | `plan.?` |
| `apm_idea_action` | `apm_idea_action` | `apm_idea_action.?` |
| `business_applications` | `cmdb_ci_business_app` | comma-separated sys_ids; split then join |
| `business_capabilities` | `cmdb_ci_business_capability` | comma-separated sys_ids; split then join |
| `business_unit` | `business_unit` | `business_unit.name` |
| `demand` | `dmn_demand` | `demand.?` |
| `department` | `cmn_department` | `department.name` |
| `goal` | `goal` | `goal.?` |
| `goals` | `goal` | comma-separated sys_ids; split then join |
| `group_resource_assignee` | `sys_user_group` | comma-separated sys_ids; split then join |
| `impacted_business_units` | `business_unit` | comma-separated sys_ids; split then join |
| `partition` | `sn_spm_ewd_partition` | `partition.?` |
| `primary_goal` | `sn_gf_goal` | `primary_goal.?` |
| `primary_portfolio` | `pm_portfolio` | `primary_portfolio.name` |
| `primary_program` | `pm_program` | `primary_program.?` |
| `proj_dynamic_category` | `dynamic_category` | `proj_dynamic_category.?` |
| `proj_type` | `project_type` | `proj_type.?` |
| `project_manager` | `sys_user` | `project_manager.name` |
| `rate_model` | `rate_model` | `rate_model.?` |
| `resource_assignee` | `sys_user` | comma-separated sys_ids; split then join |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `status_report` | `project_status` | `status_report.?` |
| `status_updated_by` | `sys_user` | `status_updated_by.name` |
| `strategic_objectives` | `strategic_objective` | comma-separated sys_ids; split then join |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_audit_advanced_engagement_project` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_audit_engagement` | `project` | `sn_audit_advanced_engagement_project` |
| `dmn_demand` | `project` | `pm_project` |

## Related tables and join paths

- `pm_project` — via sn_audit_advanced_engagement_project.sys_id -> pm_project. Parent table
- `sn_audit_advanced_plan` — via sn_audit_advanced_engagement_project.plan -> sn_audit_advanced_plan. Audit plan

## Notes for models

- Its parent is pm_project, which is incomplete on the checked instance: number, short_description and state are missing there, so they are missing here too. Check both tables in sys_db_object and sys_dictionary on your own instance.
- The rows also appear in pm_project. Filter sys_class_name there if audits must not count as projects.
- The audit docs page read describes engagements in general and does not name this table.
- The checked instance has no rows.
- Instance check: plugin: Not on a base instance; created by the GRC: Advanced Audit plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

