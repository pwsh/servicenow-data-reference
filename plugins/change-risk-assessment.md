---
plugin: change-risk-assessment
title: "Change Risk Assessment"
plugin_id: "com.snc.change_management.risk_assessment"
kind: plugin
labels: ["Change Management - Risk Assessment"]
export: instance-planning
release: brazil
doc_type: plugin
---

# Change Risk Assessment

Lets the person who plans a change answer a risk questionnaire. The weighted answers give a score, and thresholds turn the score into the risk of the change.

## What it adds

- Risk questionnaires as a child table of asmt_metric_type, so they use the normal survey tables.
- Thresholds that translate a score into a risk.
- The column risk_value on change_request with the total score.

## Install and dependencies

- Name: Change Management - Risk Assessment (`com.snc.change_management.risk_assessment`)
- Kind: plugin, version 2.0.0
- Checked in export `instance-planning`.
- Packages (`sys_package` names used in `plugin` tags): Change Management - Risk Assessment
- Requires:
  - Change Management - Risk Calculator (com.snc.bestpractice.change_risk)
  - Assessment (com.snc.assessment_core)
  - Assessment Designer (com.glide.assessment_designer)

## License

No licensing statement was found in the pages read. Check the entitlement before production use.

## On the developer instance (PDI)

- Installed with demo data on 2026-12-16: one questionnaire and 3 thresholds. change_risk_details has no rows, so no calculation was recorded.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`change_risk_asmt`](../tables/change_risk_asmt.md) | One risk questionnaire. | Change administrators. |
| `change_risk_asmt_threshold` | A score limit and the risk it leads to. | Change administrators. |
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | The questionnaire filled in for one change. | Created for the change, answered by its planner. |
| [`asmt_metric_result`](../tables/asmt_metric_result.md) | The answers and their scores. | The system, when the form is submitted. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`change_risk_asmt`](../tables/change_risk_asmt.md) | Change Risk Assessment | [`asmt_metric_type`](../tables/asmt_metric_type.md) | yes | A risk questionnaire for changes. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [change-risk-assessment-catalog.md](change-risk-assessment-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Change Management - Risk Assessment | 2 | 3 | [`change_risk_asmt`](../tables/change_risk_asmt.md) |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`change_request`](../tables/change_request.md) | `risk_value` | Risk value | integer |  | Total score of the risk questionnaire. The resulting level is in risk. |
| [`change_risk_details`](../tables/change_risk_details.md) | `asmt_assessment_instance` | Change Risk Assessment Instance | reference | [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | The questionnaire that was filled in for the change. |
| [`change_risk_details`](../tables/change_risk_details.md) | `change_risk_asmt` | Change Risk Assessment | reference | [`change_risk_asmt`](../tables/change_risk_asmt.md) | Risk questionnaire definition that was used. |
| [`change_risk_details`](../tables/change_risk_details.md) | `risk_assessment` | Risk assessment | string |  | Risk that came from the questionnaire. |
| [`change_risk_details`](../tables/change_risk_details.md) | `risk_assessment_has_run` | Risk assessment has run | boolean |  | Whether the questionnaire result was evaluated. |
| [`change_risk_details`](../tables/change_risk_details.md) | `risk_assessment_prev` | Risk assessment prev | string |  | Previous risk from the questionnaire. |

## Choices added

_None found._

## Columns of the new tables

### [`change_risk_asmt`](../tables/change_risk_asmt.md) Change Risk Assessment

Extends [`asmt_metric_type`](../tables/asmt_metric_type.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

## Notes for models

- Report on change_request.risk for the level and on risk_value for the score. Scores of different questionnaires are not comparable.
- The score is the sum of normalized_value in asmt_metric_result. A risk is reached when the score is above score_greater_than.
- Risk conditions (risk_conditions, from the Risk Calculator plugin) can override the questionnaire.
- An empty risk_value usually means nobody filled in the questionnaire, not that the change is safe (inferred).
- The older plugin com.snc.change.risk_assessment used other tables. Upgraded instances may still hold them.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/change-management/activate-change-risk-assessment.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/t_DefineARiskAssessment.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/change-risk-conflict-analysis.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/legacy-change-risk-assessment-migration.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
