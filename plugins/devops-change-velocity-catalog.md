---
plugin: devops-change-velocity
title: "DevOps Change Velocity"
plugin_id: "sn_devops_chgvlcty"
kind: store_app
labels: ["DevOps Data Model", "DevOps Workspace", "DevOps Insights", "Jenkins v2 Spoke", "Jira Spoke"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# DevOps Change Velocity: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [devops-change-velocity.md](devops-change-velocity.md).

## DevOps Data Model

98 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_devops_api_schema_definition` | API Schema Definition |  | 11 | `tool_integration`→`sn_devops_tool_integration` |  |
| [`sn_devops_app`](../tables/sn_devops_app.md) | App |  | 15 | `business_app`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `managed_by_group`→[`sys_user_group`](../tables/sys_user_group.md), `owner`→[`sys_user`](../tables/sys_user.md), `sdlc_component`→[`cmdb_ci_sdlc_component`](../tables/cmdb_ci_sdlc_component.md) | An application as the DevOps tools see it. |
| `sn_devops_artifact` | Artifact |  | 9 | `artifact_repository`→`sn_devops_artifact_repository` | An artifact without its version. |
| `sn_devops_artifact_repository` | Artifact Repository |  | 11 | `project`→`sn_devops_project`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) | A store for artifacts in an outside tool. |
| `sn_devops_artifact_staging` | Artifact staged request |  | 28 | `art_tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `artifact`→`sn_devops_artifact`, `artifact_version`→[`sn_devops_artifact_version`](../tables/sn_devops_artifact_version.md), `orch_tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `package_ref`→[`sn_devops_package`](../tables/sn_devops_package.md), `project`→`sn_devops_project`, `task_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) |  |
| [`sn_devops_artifact_version`](../tables/sn_devops_artifact_version.md) | Artifact Version |  | 14 | `artifact`→`sn_devops_artifact`, `pipeline_execution`→[`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md), `task_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | One built version of an artifact, such as a library or a container image. |
| [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md) | Base Planning Item |  | 19 | `previous_native_id`→[`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md), `project`→`sn_devops_project`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) | Parent table of plans, work items and release versions that come from planning tools. |
| `sn_devops_branch` | Branch |  | 10 | `repository`→[`sn_devops_repository`](../tables/sn_devops_repository.md) | A code branch of a repository. |
| `sn_devops_build_test_result` | Build Test Result |  | 16 | `build_test_summary`→`sn_devops_build_test_summary` | One build test case with its result. 741 rows. |
| `sn_devops_build_test_summary` | Build Test Summary |  | 14 | `task_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Totals of build tests per job run. Points to the task execution. |
| `sn_devops_callback` | Callback |  | 16 | `step_execution`→[`sn_devops_step_execution`](../tables/sn_devops_step_execution.md) | Answers sent back to the tool after a change decision. |
| [`sn_devops_change_reference`](../tables/sn_devops_change_reference.md) | Change Reference |  | 13 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `change_request`→[`change_request`](../tables/change_request.md), `package_ref`→[`sn_devops_package`](../tables/sn_devops_package.md), `pipeline_executions`→[`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md) | A link between a change request and the DevOps data it covers, such as a package, a plan or pipeline runs. |
| [`sn_devops_commit`](../tables/sn_devops_commit.md) | Commit |  | 25 | `commit_reverted`→[`sn_devops_commit`](../tables/sn_devops_commit.md), `repository`→[`sn_devops_repository`](../tables/sn_devops_repository.md), `user`→`sn_devops_committer`, `work_item`→[`sn_devops_work_item`](../tables/sn_devops_work_item.md) | One code commit received from a source code tool. |
| `sn_devops_commit_details` | Commit Details |  | 14 | `commit`→[`sn_devops_commit`](../tables/sn_devops_commit.md) | Changed files of a commit. No rows. |
| `sn_devops_committer` | Committer |  | 13 | `participant`→`sn_devops_participant` | Commit statistics of one author. Points to the participant. |
| `sn_devops_contributor_score_chg_factor` | Contributor Score Change Factor |  | 10 |  |  |
| `sn_devops_environment` | Environment |  | 12 | `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md) |  |
| `sn_devops_evd_repo_version_relationship` | Evidence Repository Version Relationship |  | 8 | `repository_version`→`sn_devops_evidence_repository_version` |  |
| `sn_devops_event` | Event |  | 13 | `processor`→`sn_devops_event_processor`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_event_processor` | Event Processor |  | 13 | `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_event_processor_timestamp` | Event Processor Timestamp |  | 9 |  |  |
| `sn_devops_evidence_payload` | Evidence Payload |  | 8 |  |  |
| `sn_devops_evidence_repository` | Evidence Repository |  | 12 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `project`→`sn_devops_project`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_evidence_repository_version` | Evidence Repository Version |  | 9 | `evidence_repository`→`sn_devops_evidence_repository` |  |
| `sn_devops_import_filter` | Import Filter |  | 7 |  |  |
| `sn_devops_import_request` | Import Request |  | 34 | `action`→`sn_devops_tool_action`, `capability`→`sn_devops_tool_type_capability`, `exclude_filters`→`sn_devops_import_filter`, `include_filters`→`sn_devops_import_filter`, `processor`→`sys_script_include`, `reference_tool_type`→`sn_devops_tool_integration`, `requested_by`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_devops_import_request_page` | Import Request Page |  | 26 | `import_request`→`sn_devops_import_request` |  |
| `sn_devops_inbound_event` | Inbound Event |  | 28 | `capability`→`sn_devops_tool_type_capability`, `project`→`sn_devops_project`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` | Raw messages received from tools. Technical, useful to find missing data. |
| `sn_devops_integration_capability` | Integration Capability | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `action`→`sn_devops_tool_action`, `capability_mapping`→`sn_devops_tool_capability_mapping`, `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_log` | Log | `syslog` | 6 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_log0000` | Log | `syslog0000` | 6 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_log0001` | Log | `syslog0001` | 6 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_log0002` | Log | `syslog0002` | 6 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_log0003` | Log | `syslog0003` | 6 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_log0004` | Log | `syslog0004` | 6 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_log0005` | Log | `syslog0005` | 6 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_log0006` | Log | `syslog0006` | 6 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_log0007` | Log | `syslog0007` | 6 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_m2m_app_artifact` | App to Artifact |  | 8 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `artifact`→`sn_devops_artifact` |  |
| `sn_devops_m2m_app_artifact_repository` | App to Artifact Repository |  | 8 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `artifact_repository`→`sn_devops_artifact_repository` |  |
| `sn_devops_m2m_app_plan` | App to Plan |  | 9 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `plan`→[`sn_devops_plan`](../tables/sn_devops_plan.md) | Connects an app with its plans. 3 rows. |
| `sn_devops_m2m_artifact_execution` | Deployed Artifact to TaskExecution |  | 8 | `artifact`→`sn_devops_artifact`, `task_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Connects an artifact with the job run that deployed it. No rows. |
| `sn_devops_m2m_artifact_version_commit` | Artifact Version to Commit |  | 8 | `artifact_version`→[`sn_devops_artifact_version`](../tables/sn_devops_artifact_version.md), `commit`→[`sn_devops_commit`](../tables/sn_devops_commit.md) | Connects an artifact version with the commits in it. 19 rows. |
| `sn_devops_m2m_artifact_version_package` | Artifact Version to Package |  | 8 | `artifact_version`→[`sn_devops_artifact_version`](../tables/sn_devops_artifact_version.md), `package_ref`→[`sn_devops_package`](../tables/sn_devops_package.md) | Connects an artifact version with a package. 1 row. |
| `sn_devops_m2m_branch_commit` | Branch To Commit |  | 8 | `branch`→`sn_devops_branch`, `commit`→[`sn_devops_commit`](../tables/sn_devops_commit.md) | Connects a branch with its commits. 116 rows. |
| `sn_devops_m2m_capability_transformer` | Integration Capability Transformer | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `integration_capability`→`sn_devops_integration_capability`, `record_transformer`→`sys_record_transformer` |  |
| `sn_devops_m2m_commit_execution` | Run Commit |  | 8 | `commit`→[`sn_devops_commit`](../tables/sn_devops_commit.md), `task_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Run commits: connects a commit with a job run. 510 rows. |
| `sn_devops_m2m_commit_pull_request` | Commit to Pull Request |  | 9 | `commit`→[`sn_devops_commit`](../tables/sn_devops_commit.md), `pull_request`→`sn_devops_pull_request` | Connects a commit with a pull request. No rows. |
| `sn_devops_m2m_commit_work_item` | Commit To Work Item |  | 8 | `commit`→[`sn_devops_commit`](../tables/sn_devops_commit.md), `workitem`→[`sn_devops_work_item`](../tables/sn_devops_work_item.md) | Connects a commit with several work items. No rows. |
| `sn_devops_m2m_inbound_event_import_request` | Import Request to Inbound Event Mapping | `sn_devops_import_request` | 1 | `inbound_event`→`sn_devops_inbound_event` |  |
| `sn_devops_m2m_plan_version_software_model` | Plan Version to Software Model |  | 8 | `cmdb_software_product_model`→`cmdb_sw_component_model`, `sn_devops_plan_version`→`sn_devops_plan_version` |  |
| `sn_devops_m2m_tool_integration_configuration_template` | Tool Integration Configuration Template |  | 9 | `configuration_template`→`sys_alias_templates`, `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_m2m_work_item_plan_version` | Work Item To Release Version |  | 8 | `plan_version`→`sn_devops_plan_version`, `work_item`→[`sn_devops_work_item`](../tables/sn_devops_work_item.md) | Connects a work item with a release version. 1 row. |
| `sn_devops_orchestration_integration_relation` | DevOps Orchestration Integration Relation |  | 10 | `capability`→`sn_devops_tool_type_capability`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_orchestration_task` | Orchestration Task |  | 18 | `project`→`sn_devops_project`, `step`→[`sn_devops_step`](../tables/sn_devops_step.md), `task_definition`→`sn_devops_orchestration_task_definition`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) | A job in the outside tool. Points to the step it belongs to. |
| `sn_devops_orchestration_task_definition` | Orchestration Task Definition |  | 8 |  |  |
| [`sn_devops_package`](../tables/sn_devops_package.md) | Package | [`cmdb_ci`](../tables/cmdb_ci.md) | 6 | `task_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | A set of artifact versions that is released together. |
| `sn_devops_participant` | Participant |  | 12 | `user`→[`sys_user`](../tables/sys_user.md) | A person known from a tool, with a link to sys_user. |
| `sn_devops_performance_test_summary` | Performance test summary | [`sn_devops_test_summary`](../tables/sn_devops_test_summary.md) | 7 |  |  |
| [`sn_devops_pipeline`](../tables/sn_devops_pipeline.md) | Pipeline |  | 17 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `project`→`sn_devops_project`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) | A build or deployment pipeline known from an outside tool. |
| [`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md) | Pipeline Execution |  | 25 | `branch`→`sn_devops_branch`, `package_ref`→[`sn_devops_package`](../tables/sn_devops_package.md), `pipeline`→[`sn_devops_pipeline`](../tables/sn_devops_pipeline.md), `pull_request`→`sn_devops_pull_request` | One run of a whole pipeline. |
| `sn_devops_pipeline_execution_context` | Pipeline execution context |  | 9 | `pipeline`→[`sn_devops_pipeline`](../tables/sn_devops_pipeline.md) |  |
| [`sn_devops_plan`](../tables/sn_devops_plan.md) | Plan | [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md) | 6 | `team`→[`sys_user_group`](../tables/sys_user_group.md) | A plan, board or project in a planning tool such as Jira or Azure Boards. |
| `sn_devops_plan_version` | Release Version | [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md) | 3 | `plan`→[`sn_devops_plan`](../tables/sn_devops_plan.md) | A release version from the planning tool. |
| `sn_devops_processed_inbound_event` | Processed Inbound Event |  | 31 | `capability`→`sn_devops_tool_type_capability`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md), `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_project` | Project |  | 18 | `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_pull_request` | Pull Request |  | 28 | `approvers`→`sn_devops_participant`, `assignees`→`sn_devops_participant`, `closed_by`→`sn_devops_participant`, `destination_branch`→`sn_devops_branch`, `merged_by`→`sn_devops_participant`, `origin_branch`→`sn_devops_branch`, `raised_by`→`sn_devops_participant`, `repository`→[`sn_devops_repository`](../tables/sn_devops_repository.md), `reviewers`→`sn_devops_participant` | A pull request with its reviewers and dates. No rows. |
| [`sn_devops_repository`](../tables/sn_devops_repository.md) | Repository |  | 25 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `project`→`sn_devops_project`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) | A source code repository known from an outside tool. |
| `sn_devops_software_quality_category` | Software Quality Category |  | 9 |  |  |
| `sn_devops_software_quality_category_detail` | Software Quality Category Detail |  | 10 | `software_quality_scan_detail`→`sn_devops_software_quality_scan_detail`, `sub_category`→`sn_devops_software_quality_sub_category` |  |
| `sn_devops_software_quality_scan_detail` | Software Quality Scan Detail |  | 10 | `category`→`sn_devops_software_quality_category`, `software_quality_summary`→`sn_devops_software_quality_scan_summary` |  |
| `sn_devops_software_quality_scan_summary` | Software Quality Scan Summary |  | 16 | `initiated_by`→`sn_devops_participant`, `project`→`sn_devops_project`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) | One scan by a code quality tool. No rows. |
| `sn_devops_software_quality_scan_summary_relations` | Software Quality Scan Summary Relations |  | 9 | `software_quality_scan_summary`→`sn_devops_software_quality_scan_summary` |  |
| `sn_devops_software_quality_sub_category` | Software Quality Sub Category |  | 10 | `category`→`sn_devops_software_quality_category` |  |
| `sn_devops_st_commits_source` | Commits source |  | 7 | `artifact_version`→[`sn_devops_artifact_version`](../tables/sn_devops_artifact_version.md), `branch`→`sn_devops_branch`, `change_request`→[`change_request`](../tables/change_request.md), `commit`→[`sn_devops_commit`](../tables/sn_devops_commit.md), `pipeline_execution`→[`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md), `repository`→[`sn_devops_repository`](../tables/sn_devops_repository.md) |  |
| `sn_devops_st_permission_check` | Tool permission check |  | 10 | `connection_alias`→`sys_alias`, `release_connection_alias`→`sys_alias`, `tool_integration`→`sn_devops_tool_integration` |  |
| [`sn_devops_step`](../tables/sn_devops_step.md) | Step |  | 24 | `business_service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `change_approval_group`→[`sys_user_group`](../tables/sys_user_group.md), `change_model`→`chg_model`, `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md), `pipeline`→[`sn_devops_pipeline`](../tables/sn_devops_pipeline.md), `standard_change_template`→[`std_change_record_producer`](../tables/std_change_record_producer.md), `template`→`sys_template` | A stage of a pipeline as it is modelled on the platform, with its type and its change control settings. |
| [`sn_devops_step_execution`](../tables/sn_devops_step_execution.md) | Step Execution |  | 21 | `change_request`→[`change_request`](../tables/change_request.md), `orchestration_task`→`sn_devops_orchestration_task`, `pipeline_execution`→[`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md), `step`→[`sn_devops_step`](../tables/sn_devops_step.md), `task_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | One run of one pipeline step. |
| `sn_devops_tag` | Tag |  | 13 | `commit`→[`sn_devops_commit`](../tables/sn_devops_commit.md), `repository`→[`sn_devops_repository`](../tables/sn_devops_repository.md) |  |
| [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Task Execution |  | 28 | `downstream_executions`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md), `environment`→`sn_devops_environment`, `orchestration_task`→`sn_devops_orchestration_task`, `parent_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md), `previous_attempt_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md), `upstream_executions`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | One run of a job in the outside tool. |
| `sn_devops_test_execution` | Test Execution |  | 14 | `project`→`sn_devops_project`, `task_execution`→[`sn_devops_task_execution`](../tables/sn_devops_task_execution.md), `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_test_result` | Test Result |  | 13 | `test_execution`→`sn_devops_test_execution`, `type`→`sn_devops_test_type` |  |
| [`sn_devops_test_summary`](../tables/sn_devops_test_summary.md) | Test Summary |  | 20 | `project`→`sn_devops_project`, `test_type`→`sn_devops_test_type`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) | Totals of one test run: how many tests passed, failed or were skipped. |
| `sn_devops_test_summary_relations` | Test Summary Relations |  | 9 | `test_summary`→[`sn_devops_test_summary`](../tables/sn_devops_test_summary.md) | Connects a test summary with any record. No rows. |
| `sn_devops_test_type` | Test Type |  | 8 |  |  |
| `sn_devops_test_type_mapping` | Test Type Mapping |  | 13 | `test_type`→`sn_devops_test_type`, `tool_integration`→`sn_devops_tool_integration` |  |
| [`sn_devops_tool`](../tables/sn_devops_tool.md) | DevOps Tool |  | 35 | `connection_alias`→`sys_alias`, `connection_credential_template`→`sys_alias_templates`, `feed_connection_alias`→`sys_alias`, `managed_by_group`→[`sys_user_group`](../tables/sys_user_group.md), `release_connection_alias`→`sys_alias`, `secure_token`→`token_verification`, `tool_integration`→`sn_devops_tool_integration` | One connection to an outside DevOps tool, such as Jenkins, GitHub or Jira. |
| `sn_devops_tool_action` | Tool Action | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_devops_tool_capability_mapping` | Tool Integration Capability Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `tool_integration`→`sn_devops_tool_integration`, `tool_type_capability`→`sn_devops_tool_type_capability` |  |
| `sn_devops_tool_configuration` | Tool Configuration |  | 10 | `configuration`→`sn_devops_tool_integration_configuration`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_tool_connection_status` | Tool Connection Status |  | 14 | `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_tool_connectivity_history` | Tool Connectivity History |  | 10 | `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |
| `sn_devops_tool_integration` | DevOps Tool Integration | [`sys_metadata`](../tables/sys_metadata.md) | 12 | `api_manager`→`sys_script_include` |  |
| `sn_devops_tool_integration_configuration` | Tool Integration Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_tool_permission` | Tool permission | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_tool_type_capability` | Tool Integration Capability | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_devops_waiting_reason_tracking` | Waiting Reason Tracking |  | 11 |  |  |
| [`sn_devops_work_item`](../tables/sn_devops_work_item.md) | Work Item | [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md) | 14 | `assignee`→[`sys_user`](../tables/sys_user.md), `assignees`→`sn_devops_participant`, `owner`→[`sys_user`](../tables/sys_user.md), `parent`→[`sn_devops_work_item`](../tables/sn_devops_work_item.md), `plan`→[`sn_devops_plan`](../tables/sn_devops_plan.md) | A story, bug, task or similar item from a planning tool. |

## DevOps Insights

5 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_devops_insights_application_product_detail` | Application Product Detail |  | 7 | `app`→[`sn_devops_app`](../tables/sn_devops_app.md), `products`→[`cmdb_application_product_model`](../tables/cmdb_application_product_model.md) |  |
| `sn_devops_insights_auto_approval_rejection_action` | Auto Approval Rejection Action |  | 7 |  |  |
| `sn_devops_insights_change_request_repo_detail` | Change Request Repo Detail |  | 14 | `business_apps`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `change_request`→[`change_request`](../tables/change_request.md), `pipeline_execution`→[`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md), `products`→[`cmdb_application_product_model`](../tables/cmdb_application_product_model.md), `repositories`→[`sn_devops_repository`](../tables/sn_devops_repository.md), `step_execution`→[`sn_devops_step_execution`](../tables/sn_devops_step_execution.md) | Reporting table that joins a change with its pipeline run and repositories. No rows. |
| `sn_devops_insights_st_summary` | Insights Summary |  | 8 | `application`→[`sn_devops_app`](../tables/sn_devops_app.md), `repositories`→[`sn_devops_repository`](../tables/sn_devops_repository.md) |  |
| `sn_devops_insights_work_item_state_detail` | Work Item State Detail |  | 12 | `apps`→[`sn_devops_app`](../tables/sn_devops_app.md), `configuration_items`→[`cmdb_ci`](../tables/cmdb_ci.md), `repositories`→[`sn_devops_repository`](../tables/sn_devops_repository.md), `services`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `work_item`→[`sn_devops_work_item`](../tables/sn_devops_work_item.md) |  |

## DevOps Workspace

7 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_devops_activity_help` | Activity Help | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `activity_definition`→`sys_pd_activity_definition`, `capability`→`sn_devops_tool_type_capability`, `help_guidance`→`help_guidance`, `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_capability_activity_mapping` | Tool Capability Activity Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `activity_definition`→`sys_pd_activity_definition`, `capability`→`sn_devops_tool_type_capability` |  |
| `sn_devops_recommended_action` | Recommended Action | [`sys_metadata`](../tables/sys_metadata.md) | 10 |  |  |
| `sn_devops_ws_app_activity` | App Activity |  | 4 | `application`→[`sn_devops_app`](../tables/sn_devops_app.md) |  |
| `sn_devops_ws_onboarding_task` | Onboarding task | [`task`](../tables/task.md) | 4 | `onboarding_task_type`→`sn_devops_ws_onboarding_task_type` |  |
| `sn_devops_ws_onboarding_task_type` | Onboarding task type | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `tool_integration`→`sn_devops_tool_integration` |  |
| `sn_devops_ws_st_pipelines_with_change_control` | Pipelines with Change control |  | 5 | `application`→[`sn_devops_app`](../tables/sn_devops_app.md), `name`→[`sn_devops_pipeline`](../tables/sn_devops_pipeline.md), `project`→`sn_devops_project`, `tool`→[`sn_devops_tool`](../tables/sn_devops_tool.md) |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
