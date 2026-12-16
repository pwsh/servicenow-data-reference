---
plugin: change-risk-assessment
title: "Change Risk Assessment"
plugin_id: "com.snc.change_management.risk_assessment"
kind: plugin
labels: ["Change Management - Risk Assessment"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Change Risk Assessment: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [change-risk-assessment.md](change-risk-assessment.md).

## Change Management - Risk Assessment

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| [`change_risk_asmt`](../tables/change_risk_asmt.md) | Change Risk Assessment | [`asmt_metric_type`](../tables/asmt_metric_type.md) | 0 |  | A risk questionnaire for changes. |
| `change_risk_asmt_threshold` | Change Risk Assessment Threshold | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `assessment`→[`change_risk_asmt`](../tables/change_risk_asmt.md) | Score limits per questionnaire: assessment, score_greater_than and risk. |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
