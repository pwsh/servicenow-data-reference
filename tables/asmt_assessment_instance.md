---
table: asmt_assessment_instance
label: "Assessment Instance"
extends: null
ancestors: []
group: survey
display_field: number
release: brazil
kind: table
availability: plugin (Assessment)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/survey-result-database-view.html
  - https://www.servicenow.com/docs/r/servicenow-platform/c_SurveyResults.html
  - https://www.servicenow.com/docs/r/servicenow-platform/c_AssessmentResultsCalculation.html
---

# Assessment Instance [`asmt_assessment_instance`]

> **Plugin table:** created by the **[Assessment](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One survey or assessment sent to one person. Use it for response rates.

- Table name: `asmt_assessment_instance`  |  Label: Assessment Instance  |  Release: Brazil
- Class chain: `asmt_assessment_instance`
- Display field: `number` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `asmt_assessment_instance`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `allow_ai_reasoning` | AI Enabled | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Whether AI reasoning may be shown. |
| `assessment_group` | Assessment group | reference | `asmt_assessment` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Assessment group (batch) the instance belongs to. |
| `channel` | Channel | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Where it was answered, for example portal, mobile or virtual agent. |
| `continue_from_question` | Continue from question | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical bookmark for a half-finished survey. |
| `due_date` | Due date | glide_date |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Deadline for answering. |
| `expiration_date` | Expiration date | glide_date |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Date after which the person may be surveyed again. |
| `metric_type` | Metric type | reference | `asmt_metric_type` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Survey or assessment definition. |
| `notification_flow_context_id` | Notification flow context Id | reference | `sys_flow_context` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Technical link to the notification flow run. |
| `number` | Number | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Readable ID of the instance. |
| `original_risk_rating` | Original risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Risk rating before a later change (inferred). |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | instance, plugin: [SPM Enterprise-Wide Deployment](../plugins/project-and-financial-management.md) | Technical partition for access separation. |
| `percent_answered` | Percent answered | percent_complete |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Share of questions answered. |
| `portal_progress` | Portal progress | percent_complete |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Progress as shown in the portal. |
| `preview` | Preview | boolean |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | True for test previews. Exclude them from reports. |
| `related_id_1` | Related record 1 | document_id |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Sys_id of an extra linked record; table in related_table_1. |
| `related_id_2` | Related record 2 | document_id |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Sys_id of an extra linked record; table in related_table_2. |
| `related_id_3` | Related record 3 | document_id |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Sys_id of an extra linked record; table in related_table_3. |
| `related_id_4` | Related record 4 | document_id |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Sys_id of an extra linked record; table in related_table_4. |
| `related_table_1` | Related table 1 | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table name for related_id_1. |
| `related_table_2` | Related table 2 | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table name for related_id_2. |
| `related_table_3` | Related table 3 | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table name for related_id_3. |
| `related_table_4` | Related table 4 | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table name for related_id_4. |
| `risk_rating` | Risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Current risk rating, in GRC assessments. |
| `signature` | Signature | reference | `asmt_signature` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Declaration to be signed. |
| `signature_result` | Signature result | string |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | What was entered as signature. |
| `sn_ex_sp_pro_feedback_record_id` | Feedback record | string |  | instance, plugin: [Employee Center Pro](../plugins/employee-center.md) | Sys_id of the record that received portal feedback. |
| `sn_ex_sp_pro_feedback_table` | Feedback table | table_name |  | instance, plugin: [Employee Center Pro](../plugins/employee-center.md) | Table name of the record that received portal feedback. |
| `sn_ex_sp_pro_portal` | Portal | reference | `sp_portal` | instance, plugin: [Employee Center Pro](../plugins/employee-center.md) | Portal where the feedback was given. |
| `sn_ex_sp_pro_portal_page` | Portal page | reference | `sp_page` | instance, plugin: [Employee Center Pro](../plugins/employee-center.md) | Portal page where the feedback was given. |
| `sn_ex_sp_pro_portal_page_params` | Portal page params | simple_name_values |  | instance, plugin: [Employee Center Pro](../plugins/employee-center.md) | Technical page parameters of the feedback. |
| `sn_grc_group_type` | Response type | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Whether grouped GRC assessments share one answer or have separate ones. |
| `sn_grc_item` | Control/Risk/Requirement | reference | `sn_grc_item` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Control, risk or requirement being assessed. |
| `sn_grc_parent` | Grouped assessment | reference | `asmt_assessment_instance` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Group instance that contains this one. |
| `sn_grc_profile` | Entity | reference | `sn_grc_profile` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | GRC entity being assessed. |
| `sn_grc_status` | Processing status | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Technical processing status of the group. |
| `sn_vdr_risk_asmt_additional_assignees` | Additional Assignees | glide_list | `vm_vdr_contact` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Further third-party contacts who may answer. |
| `sn_vdr_risk_asmt_assessment` | Assessment number | reference | `sn_vdr_risk_asmt_assessment` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Third-party risk assessment this questionnaire belongs to. |
| `sn_vdr_risk_asmt_assessment_name` | Assessment name | string |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Name of that third-party risk assessment. |
| `sn_vdr_risk_asmt_comments` | Internal Comment | simple_name_values |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Internal remarks, as name and value pairs. |
| `sn_vdr_risk_asmt_ext_comments` | External Comment | simple_name_values |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Remarks shared with the third party, as name and value pairs. |
| `sn_vdr_risk_asmt_is_calculating` | Is calculating percentage | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Technical flag while the percentage is being computed. |
| `sn_vdr_risk_asmt_mandatory_unanswered` | Unanswered mandatory questions | integer |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Number of required questions still open. The default is -1, not 0. |
| `sn_vdr_risk_asmt_quantitative_score` | Risk score | integer |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Risk score of the questionnaire. |
| `sn_vdr_risk_asmt_reviewer_signature` | Reviewer signature | reference | `sn_grc_esignature` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Signature given by the reviewer. |
| `sn_vdr_risk_asmt_reviewer_signature_required` | Reviewer signature required | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Whether the reviewer must sign. |
| `sn_vdr_risk_asmt_starred` | Follow Up | simple_name_values |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Questions marked for follow-up, as name and value pairs. |
| `sn_vdr_risk_asmt_tiering_score` | Internal risk score | integer |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Internal risk score of the third party. |
| `sn_vdr_risk_asmt_toggle_risk_rating` | Toggle risk rating | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Technical switch for the risk rating. |
| `sn_vdr_risk_asmt_vendor_signature` | Third-party signature | reference | `sn_grc_esignature` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Signature given by the third party. |
| `sn_vdr_risk_asmt_vendor_signature_required` | Third-party signature required | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Whether the third party must sign. |
| `state` | State | string (choice) |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Progress. Only complete instances have final answers. |
| `take_attestation` | Take attestation | glide_action_list |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Technical action button. No report value. |
| `taken_on` | Taken on | glide_date_time |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | When it was answered. Use it for trends in survey results. |
| `task_id` | Task | reference | `task` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Task the survey is about, for example the incident or the change. |
| `trigger_condition` | Trigger condition | reference | `asmt_condition` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Rule that sent the survey. |
| `trigger_id` | Trigger ID | document_id |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Sys_id of the record that triggered the survey. |
| `trigger_table` | Trigger table | table_name |  | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Table name for trigger_id, for example incident. |
| `user` | Assigned to | reference | `sys_user` | instance, plugin: [Assessment](../plugins/features-active-by-default.md) | Person asked to answer. |
| `vdr_tiering_assessment` | Internal assessment | reference | `sn_vdr_risk_asmt_vdr_tiering_assessment` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Internal tiering assessment for a third party. |
| `view_response` | View responses | glide_action_list |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Technical action button. No report value. |

## Inherited columns available on `asmt_assessment_instance`

These come from parent classes (or are platform system fields) and can be queried directly on `asmt_assessment_instance`.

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

### Choice values for `asmt_assessment_instance.channel`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `platform` | Platform |
| `portal` | Portal |
| `mobile` | Mobile |
| `oam` | Outlook actionable message |
| `workspace` | Workspace |
| `va` | Virtual agent |

### Choice values for `asmt_assessment_instance.sn_grc_group_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `consolidated` | Same response |
| `grouped` | Different responses |

### Choice values for `asmt_assessment_instance.sn_grc_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `no_action` | No action in progress |
| `group_completion` | Group completion in progress |

### Choice values for `asmt_assessment_instance.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `ready` | Ready to take |
| `wip` | In progress |
| `complete` | Complete |
| `canceled` | Cancelled |

## Outgoing references from `asmt_assessment_instance` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assessment_group` | `asmt_assessment` | `assessment_group.?` |
| `metric_type` | `asmt_metric_type` | `metric_type.name` |
| `notification_flow_context_id` | `sys_flow_context` | `notification_flow_context_id.?` |
| `original_risk_rating` | `sn_grc_choice` | `original_risk_rating.?` |
| `partition` | `sn_spm_ewd_partition` | `partition.?` |
| `risk_rating` | `sn_grc_choice` | `risk_rating.?` |
| `signature` | `asmt_signature` | `signature.?` |
| `sn_ex_sp_pro_portal` | `sp_portal` | `sn_ex_sp_pro_portal.?` |
| `sn_ex_sp_pro_portal_page` | `sp_page` | `sn_ex_sp_pro_portal_page.?` |
| `sn_grc_item` | `sn_grc_item` | `sn_grc_item.name` |
| `sn_grc_parent` | `asmt_assessment_instance` | `sn_grc_parent.number` |
| `sn_grc_profile` | `sn_grc_profile` | `sn_grc_profile.name` |
| `sn_vdr_risk_asmt_additional_assignees` | `vm_vdr_contact` | comma-separated sys_ids; split then join |
| `sn_vdr_risk_asmt_assessment` | `sn_vdr_risk_asmt_assessment` | `sn_vdr_risk_asmt_assessment.name` |
| `sn_vdr_risk_asmt_reviewer_signature` | `sn_grc_esignature` | `sn_vdr_risk_asmt_reviewer_signature.?` |
| `sn_vdr_risk_asmt_vendor_signature` | `sn_grc_esignature` | `sn_vdr_risk_asmt_vendor_signature.?` |
| `task_id` | `task` | `task_id.number` |
| `trigger_condition` | `asmt_condition` | `trigger_condition.?` |
| `user` | `sys_user` | `user.name` |
| `vdr_tiering_assessment` | `sn_vdr_risk_asmt_vdr_tiering_assessment` | `vdr_tiering_assessment.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `asmt_assessment_instance` or its parents)

| From table | Column | Points at |
|---|---|---|
| `asmt_assessment_instance` | `sn_grc_parent` | `asmt_assessment_instance` |
| `asmt_metric_result` | `instance` | `asmt_assessment_instance` |
| `change_risk_details` | `asmt_assessment_instance` | `asmt_assessment_instance` |
| `sn_hr_core_task` | `survey_instance` | `asmt_assessment_instance` |

## Related tables and join paths

- `asmt_metric_type` — via asmt_assessment_instance.metric_type -> asmt_metric_type. Survey definition.
- `task` — via asmt_assessment_instance.task_id -> task. Ticket it is about.
- `sys_user` — via asmt_assessment_instance.user -> sys_user. Person asked.
- `asmt_metric_result` — via asmt_metric_result.instance -> asmt_assessment_instance. Answers.

## Notes for models

- Response rate: instances with state complete divided by all instances, without preview and canceled rows.
- The ticket behind a survey is in task_id, or in trigger_table plus trigger_id. Check both.
- user is who was asked. On a satisfaction survey that is the caller, while the rated group must be read from the ticket.
- Questions are in asmt_assessment_instance_question, answers with scores in asmt_metric_result.
- Columns that start with sn_grc_ or sn_vdr_ belong to GRC and third-party risk. They are empty on surveys.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/survey-result-database-view.html
- https://www.servicenow.com/docs/r/servicenow-platform/c_SurveyResults.html
- https://www.servicenow.com/docs/r/servicenow-platform/c_AssessmentResultsCalculation.html
