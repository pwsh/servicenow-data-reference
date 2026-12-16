---
table: asmt_metric
label: "Assessment Metric"
extends: sys_metadata
ancestors: [sys_metadata]
group: survey
display_field: name
release: brazil
kind: table
availability: plugin (Assessment)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/c_AssessmentMetrics.html
  - https://www.servicenow.com/docs/r/servicenow-platform/c_AssessmentMetricCategories.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/t_DefineARiskAssessment.html
---

# Assessment Metric [`asmt_metric`]

> **Plugin table:** created by the **[Assessment](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One question of a survey or assessment, with its answer type, range and weight.

- Table name: `asmt_metric`  |  Label: Assessment Metric  |  Release: Brazil
- Class chain: `asmt_metric` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `asmt_metric`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the question is in use. |
| `add_info_label` | Additional information label | translated_text |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Caption of the extra text box. |
| `ai_reasoning_label` | AI Reasoning label | translated_text |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Caption of the AI reasoning box. |
| `allow_add_info` | Allow additional information | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the respondent can add free text to the answer. |
| `allow_not_applicable` | Allow not applicable | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether not applicable is a possible answer. |
| `auto_gen` | Auto dependent | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | True when the system created the question as a follow-up. |
| `category` | Category | reference | `asmt_metric_category` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Category that groups the question. |
| `cond_question` | Ask question | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether to still ask when a default answer exists. |
| `condition` | Condition | conditions |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Filter on the records a reference question offers. |
| `context` | Context | reference | `sys_cs_virtual_agent_context` | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Virtual agent setting for the question. |
| `correct_answer` | Correct answer | integer |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Right answer as a number, for quizzes. |
| `correct_answer_checkbox` | Correct answer | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Right answer for a checkbox question. |
| `correct_answer_choice` | Correct answer | glide_list | `asmt_metric_definition` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Right options for a choice question, as a list. |
| `correct_answer_template` | Correct answer | glide_list | `asmt_template_definition` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Right options when the question uses an answer template. |
| `correct_answer_yesno` | Correct answer | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Right answer for a yes or no question. |
| `custom_metric` | Custom Metric | reference | `asmt_custom_metric` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Custom question type used by the question. |
| `datatype` | Data type | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Answer type. Decides which result column holds the answer. |
| `default_value_field` | Default answer | field_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Field from which the default answer is read. |
| `depends_on` | Depends on | reference | `asmt_metric` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Parent question. This one appears only after a certain answer there. |
| `description` | Description | translated_text |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Tooltip of the question. |
| `details` | Details | translated_html |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Longer explanation shown with the question. |
| `displayed_when` | Displayed when | glide_list | `asmt_metric_definition` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Options of the parent question that make this one appear. |
| `displayed_when_checkbox` | Displayed when | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Checkbox answer of the parent that makes this one appear. |
| `displayed_when_template` | Displayed when | glide_list | `asmt_template_definition` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Template options of the parent that make this one appear. |
| `displayed_when_yesno` | Displayed when | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Yes or no answer of the parent that makes this one appear. |
| `duration` | Duration | glide_duration |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Duration value belonging to the question. Its use was not checked. |
| `field_validation` | Field validation | reference | `sys_cs_field_script_validator` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Format check for the answer. |
| `hide_label` | Hide label | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the question text is hidden on the form. |
| `is_default` | Default | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Marks the question as default. Meaning not documented in the pages read. |
| `mandatory` | Mandatory | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the question must be answered. |
| `max` | Max | integer |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Highest possible answer. Needed to read a raw score. |
| `max_weight` | Max weight | decimal |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Upper limit of the weight. |
| `maximum_normalization_input` | Maximum normalization input | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical option for how scores are normalized. |
| `method` | Method | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Where the value comes from: the respondent, a default, or a script. |
| `metric_type` | Type | reference | `asmt_metric_type` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Survey or assessment that contains the question. |
| `min` | Min | integer |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Lowest possible answer. |
| `name` | Name | translated_text |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Short name of the question. The full wording is in question. |
| `order` | Order | integer |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Place of the question in the survey. |
| `plugin` | Dependent plugin | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Plugin this metric depends on. |
| `question` | Question | translated_text |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Wording shown to the respondent. |
| `randomize_answers` | Randomize answers | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether answer options appear in random order. |
| `read_only` | Read only | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the respondent cannot change the answer. |
| `reference_table` | Reference table | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table from which a reference question offers records. |
| `scale` | Scale definition | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether a high or a low number is the good result. Check it before ranking. |
| `scored` | Scored | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether the answer counts in the result. |
| `script` | Script | script |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Script that computes the value when no person answers. |
| `sn_sig_asmt_track_progress_in_portal` | Track progress in portal | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Whether the question counts for progress in the portal. |
| `source_field` | Source field | field_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Field that passes an extra value into the question. |
| `string_option` | String option | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Size of the text box. |
| `template` | Template | reference | `asmt_template` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Reusable set of answer options. |
| `value_parameters` | Value parameters | simple_name_values |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical name and value pairs passed to the question. |
| `weight` | Weight | decimal |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Importance of the question against others in its category. |

## Inherited columns available on `asmt_metric`

These come from parent classes (or are platform system fields) and can be queried directly on `asmt_metric`.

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

### Choice values for `asmt_metric.correct_answer_checkbox`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Checked |
| `0` | Unchecked |

### Choice values for `asmt_metric.correct_answer_yesno`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Yes |
| `0` | No |

### Choice values for `asmt_metric.datatype`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `attachment` | Attachment |
| `checkbox` | Checkbox |
| `choice` | Choice |
| `custom` | Custom |
| `date` | Date |
| `datetime` | Date/Time |
| `duration` | Duration |
| `imagescale` | Image Scale |
| `scale` | Likert Scale |
| `multiplecheckbox` | Multiple Selection |
| `long` | Number |
| `numericscale` | Numeric Scale |
| `percentage` | Percentage |
| `ranking` | Ranking |
| `rating` | Ratings |
| `reference` | Reference |
| `string` | String |
| `template` | Template |
| `boolean` | Yes/No |

### Choice values for `asmt_metric.displayed_when_checkbox`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Checked |
| `0` | Unchecked |

### Choice values for `asmt_metric.displayed_when_yesno`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Yes |
| `0` | No |

### Choice values for `asmt_metric.plugin`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `com.snc.asset_management` | Asset Management |
| `com.snc.cmdb` | CMDB |
| `com.snc.core` | Core |
| `com.snc.cost_management` | Cost Management |
| `com.snc.procurement` | Procurement |
| `com.snc.software_asset_management` | Software Asset Management |

### Choice values for `asmt_metric.scale`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `low` | Low |
| `high` | High |

### Choice values for `asmt_metric.string_option`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `short` | Single line |
| `wide` | Single line wide |
| `multiline` | Multiline |

## Outgoing references from `asmt_metric` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `category` | `asmt_metric_category` | `category.?` |
| `context` | `sys_cs_virtual_agent_context` | `context.?` |
| `correct_answer_choice` | `asmt_metric_definition` | comma-separated sys_ids; split then join |
| `correct_answer_template` | `asmt_template_definition` | comma-separated sys_ids; split then join |
| `custom_metric` | `asmt_custom_metric` | `custom_metric.?` |
| `depends_on` | `asmt_metric` | `depends_on.name` |
| `displayed_when` | `asmt_metric_definition` | comma-separated sys_ids; split then join |
| `displayed_when_template` | `asmt_template_definition` | comma-separated sys_ids; split then join |
| `field_validation` | `sys_cs_field_script_validator` | `field_validation.?` |
| `metric_type` | `asmt_metric_type` | `metric_type.name` |
| `template` | `asmt_template` | `template.?` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `asmt_metric` or its parents)

| From table | Column | Points at |
|---|---|---|
| `asmt_metric` | `depends_on` | `asmt_metric` |
| `asmt_metric_result` | `metric` | `asmt_metric` |
| `asmt_metric_type` | `sample_metric` | `asmt_metric` |

## Related tables and join paths

- `asmt_metric_type` — via asmt_metric.metric_type -> asmt_metric_type. Survey that owns the question.
- `asmt_metric_result` — via asmt_metric_result.metric -> asmt_metric. Answers.
- `asmt_metric` — via asmt_metric.depends_on -> asmt_metric. Parent question.

## Notes for models

- Average only questions of one datatype with the same min and max, or use scaled_value from the results.
- If scale is low, a small number is the good answer. Turn it around before comparing.
- Edits also change how old answers look. The docs warn against changing the meaning of a question that is in use.
- Date, date-time and text questions have no score.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/c_AssessmentMetrics.html
- https://www.servicenow.com/docs/r/servicenow-platform/c_AssessmentMetricCategories.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/t_DefineARiskAssessment.html
