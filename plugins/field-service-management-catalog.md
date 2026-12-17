---
plugin: field-service-management
title: "Field Service Management"
plugin_id: "sn_wm_core"
kind: store_app
labels: ["Field Service Management", "Agent Schedule", "Resource Matching Engine", "State Flows", "Asset Audit Response", "Business Calendars"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Field Service Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [field-service-management.md](field-service-management.md).

## Agent Schedule

7 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `agent_daily_schedule` | Agent Daily Schedule |  | 8 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `agent_events` | Agent Personal Schedule |  | 8 | `personal_schedule`→[`cmn_schedule`](../tables/cmn_schedule.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `agent_schedule_definition_theme` | Agent Schedule Definition Theme |  | 8 |  |  |
| `agent_schedule_task_config` | Event Configuration |  | 26 | `color_theme`→`agent_schedule_definition_theme`, `color_variable`→`sys_ux_theme_property` |  |
| `agent_schedule_task_config_rel_user_pref` | Agent Schedule Relationship |  | 8 | `config`→`agent_schedule_user_pref`, `task_config`→`agent_schedule_task_config` |  |
| `agent_schedule_user_pref` | Agent Schedule User Config |  | 8 | `default_group`→[`sys_user_group`](../tables/sys_user_group.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `agent_work_schedule` | Agent Work Schedule |  | 10 | `user`→[`sys_user`](../tables/sys_user.md), `work_schedule`→[`cmn_schedule`](../tables/cmn_schedule.md) |  |

## Asset Audit Response

5 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `amg_asset_evidence` | Asset Evidence |  | 20 | `asset_evidence_task`→`amg_asset_evidence_task`, `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `par_visualization`→`par_visualization`, `report`→`sys_report` |  |
| `amg_asset_evidence_task` | Asset Evidence Task | [`task`](../tables/task.md) | 10 | `citation`→[`sn_compliance_citation`](../tables/sn_compliance_citation.md), `control_objective`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md), `evidence_task`→`sn_grc_advanced_evidence_response` |  |
| `amg_evidence_remediation_rule` | Evidence Remediation Rule |  | 19 | `asset_evidence`→`amg_asset_evidence`, `asset_evidence_task`→`amg_asset_evidence_task`, `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `amg_evidence_remediation_task` | Evidence Remediation Task | [`task`](../tables/task.md) | 4 | `asset_evidence_task`→`amg_asset_evidence_task`, `evidence_remediation_rule`→`amg_evidence_remediation_rule` |  |
| `amg_impacted_record` | Impacted Record |  | 12 | `asset_evidence_task`→`amg_asset_evidence_task`, `evidence_remediation_task`→`amg_evidence_remediation_task` |  |

## Business Calendars

5 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`business_calendar`](../tables/business_calendar.md) | Business Calendar | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `parent`→[`business_calendar`](../tables/business_calendar.md) | Parent table of all calendars, business and fiscal. |
| `business_calendar_filter_option` | Business Calendar Filter Option | [`sys_metadata`](../tables/sys_metadata.md) | 2 | `calendar`→[`business_calendar`](../tables/business_calendar.md) |  |
| `business_calendar_group` | Business Calendar Group | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| [`business_calendar_span`](../tables/business_calendar_span.md) | Business Calendar Entry |  | 21 | `calendar`→[`business_calendar`](../tables/business_calendar.md), `span_name`→`business_calendar_span_name` | One period in a calendar, such as a week or a month. |
| `business_calendar_span_name` | Business Calendar Entry Name | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `calendar`→[`business_calendar`](../tables/business_calendar.md) |  |

## Field Service Management

27 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sf_work_order` | Work Order Flow | `sf_sm_flow` | 0 |  |  |
| `sf_work_task` | Work Task Flow | `sf_sm_flow` | 0 |  |  |
| `wm_agent_recom_sort_criteria` | Agent Recommendation Sort Criteria | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `criterion`→`matching_dimension` |  |
| `wm_agent_schedule_attribute_plan` | Resource Schedule Attribute |  | 20 | `end_location`→[`cmn_location`](../tables/cmn_location.md), `start_location`→[`cmn_location`](../tables/cmn_location.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `wm_agent_shift_history` | Agent Shift History |  | 9 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `wm_agent_work_configuration` | Work Parameters |  | 12 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `wm_dispatcher_map_filter` | Wm Dispatcher Map Filter |  | 13 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `wm_intraday_event_type` | Intraday Event Type | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `wm_intraday_events` | Intraday Event |  | 10 | `job_id`→`wm_intraday_jobs`, `type`→`wm_intraday_event_type` |  |
| `wm_intraday_job_m2m_qualifier` | Intraday Job Qualifier |  | 9 | `job`→`wm_intraday_jobs` |  |
| `wm_intraday_jobs` | Intraday Job |  | 12 |  |  |
| `wm_m2m_group_to_model` | Work Group Model Dependency |  | 8 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `model`→[`cmdb_model`](../tables/cmdb_model.md) |  |
| `wm_m2m_product_to_work_order` | Affected Product |  | 13 | `affected_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `asset`→[`alm_asset`](../tables/alm_asset.md), `wm_order`→[`wm_order`](../tables/wm_order.md), `wm_task`→[`wm_task`](../tables/wm_task.md) |  |
| `wm_m2m_user_flag_task` | Flagged Work Order Task |  | 7 | `user`→[`sys_user`](../tables/sys_user.md), `work_order_task`→[`wm_task`](../tables/wm_task.md) |  |
| `wm_manager_map_filter` | Wm Manager Map Filter |  | 12 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `wm_map_filters_config` | Wm Map Filters Config |  | 11 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| [`wm_order`](../tables/wm_order.md) | Work Order | [`sm_order`](../tables/sm_order.md) | 2 |  | A work order: field work requested at a location, such as a repair or installation. |
| [`wm_task`](../tables/wm_task.md) | Work Order Task | [`sm_task`](../tables/sm_task.md) | 21 | `work_order`→[`wm_order`](../tables/wm_order.md), `work_type`→`wm_work_type` | A work order task: one visit or job that a technician does for a work order. |
| `wm_task_for_review` | Work Order Task For Review |  | 7 | `work_order_task`→[`wm_task`](../tables/wm_task.md) |  |
| `wm_task_proposed_schedule` | Work Order Task Proposed Schedule |  | 12 | `proposed_user`→[`sys_user`](../tables/sys_user.md), `work_order_task`→[`wm_task`](../tables/wm_task.md) |  |
| `wm_task_rejection` | Work Order Task Rejection History |  | 9 | `agent`→[`sys_user`](../tables/sys_user.md), `wm_task`→[`wm_task`](../tables/wm_task.md) |  |
| `wm_task_scheduling_conflict` | Work Order Task Scheduling Conflict |  | 10 | `technician`→[`sys_user`](../tables/sys_user.md), `work_order_task`→[`wm_task`](../tables/wm_task.md) |  |
| `wm_task_scheduling_history` | Work Order Task Scheduling History |  | 8 | `assigned_user`→[`sys_user`](../tables/sys_user.md), `work_order_task`→[`wm_task`](../tables/wm_task.md) |  |
| `wm_task_tech_preference` | Technician Preference for Work Order Task |  | 8 | `task`→[`wm_task`](../tables/wm_task.md), `technician`→[`sys_user`](../tables/sys_user.md) |  |
| `wm_weekly_resource_span` | Wm Weekly Resource Span |  | 12 |  |  |
| `wm_work_order_task_potential_assignment_groups` | Work Order Task Potential Assignment Groups |  | 8 | `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `work_order_task`→[`wm_task`](../tables/wm_task.md) |  |
| `wm_work_type` | Work Type | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  | Type of work with defaults for tasks. |

## Resource Matching Engine

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `matching_dimension` | Matching Criterion | [`sys_metadata`](../tables/sys_metadata.md) | 21 |  |  |
| `matching_dimension_for_assignment` | Select Criterion | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `dimension`→`matching_dimension`, `matching_rule`→`matching_rule`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `matching_rule` | Matching Rule | [`sys_metadata`](../tables/sys_metadata.md) | 14 | `assignment_rule`→[`sysrule_assignment`](../tables/sysrule_assignment.md) |  |

## State Flows

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sf_state_flow` | State Flow | [`sys_metadata`](../tables/sys_metadata.md) | 35 | `automatic_roles`→[`sys_user_role`](../tables/sys_user_role.md), `business_rule`→`sys_script`, `change_client_script`→`sys_script_client`, `client_script`→`sys_script_client`, `ending_state`→[`sys_choice`](../tables/sys_choice.md), `event`→`sysevent_register`, `event_rule`→`sys_script`, `mandatory_fields`→[`sys_dictionary`](../tables/sys_dictionary.md), `manual_roles`→[`sys_user_role`](../tables/sys_user_role.md), `not_mandatory`→[`sys_dictionary`](../tables/sys_dictionary.md), `not_read_only`→[`sys_dictionary`](../tables/sys_dictionary.md), `not_visible`→[`sys_dictionary`](../tables/sys_dictionary.md), `override`→`sys_dictionary_override`, `read_only_fields`→[`sys_dictionary`](../tables/sys_dictionary.md), `roles`→[`sys_user_role`](../tables/sys_user_role.md), `starting_state`→[`sys_choice`](../tables/sys_choice.md), `ui_action`→`sys_ui_action`, `visible_fields`→[`sys_dictionary`](../tables/sys_dictionary.md), `work_notes_rule`→`sys_script` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
