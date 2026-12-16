---
table: change_risk_asmt
label: "Change Risk Assessment"
extends: asmt_metric_type
ancestors: [asmt_metric_type, sys_metadata]
group: survey
display_field: name
release: brazil
kind: table
availability: plugin (Change Management - Risk Assessment)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/change-management/t_DefineARiskAssessment.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/activate-change-risk-assessment.html
---

# Change Risk Assessment [`change_risk_asmt`]

> **Plugin table:** created by the **[Change Management - Risk Assessment](../plugins/change-risk-assessment.md)** plugin; not on a base instance.

**TL;DR:** A risk questionnaire for changes. It has no columns of its own; all come from asmt_metric_type.

- Table name: `change_risk_asmt`  |  Label: Change Risk Assessment  |  Release: Brazil
- Class chain: `change_risk_asmt` → `asmt_metric_type` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `change_risk_asmt`

_No table-specific columns documented; see inherited columns._

## Inherited columns available on `change_risk_asmt`

These come from parent classes (or are platform system fields) and can be queried directly on `change_risk_asmt`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `active` | boolean |  | `asmt_metric_type` |
| `allow_public` | boolean |  | `asmt_metric_type` |
| `allow_retake` | boolean |  | `asmt_metric_type` |
| `anonymize` | boolean |  | `asmt_metric_type` |
| `business_rule` | reference | `sys_script` | `asmt_metric_type` |
| `chat_survey` | boolean |  | `asmt_metric_type` |
| `classification` | string |  | `asmt_metric_type` |
| `condition` | conditions |  | `asmt_metric_type` |
| `default_filter` | string |  | `asmt_metric_type` |
| `delete_business_rule` | reference | `sys_script` | `asmt_metric_type` |
| `description` | translated_text |  | `asmt_metric_type` |
| `disable_ui_action` | reference | `sys_ui_action` | `asmt_metric_type` |
| `display_all_filters` | boolean |  | `asmt_metric_type` |
| `display_field` | field_name |  | `asmt_metric_type` |
| `duration` | glide_duration |  | `asmt_metric_type` |
| `enable_ui_action` | reference | `sys_ui_action` | `asmt_metric_type` |
| `end_note` | translated_html |  | `asmt_metric_type` |
| `enforce_condition` | boolean |  | `asmt_metric_type` |
| `evaluation_method` | string |  | `asmt_metric_type` |
| `filter_condition` | conditions |  | `asmt_metric_type` |
| `filter_table` | string |  | `asmt_metric_type` |
| `grc_classification` | reference | `sn_grc_choice` | `asmt_metric_type` |
| `grc_type` | string |  | `asmt_metric_type` |
| `introduction` | translated_html |  | `asmt_metric_type` |
| `job` | reference | `sys_trigger` | `asmt_metric_type` |
| `live_feed` | boolean |  | `asmt_metric_type` |
| `ms_adaptive_cards` | boolean |  | `asmt_metric_type` |
| `name` | translated_text |  | `asmt_metric_type` |
| `not_show_intro_note` | boolean |  | `asmt_metric_type` |
| `notify_if_overdue` | boolean |  | `asmt_metric_type` |
| `notify_user` | boolean |  | `asmt_metric_type` |
| `one_click_survey` | boolean |  | `asmt_metric_type` |
| `overdue_notify_user` | reference | `sys_user` | `asmt_metric_type` |
| `portal_pagination` | string |  | `asmt_metric_type` |
| `publish_state` | string |  | `asmt_metric_type` |
| `risk_area_definition` | reference | `sn_vdr_risk_asmt_risk_area_definition` | `asmt_metric_type` |
| `roles` | user_roles |  | `asmt_metric_type` |
| `sample_metric` | reference | `asmt_metric` | `asmt_metric_type` |
| `scale_factor` | integer |  | `asmt_metric_type` |
| `schedule_period` | string |  | `asmt_metric_type` |
| `schedule_type` | string |  | `asmt_metric_type` |
| `scoring_type` | string |  | `asmt_metric_type` |
| `signature` | reference | `asmt_signature` | `asmt_metric_type` |
| `sn_vdr_risk_asmt_reviewer_signature_required` | boolean |  | `asmt_metric_type` |
| `sn_vdr_risk_asmt_vendor_signature_required` | boolean |  | `asmt_metric_type` |
| `source_table` | table_name |  | `asmt_metric_type` |
| `survey_owners` | glide_list | `sys_user` | `asmt_metric_type` |
| `table` | table_name |  | `asmt_metric_type` |
| `url` | string |  | `asmt_metric_type` |
| `user_field` | field_name |  | `asmt_metric_type` |
| `user_field_business_rule` | reference | `sys_script` | `asmt_metric_type` |
| `sys_name` | string |  | `sys_metadata` |
| `sys_package` | reference | `sys_package` | `sys_metadata` |
| `sys_policy` | string |  | `sys_metadata` |
| `sys_scope` | reference | `sys_scope` | `sys_metadata` |
| `sys_update_name` | string |  | `sys_metadata` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `change_risk_asmt` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `business_rule` | `sys_script` | `business_rule.?` |
| `delete_business_rule` | `sys_script` | `delete_business_rule.?` |
| `disable_ui_action` | `sys_ui_action` | `disable_ui_action.?` |
| `enable_ui_action` | `sys_ui_action` | `enable_ui_action.?` |
| `grc_classification` | `sn_grc_choice` | `grc_classification.?` |
| `job` | `sys_trigger` | `job.?` |
| `overdue_notify_user` | `sys_user` | `overdue_notify_user.name` |
| `risk_area_definition` | `sn_vdr_risk_asmt_risk_area_definition` | `risk_area_definition.?` |
| `sample_metric` | `asmt_metric` | `sample_metric.name` |
| `signature` | `asmt_signature` | `signature.?` |
| `survey_owners` | `sys_user` | comma-separated sys_ids; split then join |
| `user_field_business_rule` | `sys_script` | `user_field_business_rule.?` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `change_risk_asmt` or its parents)

| From table | Column | Points at |
|---|---|---|
| `change_risk_details` | `change_risk_asmt` | `change_risk_asmt` |
| `apm_metric` | `asmt_metric_type` | `asmt_metric_type` |
| `asmt_assessment_instance` | `metric_type` | `asmt_metric_type` |
| `asmt_metric` | `metric_type` | `asmt_metric_type` |
| `sn_grc_content` | `attestation` | `asmt_metric_type` |
| `sn_grc_item` | `attestation` | `asmt_metric_type` |
| `sn_hr_core_task` | `survey` | `asmt_metric_type` |

## Related tables and join paths

- `asmt_metric` — via asmt_metric.metric_type -> asmt_metric_type. Questions.
- `change_risk_details` — via change_risk_details.change_risk_asmt -> change_risk_asmt. Calculations that used it.

## Notes for models

- condition decides which changes get the questionnaire. Usually the first one that matches is used.
- The total is the sum of normalized_value over the answers in asmt_metric_result. change_risk_asmt_threshold (assessment, score_greater_than, risk) turns the total into a risk.
- Questions are asmt_metric rows with metric_type = this row. Filled-in forms are asmt_assessment_instance rows; change_risk_details links them to the change, and task_id probably does too (inferred).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/change-management/t_DefineARiskAssessment.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/activate-change-risk-assessment.html
