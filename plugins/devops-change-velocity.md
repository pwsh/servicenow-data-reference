---
plugin: devops-change-velocity
title: "DevOps Change Velocity"
plugin_id: "sn_devops_chgvlcty"
kind: store_app
labels: ["DevOps Data Model", "DevOps Workspace", "DevOps Insights", "Jenkins v2 Spoke", "Jira Spoke"]
export: instance-planning
release: brazil
doc_type: plugin
---

# DevOps Change Velocity

Collects data from planning, source code, build and test tools, and creates and approves change requests from deployment pipelines. Development teams, change managers and auditors use the data to see which code went into which change.

## What it adds

- Apps, tools, plans, repositories and pipelines as definitions, with a link from the app to the business application.
- Runs of pipelines, steps and jobs, with the change request on the step run.
- Commits, work items, artifact versions and packages, connected through link tables.
- Test and software quality results.
- A devops_change flag and a DevOps category on change_request.
- A workspace, and an Insights app with delivery metrics.

## Install and dependencies

- Name: DevOps Change Velocity (`sn_devops_chgvlcty`)
- Kind: store_app, version 7.1.1
- Checked in export `instance-planning`.
- Installed with it: DevOps Data Model (sn_devops) 7.1.1; DevOps Workspace (sn_devops_ws) 7.1.1; DevOps Insights (sn_devops_insights) 7.1.1; DevOps Integrations (sn_devops_ints) 7.1.1; Jenkins v2 Spoke (sn_jenkinsv2_spoke) 1.4.1; Jira Spoke (sn_jira_spoke) 6.1.3
- Packages (`sys_package` names used in `plugin` tags): DevOps Data Model, DevOps Workspace, DevOps Insights, Jenkins v2 Spoke, Jira Spoke
- Requires:
  - DevOps Data Model (sn_devops), which owns nearly all tables
  - Change Management with change models, for the change requests

## License

A store app. A paid subscription is normally needed in production (inferred, not checked in the docs). It installed on the developer instance.

## On the developer instance (PDI)

- Installed with demo data on 2026-12-16: 3 apps, 3 pipelines, 110 pipeline executions, 448 step executions, 448 task executions, 306 commits, 11 artifact versions and 1 package.
- No rows in sn_devops_change_reference, sn_devops_pull_request, sn_devops_project, sn_devops_environment, sn_devops_m2m_commit_work_item and sn_devops_m2m_artifact_execution.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_devops_app`](../tables/sn_devops_app.md) | One application as seen by the DevOps tools. | DevOps administrators or app owners. |
| [`sn_devops_tool`](../tables/sn_devops_tool.md) | One connection to an outside tool. | DevOps administrators or tool owners. |
| [`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md) | One run of a pipeline. | Events from the orchestration tool. |
| [`sn_devops_step_execution`](../tables/sn_devops_step_execution.md) | One run of a step, with its change request. | Events from the tool. Approval flows update the state. |
| [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | One run of a job, with its result. | Events from the orchestration tool. |
| [`sn_devops_commit`](../tables/sn_devops_commit.md) | One code commit. | Events or imports from the source code tool. |
| [`sn_devops_work_item`](../tables/sn_devops_work_item.md) | One story, bug or task. | Events or imports from the planning tool. |
| [`sn_devops_artifact_version`](../tables/sn_devops_artifact_version.md) | One built version of an artifact. | Calls from the pipeline, or an artifact tool such as JFrog. |
| [`sn_devops_package`](../tables/sn_devops_package.md) | A set of versions released together. | Calls from the pipeline. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_devops_app`](../tables/sn_devops_app.md) | App |  | yes | An application as the DevOps tools see it. |
| [`sn_devops_artifact_version`](../tables/sn_devops_artifact_version.md) | Artifact Version |  | yes | One built version of an artifact, such as a library or a container image. |
| [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md) | Base Planning Item |  | yes | Parent table of plans, work items and release versions that come from planning tools. |
| [`sn_devops_change_reference`](../tables/sn_devops_change_reference.md) | Change Reference |  | yes | A link between a change request and the DevOps data it covers, such as a package, a plan or pipeline runs. |
| [`sn_devops_commit`](../tables/sn_devops_commit.md) | Commit |  | yes | One code commit received from a source code tool. |
| [`sn_devops_package`](../tables/sn_devops_package.md) | Package | [`cmdb_ci`](../tables/cmdb_ci.md) | yes | A set of artifact versions that is released together. |
| [`sn_devops_pipeline`](../tables/sn_devops_pipeline.md) | Pipeline |  | yes | A build or deployment pipeline known from an outside tool. |
| [`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md) | Pipeline Execution |  | yes | One run of a whole pipeline. |
| [`sn_devops_plan`](../tables/sn_devops_plan.md) | Plan | [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md) | yes | A plan, board or project in a planning tool such as Jira or Azure Boards. |
| [`sn_devops_repository`](../tables/sn_devops_repository.md) | Repository |  | yes | A source code repository known from an outside tool. |
| [`sn_devops_step`](../tables/sn_devops_step.md) | Step |  | yes | A stage of a pipeline as it is modelled on the platform, with its type and its change control settings. |
| [`sn_devops_step_execution`](../tables/sn_devops_step_execution.md) | Step Execution |  | yes | One run of one pipeline step. |
| [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Task Execution |  | yes | One run of a job in the outside tool. |
| [`sn_devops_test_summary`](../tables/sn_devops_test_summary.md) | Test Summary |  | yes | Totals of one test run: how many tests passed, failed or were skipped. |
| [`sn_devops_tool`](../tables/sn_devops_tool.md) | DevOps Tool |  | yes | One connection to an outside DevOps tool, such as Jenkins, GitHub or Jira. |
| [`sn_devops_work_item`](../tables/sn_devops_work_item.md) | Work Item | [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md) | yes | A story, bug, task or similar item from a planning tool. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [devops-change-velocity-catalog.md](devops-change-velocity-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| DevOps Data Model | 98 | 1199 | [`sn_devops_app`](../tables/sn_devops_app.md), [`sn_devops_artifact_version`](../tables/sn_devops_artifact_version.md), [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md), [`sn_devops_change_reference`](../tables/sn_devops_change_reference.md), [`sn_devops_commit`](../tables/sn_devops_commit.md), [`sn_devops_package`](../tables/sn_devops_package.md), [`sn_devops_pipeline`](../tables/sn_devops_pipeline.md), [`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md), [`sn_devops_plan`](../tables/sn_devops_plan.md), [`sn_devops_repository`](../tables/sn_devops_repository.md), [`sn_devops_step`](../tables/sn_devops_step.md), [`sn_devops_step_execution`](../tables/sn_devops_step_execution.md), [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md), [`sn_devops_test_summary`](../tables/sn_devops_test_summary.md), [`sn_devops_tool`](../tables/sn_devops_tool.md), [`sn_devops_work_item`](../tables/sn_devops_work_item.md) |
| DevOps Insights | 5 | 48 |  |
| DevOps Workspace | 7 | 40 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`change_request`](../tables/change_request.md) | `devops_change` | DevOps change | boolean |  | Marks a change handled through DevOps. Added by the DevOps data model. |

## Choices added

### `change_request.category`

| Value | Label |
|---|---|
| `DevOps` | DevOps |

## Columns of the new tables

### [`sn_devops_app`](../tables/sn_devops_app.md) App

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True while the app is in use. |
| `business_app` | Business app | reference | [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | Business application in the CMDB that this DevOps app stands for. Use it to reach owners and departments. |
| `creation_source` | Creation source | string |  | How the app record came to exist. The values are not documented here. |
| `log_level` | Log Level | string |  | How much detail is logged for this app. Technical setting. |
| `managed_by_group` | Maintained by | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups that maintain the app. A list, so one row can hold several groups. |
| `name` | Name | string |  | Name of the app. Use it as the label in reports. |
| `owner` | Owner | reference | [`sys_user`](../tables/sys_user.md) | Person who owns the app. |
| `record_type` | Record type | string |  | Technical type marker of the record. |
| `sdlc_component` | SDLC Component | reference | [`cmdb_ci_sdlc_component`](../tables/cmdb_ci_sdlc_component.md) | Software component CI linked to this app. |

### [`sn_devops_artifact_version`](../tables/sn_devops_artifact_version.md) Artifact Version

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `artifact` | Artifact | reference | `sn_devops_artifact` | Artifact that this is a version of. |
| `built_on` | Built on | glide_date_time |  | When the version was built. |
| `name` | Name | string |  | Name of the version. Use it as the label. |
| `pipeline_execution` | Pipeline execution | reference | [`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md) | Pipeline run that built the version. Not the run that deployed it. |
| `semantic_version` | Semantic version | string |  | Version in major.minor.patch form. Decides which commits count for a change. |
| `task_execution` | Built by | reference | [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Job run that built the version. |
| `url` | Version URL | url |  | Link to the version in the outside tool. |
| `version` | Version | string |  | Version as text. Sorting on it puts 10 before 9. |

### [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md) Base Planning Item

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `closed_date` | Completed date | glide_date_time |  | When the item was completed. Empty while it is open. |
| `external_created_date` | External created date | glide_date_time |  | When the item was created in the planning tool. |
| `external_updated_date` | External updated date | glide_date_time |  | When the item last changed in the planning tool. |
| `id` | ID | string |  | Readable key of the item, such as an issue key (inferred). Compare with native_id. |
| `name` | Name | string |  | Title of the item. |
| `native_id` | Native ID | string |  | Identifier of the item in the planning tool. |
| `previous_native_id` | Previous native IDs | glide_list | [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md) | Records with identifiers the item had earlier, for example before a move. |
| `project` | Project | reference | `sn_devops_project` | Project in the tool that holds the item. |
| `start_date` | Start date | glide_date_time |  | When work on the item started. |
| `tool` | Tool | reference | [`sn_devops_tool`](../tables/sn_devops_tool.md) | Planning tool the item comes from. |
| `tool_id` | Tool ID | string |  | Identifier of the tool as text. Use the tool reference for joins. |
| `url` | URL | url |  | Link to the item in the planning tool. |

### [`sn_devops_change_reference`](../tables/sn_devops_change_reference.md) Change Reference

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `app` | App | reference | [`sn_devops_app`](../tables/sn_devops_app.md) | DevOps app that the change request concerns. |
| `change_request` | Change request | reference | [`change_request`](../tables/change_request.md) | Change request that the DevOps data is attached to. |
| `data_type` | Data Type | string |  | Kind of data attached, for example a plan or a pipeline execution. |
| `data_value` | Data Value | string |  | Identifier of the attached data. Read it together with data_type. |
| `initiated_by` | Initiated by | string |  | Who or what started the link. Stored as text. |
| `package_ref` | Package | reference | [`sn_devops_package`](../tables/sn_devops_package.md) | Package that the change releases. |
| `pipeline_executions` | Pipeline executions | glide_list | [`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md) | Pipeline runs covered by the change. A list of references. |

### [`sn_devops_commit`](../tables/sn_devops_commit.md) Commit

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `additions` | Additions | integer |  | Number of lines added. |
| `commit_api_url` | Commit API URL | url |  | Address of the commit in the tool's API. Technical. |
| `commit_id` | Commit ID | string |  | Hash of the commit in the source code tool. Match outside data on this. |
| `commit_reverted` | Commit reverted | reference | [`sn_devops_commit`](../tables/sn_devops_commit.md) | Earlier commit that this one undoes. |
| `commit_url` | Commit URL | url |  | Link to the commit in the outside tool. |
| `committed_at` | Committed at | glide_date_time |  | When the code was committed. Use this date, not the date the record was created. |
| `committer_email` | Committer email | email |  | Email address of the author. Personal data. |
| `deletions` | Deletions | integer |  | Number of lines removed. |
| `invalid_app` | Invalid app | boolean |  | True if the app could not be matched correctly (inferred from the label). |
| `merge` | Merge | boolean |  | True for a merge commit. Consider leaving these out when you measure individual work. |
| `message` | Message | string |  | Commit message. Work item keys in it create the link to the work item. |
| `number` | Number | string |  | Number of the commit record here. The hash is in commit_id. |
| `record_type` | Record type | string |  | Technical type marker of the record. |
| `repository` | Repository | reference | [`sn_devops_repository`](../tables/sn_devops_repository.md) | Repository the commit was made in. Leads to the app and the tool. |
| `revert` | Revert | boolean |  | True if this commit undoes an earlier one. Such commits are left out of change requests. |
| `total_changes` | Total changes | integer |  | Number of lines changed, added and removed together. |
| `total_files` | Total files | integer |  | Number of files touched. |
| `user` | Committer | reference | `sn_devops_committer` | Author as a committer record, not a sys_user. Reach the person through the participant. |
| `work_item` | Work item | reference | [`sn_devops_work_item`](../tables/sn_devops_work_item.md) | A single work item of the commit. Several are linked through sn_devops_m2m_commit_work_item. |

### [`sn_devops_package`](../tables/sn_devops_package.md) Package

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `built_on` | Built on | glide_date_time |  | When the package was put together. |
| `native_id` | Native ID | string |  | Identifier of the package in the outside tool. |
| `package_url` | Package URL | url |  | Link to the package in the outside tool. |
| `production_deploy` | Production deploy | boolean |  | Marks a production deployment of the package. When it is set was not checked. |
| `release_candidate` | Release candidate | boolean |  | True if the package is a candidate for release. |
| `task_execution` | Built by | reference | [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Job run that created the package. |

### [`sn_devops_pipeline`](../tables/sn_devops_pipeline.md) Pipeline

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `app` | App | reference | [`sn_devops_app`](../tables/sn_devops_app.md) | DevOps app the pipeline belongs to. Use it to group pipelines by application. |
| `auto_close_change` | Auto close change | string |  | Whether a finished run only updates its change request or also closes it. |
| `description` | Description | string |  | Free text about the pipeline. |
| `name` | Name | string |  | Name of the pipeline. |
| `native_id` | Native ID | string |  | Identifier of the pipeline in the outside tool. |
| `orch_pipeline` | Orchestration pipeline | string |  | Name of the pipeline in the outside tool, used to match incoming runs. |
| `pipeline_url` | Pipeline URL | url |  | Link to the pipeline in the outside tool. |
| `project` | Project | reference | `sn_devops_project` | Project in the tool that holds the pipeline. |
| `record_type` | Record type | string |  | Technical type marker of the record. |
| `tool` | Tool | reference | [`sn_devops_tool`](../tables/sn_devops_tool.md) | Tool that runs the pipeline. |
| `track` | Track | boolean |  | True if data of this pipeline is collected. False is the starting value. |

### [`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md) Pipeline Execution

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `branch` | Branch | reference | `sn_devops_branch` | Code branch the run was started on. |
| `build_number` | Build number | string |  | Build number given by the outside tool. |
| `build_test_passing_percent` | Build Test Passing % | integer |  | Share of build tests that passed in this run, in percent. |
| `committer_score` | Committer score | decimal |  | Score of the people whose commits are in the run. A risk signal. |
| `critical_vulnerabilities` | Critical vulnerabilities | integer |  | Number of critical security findings reported for the run. |
| `current_step` | Current step | integer |  | Position of the step the run has reached. Compare with total_steps. |
| `duration` | Duration | glide_duration |  | How long the run took. |
| `end_time` | End time | glide_date_time |  | When the run ended. Empty while it is still running. |
| `execution_url` | Pipeline Execution URL | url |  | Link to the run in the outside tool. |
| `important_vulnerabilities` | Important vulnerabilities | integer |  | Number of security findings rated important. Critical ones have their own column. |
| `lead_time` | Lead time | glide_duration |  | Time from the earliest commit until the code reached production. |
| `number` | Number | string |  | Number of the run record. Use it as the label. |
| `package_ref` | Package | reference | [`sn_devops_package`](../tables/sn_devops_package.md) | Package handled by the run. Often the link from a release run to its artifacts. |
| `pipeline` | Pipeline | reference | [`sn_devops_pipeline`](../tables/sn_devops_pipeline.md) | Pipeline that was run. Go through it to reach the app and the tool. |
| `pull_request` | Pull request | reference | `sn_devops_pull_request` | Pull request linked to the run. |
| `sequence_number` | Sequence number | integer |  | Order of this run among others. |
| `start_time` | Start time | glide_date_time |  | When the run began. Use it to place runs in a month. |
| `testing_passed` | Testing passed | boolean |  | True if testing passed. False is also the starting value, so it can mean not tested. |
| `total_steps` | Total steps | integer |  | Number of steps in the run. |

### [`sn_devops_plan`](../tables/sn_devops_plan.md) Plan

Extends [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True while the plan is in use. |
| `discovered` | Discovered | glide_date_time |  | When the plan was first found in the tool. |
| `last_import` | Last import | glide_date_time |  | When data of the plan was last imported. |
| `record_type` | Record type | string |  | Technical type marker of the record. |
| `team` | Team | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group responsible for the plan. |
| `track` | Track | boolean |  | True if work items of this plan are collected. |

### [`sn_devops_repository`](../tables/sn_devops_repository.md) Repository

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `app` | App | reference | [`sn_devops_app`](../tables/sn_devops_app.md) | DevOps app that the repository belongs to. |
| `avg_files_per_commit` | Average files per commit | integer |  | Average number of files touched by a commit. |
| `avg_lines_per_commit` | Average lines per commit | integer |  | Average number of lines changed by a commit. |
| `avg_no_committers` | Average number of committers | integer |  | Average number of people committing. The period is not documented here. |
| `configure_status` | Configure status | string |  | Whether the webhook of the repository has been set up (inferred). |
| `external_created_date` | External created date | glide_date_time |  | When the repository was created in the outside tool. |
| `fork` | Fork | boolean |  | True if the repository is a copy of another one. |
| `name` | Name | string |  | Name of the repository. |
| `native_id` | Native ID | string |  | Identifier of the repository in the outside tool. |
| `project` | Project | reference | `sn_devops_project` | Project in the tool that holds the repository. |
| `record_type` | Record type | string |  | Technical type marker of the record. |
| `repository_score` | Repository score | integer |  | Calculated score of the repository. The formula is not documented here. |
| `repository_url` | Repository URL | url |  | Link to the repository in the outside tool. |
| `tool` | Tool | reference | [`sn_devops_tool`](../tables/sn_devops_tool.md) | Source code tool that hosts the repository. |
| `total_commits` | Total commits | integer |  | Stored count of commits. Can differ from the rows in sn_devops_commit. |
| `total_merges` | Total merges | integer |  | Stored count of merge commits. |
| `total_reverts` | Total reverts | integer |  | Stored count of commits that undo earlier ones. |
| `track` | Track | boolean |  | True if data of this repository is collected. |
| `track_file_changes` | Track file changes | boolean |  | True if changes are also recorded per file. |

### [`sn_devops_step`](../tables/sn_devops_step.md) Step

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `branches` | Change controlled branches | string |  | Branches that need a change request, separated by commas. Only for multibranch pipelines with change_control on. |
| `business_service` | Service | reference | [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Service the step deploys to. Use it to connect deployments with services. |
| `change_approval_group` | Change assignment group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that change requests from this step are assigned to. |
| `change_control` | Change control | boolean |  | True if the step needs a change request before the pipeline goes on. |
| `change_model` | Change model | reference | `chg_model` | Change model for the change requests this step creates. |
| `change_receipt` | Change receipt | boolean |  | True if the change is only recorded and the pipeline does not wait for approval (inferred). |
| `change_type` | Change type | string |  | Change type used when no change model applies. The starting value is normal. |
| `configuration_item` | Configuration item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | CI that the step affects. |
| `impact_threshold` | Impact threshold | string |  | Impact limit used in change decisions (inferred). |
| `name` | Name | string |  | Name of the step. |
| `order` | Order | integer |  | Position of the step within the pipeline. |
| `pipeline` | Pipeline | reference | [`sn_devops_pipeline`](../tables/sn_devops_pipeline.md) | Pipeline that contains the step. |
| `pipeline_stage` | Orchestration stage | string |  | Name of the stage or job in the outside tool, used for matching. |
| `record_type` | Record type | string |  | Technical type marker of the record. |
| `risk_threshold` | Risk threshold | string |  | Risk limit used in change decisions (inferred). |
| `standard_change_template` | Standard change template | reference | [`std_change_record_producer`](../tables/std_change_record_producer.md) | Standard change template for the change requests of this step. |
| `template` | Template | reference | `sys_template` | Template that fills in fields of the change request. |
| `type` | Type | string |  | What the step does. Filter on prod_deploy to count production deployments. |

### [`sn_devops_step_execution`](../tables/sn_devops_step_execution.md) Step Execution

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `calculated_impact` | Calculated impact | string |  | Impact worked out for the change of this step run. |
| `calculated_risk` | Calculated risk | string |  | Risk worked out for the change of this step run. |
| `change_comments` | Change Comments | string |  | Comments about the change decision. |
| `change_request` | Change request | reference | [`change_request`](../tables/change_request.md) | Change request raised for this step run. Empty when no change was needed. |
| `committer_risk_score` | Committer risk score | decimal |  | Risk score based on the people who wrote the commits. |
| `devops_data_on_change` | DevOps data on change | string |  | Whether all DevOps data has reached the change request or only part of it. |
| `duration` | Duration | glide_duration |  | How long the step ran. Whether waiting for approval counts was not checked. |
| `end_time` | End time | glide_date_time |  | When the step ended. Use it as the deployment date for finished production steps. |
| `number` | Number | string |  | Number of the step run record. |
| `orchestration_task` | Orchestration task | reference | `sn_devops_orchestration_task` | Job in the outside tool that carried out the step. |
| `pipeline_execution` | Pipeline execution | reference | [`sn_devops_pipeline_execution`](../tables/sn_devops_pipeline_execution.md) | Pipeline run that this step run is part of. |
| `start_time` | Start time | glide_date_time |  | When the step began. |
| `state` | State | string |  | Progress of the step. Covers both the work and the change decision. |
| `step` | Step | reference | [`sn_devops_step`](../tables/sn_devops_step.md) | Step definition. Holds the type, the service and the change settings. |
| `task_execution` | Task execution | reference | [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Job run behind the step. Holds the result, the log and the links to commits. |

### [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) Task Execution

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `build_number` | Build number | string |  | Build number given by the outside tool. |
| `downstream_executions` | Downstream executions | glide_list | [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Job runs that came after this one. A list of references. |
| `duration` | Duration | glide_duration |  | How long the job ran. |
| `end_time` | End time | glide_date_time |  | When the job ended. Empty while it is running. |
| `environment` | Environment | reference | `sn_devops_environment` | Environment the job deployed to or ran in. |
| `execution_url` | Task Execution URL | url |  | Link to the job run in the outside tool. |
| `has_child` | Has Child Execution | boolean |  | True if other job runs sit below this one. |
| `imported` | Imported | boolean |  | True if the run was loaded by an import rather than received as a live event (inferred). |
| `log` | Log | string |  | Log text of the job run. Can be long, leave out of exports. |
| `log_url` | Log URL | url |  | Link to the log in the outside tool. |
| `native_id` | Native ID | string |  | Identifier of the run in the outside tool. |
| `number` | Number | string |  | Number of the job run record. |
| `orchestration_task` | Orchestration task | reference | `sn_devops_orchestration_task` | Job that was run. |
| `parent_execution` | Parent execution | reference | [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Job run directly above this one. |
| `post_processing_complete` | Post processing complete | boolean |  | True once the platform has finished handling the run's data. |
| `previous_attempt_execution` | Previous attempt execution | reference | [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Earlier attempt of the same run. Filled in on a retry, so check it before counting. |
| `processing_errors` | Processing errors | string |  | Errors met while handling the run's data. |
| `processing_status` | Processing status | string |  | Whether the run's data was handled. This is not the result of the job. |
| `result` | Result | string |  | Outcome of the job in the tool. Use this for success and failure rates. |
| `start_time` | Start time | glide_date_time |  | When the job began. |
| `trigger_type` | Trigger type | string |  | What started the job: an earlier job, a person or a source code change. |
| `upstream_executions` | Upstream executions | glide_list | [`sn_devops_task_execution`](../tables/sn_devops_task_execution.md) | Job runs that came before this one. A list of references. |

### [`sn_devops_test_summary`](../tables/sn_devops_test_summary.md) Test Summary

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `blocked_tests` | Blocked tests | integer |  | Number of tests that could not be run. |
| `duration` | Duration | float |  | Length of the test run in seconds. |
| `failed_tests` | Failed tests | integer |  | Number of tests that failed. |
| `finish_time` | Finish time | glide_date_time |  | When the test run ended. |
| `name` | Name | string |  | Name of the test run. |
| `passed_tests` | Passed tests | integer |  | Number of tests that passed. |
| `passing_percent` | Passing % | integer |  | Share of tests that passed, in percent. Weight it by total_tests before averaging. |
| `project` | Project | reference | `sn_devops_project` | Project in the tool that the tests belong to. |
| `skipped_tests` | Skipped tests | integer |  | Number of tests left out. |
| `start_time` | Start time | glide_date_time |  | When the test run began. |
| `test_type` | Test type | reference | `sn_devops_test_type` | Kind of test, such as unit or functional. |
| `tool` | Tool | reference | [`sn_devops_tool`](../tables/sn_devops_tool.md) | Tool that reported the tests. |
| `total_tests` | Total tests | integer |  | Number of tests in the run. |
| `url` | Test URL | url |  | Link to the test results in the outside tool. |

### [`sn_devops_tool`](../tables/sn_devops_tool.md) DevOps Tool

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `allow_access_to_app_owners` | All App Owners can view and associate tool objects to applications | boolean |  | True if every app owner may see the tool's plans, repositories and pipelines and link them to an app. |
| `configuration_status` | Configuration status | string |  | Whether the webhook that sends data from the tool has been set up. |
| `connected_date` | Connected date | glide_date_time |  | When the tool was connected. |
| `connection_alias` | Connection alias | reference | `sys_alias` | Connection and credential alias used to call the tool. |
| `connection_credential_template` | Connection and credential template | reference | `sys_alias_templates` | Template used to create the connection and its credentials. |
| `connection_state` | Connection state | string |  | Whether the tool is connected. For a broader health view use overall_status. |
| `creation_source` | Creation source | string |  | How the tool record came to exist. The values are not documented here. |
| `credential_expiry` | Credentials expiration | glide_date_time |  | When the stored credentials stop working. Useful for finding connections about to break. |
| `external_url` | External URL | url |  | Address of the tool for outside access. |
| `feed_connection_alias` | Feed connection alias | reference | `sys_alias` | Connection alias used for the tool's package feeds (inferred). |
| `last_discovery` | Last discovery | glide_date_time |  | When plans, repositories and pipelines were last discovered from the tool. |
| `last_event_received` | Last webhook activity | glide_date_time |  | When the tool last sent a webhook message. An old date can mean missing data. |
| `last_permission_check` | Last permission check | glide_date_time |  | When the rights of the stored credentials were last tested. |
| `last_permission_check_result` | Permission check result | string |  | Outcome of the last test of the credentials' rights. |
| `managed_by_group` | Maintained by | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups that maintain the tool. Empty means access depends on roles alone. |
| `manual_configuration` | Manual configuration | boolean |  | True if the webhook was set up by hand (inferred). |
| `name` | Name | string |  | Name given to the tool connection. |
| `overall_status` | Overall status | string |  | Combined health of the connection. Best column for finding tools that need work. |
| `project_count` | Projects | string |  | Number of projects in the tool. Stored as text, so convert it before doing maths. |
| `record_type` | Record type | string |  | Technical type marker of the record. |
| `release_connection_alias` | Release connection alias | reference | `sys_alias` | Connection alias used for the tool's release service (inferred). |
| `secure_token` | Secure Token | reference | `token_verification` | Token that verifies calls coming from the tool. Sensitive, leave out of reports. |
| `tool_integration` | Tool integration | reference | `sn_devops_tool_integration` | Kind of product, such as Jenkins or GitHub. Group tools by this. |
| `tool_url` | Tool URL | url |  | Address of the tool itself. |
| `track_specific_pipeline` | Track Specific Pipeline | boolean |  | True if only chosen pipelines are followed (inferred from the label). |
| `valid_credentials` | Tool credentials | boolean |  | True if the stored credentials work. |
| `webhook` | Webhook | string |  | State of the webhook that delivers the tool's events. |
| `webhook_url` | Webhook URL | url |  | Address to which the tool sends its events. |

### [`sn_devops_work_item`](../tables/sn_devops_work_item.md) Work Item

Extends [`sn_devops_base_planning_item`](../tables/sn_devops_base_planning_item.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True while the work item is open. |
| `assignee` | Assignee | reference | [`sys_user`](../tables/sys_user.md) | Person working on the item, as a platform user. Can be empty if no user matches. |
| `assignees` | Assignees | glide_list | `sn_devops_participant` | All people on the item, as participant records from the tool. A list. |
| `description` | Description | string |  | Full text of the item. |
| `native_state` | Native State | string |  | State exactly as named in the planning tool. |
| `native_type` | Native Type | string |  | Type exactly as named in the planning tool. |
| `number` | Number | string |  | Number of the work item record here, not the key used in the planning tool. |
| `owner` | Owner | reference | [`sys_user`](../tables/sys_user.md) | Person who owns the item, as a platform user. |
| `parent` | Parent | reference | [`sn_devops_work_item`](../tables/sn_devops_work_item.md) | Work item above this one, for example the epic of a story. |
| `plan` | Plan | reference | [`sn_devops_plan`](../tables/sn_devops_plan.md) | Plan the item belongs to. Leads to the app. |
| `record_type` | Record type | string |  | Technical type marker of the record. |
| `state` | State | string |  | State translated to common values. Use it to compare items from different tools. |
| `type` | Type | string |  | Kind of item translated to common values, such as story or bug. |
| `unique_key` | Unique Key | string |  | Technical key that prevents duplicate items (inferred). |

## Notes for models

- From commit to change with artifacts: sn_devops_commit, sn_devops_m2m_artifact_version_commit, sn_devops_artifact_version, sn_devops_m2m_artifact_version_package, sn_devops_package, sn_devops_pipeline_execution (package_ref), sn_devops_step_execution, change_request.
- From commit to change without artifacts: sn_devops_commit, sn_devops_m2m_commit_execution, sn_devops_task_execution, sn_devops_step_execution, change_request.
- A step is the modelled stage, an orchestration task is the job in the tool, and an execution is one run. The step execution points to the pipeline execution and the task execution.
- To separate DevOps changes from others, filter change_request on devops_change.
- By default old rows are archived after 9 months and deleted 36 months after that.
- The classic Insights dashboard is deprecated for new users. The workspace has the newer one.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/devops-landing-page-new.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-overview.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-commits-release.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/commits-and-task-executions-in-devops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/associating-multiple-work-items-to-a-commit-in-devops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/devops-change-multimodel.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-insights-standard.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/insights-dashboard-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/retrieve-change-request-data-using-devopschangerelationshiphelper-script.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
