---
plugin: third-party-risk-management
title: "Third-party Risk Management"
plugin_id: "sn_vdr_risk_asmt"
kind: store_app
labels: ["Third-party Risk Management", "Vendor Core"]
export: instance-modules
release: brazil
doc_type: plugin
---

# Third-party Risk Management

Assesses the risk of suppliers and other third parties: engagements, questionnaires sent to the supplier, ratings and follow-up issues. Third parties are core_company records.

## What it adds

- External assessments with questionnaires and document requests.
- Engagements: the individual services or contracts with a third party.
- Risk ratings, tier and relationship stage on core_company.

## Install and dependencies

- Name: Third-party Risk Management (`sn_vdr_risk_asmt`)
- Kind: store_app, version 23.0.7
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): Third-party Risk Management, Vendor Core
- Requires:
  - GRC: Profiles (sn_grc)

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- Demo data was loaded: 135 external assessments.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) | One assessment of a third party or engagement. | Assessors, schedules or tiering rules create it; the third party answers in a portal; the application calculates the rating. |
| [`core_company`](../tables/core_company.md) | The third party, with the rating columns this application adds. | The application writes ratings; managers may override them. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) | External assessment | [`planned_task`](../tables/planned_task.md) | yes | An external assessment of a third party (supplier): questionnaires and document requests are sent, answered and reviewed, and a risk rating results. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [third-party-risk-management-catalog.md](third-party-risk-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Third-party Risk Management | 63 | 635 | [`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`core_company`](../tables/core_company.md) | `asessment_risk_rating` | Assessment risk rating | reference | `sn_grc_choice` | Rating from assessments of the third party. The column name really is spelled this way. |
| [`core_company`](../tables/core_company.md) | `business_owners` | Business owner | glide_list | [`sys_user`](../tables/sys_user.md) | Employees responsible for the relationship with the third party. |
| [`core_company`](../tables/core_company.md) | `child_vendor_risk_rating` | Subsidiary risk rating | reference | `sn_grc_choice` | Rating taken from subsidiaries. |
| [`core_company`](../tables/core_company.md) | `computed_risk_rating` | Computed risk rating | reference | `sn_grc_choice` | Rating calculated by the application. |
| [`core_company`](../tables/core_company.md) | `duns_number` | DUNS number | string |  | DUNS company number. |
| [`core_company`](../tables/core_company.md) | `engagement_risk_rating` | Engagement risk rating | reference | `sn_grc_choice` | Rating taken from the engagements with the third party. |
| [`core_company`](../tables/core_company.md) | `external_risk_rating` | Risk intelligence rating | reference | `sn_grc_choice` | Rating from outside risk intelligence. |
| [`core_company`](../tables/core_company.md) | `justification` | Justification | string |  | Reason entered for an overridden rating. |
| [`core_company`](../tables/core_company.md) | `overridden_on` | Overridden on | glide_date_time |  | When the overridden rating or its reason was last changed. |
| [`core_company`](../tables/core_company.md) | `overridden_risk_rating` | Overridden risk rating | reference | `sn_grc_choice` | Rating set by hand. |
| [`core_company`](../tables/core_company.md) | `override_risk_rating` | Override risk rating | boolean |  | True if the rating was set by hand. |
| [`core_company`](../tables/core_company.md) | `scoring_rule` | Scoring rule (DEPRECATED) | string |  | Deprecated; do not use. |
| [`core_company`](../tables/core_company.md) | `scoring_rule_ref` | Scoring rule ref (DEPRECATED) | reference | `sn_vdr_risk_asmt_vendor_risk_scoring_rule` | Deprecated; do not use. |
| [`core_company`](../tables/core_company.md) | `sn_tprm_annual_spend` | Total annual spend | currency |  | Yearly spend with the third party. |
| [`core_company`](../tables/core_company.md) | `sn_vrm_vendor_fourth_party` | Fourth party | boolean |  | True if the company is a fourth party (a supplier of a supplier). |
| [`core_company`](../tables/core_company.md) | `sn_vrm_vendor_third_party` | Third party | boolean |  | True if the company is managed as a third party. |
| [`core_company`](../tables/core_company.md) | `status` | Third-party state | string |  | Stage of the third-party relationship. |
| [`core_company`](../tables/core_company.md) | `tprm_industry` | Industry | reference | `sn_grc_choice` | Industry of the third party. |
| [`core_company`](../tables/core_company.md) | `ua_assessed` | Assessed (usage analytics) | boolean |  | Internal usage tracking. |
| [`core_company`](../tables/core_company.md) | `ua_last_assessment_date` | Last assessment date (usage analytics) | glide_date_time |  | Internal usage tracking. |
| [`core_company`](../tables/core_company.md) | `ua_last_managed_date` | Last managed date | glide_date_time |  | When the third party was last managed; usage tracking. |

## Choices added

### `core_company.status`

| Value | Label |
|---|---|
| `active` | Active |
| `active_unauthorized` | Active unauthorized |
| `not_selected` | Not Selected |
| `onboarding` | Onboarding |
| `onboarding_rejected` | Onboarding rejected |
| `prospect` | In Evaluation |
| `retired` | Terminated |
| `selected` | Selected |

## Columns of the new tables

### [`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) External assessment

Extends [`planned_task`](../tables/planned_task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `applies_to` | Applies to | string |  | Whether the third party itself or one engagement with it is assessed. |
| `ara_risk_assessment` | ARA risk assessment | reference | `sn_risk_advanced_risk_assessment_instance` | Related assessment in Advanced Risk. |
| `assessment_duration` | Planned duration (days) | integer |  | Planned length of the assessment in days. |
| `assessment_engine` | Assessment engine | string |  | Questionnaire engine in use. |
| `assessment_template` | Assessment template | reference | `sn_vdr_risk_asmt_template` | Template that defines questionnaires and document requests. |
| `computed_risk_rating` | Computed risk rating | reference | `sn_grc_choice` | Rating calculated by the application. |
| `engagement` | Engagement | reference | `sn_vdr_risk_asmt_vendor_engagement` | The engagement being assessed, when applies_to is engagement. |
| `is_rule_generated` | Is rule generated | boolean |  | True if a rule created the assessment. |
| `issue_risk_rating` | Issue risk rating | reference | `sn_grc_choice` | Rating that reflects how issues were resolved. |
| `justification` | Justification | string |  | Reason entered for the rating. |
| `name` | Name | string |  | Name of the assessment. |
| `original_risk_rating` | Original risk rating | reference | `sn_grc_choice` | Rating before later changes. |
| `overridden_risk_rating` | Overridden risk rating | reference | `sn_grc_choice` | Rating set by hand. |
| `override_risk_rating` | Override risk rating | boolean |  | True if the rating was set by hand. |
| `questionnaire_completion_date` | Completion date | glide_date_time |  | When the third party finished the questionnaires. |
| `questionnaire_due_date` | Due date | glide_date_time |  | Deadline for the third party. |
| `questionnaire_duration` | Planned duration (days) | integer |  | Days the third party has to answer. |
| `questionnaire_response_expected_by` | Responses expected by | glide_date_time |  | Date the third party expects feedback. |
| `questionnaire_review_duration` | Review duration (days) | integer |  | Days planned for the internal review. |
| `repeating_assessment` | Repeating assessment | reference | `sn_vdr_risk_asmt_repeating_assessment` | Schedule that created the assessment. |
| `resubmit` | Resubmit | boolean |  | True if questionnaires were sent back. |
| `resubmitted_to_vendor` | Resubmitted to third party | glide_date_time |  | When questionnaires were sent again. |
| `risk_rating` | Risk rating | reference | `sn_grc_choice` | Risk rating of the assessment. |
| `risk_rating_valid_to` | Risk rating valid to | glide_date_time |  | Date until which the rating is valid. |
| `state_history` | State history | integer |  | Questionnaire step reached. This is not the workflow state; that is task.state. |
| `submitted_to_vendor` | Submitted to third party | glide_date_time |  | When questionnaires were sent. |
| `triggered_by_vdr_tier` | Trigger by third-party tier | boolean |  | True if the third party's tier triggered the assessment. |
| `vendor` | Third party | reference | [`core_company`](../tables/core_company.md) | The third party being assessed. |

## Notes for models

- Older names: Vendor Risk Management. Table names still say vendor.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/tprm-data-model.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/tprm-external-assessment-lifecycle.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
