---
plugin: features-active-by-default
title: "Features that were already active"
plugin_id: "several"
kind: plugin
labels: ["Assessment", "Glide Conversation Server", "Service Portal Surveys", "Contract Management", "Contract Management - Form Layouts and Behavior", "Service Level Management - Contract Management Integration", "Service Portal - Service Status", "Outage Numbering", "Task-Outage Relationship", "Advanced Schedules Support", "Agent Chat", "Conversational Custom Chat Integration", "Knowledge Management Artifacts", "CI Identification", "Delegation Plugin", "Tree map"]
export: instance-planning
release: brazil
doc_type: plugin
---

# Features that were already active

A group of small platform plugins that own tables and columns in this reference, but that nobody installed on purpose. They cover surveys, contracts, outages, schedules, delegates, chat columns on interactions, and the link between a CI and the source that reported it.

## What it adds

- Surveys and assessments: metric types, questions, one instance per person asked, and one result per answer.
- Contracts (ast_contract) with the link table from a contract to the CIs it covers.
- The link between a ticket and the outage it caused or suffered.
- Schedules and their time spans, which on-call shifts, change windows and service levels all reuse.
- User delegates: who may act for whom, and for which dates.
- The source record (sys_object_source) that shows which discovery source reported a CI and when it last saw it.

## Install and dependencies

- Name: Several platform plugins, none installed by hand (`several`)
- Kind: plugin
- Checked in export `instance-planning`.
- Packages (`sys_package` names used in `plugin` tags): Assessment, Glide Conversation Server, Service Portal Surveys, Contract Management, Contract Management - Form Layouts and Behavior, Service Level Management - Contract Management Integration, Service Portal - Service Status, Outage Numbering, Task-Outage Relationship, Advanced Schedules Support, Agent Chat, Conversational Custom Chat Integration, Knowledge Management Artifacts, CI Identification, Delegation Plugin, Tree map

## License

No separate purchase was needed on the checked developer instance. Check production entitlements with ServiceNow.

## On the developer instance (PDI)

- These tables were present in the first full table list taken from the checked instance, before most of the applications in this reference were installed. Only a few are proven to exist on an untouched instance, so check sys_db_object on yours.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`asmt_metric_result`](../tables/asmt_metric_result.md) | One answer or score from a survey or assessment. | The platform, when a person submits the survey. |
| [`ast_contract`](../tables/ast_contract.md) | One contract with a vendor: dates, value, state and owner. | Contract managers, on a form or by import. |
| [`task_outage`](../tables/task_outage.md) | One link between a ticket and an outage. | Agents, when they attach an outage to a ticket. |
| [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | One time block in a schedule, often repeating. | Administrators, and the on-call application for its shifts. |
| [`sys_user_delegate`](../tables/sys_user_delegate.md) | One delegation from a person to another for a period. | The person who delegates, or an administrator. |
| [`sys_object_source`](../tables/sys_object_source.md) | One source system's own ID for a CI. | The identification engine, when Discovery or an import updates a CI. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | Assessment Instance |  | yes | One survey or assessment sent to one person. |
| [`asmt_metric`](../tables/asmt_metric.md) | Assessment Metric | [`sys_metadata`](../tables/sys_metadata.md) | yes | One question of a survey or assessment, with its answer type, range and weight. |
| [`asmt_metric_result`](../tables/asmt_metric_result.md) | Metric Result |  | yes | One answer to one question of a survey or assessment. |
| [`asmt_metric_type`](../tables/asmt_metric_type.md) | Assessment Metric Type | [`sys_metadata`](../tables/sys_metadata.md) | yes | Definition of a survey, quiz or assessment. |
| [`ast_contract`](../tables/ast_contract.md) | Contract |  | yes | One contract with a vendor or customer: term, renewal, owners and cost. |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | Asset Covered |  | yes | Links a contract to an asset it covers, with the dates on which the asset was added and removed. |
| [`cmn_schedule`](../tables/cmn_schedule.md) | Schedule | [`business_calendar`](../tables/business_calendar.md) | yes | A schedule: working hours, holidays, maintenance windows, or the duty calendar of one on-call member. |
| [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | Schedule Entry | [`business_calendar_span`](../tables/business_calendar_span.md) | yes | One entry in a schedule: a working time block, a holiday, an on-call turn or time off. |
| [`contract_rel_ci`](../tables/contract_rel_ci.md) | Contract CI |  | yes | Links a contract to a CI that it covers. |
| [`sys_object_source`](../tables/sys_object_source.md) | Source |  | yes | Shows which source reported a CI and when: one row per CI, source and key in that source. |
| [`sys_user_delegate`](../tables/sys_user_delegate.md) | Delegate |  | yes | A temporary substitute: one person lets another handle approvals, tasks or emails. |
| [`task_outage`](../tables/task_outage.md) | Outages Tasks Link |  | yes | Link between an outage and a task, such as the incident it caused. |
| [`treemap_metric`](../tables/treemap_metric.md) | Treemap Indicator |  | yes | Definition of a measure shown in a treemap. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [features-active-by-default-catalog.md](features-active-by-default-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Advanced Schedules Support | 3 | 34 | [`cmn_schedule`](../tables/cmn_schedule.md), [`cmn_schedule_span`](../tables/cmn_schedule_span.md) |
| Assessment | 28 | 463 | [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), [`asmt_metric`](../tables/asmt_metric.md), [`asmt_metric_result`](../tables/asmt_metric_result.md), [`asmt_metric_type`](../tables/asmt_metric_type.md) |
| Contract Management | 22 | 294 | [`ast_contract`](../tables/ast_contract.md), [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) |
| Service Level Management - Contract Management Integration | 5 | 37 | [`contract_rel_ci`](../tables/contract_rel_ci.md) |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`cmdb_ci_outage`](../tables/cmdb_ci_outage.md) | `details` | Details | html |  | Longer HTML text for people who follow the service status. |
| [`cmdb_ci_outage`](../tables/cmdb_ci_outage.md) | `number` | Number | string |  | Readable ID of the outage. |
| [`cmdb_ci_outage`](../tables/cmdb_ci_outage.md) | `short_description` | Short description | string |  | One-line summary; display name of the row. |
| [`cmdb_ci_outage`](../tables/cmdb_ci_outage.md) | `task_number` | Task number | reference | [`task`](../tables/task.md) | Task linked directly to the outage. For all linked tasks use task_outage. |
| [`interaction`](../tables/interaction.md) | `agent_average_response_time` | Agent Average Response Time | glide_duration |  | Average time the agent took to reply. |
| [`interaction`](../tables/interaction.md) | `agent_chat` | Agent chat | boolean |  | Whether it was a chat with a live agent. |
| [`interaction`](../tables/interaction.md) | `auto_resolution` | Auto resolution | boolean |  | Whether automatic resolution was involved. |
| [`interaction`](../tables/interaction.md) | `channel_user_profile` | Channel user profile | reference | `sys_cs_channel_user_profile` | Profile of the person in the chat channel. |
| [`interaction`](../tables/interaction.md) | `chat_summary` | Chat Summary | string |  | Short account of what was said in the chat. |
| [`interaction`](../tables/interaction.md) | `context` | Context | reference | `v_interaction_context` | Technical link to the conversation's context values. |
| [`interaction`](../tables/interaction.md) | `first_response_wait_time` | First response wait time | glide_duration |  | How long the requester waited for the agent's first reply. |
| [`interaction`](../tables/interaction.md) | `handling_duration` | Handling duration | glide_duration |  | Time spent to complete the conversation. |
| [`interaction`](../tables/interaction.md) | `help_requested_conversation` | Help requested conversation | boolean |  | Marks a conversation in which help was asked for. |
| [`interaction`](../tables/interaction.md) | `live_handoff_time` | Live Handoff Time | glide_date_time |  | When the conversation was passed to a live agent. |
| [`interaction`](../tables/interaction.md) | `opened_for_email` | Opened for email | email |  | Email address for reaching the requester. |
| [`interaction`](../tables/interaction.md) | `opened_for_phone_number` | Opened for phone number | ph_number |  | Phone number for reaching the requester. |
| [`interaction`](../tables/interaction.md) | `provider_application` | Provider application | reference | `sys_cs_provider_application` | Messaging provider setup that carried the conversation. |
| [`interaction`](../tables/interaction.md) | `requester_average_response_time` | Requester Average Response Time | glide_duration |  | Average time the requester took to reply. |
| [`interaction`](../tables/interaction.md) | `sentiment` | Sentiment | decimal |  | Sentiment score as a number. Its scale was not checked. |
| [`interaction`](../tables/interaction.md) | `supervisor_joined_conversation` | Supervisor joined conversation | boolean |  | Whether a supervisor joined. |
| [`interaction`](../tables/interaction.md) | `transcript_downloaded` | Transcript downloaded by requester | boolean |  | Whether the requester saved a copy of the transcript. |
| [`interaction`](../tables/interaction.md) | `user_language` | User language | string |  | Language of the requester. |
| [`interaction`](../tables/interaction.md) | `virtual_agent` | Virtual agent | boolean |  | Whether the virtual agent took part. |
| [`interaction`](../tables/interaction.md) | `voice_used` | Voice used | boolean |  | Whether voice was used. |
| [`kb_knowledge_base`](../tables/kb_knowledge_base.md) | `kb_publish_flow` | Publish flow | reference | `sys_hub_flow` | Flow used to publish an article. |
| [`kb_knowledge_base`](../tables/kb_knowledge_base.md) | `kb_retire_flow` | Retire flow | reference | `sys_hub_flow` | Flow used to retire an article. |

## Choices added

_None found._

## Columns of the new tables

### [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) Assessment Instance

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `allow_ai_reasoning` | AI Enabled | boolean |  | Whether AI reasoning may be shown. |
| `assessment_group` | Assessment group | reference | `asmt_assessment` | Assessment group (batch) the instance belongs to. |
| `channel` | Channel | string |  | Where it was answered, for example portal, mobile or virtual agent. |
| `continue_from_question` | Continue from question | string |  | Technical bookmark for a half-finished survey. |
| `due_date` | Due date | glide_date |  | Deadline for answering. |
| `expiration_date` | Expiration date | glide_date |  | Date after which the person may be surveyed again. |
| `metric_type` | Metric type | reference | [`asmt_metric_type`](../tables/asmt_metric_type.md) | Survey or assessment definition. |
| `notification_flow_context_id` | Notification flow context Id | reference | `sys_flow_context` | Technical link to the notification flow run. |
| `number` | Number | string |  | Readable ID of the instance. |
| `original_risk_rating` | Original risk rating | reference | `sn_grc_choice` | Risk rating before a later change (inferred). |
| `partition` | Partition | reference | `sn_spm_ewd_partition` | Technical partition for access separation. |
| `percent_answered` | Percent answered | percent_complete |  | Share of questions answered. |
| `portal_progress` | Portal progress | percent_complete |  | Progress as shown in the portal. |
| `preview` | Preview | boolean |  | True for test previews. Exclude them from reports. |
| `related_id_1` | Related record 1 | document_id |  | Sys_id of an extra linked record; table in related_table_1. |
| `related_id_2` | Related record 2 | document_id |  | Sys_id of an extra linked record; table in related_table_2. |
| `related_id_3` | Related record 3 | document_id |  | Sys_id of an extra linked record; table in related_table_3. |
| `related_id_4` | Related record 4 | document_id |  | Sys_id of an extra linked record; table in related_table_4. |
| `related_table_1` | Related table 1 | table_name |  | Table name for related_id_1. |
| `related_table_2` | Related table 2 | table_name |  | Table name for related_id_2. |
| `related_table_3` | Related table 3 | table_name |  | Table name for related_id_3. |
| `related_table_4` | Related table 4 | table_name |  | Table name for related_id_4. |
| `risk_rating` | Risk rating | reference | `sn_grc_choice` | Current risk rating, in GRC assessments. |
| `signature` | Signature | reference | `asmt_signature` | Declaration to be signed. |
| `signature_result` | Signature result | string |  | What was entered as signature. |
| `sn_ex_sp_pro_feedback_record_id` | Feedback record | string |  | Sys_id of the record that received portal feedback. |
| `sn_ex_sp_pro_feedback_table` | Feedback table | table_name |  | Table name of the record that received portal feedback. |
| `sn_ex_sp_pro_portal` | Portal | reference | `sp_portal` | Portal where the feedback was given. |
| `sn_ex_sp_pro_portal_page` | Portal page | reference | `sp_page` | Portal page where the feedback was given. |
| `sn_ex_sp_pro_portal_page_params` | Portal page params | simple_name_values |  | Technical page parameters of the feedback. |
| `sn_grc_group_type` | Response type | string |  | Whether grouped GRC assessments share one answer or have separate ones. |
| `sn_grc_item` | Control/Risk/Requirement | reference | [`sn_grc_item`](../tables/sn_grc_item.md) | Control, risk or requirement being assessed. |
| `sn_grc_parent` | Grouped assessment | reference | [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | Group instance that contains this one. |
| `sn_grc_profile` | Entity | reference | [`sn_grc_profile`](../tables/sn_grc_profile.md) | GRC entity being assessed. |
| `sn_grc_status` | Processing status | string |  | Technical processing status of the group. |
| `sn_vdr_risk_asmt_additional_assignees` | Additional Assignees | glide_list | [`vm_vdr_contact`](../tables/vm_vdr_contact.md) | Further third-party contacts who may answer. |
| `sn_vdr_risk_asmt_assessment` | Assessment number | reference | [`sn_vdr_risk_asmt_assessment`](../tables/sn_vdr_risk_asmt_assessment.md) | Third-party risk assessment this questionnaire belongs to. |
| `sn_vdr_risk_asmt_assessment_name` | Assessment name | string |  | Name of that third-party risk assessment. |
| `sn_vdr_risk_asmt_comments` | Internal Comment | simple_name_values |  | Internal remarks, as name and value pairs. |
| `sn_vdr_risk_asmt_ext_comments` | External Comment | simple_name_values |  | Remarks shared with the third party, as name and value pairs. |
| `sn_vdr_risk_asmt_is_calculating` | Is calculating percentage | boolean |  | Technical flag while the percentage is being computed. |
| `sn_vdr_risk_asmt_mandatory_unanswered` | Unanswered mandatory questions | integer |  | Number of required questions still open. The default is -1, not 0. |
| `sn_vdr_risk_asmt_quantitative_score` | Risk score | integer |  | Risk score of the questionnaire. |
| `sn_vdr_risk_asmt_reviewer_signature` | Reviewer signature | reference | `sn_grc_esignature` | Signature given by the reviewer. |
| `sn_vdr_risk_asmt_reviewer_signature_required` | Reviewer signature required | boolean |  | Whether the reviewer must sign. |
| `sn_vdr_risk_asmt_starred` | Follow Up | simple_name_values |  | Questions marked for follow-up, as name and value pairs. |
| `sn_vdr_risk_asmt_tiering_score` | Internal risk score | integer |  | Internal risk score of the third party. |
| `sn_vdr_risk_asmt_toggle_risk_rating` | Toggle risk rating | boolean |  | Technical switch for the risk rating. |
| `sn_vdr_risk_asmt_vendor_signature` | Third-party signature | reference | `sn_grc_esignature` | Signature given by the third party. |
| `sn_vdr_risk_asmt_vendor_signature_required` | Third-party signature required | boolean |  | Whether the third party must sign. |
| `state` | State | string |  | Progress. Only complete instances have final answers. |
| `take_attestation` | Take attestation | glide_action_list |  | Technical action button. No report value. |
| `taken_on` | Taken on | glide_date_time |  | When it was answered. Use it for trends in survey results. |
| `task_id` | Task | reference | [`task`](../tables/task.md) | Task the survey is about, for example the incident or the change. |
| `trigger_condition` | Trigger condition | reference | `asmt_condition` | Rule that sent the survey. |
| `trigger_id` | Trigger ID | document_id |  | Sys_id of the record that triggered the survey. |
| `trigger_table` | Trigger table | table_name |  | Table name for trigger_id, for example incident. |
| `user` | Assigned to | reference | [`sys_user`](../tables/sys_user.md) | Person asked to answer. |
| `vdr_tiering_assessment` | Internal assessment | reference | [`sn_vdr_risk_asmt_vdr_tiering_assessment`](../tables/sn_vdr_risk_asmt_vdr_tiering_assessment.md) | Internal tiering assessment for a third party. |
| `view_response` | View responses | glide_action_list |  | Technical action button. No report value. |

### [`asmt_metric`](../tables/asmt_metric.md) Assessment Metric

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | Whether the question is in use. |
| `add_info_label` | Additional information label | translated_text |  | Caption of the extra text box. |
| `ai_reasoning_label` | AI Reasoning label | translated_text |  | Caption of the AI reasoning box. |
| `allow_add_info` | Allow additional information | boolean |  | Whether the respondent can add free text to the answer. |
| `allow_not_applicable` | Allow not applicable | boolean |  | Whether not applicable is a possible answer. |
| `auto_gen` | Auto dependent | boolean |  | True when the system created the question as a follow-up. |
| `category` | Category | reference | `asmt_metric_category` | Category that groups the question. |
| `cond_question` | Ask question | string |  | Whether to still ask when a default answer exists. |
| `condition` | Condition | conditions |  | Filter on the records a reference question offers. |
| `context` | Context | reference | `sys_cs_virtual_agent_context` | Virtual agent setting for the question. |
| `correct_answer` | Correct answer | integer |  | Right answer as a number, for quizzes. |
| `correct_answer_checkbox` | Correct answer | string |  | Right answer for a checkbox question. |
| `correct_answer_choice` | Correct answer | glide_list | `asmt_metric_definition` | Right options for a choice question, as a list. |
| `correct_answer_template` | Correct answer | glide_list | `asmt_template_definition` | Right options when the question uses an answer template. |
| `correct_answer_yesno` | Correct answer | string |  | Right answer for a yes or no question. |
| `custom_metric` | Custom Metric | reference | `asmt_custom_metric` | Custom question type used by the question. |
| `datatype` | Data type | string |  | Answer type. Decides which result column holds the answer. |
| `default_value_field` | Default answer | field_name |  | Field from which the default answer is read. |
| `depends_on` | Depends on | reference | [`asmt_metric`](../tables/asmt_metric.md) | Parent question. This one appears only after a certain answer there. |
| `description` | Description | translated_text |  | Tooltip of the question. |
| `details` | Details | translated_html |  | Longer explanation shown with the question. |
| `displayed_when` | Displayed when | glide_list | `asmt_metric_definition` | Options of the parent question that make this one appear. |
| `displayed_when_checkbox` | Displayed when | string |  | Checkbox answer of the parent that makes this one appear. |
| `displayed_when_template` | Displayed when | glide_list | `asmt_template_definition` | Template options of the parent that make this one appear. |
| `displayed_when_yesno` | Displayed when | string |  | Yes or no answer of the parent that makes this one appear. |
| `duration` | Duration | glide_duration |  | Duration value belonging to the question. Its use was not checked. |
| `field_validation` | Field validation | reference | `sys_cs_field_script_validator` | Format check for the answer. |
| `hide_label` | Hide label | boolean |  | Whether the question text is hidden on the form. |
| `is_default` | Default | boolean |  | Marks the question as default. Meaning not documented in the pages read. |
| `mandatory` | Mandatory | boolean |  | Whether the question must be answered. |
| `max` | Max | integer |  | Highest possible answer. Needed to read a raw score. |
| `max_weight` | Max weight | decimal |  | Upper limit of the weight. |
| `maximum_normalization_input` | Maximum normalization input | boolean |  | Technical option for how scores are normalized. |
| `method` | Method | string |  | Where the value comes from: the respondent, a default, or a script. |
| `metric_type` | Type | reference | [`asmt_metric_type`](../tables/asmt_metric_type.md) | Survey or assessment that contains the question. |
| `min` | Min | integer |  | Lowest possible answer. |
| `name` | Name | translated_text |  | Short name of the question. The full wording is in question. |
| `order` | Order | integer |  | Place of the question in the survey. |
| `plugin` | Dependent plugin | string |  | Plugin this metric depends on. |
| `question` | Question | translated_text |  | Wording shown to the respondent. |
| `randomize_answers` | Randomize answers | boolean |  | Whether answer options appear in random order. |
| `read_only` | Read only | boolean |  | Whether the respondent cannot change the answer. |
| `reference_table` | Reference table | table_name |  | Table from which a reference question offers records. |
| `scale` | Scale definition | string |  | Whether a high or a low number is the good result. Check it before ranking. |
| `scored` | Scored | boolean |  | Whether the answer counts in the result. |
| `script` | Script | script |  | Script that computes the value when no person answers. |
| `sn_sig_asmt_track_progress_in_portal` | Track progress in portal | boolean |  | Whether the question counts for progress in the portal. |
| `source_field` | Source field | field_name |  | Field that passes an extra value into the question. |
| `string_option` | String option | string |  | Size of the text box. |
| `template` | Template | reference | `asmt_template` | Reusable set of answer options. |
| `value_parameters` | Value parameters | simple_name_values |  | Technical name and value pairs passed to the question. |
| `weight` | Weight | decimal |  | Importance of the question against others in its category. |

### [`asmt_metric_result`](../tables/asmt_metric_result.md) Metric Result

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `actual_value` | Actual value | decimal |  | The answer as a raw number. -1 means it does not count, for example not answered. |
| `add_info` | Additional Information | string |  | Free text the respondent added to the answer. |
| `ai_reasoning` | AI Reasoning | string |  | AI-written reasoning for the answer. |
| `assessment_group` | Assessment group | reference | `asmt_assessment` | Assessment group (batch) this answer belongs to. |
| `assign_to_order` | Assign to - order | string |  | Technical sort key from respondent and question order. |
| `duration_value` | Duration value | glide_duration |  | Answer of a duration question. |
| `instance` | Instance | reference | [`asmt_assessment_instance`](../tables/asmt_assessment_instance.md) | The filled-in survey. Use it to count responses; one response has many rows. |
| `instance_question` | Question | reference | `asmt_assessment_instance_question` | The question row of the instance that this result came from. |
| `is_default` | Question default | boolean |  | Default flag copied from the question (inferred). |
| `metric` | Metric | reference | [`asmt_metric`](../tables/asmt_metric.md) | The question that was answered. |
| `metric_definition` | Metric definition | reference | `asmt_metric_definition` | Chosen answer option, when the question defines its own options. |
| `normalized_value` | Normalized value | decimal |  | Score after scaling and weighting. Summed for change risk. -1 means left out. |
| `nps_value` | NPS value | integer |  | Value for a Net Promoter Score question. |
| `passed` | Passed | string |  | Whether the quiz answer was right, as text. |
| `reference_table` | Reference table | table_name |  | Table name for reference_value. |
| `reference_value` | Reference value | document_id |  | Sys_id of the record chosen in a reference question. |
| `scaled_value` | Scaled value | decimal |  | Answer converted to the common scale, before weighting. -1 means left out. |
| `sn_ex_sp_pro_feedback_comment` | Feedback comment | string |  | Comment given with portal feedback. |
| `sn_ex_sp_pro_scaled_value` | Scaled value | decimal |  | Scaled value for portal feedback only. Otherwise use scaled_value. |
| `sn_ex_sp_pro_topic` | Topic | reference | `topic` | Topic the portal feedback is about. |
| `source_id` | Source | document_id |  | Sys_id of the record being rated; table in source_table. |
| `source_table` | Source table | table_name |  | Table name for source_id. |
| `string_value` | String value | string |  | The answer as text. Also lists names of attached files. |
| `template_definition` | Template definition | reference | `asmt_template_definition` | Chosen answer option, when the question uses a template. |
| `user` | Assigned to | reference | [`sys_user`](../tables/sys_user.md) | Person who answered. May be hidden if the survey is anonymous. |
| `weighted_value` | Weighted value | decimal |  | Score with the weight applied. |

### [`asmt_metric_type`](../tables/asmt_metric_type.md) Assessment Metric Type

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | Whether the survey or assessment can be sent out. |
| `allow_public` | Allow Public | boolean |  | Whether people without a login can answer. |
| `allow_retake` | Allow retake | boolean |  | Whether answers can be changed after submitting, until the deadline. |
| `anonymize` | Anonymize responses | boolean |  | True when the respondent is removed from the answers. Do not expect names then. |
| `business_rule` | Business rule | reference | `sys_script` | Technical generated rule that creates assessable records. |
| `chat_survey` | Chat Survey | boolean |  | Whether the survey runs in virtual agent chats. |
| `classification` | Classification | string |  | Template kind used in third-party risk. Ignore it for normal surveys. |
| `condition` | Condition | conditions |  | Filter that picks the records to assess from the table. |
| `default_filter` | Default matrix filter | string |  | Preselected filter in decision matrixes. |
| `delete_business_rule` | Deletion business rule | reference | `sys_script` | Technical generated rule that removes assessable records. |
| `description` | Description | translated_text |  | What the survey or assessment is for. |
| `disable_ui_action` | Disable UI Action | reference | `sys_ui_action` | Technical generated button, counterpart of enable_ui_action. |
| `display_all_filters` | Display all filters | boolean |  | Whether every filter choice is shown. |
| `display_field` | Filter field | field_name |  | Field that supplies the filter choices in matrixes and scorecards. |
| `duration` | Assessment duration | glide_duration |  | Time allowed for answering, counted from when the survey is sent. |
| `enable_ui_action` | Enable UI Action | reference | `sys_ui_action` | Technical generated button that starts assessing a record. |
| `end_note` | End note | translated_html |  | Closing text for the respondent. |
| `enforce_condition` | Enforce condition | boolean |  | True when assessable records that stop matching the condition are deleted. |
| `evaluation_method` | Evaluation method | string |  | Kind of definition. Filter on survey to leave out quizzes, attestations and risk assessments. |
| `filter_condition` | Filter condition | conditions |  | Filter for the records offered as filter choices. |
| `filter_table` | Filter table | string |  | Table that supplies the filter choices. |
| `grc_classification` | Classification | reference | `sn_grc_choice` | Classification used by the GRC applications. |
| `grc_type` | Type | string |  | GRC subtype, such as privacy. |
| `introduction` | Introduction | translated_html |  | Opening text for the respondent. |
| `job` | Scheduled job | reference | `sys_trigger` | Technical job that sends recurring assessments. |
| `live_feed` | Live feed | boolean |  | Whether live feed groups are created for new assessable records. |
| `ms_adaptive_cards` | Outlook Actionable Message | boolean |  | Whether the survey can be answered inside an Outlook message. |
| `name` | Name | translated_text |  | Name of the survey or assessment. |
| `not_show_intro_note` | Do not show survey introduction notes | boolean |  | Whether the opening text is hidden. |
| `notify_if_overdue` | Notify manager if overdue | boolean |  | Whether the manager is told about late answers. |
| `notify_user` | Send notifications | boolean |  | Whether respondents get emails about new and nearly due surveys. |
| `one_click_survey` | One Click Survey | boolean |  | Whether one click in the message answers the survey. |
| `overdue_notify_user` | Assessment manager | reference | [`sys_user`](../tables/sys_user.md) | Person in charge of the assessment; told about late answers (inferred). |
| `portal_pagination` | Pagination setting for Service Portal view | string |  | How questions are split over pages in the portal. |
| `publish_state` | State | string |  | Draft or published. |
| `risk_area_definition` | Third-party risk area | reference | `sn_vdr_risk_asmt_risk_area_definition` | Third-party risk area that the questionnaire covers. |
| `roles` | Roles | user_roles |  | Roles that may read this definition. |
| `sample_metric` | Sample metric | reference | [`asmt_metric`](../tables/asmt_metric.md) | Question shown as an example in the email. |
| `scale_factor` | Scale factor | integer |  | Common scale to which results are converted. Needed to read scaled values. |
| `schedule_period` | Schedule period | string |  | How often the assessment repeats. |
| `schedule_type` | Schedule type | string |  | Whether it is sent by schedule or on demand. |
| `scoring_type` | Scoring type | string |  | Scoring by percentage, or only full marks count. |
| `signature` | Signature | reference | `asmt_signature` | Declaration the respondent signs when submitting. |
| `sn_vdr_risk_asmt_reviewer_signature_required` | Reviewer signature required | boolean |  | Whether the reviewer must sign, in third-party risk. |
| `sn_vdr_risk_asmt_vendor_signature_required` | Third-party signature required | boolean |  | Whether the third party must sign. |
| `source_table` | Source table | table_name |  | Table whose records pass extra values into the survey. |
| `survey_owners` | Owners | glide_list | [`sys_user`](../tables/sys_user.md) | People who own the survey, as a list. |
| `table` | Table | table_name |  | Table of the records being assessed. |
| `url` | Return URL | string |  | Page that opens after submitting. |
| `user_field` | User field | field_name |  | Field on the assessed record that names the respondents. |
| `user_field_business_rule` | Business rule | reference | `sys_script` | Technical generated rule that reacts to changes of the respondent field. |

### [`ast_contract`](../tables/ast_contract.md) Contract

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `account` | Account | reference | [`customer_account`](../tables/customer_account.md) | Customer account the contract is with, for contracts with customers. |
| `active` | Active | boolean |  | Whether the contract is in use. New drafts are also true by default, so filter on state too. |
| `affiliates_included` | Includes affiliates | boolean |  | True when affiliated companies are covered as well. |
| `applicable_taxes` | Applicable taxes | string |  | Whether sales tax applies or the contract is exempt. |
| `application_model` | Application model | reference | [`cmdb_application_product_model`](../tables/cmdb_application_product_model.md) | Application product that the contract supports. |
| `approval_history` | Approval History | journal |  | Log of approval comments. Not useful for counts. |
| `approver` | Approver | reference | [`sys_user`](../tables/sys_user.md) | Person who reviews and approves the contract. |
| `average_lead_time` | Average lead time | integer |  | Usual lead time in days. |
| `business_owner` | Business owner | reference | [`sys_user`](../tables/sys_user.md) | Internal person responsible for the goods or services under contract. |
| `commitment` | Commitment | currency |  | Spend we promised the vendor over the term. It is a promise, not actual spend. |
| `consumer` | Consumer | reference | `csm_consumer` | Private customer the contract is with. |
| `contract_administrator` | Contract administrator | reference | [`sys_user`](../tables/sys_user.md) | Internal person who looks after the contract. Usually the right person for renewal reports. |
| `contract_composite` | Contract | composite_field |  | Technical display field built from other columns. Do not filter on it. |
| `contract_duration` | Contract duration | string |  | Length of the contract in years, stored as text. Use starts and ends for calculations. |
| `contract_model` | Contract model | reference | [`cmdb_model`](../tables/cmdb_model.md) | Kind of contract, such as a service contract or purchase agreement. Use it to group contracts by type. |
| `contract_notification_participants` | Contract notification participants | glide_list | [`sys_user`](../tables/sys_user.md) | Users who get notifications about this contract. |
| `cost_adjustment` | Cost adjustment amount | decimal |  | Amount by which the cost was changed. A plain number without a currency. |
| `cost_adjustment_percentage` | Cost adjustment percentage | decimal |  | Percentage by which the cost was changed. |
| `cost_adjustment_reason` | Cost adjustment reason | string |  | Why the cost was changed. |
| `cost_adjustment_type` | Cost adjustment type | string |  | How the cost change is set: fixed, manual or by a consumer price index. |
| `cost_center` | Cost center | reference | [`cmn_cost_center`](../tables/cmn_cost_center.md) | Cost center that pays for the contract. Covered assets can have other cost centers. |
| `cost_per_unit` | Cost per unit | currency |  | Cost of one unit covered by the contract. |
| `covers` | Covers | string |  | Free text saying what is covered. Do not join on it. |
| `customer` | Customer | reference | [`core_company`](../tables/core_company.md) | Company that is the customer in this contract. |
| `description` | Description | string |  | Longer text about the contract. |
| `discount` | Discount | decimal |  | Discount the vendor gives on covered products. |
| `ends` | End date | glide_date |  | Last day of the contract. The main column for expiry reports. |
| `expiration` | Expiration | reference | `clm_condition_checker` | Condition that shows which contract limit, if any, has been crossed. |
| `governing_law` | Governing law | string |  | Law that applies to the contract, as text. |
| `has_auto_renewal_clause` | Auto renewal clause available | boolean |  | True when the contract text contains an automatic renewal clause. Compare with renewable. |
| `invoice_payment_terms` | Invoice payment terms | string |  | How soon invoices must be paid. |
| `is_force_majeure_applicable` | Force majeure applicable | boolean |  | True when a force majeure clause applies. |
| `is_publicity_restricted` | Publicity restriction applicable | boolean |  | True when the contract limits publicity about the deal. |
| `is_recipients_assigned` | Recipients assigned | boolean |  | Marker that recipients have been set. |
| `late_payment_fees` | Late payment fees | string |  | Charge for late payment, as text holding a number or a percentage. |
| `liability_cap` | Liability limit | string |  | Upper limit of liability, as text holding a number or a percentage. |
| `license_quantity_entitled` | License quantity entitled | integer |  | License rights written in the contract. Use alm_license for the rights recorded as entitlements. |
| `license_type` | Agreement type | string |  | Kind of license agreement, such as enterprise or subscription. |
| `life_cycle_stage` | Life Cycle Stage | reference | `life_cycle_stage` | Broad CSDM life cycle stage of the contract. |
| `life_cycle_stage_status` | Life Cycle Stage Status | reference | `life_cycle_stage_status` | Detailed CSDM status within the stage. |
| `lifetime_cost` | Lifetime cost | currency |  | Cost over the whole term. Do not add it to monthly or yearly cost. |
| `location` | Location | reference | [`cmn_location`](../tables/cmn_location.md) | Location that the contract covers. |
| `monthly_cost` | Monthly cost | currency |  | Cost per month. An alternative view of the same money as yearly_cost. |
| `most_favorite_nation_applicable` | Most Favored Nation available | boolean |  | True when a most favored nation clause applies, which promises terms as good as other customers get. |
| `notice_date` | Notice date | glide_date |  | Date connected with giving notice. Check that it is filled before you rely on it. |
| `number` | Number | string |  | Internal contract number. The vendor's number is in vendor_contract. |
| `ongoing_contract_event` | Ongoing contract event | string |  | Amendment or renewal now in progress, added by Contracts Core. Empty when none is open. |
| `parent_contract` | Parent contract | reference | [`ast_contract`](../tables/ast_contract.md) | Master agreement above this contract. Costs may be recorded at both levels. |
| `payment_amount` | Payment amount | currency |  | Amount of one payment per the docs, but amount paid to date per its help text. Verify first. |
| `payment_schedule` | Payment schedule | string |  | How often payments are due. New contracts start as monthly. |
| `po_number` | PO Number | string |  | Order number as plain text. Orders link to contracts through proc_po.contract. |
| `process` | Process | string |  | Whether an extension or a renewal is being worked on. |
| `process_non_contractual_slas` | Process non-contractual SLAs | boolean |  | When true, tasks can also get SLAs that are not tied to this contract. |
| `ratecard` | Has rate card | boolean |  | True when costs are controlled by rate cards. |
| `renewable` | Automatically renew | boolean |  | Marked to renew automatically. New contracts start as true, so it may not be a real decision. |
| `renewal_cap` | Renewal limit | string |  | Upper limit for a renewal, as text holding a number or a percentage. |
| `renewal_contact` | Renewal/Extension contact | reference | [`sys_user`](../tables/sys_user.md) | Vendor contact for a renewal or extension. |
| `renewal_date` | Renewal start date | glide_date |  | First day of the renewed term, not the deadline for deciding. |
| `renewal_end_date` | Renewal end date | glide_date |  | Last day of the renewed term. |
| `renewal_notice_period` | Renewal notice period | integer |  | Days of notice needed for a renewal. |
| `renewal_options` | Options | string |  | Length of the renewal, in years. |
| `sales_tax` | Sales tax | boolean |  | True when sales tax is added to the cost. |
| `short_description` | Name | string |  | Name of the contract. Show this in reports, since the display column is a number. |
| `starts` | Start date | glide_date |  | First day of the contract. |
| `state` | State | string |  | Main status of the contract. Filter on active for running contracts. |
| `sub_total_cost` | Sub total cost | currency |  | Cost before tax (inferred from the name). |
| `substate` | Substate | string |  | Step within the state, mostly about review, renewal or extension. Allowed values depend on state. |
| `tax_cost` | Tax cost | currency |  | Tax part of the cost. |
| `tax_exempt` | Tax exempt | boolean |  | True when no tax is due. |
| `tax_rate` | Effective tax rate | decimal |  | Tax rate for the contract. New contracts get a preset rate, so check it. |
| `termination_fees` | Termination fees | string |  | Charge for ending early, as text holding a number or a percentage. |
| `termination_for_cause` | Termination for cause | string |  | Text on ending the contract for cause, such as a breach. |
| `termination_for_convience_rights` | Termination for convenience rights available | boolean |  | True when the contract can be ended without a reason. The column name is misspelled. |
| `termination_notice_days` | Termination notice period | integer |  | Days of notice needed to end the contract. |
| `termination_notice_period` | Renewal termination notice period | integer |  | Days of notice needed to stop a renewal. Differs from termination_notice_days. |
| `terms_and_conditions` | Terms and conditions | translated_html |  | Full legal text as HTML. Leave it out of exports. |
| `total_cost` | Total cost | currency |  | Value of the contract after adjustments. The usual column for contract value. |
| `vendor` | Vendor | reference | [`core_company`](../tables/core_company.md) | Company on the other side of the contract. Use it to group contracts by vendor. |
| `vendor_account` | Vendor account | string |  | Our account at the vendor, as text. |
| `vendor_contract` | Contract number | string |  | Contract number given by the vendor, as text. Also the display value of the record. |
| `yearly_cost` | Yearly cost | currency |  | Cost per year. The best column for comparing contracts of different length. |

### [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) Asset Covered

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `added` | Date added | glide_date |  | Day the asset came under the contract. |
| `asset` | Asset | reference | [`alm_asset`](../tables/alm_asset.md) | Covered asset. |
| `cmn_buyout_amount` | Buyout amount | currency |  | Price for buying the leased asset. (inactive) |
| `cmn_buyout_confirmation` | Buyout confirmation | string |  | Reference for the confirmed buyout, as text. (inactive) |
| `cmn_buyout_date` | Buyout date | glide_date |  | Day the leased asset was bought. (inactive) |
| `cmn_extension_confirmation` | Extension confirmation | string |  | Reference for the confirmed lease extension, as text. (inactive) |
| `cmn_extension_cost` | Extension cost | currency |  | Cost of extending the lease for this asset. (inactive) |
| `cmn_extension_end_date` | Extension end date | glide_date |  | Last day of the lease extension. (inactive) |
| `cmn_extension_start_date` | Extension start date | glide_date |  | First day of the lease extension. (inactive) |
| `cmn_flow_context` | Flow context | reference | `sys_flow_context` | Technical link to the automation that handles the row. (inactive) |
| `cmn_lease_action` | Lease action | string |  | What is done with the asset when the lease ends. (inactive) |
| `cmn_lease_extension_contract` | Extension contract | reference | [`ast_contract`](../tables/ast_contract.md) | Contract that covers the extension. (inactive) |
| `cmn_lease_settlement` | Settlement | string |  | How the lease was settled. (inactive) |
| `cmn_lease_settlement_amount` | Settlement amount | currency |  | Amount paid to settle the lease. (inactive) |
| `cmn_like_kind_returned_asset` | Like-kind returned asset | reference | [`alm_asset`](../tables/alm_asset.md) | Similar asset returned in place of this one (inferred from the label). (inactive) |
| `cmn_return_confirmation` | Return confirmation | string |  | Reference for the confirmed return, as text. (inactive) |
| `contract` | Contract | reference | [`ast_contract`](../tables/ast_contract.md) | Contract that covers the asset. |
| `current_task` | Current task | reference | [`asset_task`](../tables/asset_task.md) | Asset task now open for this link. (inactive) |
| `removed` | Date removed | glide_date |  | Day the asset left the contract. Empty while it is covered. |
| `renewal_cost` | Renewal cost | currency |  | Cost of renewing the contract for this asset. (inactive) |
| `return_confirmation_number` | Return confirmation number | string |  | Number that confirms the return. (inactive) |
| `stage` | Stage | workflow |  | Technical step in the process for this asset. (inactive) |

### [`cmn_schedule`](../tables/cmn_schedule.md) Schedule

Extends [`business_calendar`](../tables/business_calendar.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `document` | Document | string |  | Table of the record the schedule was made for, if any. |
| `document_key` | Document key | string |  | Sys_id of the record the schedule was made for, if any. |
| `name` | Name | string |  | Name of the schedule. Use this one, not the inherited calendar_name. |
| `read_only` | Read only | boolean |  | True when users cannot change the schedule in the interface. |
| `type` | Type | string |  | Kind of schedule, as text. |

### [`cmn_schedule_span`](../tables/cmn_schedule_span.md) Schedule Entry

Extends [`business_calendar_span`](../tables/business_calendar_span.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `all_day` | All day | boolean |  | True when the entry covers entire days. |
| `days_of_week` | Repeat on | days_of_week |  | Weekdays of a weekly repeat, stored as day digits. |
| `end_date_time` | End date time | schedule_date_time |  | End of the first occurrence, not of the whole series. See the table notes for its format. |
| `float_day` | Float day | string |  | Weekday for a rule such as second Tuesday. 1 is Sunday. |
| `float_week` | Float week | string |  | Which week of the month the rule means, first to fourth or last. |
| `group` | Group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group the entry is for. Added by On-Call Scheduling. |
| `month` | Month | month_of_year |  | Month for a yearly repeat. |
| `monthly_type` | Monthly type | string |  | How a monthly repeat picks its day. |
| `name` | Name | string |  | Title of the entry, for example a holiday. |
| `notes` | Notes | string |  | Free text. Added by On-Call Scheduling. |
| `override_start_date` | Overridden Start Date | integer_date |  | Date of the occurrence that this entry replaces. |
| `parent` | Overridden Item | reference | [`cmn_schedule_span`](../tables/cmn_schedule_span.md) | Repeating entry that this single occurrence replaces. Empty for normal entries. |
| `repeat_count` | Repeat every | repeat_count |  | Interval between repeats, for example 2 with weekly is every other week. |
| `repeat_type` | Repeats | repeat_type |  | Repeat rule. Empty means the entry happens once. |
| `repeat_until` | Repeat until | integer_date |  | Last date of the series. Empty means no end date is set. |
| `schedule` | Schedule | reference | [`cmn_schedule`](../tables/cmn_schedule.md) | Schedule this entry belongs to. |
| `show_as` | Show as | string |  | How the time counts: busy, free, tentative or on call. |
| `start_date_time` | Start date time | schedule_date_time |  | Start of the first occurrence. Later ones must be computed from the repeat rule. |
| `type` | Type | string |  | Kind of entry: excluded time, time off, on-call duty, meeting and so on. |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | Person the entry is for, such as the one on duty or absent. |
| `yearly_type` | Yearly type | string |  | Whether a yearly repeat uses a fixed date or a rule. |

### [`contract_rel_ci`](../tables/contract_rel_ci.md) Contract CI

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ci_item` | Configuration Item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | CI covered by the contract. |
| `contract` | Contract | reference | [`ast_contract`](../tables/ast_contract.md) | Contract that covers the CI. |

### [`sys_object_source`](../tables/sys_object_source.md) Source

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `id` | ID | string |  | Key of the CI in the source system. Use it to match records with that system. |
| `last_scan` | Last scan | glide_date_time |  | Last time this source reported the CI. Old dates show a source that no longer sees it. |
| `name` | Name | string |  | Name of the discovery source, such as an inventory tool or a connector. |
| `source_feed` | Source feed | string |  | Part or feed of the source that sent the CI. |
| `target_sys_id` | Target sys ID | document_id |  | sys_id of the record the source reported. Equals cmdb_ci.sys_id for CIs. |
| `target_table` | Target table | table_name |  | Table of the reported record. Add it to the filter when joining. |

### [`sys_user_delegate`](../tables/sys_user_delegate.md) Delegate

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `approvals` | Approvals | boolean |  | The substitute may approve for the user. |
| `assignments` | Assignments | boolean |  | The substitute may work on the user's assigned tasks. |
| `delegate` | Delegate | reference | [`sys_user`](../tables/sys_user.md) | The substitute, who acts for the user. |
| `ends` | Ends | glide_date_time |  | When the delegation stops. |
| `invitations` | Meeting invitations | boolean |  | The substitute gets copies of meeting invitations. |
| `notifications` | All notifications | boolean |  | The substitute gets copies of other email notifications. |
| `starts` | Starts | glide_date_time |  | When the delegation begins. |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | The person who hands over the work. |

### [`task_outage`](../tables/task_outage.md) Outages Tasks Link

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `outage` | Outage | reference | [`cmdb_ci_outage`](../tables/cmdb_ci_outage.md) | The outage in this link. |
| `task` | Task | reference | [`task`](../tables/task.md) | The incident, problem or change in this link. |

### [`treemap_metric`](../tables/treemap_metric.md) Treemap Indicator

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active | boolean |  | False if the indicator is no longer offered. |
| `automatic_refresh_interval` | Automatic refresh interval | string |  | Seconds between automatic refreshes of the treemap. 0 means no refresh. |
| `click_through_url_script` | Click through URL script | script |  | Technical script that creates the link opened from a tile. |
| `custom_script` | Custom script | script |  | Technical script that returns the data when the source is a custom script. |
| `data_source` | Data source | string |  | Where the values come from: Performance Analytics, a script or a table query. |
| `default_breakdown` | Default breakdown | reference | [`pa_breakdowns`](../tables/pa_breakdowns.md) | Breakdown shown first when the data comes from Performance Analytics. |
| `dimension` | Category | reference | `treemap_dimension` | Category the indicator is grouped under. |
| `direction` | Direction | string |  | Whether a high value or a low value is good. Check this before ranking scores. |
| `name` | Name | translated_text |  | Name of the indicator. Text can be translated. |
| `order` | Order | integer |  | Sort position in the list of indicators. |
| `query_aggregate_field` | Aggregate field | field_name |  | Field that is summed or averaged when the source is a table query. |
| `query_aggregate_type` | Aggregate type | string |  | Calculation applied to the queried rows, such as count or sum. |
| `query_conditions` | Query conditions | conditions |  | Filter applied to the query table. |
| `query_group_by` | Group by | field_name |  | Field that splits the queried rows into tiles. |
| `query_table` | Query table | table_name |  | Table the values are read from when the source is a query. |
| `result_limit` | Result limit | integer |  | Largest number of tiles shown. |
| `result_precision` | Result precision | integer |  | Number of decimals shown. |
| `short_description` | Short description | string |  | Short text used as a heading. |
| `source_pa_indicator` | Indicator | reference | [`pa_indicators`](../tables/pa_indicators.md) | Performance Analytics indicator that supplies the values. Empty for other sources. |
| `unit` | Unit | reference | `pa_units` | Unit of the values, for example a currency or a percentage. |
| `url_navigation_type` | Click through URL navigation type | string |  | Where the link of a tile opens: new window, same window or dialog. |

## Notes for models

- This page groups packages for convenience. It is not one product and there is nothing to install under this name.

## Sources

- none listed
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
