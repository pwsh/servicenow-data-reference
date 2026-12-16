---
table: asmt_metric_result
label: "Metric Result"
extends: null
ancestors: []
group: survey
display_field: metric
release: brazil
kind: table
availability: plugin (Assessment)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/c_SurveyResults.html
  - https://www.servicenow.com/docs/r/servicenow-platform/r_AssessmentResults.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/t_DefineARiskAssessment.html
---

# Metric Result [`asmt_metric_result`]

> **Plugin table:** created by the **[Assessment](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One answer to one question of a survey or assessment. This is the table for survey scores.

- Table name: `asmt_metric_result`  |  Label: Metric Result  |  Release: Brazil
- Class chain: `asmt_metric_result`
- Display field: `metric` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `asmt_metric_result`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `actual_value` | Actual value | decimal |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | The answer as a raw number. -1 means it does not count, for example not answered. |
| `add_info` | Additional Information | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Free text the respondent added to the answer. |
| `ai_reasoning` | AI Reasoning | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | AI-written reasoning for the answer. |
| `assessment_group` | Assessment group | reference | `asmt_assessment` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Assessment group (batch) this answer belongs to. |
| `assign_to_order` | Assign to - order | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical sort key from respondent and question order. |
| `duration_value` | Duration value | glide_duration |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Answer of a duration question. |
| `instance` | Instance | reference | `asmt_assessment_instance` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | The filled-in survey. Use it to count responses; one response has many rows. |
| `instance_question` | Question | reference | `asmt_assessment_instance_question` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | The question row of the instance that this result came from. |
| `is_default` | Question default | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Default flag copied from the question (inferred). |
| `metric` | Metric | reference | `asmt_metric` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | The question that was answered. |
| `metric_definition` | Metric definition | reference | `asmt_metric_definition` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Chosen answer option, when the question defines its own options. |
| `normalized_value` | Normalized value | decimal |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Score after scaling and weighting. Summed for change risk. -1 means left out. |
| `nps_value` | NPS value | integer (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Value for a Net Promoter Score question. |
| `passed` | Passed | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the quiz answer was right, as text. |
| `reference_table` | Reference table | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table name for reference_value. |
| `reference_value` | Reference value | document_id |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Sys_id of the record chosen in a reference question. |
| `scaled_value` | Scaled value | decimal |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Answer converted to the common scale, before weighting. -1 means left out. |
| `sn_ex_sp_pro_feedback_comment` | Feedback comment | string |  | instance, plugin: [Employee Center Pro](../plugins/employee-center.md) | Comment given with portal feedback. |
| `sn_ex_sp_pro_scaled_value` | Scaled value | decimal |  | instance, plugin: [Employee Center Pro](../plugins/employee-center.md) | Scaled value for portal feedback only. Otherwise use scaled_value. |
| `sn_ex_sp_pro_topic` | Topic | reference | `topic` | instance, plugin: [Employee Center Pro](../plugins/employee-center.md) | Topic the portal feedback is about. |
| `source_id` | Source | document_id |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Sys_id of the record being rated; table in source_table. |
| `source_table` | Source table | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table name for source_id. |
| `string_value` | String value | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | The answer as text. Also lists names of attached files. |
| `template_definition` | Template definition | reference | `asmt_template_definition` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Chosen answer option, when the question uses a template. |
| `user` | Assigned to | reference | `sys_user` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Person who answered. May be hidden if the survey is anonymous. |
| `weighted_value` | Weighted value | decimal |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Score with the weight applied. |

## Inherited columns available on `asmt_metric_result`

These come from parent classes (or are platform system fields) and can be queried directly on `asmt_metric_result`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `asmt_metric_result` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assessment_group` | `asmt_assessment` | `assessment_group.?` |
| `instance` | `asmt_assessment_instance` | `instance.number` |
| `instance_question` | `asmt_assessment_instance_question` | `instance_question.?` |
| `metric` | `asmt_metric` | `metric.name` |
| `metric_definition` | `asmt_metric_definition` | `metric_definition.?` |
| `sn_ex_sp_pro_topic` | `topic` | `sn_ex_sp_pro_topic.?` |
| `template_definition` | `asmt_template_definition` | `template_definition.?` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `asmt_assessment_instance` — via asmt_metric_result.instance -> asmt_assessment_instance. Survey, ticket and date.
- `asmt_metric` — via asmt_metric_result.metric -> asmt_metric. Question and its range.
- `sys_user` — via asmt_metric_result.user -> sys_user. Person who answered.

## Notes for models

- Which column to use: string_value for the text, actual_value for the raw number, scaled_value to compare questions with different ranges, normalized_value for weighted totals.
- Exclude -1. The score columns hold it for unanswered or not applicable questions and for date and text answers, and it pulls averages down.
- One filled-in survey has one row per question, and a multiple choice or ranking question can have several. Count distinct instance for responses.
- Score by support group: asmt_metric_result.instance -> asmt_assessment_instance.task_id -> task.assignment_group. Filter the survey through metric.metric_type.
- asmt_category_result holds weighted averages per category. asmt_nps_result holds ready Net Promoter Scores with promoters, passives and detractors.
- Change risk answers are stored here as well. Filter by survey before averaging.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/c_SurveyResults.html
- https://www.servicenow.com/docs/r/servicenow-platform/r_AssessmentResults.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/t_DefineARiskAssessment.html
