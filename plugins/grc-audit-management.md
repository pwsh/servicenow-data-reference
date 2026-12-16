---
plugin: grc-audit-management
title: "GRC: Audit Management"
plugin_id: "sn_audit"
kind: store_app
labels: ["GRC: Audit Management", "GRC: Advanced Audit", "GRC: Audit Management Workspace"]
export: instance-modules
release: brazil
doc_type: plugin
---

# GRC: Audit Management

Plans and runs internal audits: engagements with their scope, audit tasks and control tests, findings and report.

## What it adds

- Audit engagements, tasks, control tests and test plans.
- Links from an engagement to the entities, controls and risks in scope.
- Audit plans, projects and milestones (Advanced Audit).

## Install and dependencies

- Name: GRC: Audit Management (`sn_audit`)
- Kind: store_app, version 23.0.2
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): GRC: Audit Management, GRC: Advanced Audit, GRC: Audit Management Workspace
- Requires:
  - GRC: Profiles (sn_grc)
  - GRC: Policy and Compliance Management (sn_compliance)

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- Demo data is present: 25 engagements.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_audit_engagement`](../tables/sn_audit_engagement.md) | One audit. | Audit managers; auditors update it during the work. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_audit_advanced_engagement_project`](../tables/sn_audit_advanced_engagement_project.md) | Engagement Project | [`pm_project`](../tables/pm_project.md) | yes | An audit engagement kept as a project. |
| [`sn_audit_engagement`](../tables/sn_audit_engagement.md) | Engagement | [`planned_task`](../tables/planned_task.md) | yes | An audit engagement: one audit with its scope, auditors, dates, findings and result. |
| `sn_grc_m2m_issue_engagement` | Issue to Engagement | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | no |  |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [grc-audit-management-catalog.md](grc-audit-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| GRC: Advanced Audit | 15 | 144 | [`sn_audit_advanced_engagement_project`](../tables/sn_audit_advanced_engagement_project.md) |
| GRC: Audit Management | 19 | 197 | [`sn_audit_engagement`](../tables/sn_audit_engagement.md) |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`sn_compliance_control`](../tables/sn_compliance_control.md) | `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit and hidden from second-line users. |
| [`sn_compliance_control`](../tables/sn_compliance_control.md) | `source_control` | Audit entry source | reference | [`sn_compliance_control`](../tables/sn_compliance_control.md) | Control an internal audit copy was made from. |
| [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit and hidden from second-line users. |
| [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | `source_control_objective` | Audit entry source | reference | [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | Control objective an internal audit copy was made from. |
| [`sn_grc_issue`](../tables/sn_grc_issue.md) | `sn_audit_engagement` | Engagement | reference | [`sn_audit_engagement`](../tables/sn_audit_engagement.md) | Audit engagement the issue belongs to. |
| [`sn_grc_profile`](../tables/sn_grc_profile.md) | `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit (third line) and hidden from second-line users. |
| [`sn_risk_definition`](../tables/sn_risk_definition.md) | `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit and hidden from second-line users. |
| [`sn_risk_definition`](../tables/sn_risk_definition.md) | `source_risk_statement` | Audit entry source | reference | [`sn_risk_definition`](../tables/sn_risk_definition.md) | Risk statement an internal audit copy was made from. |
| [`sn_risk_risk`](../tables/sn_risk_risk.md) | `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit and hidden from second-line users. |
| [`sn_risk_risk`](../tables/sn_risk_risk.md) | `source_risk` | Audit entry source | reference | [`sn_risk_risk`](../tables/sn_risk_risk.md) | Risk an internal audit copy was made from. |

## Choices added

_None found._

## Columns of the new tables

### [`sn_audit_advanced_engagement_project`](../tables/sn_audit_advanced_engagement_project.md) Engagement Project

Extends [`pm_project`](../tables/pm_project.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `objectives` | Objectives | string |  | What the audit engagement should find out. |
| `plan` | Plan | reference | `sn_audit_advanced_plan` | Audit plan the engagement belongs to. |

### [`sn_audit_engagement`](../tables/sn_audit_engagement.md) Engagement

Extends [`planned_task`](../tables/planned_task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `actual_resources` | Actual resources | glide_duration |  | Hours actually spent. |
| `approvers` | Approvers | glide_list | [`sys_user`](../tables/sys_user.md) | People who approve the engagement. |
| `audit_end_date` | Audit period end | glide_date |  | End of the period being audited. |
| `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit and hidden from second-line users. |
| `audit_period_end` | Engagement planned end | glide_date |  | Planned end of the engagement itself. Despite the name, this is not the audited period. |
| `audit_period_start` | Engagement planned start | glide_date |  | Planned start of the engagement itself. Despite the name, this is not the audited period. |
| `audit_start_date` | Audit period start | glide_date |  | Start of the period being audited. |
| `auditors` | Auditors | glide_list | [`sys_user`](../tables/sys_user.md) | Auditors assigned to the engagement. |
| `confidential_user_groups` | Allowed groups | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups that may read a confidential engagement. |
| `confidential_users` | Allowed users | glide_list | [`sys_user`](../tables/sys_user.md) | People who may read a confidential engagement. |
| `engagement_actual_end` | Engagement actual end | glide_date_time |  | Actual end of the engagement. |
| `engagement_actual_start` | Engagement actual start | glide_date_time |  | Actual start of the engagement. |
| `engagement_budgeted_resources` | Budgeted resources | glide_duration |  | Budgeted hours. |
| `engagement_ends` | Engagement ends | string |  | State change that sets the actual end date. |
| `engagement_starts` | Engagement starts | string |  | State change that sets the actual start date. |
| `engagement_type` | Type | string |  | Kind of audit. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | GRC areas in whose workspaces the engagement appears. |
| `high_priority_issues` | High priority issues | integer |  | Number of critical and high priority issues. |
| `is_confidential` | Confidential | boolean |  | True if access is limited to the allowed users and groups. |
| `kb_article` | Report | reference | [`kb_knowledge`](../tables/kb_knowledge.md) | Published audit report. |
| `kb_article_draft` | KB article draft | reference | [`kb_knowledge`](../tables/kb_knowledge.md) | Draft of the audit report article. |
| `kb_knowledge_base` | Report knowledge base | reference | [`kb_knowledge_base`](../tables/kb_knowledge_base.md) | Knowledge base the report is published to. |
| `milestones_progress` | Milestones progress | string |  | Whether milestones are overdue or on track. |
| `name` | Name | string |  | Name of the engagement. |
| `objectives` | Objectives | string |  | What the audit is meant to establish. |
| `opinion` | Opinion | string |  | The auditors' conclusion in words. |
| `planned_resources` | Planned resources | glide_duration |  | Planned hours. |
| `project` | Project | reference | [`sn_audit_advanced_engagement_project`](../tables/sn_audit_advanced_engagement_project.md) | Project behind the engagement when advanced planning is used. |
| `rem_expense_budget` | Remaining expense budget (%) | integer |  | Remaining expense budget in percent. |
| `rem_resource_budget` | Remaining resource budget (%) | integer |  | Remaining resource budget in percent. |
| `remaining_budgeted_expenses` | Remaining budgeted expenses | currency |  | Remaining expense budget in currency. |
| `report_template` | Report template | reference | `sn_audit_report_template` | Template for the audit report. |
| `result` | Result | string |  | Overall result of the audit. |
| `task_percent_complete` | Fieldwork complete (%) | percent_complete |  | Progress of the audit tasks in percent. |
| `template_type` | Template type | string |  | Kind of report template. |
| `timecard_approver` | Time card approvers | glide_list | [`sys_user`](../tables/sys_user.md) | People who approve time cards booked on the engagement. |
| `top_plan` | Parent plan | reference | `sn_audit_advanced_plan` | Audit plan the engagement belongs to. |

### `sn_grc_m2m_issue_engagement` Issue to Engagement

Extends [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `sn_audit_engagement` | Name | reference | [`sn_audit_engagement`](../tables/sn_audit_engagement.md) | Name |

## Notes for models

- Findings are GRC issues: sn_grc_issue.sn_audit_engagement.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/audit-management/c_Engagements.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
