---
plugin: grc-audit-management
title: "GRC: Audit Management"
plugin_id: "sn_audit"
kind: store_app
labels: ["GRC: Audit Management", "GRC: Advanced Audit", "GRC: Audit Management Workspace"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# GRC: Audit Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [grc-audit-management.md](grc-audit-management.md).

## GRC: Advanced Audit

15 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_audit_advanced_auditable_unit` | Auditable Unit |  | 20 | `owner`→[`sys_user`](../tables/sys_user.md), `owning_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| [`sn_audit_advanced_engagement_project`](../tables/sn_audit_advanced_engagement_project.md) | Engagement Project | [`pm_project`](../tables/pm_project.md) | 2 | `plan`→`sn_audit_advanced_plan` | An audit engagement kept as a project. |
| `sn_audit_advanced_m2m_audit_task_milestone` | Audit Task to Milestone |  | 9 | `audit_task`→`sn_audit_task`, `milestone`→`sn_audit_advanced_milestone` |  |
| `sn_audit_advanced_m2m_unit_authority_document` | Auditable Unit To Authority Document |  | 9 | `authority_document`→[`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md), `sn_auditable_unit`→`sn_audit_advanced_auditable_unit` |  |
| `sn_audit_advanced_m2m_unit_business_application` | Auditable Unit To Business Application |  | 9 | `business_application`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `sn_auditable_unit`→`sn_audit_advanced_auditable_unit` |  |
| `sn_audit_advanced_m2m_unit_business_process` | Auditable Unit To Business Process |  | 9 | `business_process`→[`cmdb_ci_business_process`](../tables/cmdb_ci_business_process.md), `sn_auditable_unit`→`sn_audit_advanced_auditable_unit` |  |
| `sn_audit_advanced_m2m_unit_business_unit` | Auditable Unit To Business Unit |  | 9 | `business_unit`→[`business_unit`](../tables/business_unit.md), `sn_auditable_unit`→`sn_audit_advanced_auditable_unit` |  |
| `sn_audit_advanced_m2m_unit_cmn_department` | Auditable Unit To Department |  | 9 | `department`→[`cmn_department`](../tables/cmn_department.md), `sn_auditable_unit`→`sn_audit_advanced_auditable_unit` |  |
| `sn_audit_advanced_m2m_unit_location` | Auditable Unit To Location |  | 9 | `location`→[`cmn_location`](../tables/cmn_location.md), `sn_auditable_unit`→`sn_audit_advanced_auditable_unit` |  |
| `sn_audit_advanced_m2m_unit_policy` | Auditable Unit To Policy |  | 9 | `policy`→[`sn_compliance_policy`](../tables/sn_compliance_policy.md), `sn_auditable_unit`→`sn_audit_advanced_auditable_unit` |  |
| `sn_audit_advanced_m2m_unit_product_model` | Auditable Unit To Product |  | 9 | `product`→[`cmdb_model`](../tables/cmdb_model.md), `sn_auditable_unit`→`sn_audit_advanced_auditable_unit` |  |
| `sn_audit_advanced_m2m_unit_vendor` | Auditable Unit To Vendor |  | 9 | `sn_auditable_unit`→`sn_audit_advanced_auditable_unit`, `vendor`→[`core_company`](../tables/core_company.md) |  |
| `sn_audit_advanced_milestone` | Milestone | [`planned_task`](../tables/planned_task.md) | 4 | `functional_domain`→`sn_grc_functional_domain` |  |
| `sn_audit_advanced_observation` | Observation | `sn_grc_advanced_triage` | 8 | `audit_task`→`sn_audit_task`, `confidential_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_users`→[`sys_user`](../tables/sys_user.md), `engagement`→[`sn_audit_engagement`](../tables/sn_audit_engagement.md), `respondent`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_audit_advanced_plan` | Plan | [`planned_task`](../tables/planned_task.md) | 20 | `approver`→[`sys_user`](../tables/sys_user.md), `approvers`→[`sys_user`](../tables/sys_user.md), `functional_domain`→`sn_grc_functional_domain` |  |

## GRC: Audit Management

19 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_audit_activity` | Activity | `sn_audit_task` | 0 |  |  |
| `sn_audit_asmnt_procedure` | Assessment procedure template |  | 13 |  |  |
| `sn_audit_asmnt_procedure_control_test` | Assessment procedure |  | 15 | `control_test`→`sn_audit_control_test` |  |
| `sn_audit_asmnt_procedure_test_plan` | Assessment procedure plan |  | 12 | `test_plan`→`sn_audit_test_plan` |  |
| `sn_audit_base_test` | Base Audit Test |  | 17 | `functional_domain`→`sn_grc_functional_domain` |  |
| `sn_audit_control_test` | Control test | `sn_audit_task` | 19 | `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `issue`→[`sn_grc_issue`](../tables/sn_grc_issue.md), `test_plan`→`sn_audit_test_plan` | Test of one control during an audit. |
| [`sn_audit_engagement`](../tables/sn_audit_engagement.md) | Engagement | [`planned_task`](../tables/planned_task.md) | 37 | `approvers`→[`sys_user`](../tables/sys_user.md), `auditors`→[`sys_user`](../tables/sys_user.md), `confidential_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_users`→[`sys_user`](../tables/sys_user.md), `functional_domain`→`sn_grc_functional_domain`, `kb_article`→[`kb_knowledge`](../tables/kb_knowledge.md), `kb_article_draft`→[`kb_knowledge`](../tables/kb_knowledge.md), `kb_knowledge_base`→[`kb_knowledge_base`](../tables/kb_knowledge_base.md), `project`→[`sn_audit_advanced_engagement_project`](../tables/sn_audit_advanced_engagement_project.md), `report_template`→`sn_audit_report_template`, `timecard_approver`→[`sys_user`](../tables/sys_user.md), `top_plan`→`sn_audit_advanced_plan` | An audit engagement: one audit with its scope, auditors, dates, findings and result. |
| `sn_audit_interview` | Interview | `sn_audit_task` | 4 | `other_contacts`→[`sys_user`](../tables/sys_user.md), `primary_contact`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_audit_m2m_control_engagement` | Control to Engagement |  | 9 | `sn_audit_engagement`→[`sn_audit_engagement`](../tables/sn_audit_engagement.md), `sn_compliance_control`→[`sn_compliance_control`](../tables/sn_compliance_control.md) | Controls in scope of an engagement. |
| `sn_audit_m2m_profile_engagement` | Entity to Engagement |  | 9 | `sn_audit_engagement`→[`sn_audit_engagement`](../tables/sn_audit_engagement.md), `sn_grc_profile`→[`sn_grc_profile`](../tables/sn_grc_profile.md) | Entities in scope of an engagement. |
| `sn_audit_m2m_risk_engagement` | Risk to Engagement |  | 9 | `sn_audit_engagement`→[`sn_audit_engagement`](../tables/sn_audit_engagement.md), `sn_risk_risk`→[`sn_risk_risk`](../tables/sn_risk_risk.md) | Risks in scope of an engagement. |
| `sn_audit_m2m_test_plan_engagement` | Test plan to Engagement |  | 9 | `sn_audit_engagement`→[`sn_audit_engagement`](../tables/sn_audit_engagement.md), `sn_audit_test_plan`→`sn_audit_test_plan` |  |
| `sn_audit_m2m_test_temp_asmnt_procedure` | Test template to Assessment procedure |  | 10 | `sn_audit_asmnt_procedure`→`sn_audit_asmnt_procedure`, `sn_audit_test_template`→`sn_audit_test_template` |  |
| `sn_audit_report_template` | Audit Report Template |  | 13 |  |  |
| `sn_audit_task` | Audit task | [`planned_task`](../tables/planned_task.md) | 5 | `confidential_user_groups`→[`sys_user_group`](../tables/sys_user_group.md), `confidential_users`→[`sys_user`](../tables/sys_user.md), `functional_domain`→`sn_grc_functional_domain`, `sn_audit_engagement`→[`sn_audit_engagement`](../tables/sn_audit_engagement.md) | Parent of audit work such as control tests, interviews and walkthroughs. |
| `sn_audit_test_plan` | Test plan | `sn_audit_base_test` | 5 | `control`→[`sn_compliance_control`](../tables/sn_compliance_control.md), `test_template`→`sn_audit_test_template` |  |
| `sn_audit_test_template` | Test template | `sn_audit_base_test` | 4 | `policy_statement`→[`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) |  |
| `sn_audit_walkthrough` | Walkthrough | `sn_audit_task` | 6 | `other_contacts`→[`sys_user`](../tables/sys_user.md), `primary_contact`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_grc_m2m_issue_engagement` | Issue to Engagement | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | 1 | `sn_audit_engagement`→[`sn_audit_engagement`](../tables/sn_audit_engagement.md) |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
