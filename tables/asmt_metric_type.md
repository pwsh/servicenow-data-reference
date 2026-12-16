---
table: asmt_metric_type
label: "Assessment Metric Type"
extends: sys_metadata
ancestors: [sys_metadata]
group: survey
display_field: name
release: brazil
kind: table
availability: plugin (Assessment)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/assessment-metric-form.html
  - https://www.servicenow.com/docs/r/servicenow-platform/c_SurveyResults.html
---

# Assessment Metric Type [`asmt_metric_type`]

> **Plugin table:** created by the **[Assessment](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** Definition of a survey, quiz or assessment. The same tables serve satisfaction surveys, change risk, GRC attestations and vendor questionnaires.

- Table name: `asmt_metric_type`  |  Label: Assessment Metric Type  |  Release: Brazil
- Class chain: `asmt_metric_type` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `change_risk_asmt`

## Columns defined on `asmt_metric_type`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the survey or assessment can be sent out. |
| `allow_public` | Allow Public | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether people without a login can answer. |
| `allow_retake` | Allow retake | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether answers can be changed after submitting, until the deadline. |
| `anonymize` | Anonymize responses | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | True when the respondent is removed from the answers. Do not expect names then. |
| `business_rule` | Business rule | reference | `sys_script` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical generated rule that creates assessable records. |
| `chat_survey` | Chat Survey | boolean |  | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Whether the survey runs in virtual agent chats. |
| `classification` | Classification | string (choice) |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Template kind used in third-party risk. Ignore it for normal surveys. |
| `condition` | Condition | conditions |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Filter that picks the records to assess from the table. |
| `default_filter` | Default matrix filter | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Preselected filter in decision matrixes. |
| `delete_business_rule` | Deletion business rule | reference | `sys_script` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical generated rule that removes assessable records. |
| `description` | Description | translated_text |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | What the survey or assessment is for. |
| `disable_ui_action` | Disable UI Action | reference | `sys_ui_action` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical generated button, counterpart of enable_ui_action. |
| `display_all_filters` | Display all filters | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether every filter choice is shown. |
| `display_field` | Filter field | field_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Field that supplies the filter choices in matrixes and scorecards. |
| `duration` | Assessment duration | glide_duration |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Time allowed for answering, counted from when the survey is sent. |
| `enable_ui_action` | Enable UI Action | reference | `sys_ui_action` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical generated button that starts assessing a record. |
| `end_note` | End note | translated_html |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Closing text for the respondent. |
| `enforce_condition` | Enforce condition | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | True when assessable records that stop matching the condition are deleted. |
| `evaluation_method` | Evaluation method | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Kind of definition. Filter on survey to leave out quizzes, attestations and risk assessments. |
| `filter_condition` | Filter condition | conditions |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Filter for the records offered as filter choices. |
| `filter_table` | Filter table | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table that supplies the filter choices. |
| `grc_classification` | Classification | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Classification used by the GRC applications. |
| `grc_type` | Type | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | GRC subtype, such as privacy. |
| `introduction` | Introduction | translated_html |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Opening text for the respondent. |
| `job` | Scheduled job | reference | `sys_trigger` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical job that sends recurring assessments. |
| `live_feed` | Live feed | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether live feed groups are created for new assessable records. |
| `ms_adaptive_cards` | Outlook Actionable Message | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the survey can be answered inside an Outlook message. |
| `name` | Name | translated_text |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Name of the survey or assessment. |
| `not_show_intro_note` | Do not show survey introduction notes | boolean |  | instance, plugin: [Service Portal Surveys](../plugins/features-active-by-default.md) | Whether the opening text is hidden. |
| `notify_if_overdue` | Notify manager if overdue | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the manager is told about late answers. |
| `notify_user` | Send notifications | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether respondents get emails about new and nearly due surveys. |
| `one_click_survey` | One Click Survey | boolean |  | instance, plugin: [Service Portal Surveys](../plugins/features-active-by-default.md) | Whether one click in the message answers the survey. |
| `overdue_notify_user` | Assessment manager | reference | `sys_user` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Person in charge of the assessment; told about late answers (inferred). |
| `portal_pagination` | Pagination setting for Service Portal view | string (choice) |  | instance, plugin: [Service Portal Surveys](../plugins/features-active-by-default.md) | How questions are split over pages in the portal. |
| `publish_state` | State | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Draft or published. |
| `risk_area_definition` | Third-party risk area | reference (choice) | `sn_vdr_risk_asmt_risk_area_definition` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Third-party risk area that the questionnaire covers. |
| `roles` | Roles | user_roles |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Roles that may read this definition. |
| `sample_metric` | Sample metric | reference | `asmt_metric` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Question shown as an example in the email. |
| `scale_factor` | Scale factor | integer |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Common scale to which results are converted. Needed to read scaled values. |
| `schedule_period` | Schedule period | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | How often the assessment repeats. |
| `schedule_type` | Schedule type | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether it is sent by schedule or on demand. |
| `scoring_type` | Scoring type | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Scoring by percentage, or only full marks count. |
| `signature` | Signature | reference | `asmt_signature` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Declaration the respondent signs when submitting. |
| `sn_vdr_risk_asmt_reviewer_signature_required` | Reviewer signature required | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Whether the reviewer must sign, in third-party risk. |
| `sn_vdr_risk_asmt_vendor_signature_required` | Third-party signature required | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Whether the third party must sign. |
| `source_table` | Source table | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table whose records pass extra values into the survey. |
| `survey_owners` | Owners | glide_list | `sys_user` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | People who own the survey, as a list. |
| `table` | Table | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table of the records being assessed. |
| `url` | Return URL | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Page that opens after submitting. |
| `user_field` | User field | field_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Field on the assessed record that names the respondents. |
| `user_field_business_rule` | Business rule | reference | `sys_script` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical generated rule that reacts to changes of the respondent field. |

## Inherited columns available on `asmt_metric_type`

These come from parent classes (or are platform system fields) and can be queried directly on `asmt_metric_type`.

| Column | Type | References | Defined on |
|---|---|---|---|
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

### Choice values for `asmt_metric_type.classification`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `questionnaire_template` | Questionnaire template |
| `document_request_template` | Document request template |
| `tiering_questionnaire_template` | Tiering questionnaire template |
| `fourth_party_template` | Fourth-party template |
| `irq_template` | IRQ template |

### Choice values for `asmt_metric_type.evaluation_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `assessment` | Assessment |
| `survey` | Survey |
| `quiz` | Quiz |
| `attestation` | Legacy Attestation |
| `attestation_v2` | Attestation |
| `risk_assessment` | Risk Assessment |
| `vdr_risk_asmt` | Third-party risk assessment |

### Choice values for `asmt_metric_type.grc_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Privacy |

### Choice values for `asmt_metric_type.portal_pagination`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `category` | Category |
| `question` | Question |
| `none` | None |

### Choice values for `asmt_metric_type.publish_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `draft` | Draft |
| `published` | Published |

### Choice values for `asmt_metric_type.schedule_period`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `2` | Only Once |
| `0` | No Limit |
| `11` | Daily |
| `3` | Weekly |
| `4` | Monthly |
| `6` | Yearly |

### Choice values for `asmt_metric_type.schedule_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `scheduled` | Scheduled |
| `on_demand` | On demand |

### Choice values for `asmt_metric_type.scoring_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `percent` | Percent |
| `absolute` | All or nothing |

## Outgoing references from `asmt_metric_type` (resolve these to display values)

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

## Incoming references (tables that point at `asmt_metric_type` or its parents)

| From table | Column | Points at |
|---|---|---|
| `apm_metric` | `asmt_metric_type` | `asmt_metric_type` |
| `asmt_assessment_instance` | `metric_type` | `asmt_metric_type` |
| `asmt_metric` | `metric_type` | `asmt_metric_type` |
| `sn_grc_content` | `attestation` | `asmt_metric_type` |
| `sn_grc_item` | `attestation` | `asmt_metric_type` |
| `sn_hr_core_task` | `survey` | `asmt_metric_type` |

## Related tables and join paths

- `asmt_metric` — via asmt_metric.metric_type -> asmt_metric_type. Questions.
- `asmt_assessment_instance` — via asmt_assessment_instance.metric_type -> asmt_metric_type. Surveys sent to people.

## Notes for models

- Filter evaluation_method = survey for satisfaction surveys. Without it, results mix risk questionnaires with surveys.
- change_risk_asmt is a child table, so its rows show up here as well.
- anonymize means that answers cannot be traced to people. Do not try to rebuild the names from dates.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/assessment-metric-form.html
- https://www.servicenow.com/docs/r/servicenow-platform/c_SurveyResults.html
