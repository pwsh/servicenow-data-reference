---
plugin: performance-analytics
title: "Performance Analytics"
plugin_id: "com.snc.pa.premium"
kind: plugin
labels: ["Performance Analytics", "Data Snapshots", "Data Snapshots Analytics", "Data Snapshots Model", "PA Calculations", "Performance Analytics - Diagnostics", "Performance Analytics - KPI Signals", "Performance Analytics - Scores Migration"]
export: instance-hr
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Performance Analytics: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [performance-analytics.md](performance-analytics.md).

## Data Snapshots

5 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `pa_cdc_exclusions` | Data Snapshots exclusion |  | 6 |  |  |
| `pa_cdc_indicator_analytics_mapping` | Indicators to Data Snapshots Mapping |  | 8 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `mlb_related_source`→`pa_dm_analytics_source` |  |
| `pa_cdc_indicator_table_row_count` | Indicator Source Table Row Count |  | 7 |  |  |
| `pa_cdc_unsupported_reasons` | Data Snapshots Unsupported Reason |  | 7 | `pa_indicator`→[`pa_indicators`](../tables/pa_indicators.md) |  |
| `pa_datasnapshots_raptor_features` | Data Snapshots Raptor features |  | 6 |  |  |

## Data Snapshots Analytics

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `pa_datasnapshot_indicator` | Data Snapshot Indicator | [`pa_indicators_definition`](../tables/pa_indicators_definition.md) | 3 | `data_snapshot_source`→`pa_dm_analytics_source` |  |
| `pa_datasnapshot_usage` | PA Data Snapshot Usage | `paf_evt_aggregate` | 8 | `indicator`→`pa_datasnapshot_indicator` |  |
| `pa_dm_bucket_group_mapping` | Bucket Group Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `bucket_group`→`pa_bucket_groups`, `calculated_field`→`pa_calculated_field`, `data_snapshot_source`→`pa_dm_analytics_source`, `indicator`→`pa_datasnapshot_indicator` |  |
| `pa_dm_kpi_configuration` | PA KPI Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 18 | `analytics_source`→`pa_dm_analytics_source`, `calendar_freq`→[`business_calendar`](../tables/business_calendar.md), `unit`→`pa_units` |  |

## Data Snapshots Model

27 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `pa_cdc_daily_table_transfer_job_info` | Daily Table Transfer Job Info |  | 7 |  |  |
| `pa_cdc_daily_update_unsupported` | PAR Data Model Daily Update Unsupported Table |  | 8 |  |  |
| `pa_cdc_datasnapshots_gaps` | Data Snapshots gaps |  | 9 | `source`→`pa_dm_analytics_source` |  |
| `pa_cdc_dim_string_template` | PA Data Model Change Data Capture For String Value |  | 4 |  |  |
| `pa_cdc_dimension_columns` | Flat Dimension Column |  | 6 | `analytics_source`→`pa_dm_analytics_source` |  |
| `pa_cdc_fact_mapping` | Data Snapshots source to CDC Table Mapping |  | 3 | `analytics_source`→`pa_dm_analytics_source` |  |
| `pa_cdc_fact_template` | PA Data Model Change Data Capture Template |  | 6 |  |  |
| `pa_cdc_hierarchy` | Data Snapshots Hierarchy |  | 6 | `record_hierarchy`→`sys_record_hierarchy` |  |
| `pa_cdc_source_replicate_till` | Data Snapshots source Replicate till |  | 7 | `analytics_source`→`pa_dm_analytics_source` |  |
| `pa_cdc_supported_fields` | NAM Supported Fields |  | 6 |  |  |
| `pa_cdc_transfer_changes_performance` | PAR Data Model Transfer Changes Performance |  | 9 |  |  |
| `pa_dm_analytics_source` | Data Snapshots source | [`sys_metadata`](../tables/sys_metadata.md) | 13 |  |  |
| `pa_dm_cache_filter` | PA Cache Filter |  | 5 |  |  |
| `pa_dm_cache_segment` | PA Cache Segment |  | 5 | `filter_id`→`pa_dm_cache_filter` |  |
| `pa_dm_cdc_dbview_id_mapping` | DB View ID Mapping |  | 2 |  |  |
| `pa_dm_chunk_status` | Chunk Status |  | 4 |  |  |
| `pa_dm_daily_transfer_job_info` | Daily Transfer Job Info |  | 6 |  |  |
| `pa_dm_delta_changes` | Data Model Delta Changes |  | 11 |  |  |
| `pa_dm_delta_task_state` | Data Snapshots delta job info |  | 8 | `analytics_source`→`pa_dm_analytics_source` |  |
| `pa_dm_hist_temp_table` | Temporary Historical Record |  | 7 |  |  |
| `pa_dm_mining_status` | Mining Status |  | 3 |  |  |
| `pa_dm_old_topics_completed` | Transfer completed old topic |  | 6 |  |  |
| `pa_dm_single_score_cache` | Single Score Cache |  | 4 | `filter_id`→`pa_dm_cache_filter` |  |
| `pa_dm_source_dimension_created` | Data Snapshots Source Dimension Created |  | 7 | `source`→`pa_dm_analytics_source` |  |
| `pa_dm_source_state` | Data Snapshots source Info |  | 10 | `analytics_source`→`pa_dm_analytics_source` |  |
| `pa_dm_task_state` | Data Snapshots task state |  | 9 |  |  |
| `pa_dm_task_telemetry` | Data Snapshots Statistics |  | 16 | `analytics_source`→`pa_dm_analytics_source` |  |

## PA Calculations

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `pa_calculated_field` | Calculated Field | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |

## Performance Analytics

84 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `pa_active_jobs` | Active PA jobs |  | 7 |  |  |
| [`pa_aggregates`](../tables/pa_aggregates.md) | Time series | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `sys_overrides`→[`pa_aggregates`](../tables/pa_aggregates.md) | A time series: a calculation over several periods, such as a 7-day average or a year-to-date sum. |
| `pa_breakdown_mappings` | Breakdown Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `script`→`pa_scripts`, `sys_overrides`→`pa_breakdown_mappings` | Which column of a table holds the breakdown element. |
| `pa_breakdown_relations` | Breakdown Relation | [`sys_metadata`](../tables/sys_metadata.md) | 13 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `related_breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `sys_overrides`→`pa_breakdown_relations` |  |
| [`pa_breakdowns`](../tables/pa_breakdowns.md) | Breakdown | [`sys_metadata`](../tables/sys_metadata.md) | 21 | `data_source`→`sys_data_source`, `default_filter`→`pa_filters`, `dimension`→[`pa_dimensions`](../tables/pa_dimensions.md), `groups`→[`sys_user_group`](../tables/sys_user_group.md), `script`→`pa_scripts`, `sys_overrides`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `users`→[`sys_user`](../tables/sys_user.md) | A way to split a score, such as by priority, assignment group or category. |
| `pa_bucket_groups` | Bucket group | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `sys_overrides`→`pa_bucket_groups` | Groups of ranges used as a breakdown. |
| `pa_buckets` | Bucket | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `bucket_group`→`pa_bucket_groups` | Ranges, such as age 0 to 5 days. |
| `pa_cached_scores` | Cached scores |  | 14 |  |  |
| `pa_calendars_retention` | PA Business Calendar Retention Period | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `business_calendar`→[`business_calendar`](../tables/business_calendar.md) |  |
| `pa_correlation_analyzer_state` | PA Correlation Analyser State |  | 17 |  |  |
| `pa_correlation_result` | Pa Correlation Result |  | 15 |  |  |
| [`pa_cubes`](../tables/pa_cubes.md) | Indicator Source | [`sys_metadata`](../tables/sys_metadata.md) | 18 | `report_source`→`sys_report_source`, `sys_overrides`→[`pa_cubes`](../tables/pa_cubes.md) | An indicator source: one table with a filter, used by one or more indicators. |
| `pa_dashboards` | Dashboard | `analytics_dashboard` | 22 | `breakdown_source`→[`pa_dimensions`](../tables/pa_dimensions.md), `experience_dashboard`→`par_dashboard`, `group`→`pa_dashboards_group`, `groups`→[`sys_user_group`](../tables/sys_user_group.md), `managed_breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `managed_publisher`→`sys_ui_hp_publisher`, `owner`→[`sys_user`](../tables/sys_user.md), `users`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_dashboards_group` | Dashboard Group | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `groups`→[`sys_user_group`](../tables/sys_user_group.md), `users`→[`sys_user`](../tables/sys_user.md) |  |
| [`pa_dimensions`](../tables/pa_dimensions.md) | Breakdown Source | [`sys_metadata`](../tables/sys_metadata.md) | 12 | `sys_overrides`→[`pa_dimensions`](../tables/pa_dimensions.md) | A breakdown source: the list of elements a breakdown can have, read from a table such as sys_user_group or sys_choice. |
| `pa_dimensions_acl` | Elements Security List | [`sys_metadata`](../tables/sys_metadata.md) | 12 | `dimension`→[`pa_dimensions`](../tables/pa_dimensions.md), `roles`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `pa_dimensions_acl_elements` | Elements List | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `dim_acl`→`pa_dimensions_acl` |  |
| `pa_ds_preference` | PA Analytics Hub Preferences |  | 9 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_ext_elements` | External  Element |  | 10 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md) |  |
| `pa_favorites` | Pa Favorites |  | 2 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_filters` | Elements Filter | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `dimension`→[`pa_dimensions`](../tables/pa_dimensions.md), `sys_overrides`→`pa_filters` |  |
| `pa_indicator_aggregate_excl` | Indicator time series exclusion | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `aggregate`→[`pa_aggregates`](../tables/pa_aggregates.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `sys_overrides`→`pa_indicator_aggregate_excl` |  |
| `pa_indicator_aggregated_metrics` | Pa Indicator Aggregated Metrics |  | 16 | `indicator`→[`pa_indicators_definition`](../tables/pa_indicators_definition.md) |  |
| `pa_indicator_breakdown_excl` | Breakdown matrix exclusions | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `sys_overrides`→`pa_indicator_breakdown_excl` |  |
| [`pa_indicator_breakdowns`](../tables/pa_indicator_breakdowns.md) | Indicator Breakdown | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `sys_overrides`→[`pa_indicator_breakdowns`](../tables/pa_indicator_breakdowns.md) | Connects indicators with the breakdowns that can be used for them. |
| `pa_indicator_data_snapshot_status` | Pa Indicator Data Snapshot Status |  | 7 | `indicator`→[`pa_indicators_definition`](../tables/pa_indicators_definition.md) |  |
| `pa_indicator_source_run_stats` | Pa Indicator Source Run Stats |  | 21 | `indicator_source`→[`pa_cubes`](../tables/pa_cubes.md), `job_config`→`pa_job_config` |  |
| `pa_indicator_usage` | Pa Indicator Usage | `paf_evt_aggregate` | 8 | `indicator_id`→[`pa_indicators`](../tables/pa_indicators.md) |  |
| [`pa_indicators`](../tables/pa_indicators.md) | Indicator | [`pa_indicators_definition`](../tables/pa_indicators_definition.md) | 48 | `contributor`→[`sys_user`](../tables/sys_user.md), `cube`→[`pa_cubes`](../tables/pa_cubes.md), `data_source`→`sys_data_source`, `default_aggregate`→[`pa_aggregates`](../tables/pa_aggregates.md), `linked_indicator`→[`pa_indicators`](../tables/pa_indicators.md), `live_group_profile`→`live_group_profile`, `managed_breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `managing_indicator`→[`pa_indicators`](../tables/pa_indicators.md), `script`→`pa_scripts` | A Performance Analytics indicator (KPI), such as Number of open incidents. |
| [`pa_indicators_definition`](../tables/pa_indicators_definition.md) | Pa Indicators Definition | [`sys_metadata`](../tables/sys_metadata.md) | 21 | `groups`→[`sys_user_group`](../tables/sys_user_group.md), `sys_overrides`→[`pa_indicators_definition`](../tables/pa_indicators_definition.md), `unit`→`pa_units`, `users`→[`sys_user`](../tables/sys_user.md) | Parent of pa_indicators. |
| `pa_job_config` | Pa Job Config |  | 10 | `job`→`sysauto_pa` |  |
| `pa_job_indicator_breakdown_ex` | Job Indicator Breakdown exclusions | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `job_indicator`→`pa_job_indicators`, `sys_overrides`→`pa_job_indicator_breakdown_ex` |  |
| `pa_job_indicators` | Job Indicator | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `job`→`sysauto_pa`, `sys_overrides`→`pa_job_indicators` | Which collection job fills which indicator. |
| `pa_job_log_rows` | Job Log Row | `syslog` | 4 | `joblog`→`pa_job_logs` | Messages of the collection jobs. Very large, not for reporting. |
| `pa_job_log_rows0000` | Job Log Row | `syslog0000` | 4 | `joblog`→`pa_job_logs`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `pa_job_log_rows0001` | Job Log Row | `syslog0001` | 4 | `joblog`→`pa_job_logs`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `pa_job_log_rows0002` | Job Log Row | `syslog0002` | 4 | `joblog`→`pa_job_logs`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `pa_job_log_rows0003` | Job Log Row | `syslog0003` | 4 | `joblog`→`pa_job_logs`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `pa_job_log_rows0004` | Job Log Row | `syslog0004` | 4 | `joblog`→`pa_job_logs`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `pa_job_log_rows0005` | Job Log Row | `syslog0005` | 4 | `joblog`→`pa_job_logs`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `pa_job_log_rows0006` | Job Log Row | `syslog0006` | 4 | `joblog`→`pa_job_logs`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `pa_job_log_rows0007` | Job Log Row | `syslog0007` | 4 | `joblog`→`pa_job_logs`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `pa_job_logs` | Job Log |  | 17 | `job`→`sysauto_pa` | Runs of the collection jobs. |
| `pa_job_run_stats` | PA Job Run Status |  | 10 | `job_config`→`pa_job_config` |  |
| `pa_kpi_usage` | Pa Kpi Usage | `paf_evt_aggregate` | 8 | `indicator_id`→[`pa_indicators`](../tables/pa_indicators.md) |  |
| `pa_m2m_dashboard_sources` | Dashboard Breakdown Source | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `breakdown_source`→[`pa_dimensions`](../tables/pa_dimensions.md), `dashboard`→`pa_dashboards`, `publisher`→`sys_ui_hp_publisher`, `sys_overrides`→`pa_m2m_dashboard_sources` |  |
| `pa_m2m_dashboard_tabs` | Dashboard Tab | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `dashboard`→`pa_dashboards`, `homepage`→`sys_portal_page`, `sys_overrides`→`pa_m2m_dashboard_tabs`, `tab`→`pa_tabs` |  |
| `pa_m2m_indicator_notification_users` | Indicator Notification User |  | 7 | `notification`→`sysauto_indicator_notifications`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_m2m_indicator_notifications` | Notification Indicator | [`sys_metadata`](../tables/sys_metadata.md) | 2 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `notification`→`sysauto_indicator_notifications` |  |
| `pa_m2m_indicator_tags` | Indicator Group | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `tag`→`pa_tags` |  |
| `pa_m2m_indicator_text_indexes` | Indicator Text Indexes | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `sys_overrides`→`pa_m2m_indicator_text_indexes`, `text_index_configuration`→`pa_text_index_configurations` |  |
| `pa_m2m_targets_users` | Target User |  | 7 | `target`→[`pa_targets`](../tables/pa_targets.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_m2m_thresholds_users` | Threshold User |  | 7 | `threshold`→`pa_thresholds`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_m2m_widget_indicators` | Breakdown Widget Indicator | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `sys_overrides`→`pa_m2m_widget_indicators`, `widget`→`pa_widgets` |  |
| `pa_managed_sources` | Managed Source | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `sys_overrides`→`pa_managed_sources` |  |
| `pa_managed_sources_indicators` | Managed Source Indicators | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `managed_source`→`pa_managed_sources`, `sys_overrides`→`pa_managed_sources_indicators` |  |
| `pa_manual_breakdowns` | Manual Breakdown | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `sys_overrides`→`pa_manual_breakdowns` |  |
| `pa_responsibility` | Pa Responsibility |  | 10 | `table`→`pa_responsibility_table`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_responsibility_table` | Pa Responsibility Table |  | 7 | `admin_roles`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `pa_retrieval_telemetry` | Pa Retrieval Telemetry | `paf_evt_aggregate` | 8 | `indicator_id`→[`pa_indicators`](../tables/pa_indicators.md) |  |
| `pa_rw_aggregate` | Aggregation Value |  | 23 |  |  |
| `pa_score_notes` | Comment |  | 11 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_scores` | Score |  | 14 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md) | Older score table. No rows on the checked instance. |
| [`pa_scores_l1`](../tables/pa_scores_l1.md) | Score Level 1 |  | 8 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md) | Collected scores of indicators: one row per indicator, period and breakdown element, plus the total. |
| [`pa_scores_l2`](../tables/pa_scores_l2.md) | Score Level 2 |  | 5 | `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `ref_id`→[`pa_scores_l1`](../tables/pa_scores_l1.md) | Scores split by two breakdowns at once. |
| `pa_scripts` | Script | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `sys_overrides`→`pa_scripts` |  |
| `pa_single_expression` | Pa Single Expression |  | 7 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md) |  |
| `pa_snapshots` | Snapshot |  | 15 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md) | Marks for which the record IDs behind a score were kept. |
| `pa_tabs` | Tab | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `canvas_page`→`sys_grid_canvas`, `page`→`sys_portal_page`, `sys_overrides`→`pa_tabs` |  |
| `pa_tags` | Indicator Group | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  | Groups of indicators. |
| `pa_target_color_schemes` | Target color scheme |  | 23 | `range_color_1`→`sys_report_color`, `range_color_2`→`sys_report_color`, `range_color_3`→`sys_report_color`, `range_color_4`→`sys_report_color`, `range_end_color`→`sys_report_color`, `sys_overrides`→`pa_target_color_schemes` |  |
| `pa_target_jobs` | Target Job |  | 14 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md) |  |
| [`pa_target_values`](../tables/pa_target_values.md) | Target value | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `target`→[`pa_targets`](../tables/pa_targets.md) | The score to reach from a certain date. |
| [`pa_targets`](../tables/pa_targets.md) | Target | [`sys_metadata`](../tables/sys_metadata.md) | 16 | `aggregate`→[`pa_aggregates`](../tables/pa_aggregates.md), `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `color_scheme`→`pa_target_color_schemes`, `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `owner`→[`sys_user`](../tables/sys_user.md), `responsible_users`→[`sys_user`](../tables/sys_user.md), `sys_overrides`→[`pa_targets`](../tables/pa_targets.md) | A goal for an indicator, for all records or for one breakdown element. |
| `pa_text_index_configurations` | Performance Analytics Text Index Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `cube`→[`pa_cubes`](../tables/pa_cubes.md), `sys_overrides`→`pa_text_index_configurations` |  |
| `pa_text_indexes` | Performance Analytics Text Index |  | 9 | `text_index_configuration`→`pa_text_index_configurations` |  |
| `pa_text_keywords` | Text Index Keywords | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `widget`→`pa_widgets` |  |
| `pa_text_phrases` | Text Index Phrases | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md) |  |
| `pa_text_stop_words` | Text Analytics Stop Words | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `indicator_source`→[`pa_cubes`](../tables/pa_cubes.md), `owner`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_thresholds` | Threshold | [`sys_metadata`](../tables/sys_metadata.md) | 17 | `aggregate`→[`pa_aggregates`](../tables/pa_aggregates.md), `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `owner`→[`sys_user`](../tables/sys_user.md), `sys_overrides`→`pa_thresholds` | Limits that trigger a notification. |
| `pa_units` | Unit | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `sys_overrides`→`pa_units` | Units of scores. |
| `pa_widget_elements` | Widget Element | [`sys_metadata`](../tables/sys_metadata.md) | 2 | `widget`→`pa_widgets` |  |
| `pa_widget_indicators` | Widget Indicator | [`sys_metadata`](../tables/sys_metadata.md) | 20 | `aggregate`→[`pa_aggregates`](../tables/pa_aggregates.md), `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `color`→`sys_report_color`, `elements_filter`→`pa_filters`, `followed_breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `sys_overrides`→`pa_widget_indicators`, `widget`→`pa_widgets`, `widget_indicator`→`pa_widget_indicators` |  |
| `pa_widgets` | Widgets | [`sys_metadata`](../tables/sys_metadata.md) | 106 | `aggregate`→[`pa_aggregates`](../tables/pa_aggregates.md), `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `chart_color`→`sys_report_color`, `color_scheme`→`pa_chart_color_schemes`, `default_indicator`→`pa_widget_indicators`, `elements_filter`→`pa_filters`, `followed_breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `followed_breakdown_relation`→`pa_breakdown_relations`, `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `max_color`→`sys_report_color`, `pivot_breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `pivot_elements_filter`→`pa_filters`, `sys_overrides`→`pa_widgets`, `tag`→`pa_tags`, `treemap_max_color`→`sys_report_color`, `treemap_min_color`→`sys_report_color` | Dashboard widgets. |

## Performance Analytics - Diagnostics

12 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `pa_diagnostic` | Diagnostic | [`sys_metadata`](../tables/sys_metadata.md) | 11 |  |  |
| `pa_diagnostic_execution` | Diagnostic Execution |  | 14 |  |  |
| `pa_diagnostic_log` | Diagnostic Log | `syslog` | 5 | `pa_diagnostic`→`pa_diagnostic`, `pa_diagnostic_execution`→`pa_diagnostic_execution` |  |
| `pa_diagnostic_log0000` | Diagnostic Log | `syslog0000` | 5 | `pa_diagnostic`→`pa_diagnostic`, `pa_diagnostic_execution`→`pa_diagnostic_execution` |  |
| `pa_diagnostic_log0001` | Diagnostic Log | `syslog0001` | 5 | `pa_diagnostic`→`pa_diagnostic`, `pa_diagnostic_execution`→`pa_diagnostic_execution` |  |
| `pa_diagnostic_log0002` | Diagnostic Log | `syslog0002` | 5 | `pa_diagnostic`→`pa_diagnostic`, `pa_diagnostic_execution`→`pa_diagnostic_execution` |  |
| `pa_diagnostic_log0003` | Diagnostic Log | `syslog0003` | 5 | `pa_diagnostic`→`pa_diagnostic`, `pa_diagnostic_execution`→`pa_diagnostic_execution` |  |
| `pa_diagnostic_log0004` | Diagnostic Log | `syslog0004` | 5 | `pa_diagnostic`→`pa_diagnostic`, `pa_diagnostic_execution`→`pa_diagnostic_execution` |  |
| `pa_diagnostic_log0005` | Diagnostic Log | `syslog0005` | 5 | `pa_diagnostic`→`pa_diagnostic`, `pa_diagnostic_execution`→`pa_diagnostic_execution` |  |
| `pa_diagnostic_log0006` | Diagnostic Log | `syslog0006` | 5 | `pa_diagnostic`→`pa_diagnostic`, `pa_diagnostic_execution`→`pa_diagnostic_execution` |  |
| `pa_diagnostic_log0007` | Diagnostic Log | `syslog0007` | 5 | `pa_diagnostic`→`pa_diagnostic`, `pa_diagnostic_execution`→`pa_diagnostic_execution` |  |
| `pa_diagnostic_result` | Diagnostic Result |  | 8 | `pa_diagnostic`→`pa_diagnostic` |  |

## Performance Analytics - KPI Signals

4 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `pa_xmr_baselines` | KPI Signal Baseline |  | 22 | `aggregate`→[`pa_aggregates`](../tables/pa_aggregates.md), `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `process`→`pa_xmr_processes`, `signal_action`→`pa_xmr_signal_actions` |  |
| `pa_xmr_processes` | KPI Signal Configuration |  | 22 | `aggregate`→[`pa_aggregates`](../tables/pa_aggregates.md), `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md), `responsible_users`→[`sys_user`](../tables/sys_user.md) |  |
| `pa_xmr_signal_actions` | KPI Signal Action |  | 10 | `signal`→`pa_xmr_signals` |  |
| `pa_xmr_signals` | KPI Signal |  | 18 | `baseline`→`pa_xmr_baselines`, `process`→`pa_xmr_processes` |  |

## Performance Analytics - Scores Migration

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `pa_migration_ignored_scores` | Ignored Old Score |  | 2 | `ignored_score`→`pa_scores` |  |
| `pa_scores_migration_groups` | Score Migration Groups |  | 9 | `indicator`→[`pa_indicators`](../tables/pa_indicators.md) |  |
| `pa_snapshots_duplicates` | Snapshots duplicate |  | 14 | `breakdown`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `breakdown_level2`→[`pa_breakdowns`](../tables/pa_breakdowns.md), `indicator`→[`pa_indicators`](../tables/pa_indicators.md) |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
