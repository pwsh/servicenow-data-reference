---
plugin: grc-policy-and-compliance
title: "GRC: Policy and Compliance Management"
plugin_id: "sn_compliance"
kind: store_app
labels: ["GRC: Policy and Compliance Management", "GRC: Profiles", "GRC: Compliance Assessment", "GRC: Advanced Core", "GRC: Metrics", "GRC: taxonomy management", "GRC Change Management Core", "GRC Feature roles", "Business domain", "Unified Content Management"]
export: instance-modules
release: brazil
doc_type: plugin
---

# GRC: Policy and Compliance Management

Keeps the organisation's policies, the laws and standards behind them, and the controls that show whether each system, process or supplier follows them. The shared GRC tables (entities, content, items, documents, issues) come with it and are also used by risk and audit management.

## What it adds

- A library of general records: policies, control objectives, and citations from laws and standards.
- Entities (sn_grc_profile), which tie the library to real things such as CIs, departments and suppliers.
- Controls: a control objective applied to one entity, with an owner and a compliance status.
- Issues and remediation tasks when something fails, and policy exceptions with approval.
- Indicators that test controls automatically, including results from Configuration Compliance.

## Install and dependencies

- Name: GRC: Policy and Compliance Management (`sn_compliance`)
- Kind: store_app, version 23.0.2
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): GRC: Policy and Compliance Management, GRC: Profiles, GRC: Compliance Assessment, GRC: Advanced Core, GRC: Metrics, GRC: taxonomy management, GRC Change Management Core, GRC Feature roles, Business domain, Unified Content Management
- Requires:
  - GRC: Profiles (sn_grc)
  - GRC: GRC Profile Dependencies (com.snc.grc_profile_dep)

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- Demo data was loaded: 1,994 controls and 322 entities.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_grc_profile`](../tables/sn_grc_profile.md) | One thing that is managed for risk and compliance, such as a server or an application. | Generated from source records through entity filters, or created by GRC users. |
| [`sn_compliance_policy`](../tables/sn_compliance_policy.md) | One internal policy. | Policy owners and compliance managers; approvers publish it. |
| [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | One control objective. | Compliance managers, or an import from a content provider. |
| [`sn_compliance_control`](../tables/sn_compliance_control.md) | One control objective applied to one entity. | Generated when a control objective is linked to entities; owners attest it, indicators and scan results update the status. |
| [`sn_compliance_citation`](../tables/sn_compliance_citation.md) | One requirement of a law or standard. | Imported from a content provider or entered by compliance managers. |
| [`sn_grc_issue`](../tables/sn_grc_issue.md) | One problem with a control, risk, policy or supplier. | Failed indicators, attestations and control tests, auditors, or users by hand. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md) | Authority document | [`sn_grc_document`](../tables/sn_grc_document.md) | yes | An external law, regulation or standard the organisation must follow, such as ISO 27001 or PCI DSS. |
| [`sn_compliance_citation`](../tables/sn_compliance_citation.md) | Citation | [`sn_grc_content`](../tables/sn_grc_content.md) | yes | One requirement in a law, regulation or standard, such as a numbered paragraph. |
| [`sn_compliance_control`](../tables/sn_compliance_control.md) | Control | [`sn_grc_item`](../tables/sn_grc_item.md) | yes | A control: one control objective applied to one entity, with its owner and its compliance status. |
| `sn_compliance_control_requirement` | Control requirement | [`sn_grc_item`](../tables/sn_grc_item.md) | no |  |
| [`sn_compliance_m2m_statement_citation`](../tables/sn_compliance_m2m_statement_citation.md) | Control Objective to Citation |  | yes | Link between a control objective and a citation. |
| [`sn_compliance_policy`](../tables/sn_compliance_policy.md) | Policy | [`sn_grc_document`](../tables/sn_grc_document.md) | yes | An internal policy, standard or procedure, with its owner, approval, validity and publication. |
| `sn_compliance_policy_acknowledgement` | Acknowledgement Campaign | [`task`](../tables/task.md) | no | Confirmation by a user that they read a policy. |
| [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | Control objective | [`sn_grc_content`](../tables/sn_grc_content.md) | yes | A control objective: one requirement the organisation sets itself, such as a maximum password age. |
| `sn_compliance_policy_stmt_requirement` | Control objective requirement | [`sn_grc_content`](../tables/sn_grc_content.md) | no |  |
| `sn_grc_advanced_evidence_request` | Evidence request | [`task`](../tables/task.md) | no |  |
| `sn_grc_advanced_evidence_response` | Evidence | [`task`](../tables/task.md) | no |  |
| `sn_grc_advanced_triage` | Triage | [`task`](../tables/task.md) | no |  |
| `sn_grc_change_mgmt_change_task` | Change Task | [`task`](../tables/task.md) | no |  |
| [`sn_grc_content`](../tables/sn_grc_content.md) | Content |  | yes | Parent class of the GRC library: control objectives, citations and risk statements. |
| [`sn_grc_document`](../tables/sn_grc_document.md) | Document |  | yes | Parent class of GRC documents: policies, authority documents (laws and standards) and risk frameworks. |
| `sn_grc_indicator_task` | Indicator Task | [`task`](../tables/task.md) | no | Manual task for an indicator. |
| [`sn_grc_issue`](../tables/sn_grc_issue.md) | Issue | [`planned_task`](../tables/planned_task.md) | yes | A GRC issue: something is wrong with a control, a risk, a policy or a third party and must be fixed or accepted. |
| [`sn_grc_item`](../tables/sn_grc_item.md) | Item |  | yes | Parent class of controls and risks: one library record applied to one entity. |
| [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | Issue to base object |  | yes | Parent class for links between a GRC issue and other GRC records. |
| `sn_grc_m2m_issue_content` | Issue to Content | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | no |  |
| `sn_grc_m2m_issue_document` | Issue to Document | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | no |  |
| [`sn_grc_m2m_issue_item`](../tables/sn_grc_m2m_issue_item.md) | Issue to Item | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | yes | Link between a GRC issue and a control or risk. |
| `sn_grc_m2m_issue_to_entity` | Issue to Entity | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | no |  |
| `sn_grc_metric_campaign_cycle` | Campaign cycle | [`task`](../tables/task.md) | no |  |
| `sn_grc_metric_data_task` | Metric Data Task | [`task`](../tables/task.md) | no |  |
| [`sn_grc_profile`](../tables/sn_grc_profile.md) | Entity |  | yes | An entity: anything the organisation wants to manage risk and compliance for, such as a server, a business application, a process, a department or a supplier. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [grc-policy-and-compliance-catalog.md](grc-policy-and-compliance-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Business domain | 2 | 8 |  |
| GRC Change Management Core | 1 | 3 |  |
| GRC Feature roles | 1 | 9 |  |
| GRC: Advanced Core | 6 | 95 |  |
| GRC: Compliance Assessment | 3 | 28 |  |
| GRC: Metrics | 55 | 553 |  |
| GRC: Policy and Compliance Management | 43 | 468 | [`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md), [`sn_compliance_citation`](../tables/sn_compliance_citation.md), [`sn_compliance_control`](../tables/sn_compliance_control.md), [`sn_compliance_m2m_statement_citation`](../tables/sn_compliance_m2m_statement_citation.md), [`sn_compliance_policy`](../tables/sn_compliance_policy.md), [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) |
| GRC: Profiles | 112 | 1271 | [`sn_grc_content`](../tables/sn_grc_content.md), [`sn_grc_document`](../tables/sn_grc_document.md), [`sn_grc_issue`](../tables/sn_grc_issue.md), [`sn_grc_item`](../tables/sn_grc_item.md), [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md), [`sn_grc_m2m_issue_item`](../tables/sn_grc_m2m_issue_item.md), [`sn_grc_profile`](../tables/sn_grc_profile.md) |
| GRC: taxonomy management | 6 | 75 |  |
| Unified Content Management | 31 | 266 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_grc_group_type` | Response type | string |  | Whether grouped GRC assessments share one answer or have separate ones. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_grc_item` | Control/Risk/Requirement | reference | [`sn_grc_item`](../tables/sn_grc_item.md) | Control, risk or requirement being assessed. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_grc_parent` | Grouped assessment | reference | [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | Group instance that contains this one. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_grc_profile` | Entity | reference | [`sn_grc_profile`](../tables/sn_grc_profile.md) | GRC entity being assessed. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `sn_grc_status` | Processing status | string |  | Technical processing status of the group. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `take_attestation` | Take attestation | glide_action_list |  | Technical action button. No report value. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | `view_response` | View responses | glide_action_list |  | Technical action button. No report value. |
| [`asmt_metric_type`](../tables/asmt_metric_type.md) | `grc_classification` | Classification | reference | `sn_grc_choice` | Classification used by the GRC applications. |
| [`asmt_metric_type`](../tables/asmt_metric_type.md) | `grc_type` | Type | string |  | GRC subtype, such as privacy. |
| [`core_company`](../tables/core_company.md) | `risk_rating` | Risk rating | reference | `sn_grc_choice` | Risk rating of the third party. |
| [`core_company`](../tables/core_company.md) | `risk_tier` | Risk tier | reference | `sn_grc_choice` | Risk tier of the third party. |
| [`core_company`](../tables/core_company.md) | `vendor_tier` | Third-party tier | reference | `sn_grc_choice` | Tier of the third party. |
| [`kb_knowledge`](../tables/kb_knowledge.md) | `sn_grc_source` | Source | document_id |  | Policy or audit the article was created from. |
| [`kb_knowledge`](../tables/kb_knowledge.md) | `sn_grc_target_table` | Target Table | table_name |  | Table of the record in sn_grc_source. |

## Choices added

### `sn_compliance_control.assessment_method`

| Value | Label |
|---|---|
| `classic_assessment` | Classic attestation |
| `smart_assessment` | Attestation |

### `sn_compliance_control.attestation_frequency`

| Value | Label |
|---|---|
| `annually` | Annually |
| `daily` | Daily |
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `semi_annually` | Semi-Annually |
| `weekly` | Weekly |

### `sn_compliance_control.enforcement`

| Value | Label |
|---|---|
| `mandated` | Mandated |
| `voluntary` | Voluntary |

### `sn_compliance_control.frequency`

| Value | Label |
|---|---|
| `annually` | Annually |
| `daily` | Daily |
| `event` | Event Driven |
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `semi_annually` | Semi-Annually |
| `weekly` | Weekly |

### `sn_compliance_control.item_function`

| Value | Label |
|---|---|
| `0` | Standard control |
| `1` | Common control |

### `sn_compliance_control.state`

| Value | Label |
|---|---|
| `attest` | Attest |
| `draft` | Draft |
| `monitor` | Monitor |
| `retired` | Retired |
| `review` | Review |

### `sn_compliance_control.status`

| Value | Label |
|---|---|
| `compliant` | Compliant |
| `non_compliant` | Non Compliant |
| `not_applicable` | Not Applicable |

### `sn_compliance_control_requirement.state`

| Value | Label |
|---|---|
| `attest` | Attest |
| `draft` | Draft |
| `monitor` | Monitor |
| `retired` | Retired |
| `review` | Review |

### `sn_compliance_control_requirement.status`

| Value | Label |
|---|---|
| `compliant` | Compliant |
| `non_compliant` | Non Compliant |
| `not_applicable` | Not Applicable |

### `sn_compliance_policy.approval_method`

| Value | Label |
|---|---|
| `dynamic` | Use approval rule |
| `manual` | Select approvers |

### `sn_compliance_policy.collection_frequency`

| Value | Label |
|---|---|
| `annually` | Annually |
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `semi_annually` | Semi-annually |

### `sn_compliance_policy.redlining_state`

| Value | Label |
|---|---|
| `document_connected` | Document connected |
| `document_formatted` | Document formatted |
| `document_prepared` | Document prepared |
| `initiated` | Initiated |
| `pdf_attached` | PDF attached |
| `removed_comments` | Removed comments |

### `sn_compliance_policy.state`

| Value | Label |
|---|---|
| `awaiting_approval` | Awaiting approval |
| `draft` | Draft |
| `published` | Published |
| `retired` | Retired |
| `review` | Review |

### `sn_compliance_policy_acknowledgement.collection_frequency`

| Value | Label |
|---|---|
| `annually` | Annually |
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `semi_annually` | Semi-annually |

### `sn_compliance_policy_acknowledgement.state`

| Value | Label |
|---|---|
| `1` | New |
| `2` | Pending Acknowledgement |
| `3` | Closed |
| `7` | Canceled |

### `sn_compliance_policy_statement.assessment_method`

| Value | Label |
|---|---|
| `classic_assessment` | Classic attestation |
| `smart_assessment` | Attestation |

### `sn_compliance_policy_statement.revision_type`

| Value | Label |
|---|---|
| `major` | Major |
| `minor` | Minor |

### `sn_compliance_policy_statement.state`

| Value | Label |
|---|---|
| `approved` | Approved |
| `draft` | Draft |
| `published` | Published |
| `retired` | Retired |
| `review` | Review |

### `sn_grc_advanced_evidence_request.request_reason`

| Value | Label |
|---|---|
| `continuous_control_monitoring` | Continuous Control Monitoring |
| `design_effectiveness` | Design Effectiveness |
| `external_audit` | External Audit |
| `internal_audit` | Internal Audit |
| `issues` | Issues |
| `operative_effectiveness` | Operative Effectiveness |
| `regulatory_request` | Regulatory Request |
| `remediation_testing` | Remediation Testing |

### `sn_grc_advanced_evidence_request.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `2` | Work in Progress |
| `3` | Closed |

### `sn_grc_advanced_evidence_request.substate`

| Value | Label |
|---|---|
| `1` | Cancelled |

### `sn_grc_advanced_evidence_request.type`

| Value | Label |
|---|---|
| `audit` | Audit |
| `compliance` | Compliance |

### `sn_grc_advanced_evidence_response.category`

| Value | Label |
|---|---|
| `itam` | ITAM |
| `none` | None |

### `sn_grc_advanced_evidence_response.state`

| Value | Label |
|---|---|
| `1` | New |
| `2` | Work in Progress |
| `3` | Awaiting Approval |
| `4` | Review |
| `5` | Closed |

### `sn_grc_advanced_evidence_response.substate`

| Value | Label |
|---|---|
| `1` | Information requested |
| `2` | Information provided |
| `3` | Revision requested by approver |
| `4` | Revision requested by reviewer |
| `5` | Cancelled |

### `sn_grc_advanced_evidence_response.type`

| Value | Label |
|---|---|
| `audit` | Audit |
| `compliance` | Compliance |
| `none` | None |

### `sn_grc_advanced_triage.issue_discovery_source`

| Value | Label |
|---|---|
| `1` | Employee |
| `2` | Management assurance |
| `3` | Customer feedback/complaint |
| `4` | Internal audit |
| `5` | External investigation |
| `6` | Internal investigation |
| `7` | Regulatory review |

### `sn_grc_advanced_triage.issue_type`

| Value | Label |
|---|---|
| `1` | Incident or loss event |
| `10` | Other |
| `11` | Control does not meet requirement |
| `2` | Non-compliance to a regulation |
| `3` | Non-compliance to a policy |
| `4` | Improvement or suggestion to an existing policy |
| `5` | Recommendation for a new policy |
| `6` | Process optimization or improvement |
| `7` | Control design effectiveness failure |
| `8` | Control operative effectiveness failure |
| `9` | Control does not exist |

### `sn_grc_advanced_triage.priority`

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Moderate |
| `4` | 4 - Low |

### `sn_grc_advanced_triage.recommendation`

| Value | Label |
|---|---|
| `1` | No action required |
| `2` | Confirmed as a new compliance issue |
| `3` | Confirmed as an existing compliance issue |
| `4` | Confirmed as a new risk issue |
| `5` | Confirmed as an existing risk issue |
| `6` | Confirmed as a risk event |
| `7` | Track as an observation or recommendation |

### `sn_grc_advanced_triage.source`

| Value | Label |
|---|---|
| `1` | Self-identified |
| `2` | Indicator |
| `3` | Control attestation |
| `4` | Compliance evidence |

### `sn_grc_advanced_triage.source_type`

| Value | Label |
|---|---|
| `1` | Compliance |
| `2` | Risk |
| `3` | Audit |
| `4` | Other |

### `sn_grc_advanced_triage.substate`

| Value | Label |
|---|---|
| `1` | Information requested |
| `2` | Information provided |

### `sn_grc_change_mgmt_change_task.state`

| Value | Label |
|---|---|
| `10` | New |
| `20` | In Progress |
| `30` | In Review |
| `40` | Closed |

### `sn_grc_content.record_status`

| Value | Label |
|---|---|
| `live` | Current version |
| `staging` | Working draft |

### `sn_grc_indicator_task.calculated_result`

| Value | Label |
|---|---|
| `failed` | Failed |
| `passed` | Passed |

### `sn_grc_indicator_task.result`

| Value | Label |
|---|---|
| `failed` | Failed |
| `passed` | Passed |

### `sn_grc_indicator_task.state`

| Value | Label |
|---|---|
| `1` | Open |
| `2` | Work in Progress |
| `3` | Closed |
| `7` | Cancelled |

### `sn_grc_item.item_function`

| Value | Label |
|---|---|
| `0` | Standard |
| `1` | Common |

### `sn_grc_metric_campaign_cycle.state`

| Value | Label |
|---|---|
| `1` | Data collection |
| `2` | Approval |
| `3` | Closed |

### `sn_grc_metric_data_task.state`

| Value | Label |
|---|---|
| `1` | New |
| `2` | In Progress |
| `3` | Awaiting Approval |
| `4` | Closed |
| `5` | Estimated |

### `sn_grc_metric_data_task.type_of_data`

| Value | Label |
|---|---|
| `actual` | Actual |
| `estimate` | Estimate |

### `sn_grc_profile.attestation_frequency`

| Value | Label |
|---|---|
| `-- None --` | -- None -- |
| `annually` | Annually |
| `daily` | Daily |
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `semi_annually` | Semi-annually |
| `weekly` | Weekly |

## Columns of the new tables

### [`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md) Authority document

Extends [`sn_grc_document`](../tables/sn_grc_document.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `common_name` | Common name | string |  | Short or everyday name of the regulation or standard. |
| `compliance_score` | Compliance score (%) | integer |  | Compliance score of the document, in percent. |
| `url` | Url | url |  | Link to the source document. |
| `version` | Version | string |  | Version of the regulation or standard. |

### [`sn_compliance_citation`](../tables/sn_compliance_citation.md) Citation

Extends [`sn_grc_content`](../tables/sn_grc_content.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `additional_info` | Additional information | simple_name_values |  | Extra name and value pairs. |
| `authority_section` | Authority section | string |  | Section of the authority document. |
| `compliance_score` | Compliance score (%) | integer |  | Compliance score of the citation, in percent. |
| `description` | Description | string |  | Text of the requirement. |
| `has_downstream_controls` | Has downstream controls | boolean |  | True if controls exist for the citation. |
| `related_references` | Related references | string |  | References to other standards. |
| `series` | GRI series | reference | `sn_grc_choice` | GRI series, for sustainability reporting. |
| `standard` | GRI standard | reference | `sn_grc_choice` | GRI standard, for sustainability reporting. |
| `supplemental_guidance` | Supplemental guidance | html |  | Extra guidance. |

### [`sn_compliance_control`](../tables/sn_compliance_control.md) Control

Extends [`sn_grc_item`](../tables/sn_grc_item.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `assessment_method` | Attestation method | choice |  | Whether the control is attested with a classic questionnaire or a Smart Assessment. |
| `attestation_frequency` | Attestation frequency | string |  | How often the control is attested. |
| `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit and hidden from second-line users. |
| `discussion` | Discussion | string |  | Background text. |
| `enforcement` | Enforcement | string |  | Whether the control is mandatory. |
| `exempt` | Exempt | boolean |  | True if the control is exempted. |
| `failed_indicators` | Failed indicators | integer |  | Number of indicators that failed in the last run. |
| `frequency` | Frequency | string |  | How often the control is performed. |
| `from_configuration_check` | From configuration check | boolean |  | True if the control comes from a configuration check (Configuration Compliance). |
| `implementation_statement` | Implementation statement | string |  | How the control is implemented for this entity. |
| `key_control` | Key control | boolean |  | True for a key control. |
| `open_issues` | Open Issues | integer |  | Number of open issues on the control. |
| `partial_exempt` | Partially exempt | boolean |  | True if exceptions cover only part of the entity. |
| `passed_indicators` | Passed indicators | integer |  | Number of indicators that passed in the last run. |
| `requirement_level_attestation` | Take attestation at requirement level | boolean |  | If true, attestation happens per requirement. |
| `source_control` | Audit entry source | reference | [`sn_compliance_control`](../tables/sn_compliance_control.md) | Control an internal audit copy was made from. |
| `supplemental_guidance` | Supplemental guidance | string |  | Extra guidance. |
| `weighting` | Weighting | integer |  | Weight of the control. |

### `sn_compliance_control_requirement` Control requirement

Extends [`sn_grc_item`](../tables/sn_grc_item.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `control` | Control | reference | [`sn_compliance_control`](../tables/sn_compliance_control.md) | Control |
| `policy_statement_requirement` | Control objective requirement | reference | `sn_compliance_policy_stmt_requirement` | Control objective requirement |
| `requirement_number` | Requirement number | string |  | Requirement number |

### [`sn_compliance_m2m_statement_citation`](../tables/sn_compliance_m2m_statement_citation.md) Control Objective to Citation

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `has_imported` | Imported | boolean |  | True if the link came from an import. |
| `sn_compliance_citation` | Citation | reference | [`sn_compliance_citation`](../tables/sn_compliance_citation.md) | The citation (requirement). |
| `sn_compliance_policy_statement` | Control objective | reference | [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | The control objective linked to it. |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_domain_path` | Domain Path | domain_path |  | Domain Path |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |

### [`sn_compliance_policy`](../tables/sn_compliance_policy.md) Policy

Extends [`sn_grc_document`](../tables/sn_grc_document.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `allow_decline` | Allow users to decline policy | boolean |  | If true, users may decline to acknowledge the policy. |
| `allow_request_exception` | Allow users to request exception | boolean |  | If true, users may ask for an exception while acknowledging. |
| `approval_method` | Approval method | choice |  | Whether approvers are picked by hand or by a rule. |
| `approval_rule` | Approval rule | reference | `sn_grc_appr_approval_configuration` | Approval rule that applies. |
| `article_template` | Policy template | reference | `sn_compliance_article_template` | Template for the published article. |
| `audience` | Audience | reference | `sn_grc_audience` | People who must acknowledge the policy. |
| `collection_frequency` | Frequency | string |  | How often acknowledgement is requested. |
| `comments` | Additional comments | journal_input |  | Journal comments. |
| `compliance_score` | Compliance score (%) | integer |  | Compliance score of the policy, in percent. |
| `connect_document` | Connect document | boolean |  | True if an external document is connected. |
| `contributors` | Contributors | glide_list | [`sys_user`](../tables/sys_user.md) | People who help write the policy. |
| `enable_redlining` | Enable redlining | boolean |  | True if tracked changes in a connected document are allowed. |
| `first_run_date` | First acknowledgement | glide_date |  | Date of the first acknowledgement request. |
| `has_downstream_controls` | Has downstream controls | boolean |  | True if control objectives under the policy have controls. |
| `kb_article` | Published policy | reference | [`kb_knowledge`](../tables/kb_knowledge.md) | The knowledge article that holds the published policy. |
| `kb_knowledge_base` | Policy knowledge base | reference | [`kb_knowledge_base`](../tables/kb_knowledge_base.md) | Knowledge base the policy is published to. |
| `last_sync_date` | Last sync date | string |  | When the connected document was last synchronised. |
| `maximum_exception_duration` | Maximum exception duration (days) | integer |  | Longest allowed exception, in days. |
| `next_run_time` | Next acknowledgement | glide_date |  | Date of the next acknowledgement request. |
| `number_of_days_to_respond` | Number of days to respond | integer |  | Days users have to respond. |
| `parent` | Parent | reference | [`sn_compliance_policy`](../tables/sn_compliance_policy.md) | Parent policy. |
| `policy_category` | Policy categories | glide_list | `sn_compliance_policy_category` | Categories used to filter policies. |
| `policy_text` | Policy text | html |  | Full text of the policy. |
| `publish_count` | Publish count | integer |  | How many times the policy was published. |
| `redlining_state` | Redlining state | string |  | Progress of the tracked-changes process. |
| `url` | Reference material URL | url |  | Link to reference material. |

### `sn_compliance_policy_acknowledgement` Acknowledgement Campaign

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `accept_rate` | Accept rate | string |  | Accept rate |
| `accepted` | Accepted | integer |  | Accepted |
| `audience` | Audience | reference | `sn_grc_audience` | Audience |
| `collection_frequency` | Frequency | string |  | Frequency |
| `decline_rate` | Decline rate | string |  | Decline rate |
| `declined` | Declined | integer |  | Declined |
| `exception_request_rate` | Exception request rate | string |  | Exception request rate |
| `exception_requested` | Exception requested | integer |  | Exception requested |
| `exempt_rate` | Exempt rate | string |  | Exempt rate |
| `exempted` | Exempted | integer |  | Exempted |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | Functional domain |
| `kb_article` | KB article | reference | [`kb_knowledge`](../tables/kb_knowledge.md) | KB article |
| `no_response_rate` | No response rate | string |  | No response rate |
| `not_responded` | Not responded | integer |  | Not responded |
| `number_of_days_to_respond` | Number of days to respond | integer |  | Number of days to respond |
| `policy` | Policy | reference | [`sn_compliance_policy`](../tables/sn_compliance_policy.md) | Policy |
| `policy_html` | Policy | translated_html |  | Policy |
| `processing_acknowledgements` | Processing acknowledgements | boolean |  | Processing acknowledgements |
| `total_response_rate` | Total response rate | string |  | Total response rate |
| `total_sent` | Total sent | integer |  | Total sent |
| `url` | Reference material URL | url |  | Reference material URL |
| `valid_from` | Valid from | glide_date |  | Valid from |
| `valid_to` | Valid to | glide_date |  | Valid to |

### [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) Control objective

Extends [`sn_grc_content`](../tables/sn_grc_content.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `assessment_method` | Attestation method | choice |  | Whether controls are attested with a classic questionnaire or a Smart Assessment. |
| `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit and hidden from second-line users. |
| `authority_section` | Authority section | string |  | Section of the source document. |
| `auto_control_create` | Creates controls automatically | boolean |  | If true, controls are generated for the mapped entities. |
| `compliance_score` | Compliance score (%) | integer |  | Compliance score of the control objective, in percent. |
| `create_control_requirements` | Create control requirements | boolean |  | If true, control requirements are generated. |
| `description` | Description | string |  | What must be achieved. |
| `discussion` | Discussion | string |  | Background text. |
| `family` | Family | string |  | Control family name. |
| `family_id` | Family ID | string |  | Short identifier of the control family. |
| `has_downstream_controls` | Has downstream controls | boolean |  | True if controls exist. |
| `owners` | Owner(s) | glide_list | [`sys_user`](../tables/sys_user.md) | People responsible for the control objective. |
| `owning_groups` | Owning group(s) | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups responsible for the control objective. |
| `related_references` | Related references | string |  | References to other standards. |
| `source_control_objective` | Audit entry source | reference | [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | Control objective an internal audit copy was made from. |
| `supplemental_guidance` | Supplemental guidance | string |  | Extra guidance. |

### `sn_compliance_policy_stmt_requirement` Control objective requirement

Extends [`sn_grc_content`](../tables/sn_grc_content.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `description` | Description | string |  | Description |
| `requirement_number` | Requirement number | string |  | Requirement number |

### `sn_grc_advanced_evidence_request` Evidence request

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `context` | Context record | document_id |  | Context record |
| `context_table` | Context | table_name |  | Context |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | Functional domain |
| `opened_on_behalf_of` | Requested on behalf of | reference | [`sys_user`](../tables/sys_user.md) | Requested on behalf of |
| `processing_related_records` | Processing related records | boolean |  | Processing related records |
| `request_reason` | Request reason | string |  | Request reason |
| `skip_evidence_collection` | Skip collection detail | boolean |  | Skip collection detail |
| `source` | Source | document_id |  | Source |
| `source_table` | Source table | table_name |  | Source table |
| `substate` | Substate | string |  | Substate |
| `type` | Type | string |  | Type |

### `sn_grc_advanced_evidence_response` Evidence

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `approvers` | Approvers | glide_list | [`sys_user`](../tables/sys_user.md) | Approvers |
| `category` | Category | glide_list |  | Category |
| `confidential_user_groups` | Allowed groups | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Allowed groups |
| `confidential_users` | Allowed users | glide_list | [`sys_user`](../tables/sys_user.md) | Allowed users |
| `context` | Context record | document_id |  | Context record |
| `context_table` | Context | table_name |  | Context |
| `evidence_collection_details` | Evidence Collection Details | reference | `sn_grc_advanced_evidence_collection_details` | Evidence Collection Details |
| `evidence_details` | Evidence collection instructions | html |  | Evidence collection instructions |
| `evidence_for` | Evidence for | document_id |  | Evidence for |
| `evidence_for_description` | 'Evidence for' description | string |  | 'Evidence for' description |
| `evidence_request` | Evidence request | reference | `sn_grc_advanced_evidence_request` | Evidence request |
| `evidence_url` | Evidence URL | url |  | Evidence URL |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | Functional domain |
| `is_confidential` | Confidential | boolean |  | Confidential |
| `opened_on_behalf_of` | Requested on behalf of | reference | [`sys_user`](../tables/sys_user.md) | Requested on behalf of |
| `request_reason` | Request reason | string |  | Request reason |
| `source` | Source | document_id |  | Source |
| `source_table` | Source table | table_name |  | Source table |
| `substate` | Substate | string |  | Substate |
| `table_name` | Table name | table_name |  | Table name |
| `total_update` | Total update | integer |  | Total update |
| `type` | Type | string |  | Type |

### `sn_grc_advanced_triage` Triage

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `authority_document` | Authority document | reference | [`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md) | Authority document |
| `compliance_indicator` | Indicator | reference | `sn_grc_indicator` | Indicator |
| `confirmed_issue` | Confirmed issue | reference | [`sn_grc_issue`](../tables/sn_grc_issue.md) | Confirmed issue |
| `content` | Control objective | reference | [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | Control objective |
| `discovered_on` | Date of discovery | glide_date |  | Date of discovery |
| `explanation` | Explanation | string |  | Explanation |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | Functional domain |
| `issue_discovery_source` | Discovered by | string |  | Discovered by |
| `issue_due_date` | Issue due date | glide_date_time |  | Issue due date |
| `issue_manager` | Issue manager | reference | [`sys_user`](../tables/sys_user.md) | Issue manager |
| `issue_manager_group` | Issue manager group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Issue manager group |
| `issue_owner` | Issue assigned to | reference | [`sys_user`](../tables/sys_user.md) | Issue assigned to |
| `issue_owning_group` | Issue assignment group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Issue assignment group |
| `issue_rating` | Issue rating | reference | `sn_grc_issue_rating` | Issue rating |
| `issue_type` | Issue type | string |  | Issue type |
| `item` | Control | reference | [`sn_compliance_control`](../tables/sn_compliance_control.md) | Control |
| `policy` | Policy | reference | [`sn_compliance_policy`](../tables/sn_compliance_policy.md) | Policy |
| `process` | Process | string |  | Process |
| `profile` | Entity | reference | [`sn_grc_profile`](../tables/sn_grc_profile.md) | Entity |
| `recommendation` | Result | string |  | Result |
| `recommendation_text` | Recommendation | string |  | Recommendation |
| `remediation_action_plan` | Action taken | string |  | Action taken |
| `requesting_user` | Requesting user | reference | [`sys_user`](../tables/sys_user.md) | Requesting user |
| `reviewer` | Reviewer | reference | [`sys_user`](../tables/sys_user.md) | Reviewer |
| `reviewer_group` | Reviewer group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Reviewer group |
| `risk` | Risk | reference | [`sn_risk_risk`](../tables/sn_risk_risk.md) | Risk |
| `risk_statement` | Risk statement | reference | [`sn_risk_definition`](../tables/sn_risk_definition.md) | Risk statement |
| `root_cause` | Root cause | string |  | Root cause |
| `source` | Source | string |  | Source |
| `source_type` | Classification | string |  | Classification |
| `specified_authority_document` | Specified authority document | string |  | Specified authority document |
| `specified_entity` | Specified entity | string |  | Specified entity |
| `specified_item` | Specified control | string |  | Specified control |
| `specified_policy` | Specified policy | string |  | Specified policy |
| `substate` | Substate | string |  | Substate |

### `sn_grc_change_mgmt_change_task` Change Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `additional_info` | Additional info | json |  | Additional info |
| `applies_to` | Applies to | table_name |  | Applies to |
| `applies_to_record` | Applies to record | document_id |  | Applies to record |

### [`sn_grc_content`](../tables/sn_grc_content.md) Content

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True while the library record is in use. |
| `attestation` | Attestation | reference | [`asmt_metric_type`](../tables/asmt_metric_type.md) | Classic questionnaire used to attest items created from this content. |
| `category` | Category | reference | `sn_grc_choice` | Category of the content. |
| `classification` | Classification | reference | `sn_grc_choice` | Classification of the content. |
| `comments` | Additional comments | journal_input |  | Journal comments. |
| `content_provider` | Provider | reference | `sn_grc_provider` | Provider the content was imported from. |
| `current_version` | Current version | reference | [`sn_grc_content`](../tables/sn_grc_content.md) | The current record when this one is a working draft. |
| `document` | Document | reference | [`sn_grc_document`](../tables/sn_grc_document.md) | Document the content belongs to: for a citation the authority document, for a risk statement the risk framework. |
| `effective_date` | Effective date | glide_date |  | Date the content takes effect. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | GRC areas in whose workspaces the record appears. |
| `has_imported` | Imported | boolean |  | True if the record came from an import. |
| `issue_group_rule` | Issue group rule | reference | `sn_grc_issue_group_rule` | Rule that groups issues raised from this content. |
| `name` | Name | string |  | Name of the control objective, citation or risk statement. |
| `order` | Order | integer |  | Sort order. |
| `parent` | Parent | reference | [`sn_grc_content`](../tables/sn_grc_content.md) | Parent content record, for hierarchies of citations or risk statements. |
| `record_status` | Record nature | choice |  | Whether this is the current version or a working draft. Exclude staging to avoid counting drafts. |
| `reference` | Reference | string |  | Reference number in the source, such as a paragraph number. |
| `revision_type` | Revision type | choice |  | Kind of change the draft makes. |
| `smart_assessment` | Attestation | reference | `sn_smart_asmt_template` | Smart Assessment template used for attestation. |
| `source` | Source | string |  | Source system or provider name. |
| `source_id` | Source ID | string |  | Identifier in the source. |
| `source_last_modified` | Source last modified | glide_date |  | Last change date in the source. |
| `source_release_version` | Source release version | string |  | Release of the source content. |
| `state` | State | choice |  | Workflow state; the list of values is defined on the child tables. |
| `sys_class_name` | Class | sys_class_name |  | Class |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_domain_path` | Domain Path | domain_path |  | Domain Path |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |
| `type` | Type | reference | `sn_grc_choice` | Type of the content. |

### [`sn_grc_document`](../tables/sn_grc_document.md) Document

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True while the document is in use. |
| `additional_information` | Additional information | string |  | Extra free text. |
| `approvers` | Approvers | glide_list | [`sys_user`](../tables/sys_user.md) | People who approve the document. |
| `category` | Category | reference | `sn_grc_choice` | Category of the document. |
| `classification` | Classification | reference | `sn_grc_choice` | Classification of the document. |
| `content_provider` | Provider | reference | `sn_grc_provider` | Provider the document was imported from. |
| `description` | Description | string |  | Description of the document. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | GRC areas in whose workspaces the document appears. |
| `has_imported` | Imported | boolean |  | True if the record came from an import. |
| `name` | Name | string |  | Document name. |
| `number` | Number | string |  | Record number. |
| `owner` | Owner | reference | [`sys_user`](../tables/sys_user.md) | Person responsible for the document. |
| `owning_group` | Owning group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group responsible for the document. |
| `reviewers` | Reviewers | glide_list | [`sys_user`](../tables/sys_user.md) | People who review the document. |
| `source` | Source | string |  | Source system or provider name. |
| `source_id` | Source ID | string |  | Identifier in the source. |
| `source_last_modified` | Source last modified | glide_date |  | Last change date in the source. |
| `source_release_version` | Source release version | string |  | Release of the source content. |
| `source_version` | Source version | string |  | Version of the document in the source. |
| `state` | State | string |  | Workflow state; the list of values is defined on the child tables. |
| `sys_class_name` | Class | sys_class_name |  | Class |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_domain_path` | Domain Path | domain_path |  | Domain Path |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |
| `type` | Type | reference | `sn_grc_choice` | Type of the document. |
| `valid_from` | Valid from | glide_date_time |  | Start of validity. |
| `valid_to` | Valid to | glide_date_time |  | End of validity. |

### `sn_grc_indicator_task` Indicator Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `calculated_result` | Calculated result | string |  | Calculated result |
| `indicator` | Indicator | reference | `sn_grc_indicator` | Indicator |
| `instructions` | Instructions | html |  | Instructions |
| `result` | Result | string |  | Result |
| `value` | Value | string |  | Value |

### [`sn_grc_issue`](../tables/sn_grc_issue.md) Issue

Extends [`planned_task`](../tables/planned_task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `action_plan` | Action plan | html |  | Plan for fixing the issue. |
| `authority_document` | Authority document | reference | [`sn_compliance_authority_document`](../tables/sn_compliance_authority_document.md) | Regulation or standard the issue relates to. |
| `calculated_risk_rating` | Calculated Risk Rating | reference | `sn_grc_issue_rating` | Rating calculated by the application. |
| `classification` | Classification | string |  | GRC function that owns the issue. |
| `confidential_user_groups` | Allowed groups | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups that may read a confidential issue. |
| `confidential_users` | Allowed users | glide_list | [`sys_user`](../tables/sys_user.md) | People who may read a confidential issue. |
| `confirmed_date` | Confirmed date | glide_date_time |  | When the issue moved to Analyze. |
| `content` | Control Objective/Risk Statement | reference | [`sn_grc_content`](../tables/sn_grc_content.md) | Control objective or risk statement behind the issue. |
| `created_manually` | Created manually | boolean |  | True if a person created the issue. |
| `document` | Document | reference | [`sn_grc_document`](../tables/sn_grc_document.md) | Policy, framework or other GRC document behind the issue. |
| `executive_owner` | Executive owner | reference | [`sys_user`](../tables/sys_user.md) | Senior leader accountable for the outcome. |
| `explanation` | Explanation | string |  | Reason for the chosen response. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | GRC areas in whose workspaces the issue appears. |
| `group_level` | Group level | string |  | Whether the issue is standalone, a parent or a child in an issue group. |
| `is_confidential` | Confidential | boolean |  | True if access is limited to the allowed users and groups. |
| `is_group` | Is group | boolean |  | True if the issue is a group of issues. |
| `is_reparenting_group` | Is reparenting group | boolean |  | Internal flag while issues move between groups. |
| `issue_group_rule` | Issue group rule | reference | `sn_grc_issue_group_rule` | Rule that grouped the issue. |
| `issue_manager` | Issue manager | reference | [`sys_user`](../tables/sys_user.md) | Person who manages and reviews the issue. The person fixing it is task.assigned_to. |
| `issue_manager_group` | Issue manager group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that manages and reviews the issue. |
| `issue_rating` | Issue rating | reference | `sn_grc_issue_rating` | Severity rating; it also drives the due date. |
| `issue_source` | Issue source | glide_list | `sn_grc_choice` | What raised the issue, for example a failed indicator, attestation or control test. |
| `issue_type` | Issue type | string |  | Kind of failure or gap. |
| `item` | Control/Risk | reference | [`sn_grc_item`](../tables/sn_grc_item.md) | The control or risk the issue was raised on. An issue can relate to more items through sn_grc_m2m_issue_item. |
| `management_method` | Management method | string |  | For groups: whether the parent or each child is worked on. |
| `parent_issue` | Parent issue | reference | [`sn_grc_issue`](../tables/sn_grc_issue.md) | Parent issue in a group. |
| `policy` | Policy | reference | [`sn_compliance_policy`](../tables/sn_compliance_policy.md) | Policy the issue relates to. |
| `profile` | Entity | reference | [`sn_grc_profile`](../tables/sn_grc_profile.md) | Entity the issue was raised on; follow it to sn_grc_profile.cmdb_ci to reach the CI. |
| `recommendation` | Recommendation | string |  | Suggested fix. |
| `response` | Response | integer |  | Decision to fix the issue or accept it. |
| `sn_audit_engagement` | Engagement | reference | [`sn_audit_engagement`](../tables/sn_audit_engagement.md) | Audit engagement the issue belongs to. |
| `substate` | Substate | string |  | Detail of the state, for an information request between manager and assignee. |
| `user_hierarchy_1` | User hierarchy 1 | reference | `sn_grc_user_hierarchy` | Internal link used for access through the user hierarchy. |
| `user_hierarchy_2` | User hierarchy 2 | reference | `sn_grc_user_hierarchy` | Internal link used for access through the user hierarchy. |
| `user_hierarchy_status` | User hierarchy status | string |  | Processing status of the user hierarchy links. |

### [`sn_grc_item`](../tables/sn_grc_item.md) Item

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True while the control or risk is in use. |
| `additional_information` | Additional Information | string |  | Extra free text. |
| `attestation` | Attestation | reference | [`asmt_metric_type`](../tables/asmt_metric_type.md) | Classic questionnaire used to attest the item. |
| `category` | Category | reference | `sn_grc_choice` | Category of the item. |
| `classification` | Classification | reference | `sn_grc_choice` | Classification of the item. |
| `comments` | Additional comments | journal_input |  | Journal comments. |
| `content` | Control objective/Risk statement | reference | [`sn_grc_content`](../tables/sn_grc_content.md) | The library record this item was created from: a control objective for a control, a risk statement for a risk. |
| `created_one_off` | Created Manually | boolean |  | True if somebody created the item by hand instead of generating it from content and entity. |
| `description` | Description | string |  | Description of the item. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | GRC areas in whose workspaces the item appears. |
| `instance` | Instance of content | boolean |  | True if the item is an instance of a content record. |
| `item_function` | Function | choice |  | Standard item or common item. A common control is shared by several entities. |
| `name` | Name | string |  | Name of the control or risk. |
| `number` | Number | string |  | Record number. |
| `owner` | Owner | reference | [`sys_user`](../tables/sys_user.md) | Person responsible for the control or risk. |
| `owning_group` | Owning group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group responsible for the control or risk. |
| `profile` | Entity | reference | [`sn_grc_profile`](../tables/sn_grc_profile.md) | The entity the control or risk applies to. Follow it to sn_grc_profile.cmdb_ci to reach the CI. |
| `profile_type` | Entity type | reference | `sn_grc_profile_type` | Entity type the item is attached to. |
| `respondents` | Respondents | glide_list | [`sys_user`](../tables/sys_user.md) | People who answer the attestation or assessment. |
| `retired_manually` | Retired manually | boolean |  | True if somebody retired the item by hand. |
| `smart_assessment` | Attestation | reference | `sn_smart_asmt_template` | Smart Assessment template used for attestation. |
| `source` | Source | string |  | Text list of the entity types the item came from. |
| `source_list` | Entity type | glide_list | `sn_grc_profile_type` | Entity types the item came from. |
| `state` | State | string |  | Workflow state; controls and risks define different values (see their own pages). |
| `status` | Status | string |  | Result status; for controls compliant, non_compliant or not_applicable. |
| `sync_with_entity_owner` | Sync with entity owner | boolean |  | If true, the owner follows the owner of the entity. |
| `sys_class_name` | Class | sys_class_name |  | Class |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_domain_path` | Domain Path | domain_path |  | Domain Path |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |
| `type` | Type | reference | `sn_grc_choice` | Type of the item. |

### [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) Issue to base object

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `is_derived` | Is derived | boolean |  | True if the link was derived from another link instead of being set directly. |
| `is_originator` | Originator | boolean |  | True for the record the issue was generated from. |
| `sn_grc_issue` | Issue | reference | [`sn_grc_issue`](../tables/sn_grc_issue.md) | The issue. |
| `source` | Source | glide_list | [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md) | Links this one was derived from. |
| `sys_class_name` | Class | sys_class_name |  | Class |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_domain_path` | Domain Path | domain_path |  | Domain Path |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |

### `sn_grc_m2m_issue_content` Issue to Content

Extends [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `sn_grc_content` | Name | reference | [`sn_grc_content`](../tables/sn_grc_content.md) | Name |

### `sn_grc_m2m_issue_document` Issue to Document

Extends [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `sn_grc_document` | Name | reference | [`sn_grc_document`](../tables/sn_grc_document.md) | Name |

### [`sn_grc_m2m_issue_item`](../tables/sn_grc_m2m_issue_item.md) Issue to Item

Extends [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `sn_grc_item` | Name | reference | [`sn_grc_item`](../tables/sn_grc_item.md) | The control or risk related to the issue. |

### `sn_grc_m2m_issue_to_entity` Issue to Entity

Extends [`sn_grc_m2m_issue_base`](../tables/sn_grc_m2m_issue_base.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `entity` | Entity | reference | [`sn_grc_profile`](../tables/sn_grc_profile.md) | Entity |

### `sn_grc_metric_campaign_cycle` Campaign cycle

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `campaign` | Campaign | reference | `sn_grc_metric_campaign` | Campaign |
| `end_date` | End date | glide_date |  | End date |
| `name` | Name | string |  | Name |
| `start_date` | Start date | glide_date |  | Start date |

### `sn_grc_metric_data_task` Metric Data Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `campaign_cycle` | Campaign cycle | reference | `sn_grc_metric_campaign_cycle` | Campaign cycle |
| `choice` | Response | string |  | Response |
| `data` | Data | reference | `sn_grc_metric_metric_data` | Data |
| `estimation_method` | Estimation method | string |  | Estimation method |
| `html` | Response | translated_html |  | Response |
| `interval_date` | Interval date | glide_date |  | Interval date |
| `is_threshold_breach` | Threshold breach | boolean |  | Threshold breach |
| `job_errors` | Job errors | string |  | Job errors |
| `job_submitted` | Job submitted | boolean |  | Job submitted |
| `justification` | Justification | string |  | Justification |
| `metric` | Metric | reference | `sn_grc_metric_metric` | Metric |
| `metric_data` | Metric data | decimal |  | Metric data |
| `metric_definition` | Metric definition | reference | `sn_grc_metric_base_definition` | Metric definition |
| `metric_status` | Threshold rating | string |  | Threshold rating |
| `name` | Name | string |  | Name |
| `number_of_past_periods` | Number of past periods | integer |  | Number of past periods |
| `overridden_choice` | Overridden response | string |  | Overridden response |
| `overridden_html` | Overridden response | translated_html |  | Overridden response |
| `overridden_metric_data` | Overridden metric data | decimal |  | Overridden metric data |
| `overridden_response` | Overridden response | translated_text |  | Overridden response |
| `override_metric_data` | Override metric data | boolean |  | Override metric data |
| `percentage_variance` | Variance (%) | decimal |  | Variance (%) |
| `response` | Response | translated_text |  | Response |
| `supporting_data` | Supporting data | string |  | Supporting data |
| `threshold_breach_justification` | Threshold breach justification | string |  | Threshold breach justification |
| `type_of_data` | Type of data | string |  | Type of data |
| `unit` | Unit | reference | `sn_grc_metric_unit` | Unit |
| `value_certified` | Value certified | boolean |  | Value certified |

### [`sn_grc_profile`](../tables/sn_grc_profile.md) Entity

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | True while the entity is in scope for GRC. |
| `alm_asset` | Asset | reference | [`alm_asset`](../tables/alm_asset.md) | The asset this entity stands for, when its source is an asset. |
| `applies_to` | Applies to record | document_id |  | The source record the entity stands for; read it together with table. |
| `ast_contract` | Contract | reference | [`ast_contract`](../tables/ast_contract.md) | The contract this entity stands for, when its source is a contract. |
| `attestation_frequency` | Attestation frequency | string |  | How often the controls of this entity must be attested. |
| `audit_entry` | Audit entry | boolean |  | True for records kept by internal audit (third line) and hidden from second-line users. |
| `auto_update_entity_name` | Auto sync entity name | boolean |  | If true, the name follows the source record. |
| `auto_update_entity_owner` | Auto update owner and class | boolean |  | If true, owner and class follow the source record. |
| `cmdb_ci` | Configuration item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | The configuration item this entity stands for. This is the direct link from GRC to the CMDB; it is empty when the source is not a CI. |
| `cmn_department` | Department | reference | [`cmn_department`](../tables/cmn_department.md) | The department this entity stands for, when its source is a department. |
| `cmn_location` | Location | reference | [`cmn_location`](../tables/cmn_location.md) | The location this entity stands for, when its source is a location. |
| `comments` | Additional comments | journal_input |  | Journal comments. |
| `compliance_score` | Compliance score (%) | integer |  | Compliance score of the entity, in percent. |
| `core_company` | Company | reference | [`core_company`](../tables/core_company.md) | The company or third party this entity stands for, when its source is a company. |
| `description` | Description | string |  | Free-text description. |
| `framework` | Framework | glide_list | `sn_grc_choice` | Frameworks the entity is assigned to. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | GRC areas in whose workspaces the entity appears. |
| `generates_target` | Generate target | boolean |  | Whether a target record is created for the entity. |
| `has_downstream_controls` | Has downstream controls | boolean |  | True if entities below this one have controls. |
| `name` | Name | string |  | Entity name, normally the display value of the source record. |
| `owned_by` | Owner | reference | [`sys_user`](../tables/sys_user.md) | Person accountable for the entity. |
| `owner_field_in_source_table` | Source field for owner | field_name |  | Field of the source table the owner is copied from. |
| `owner_last_synched_on` | Owner last synched on | glide_date_time |  | When the owner was last copied from the source record. |
| `profile_class` | Class | reference | `sn_grc_profile_class` | Entity class (for example business application or location) used to group entities and build the hierarchy. |
| `refers_to_existing_table` | Refers to existing record | boolean |  | True if the entity stands for an existing record, so applies_to must be filled. |
| `sn_risk_calculated_score` | Calculated score | reference | `sn_risk_criteria` | Calculated risk score of the entity. |
| `sn_risk_residual_score` | Residual score | reference | `sn_risk_criteria` | Risk score of the entity after responses and controls. |
| `sn_risk_score` | Inherent score | reference | `sn_risk_criteria` | Inherent risk score of the entity, before responses and controls. |
| `source` | Source | string |  | What created the entity. |
| `sys_created_by` | Created by | string |  | Created by |
| `sys_created_on` | Created | glide_date_time |  | Created |
| `sys_domain` | Domain | domain_id |  | Domain |
| `sys_domain_path` | Domain Path | domain_path |  | Domain Path |
| `sys_mod_count` | Updates | integer |  | Updates |
| `sys_updated_by` | Updated by | string |  | Updated by |
| `sys_updated_on` | Updated | glide_date_time |  | Updated |
| `table` | Table | table_name |  | Table of the source record in applies_to. |
| `task` | Task | reference | [`task`](../tables/task.md) | The task this entity stands for, when its source is a task such as a project. |
| `tried_populating_owner_source_while_upgrade` | Tried populating owner source while upgrading | boolean |  | Internal upgrade flag. |

## Notes for models

- How the tables connect: policy -> control objective -> control -> entity -> CI. Laws join in through citation -> control objective.
- Labels differ from table names: profile is Entity, policy_statement is Control objective.
- Rows can be hidden without an error by GRC access rules (entity based access, confidential records). Check the role of the integration user before trusting counts.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/grc-common-functions/what-is-an-entity.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/policy-and-compliance-management/c_GRCControls.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/policy-and-compliance-management/continuous-configuration-monitoring.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/audit-management/issue-form.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
