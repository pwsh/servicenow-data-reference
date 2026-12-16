---
table: interaction
label: "Interaction"
extends: null
ancestors: []
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Interactions Management)
sources:
  - https://www.servicenow.com/docs/r/api-reference/rest-apis/interaction-management-api.html
---

# Interaction [`interaction`]

> **Plugin table:** created by the **[Interactions Management](../plugins/customer-service-management.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One contact between a person and the service desk, such as a chat, call or walk-up visit. It can exist without any ticket.

- Table name: `interaction`  |  Label: Interaction  |  Release: Brazil
- Class chain: `interaction`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `interaction`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `account` | Account | reference | `customer_account` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Customer company, for customer service contacts. |
| `active` | Active | boolean |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Whether the conversation is still open. |
| `agent_average_response_time` | Agent Average Response Time | glide_duration |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | Average time the agent took to reply. |
| `agent_chat` | Agent chat | boolean |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | Whether it was a chat with a live agent. |
| `application` | Application | reference | `sys_scope` | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Application scope the conversation belongs to. |
| `assigned_at` | Assigned At | glide_date_time |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | When an agent got the conversation. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Agent who handles the conversation. |
| `assignment_group` | Assignment group | reference | `sys_user_group` | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Group that handles the conversation. |
| `auto_resolution` | Auto resolution | boolean |  | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Whether automatic resolution was involved. |
| `caller_phone_number` | Caller Phone Number | phone_number_e164 |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Number the call came from. |
| `category` | Category | string (choice) |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Category, as text. |
| `channel_metadata_document` | Channel Metadata Record | document_id |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Sys_id of the channel's technical record; its table is in channel_metadata_table. |
| `channel_metadata_table` | Channel Metadata Table | table_name |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Table name that belongs to channel_metadata_document. |
| `channel_user_profile` | Channel user profile | reference | `sys_cs_channel_user_profile` | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Profile of the person in the chat channel. |
| `chat_summary` | Chat Summary | string |  | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Short account of what was said in the chat. |
| `client_host` | Client host | string |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Technical host name of the client. |
| `client_session_id` | Client Session Id | string |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Technical session ID of the client. |
| `closed_at` | Closed | glide_date_time |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | When the conversation ended. |
| `closed_by` | Closed by | reference | `sys_user` | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Person who closed the conversation. |
| `company` | Company | reference | `core_company` | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Company the conversation is for. |
| `consumer` | Consumer | reference | `csm_consumer` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Private customer, when the contact is not from a company. |
| `consumer_profile` | Consumer Profile | reference | `sn_csm_consumer_profile` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Profile of the private customer. |
| `contact` | Contact | reference | `customer_contact` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Customer contact person, for company accounts. |
| `context` | Context | reference | `v_interaction_context` | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Technical link to the conversation's context values. |
| `context_document` | Context Record | document_id |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Sys_id of the record with context data. Not the resulting ticket. |
| `context_table` | Context Table | table_name |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Table name that belongs to context_document. |
| `csat_score` | Customer Satisfaction Score | decimal |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Satisfaction score stored on the conversation. |
| `direction` | Direction | string (choice) |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Inbound when the requester made contact, outbound when the agent did. |
| `duration` | Duration | glide_duration |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Total length of the conversation. |
| `first_response_wait_time` | First response wait time | glide_duration |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | How long the requester waited for the agent's first reply. |
| `handling_duration` | Handling duration | glide_duration |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | Time spent to complete the conversation. |
| `help_requested` | Help requested | boolean |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Whether the agent asked for help. |
| `help_requested_conversation` | Help requested conversation | boolean |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | Marks a conversation in which help was asked for. |
| `hold_duration` | Hold Duration | glide_duration |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Time the conversation spent on hold. |
| `internal_transcript` | Internal Transcript | string |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Full transcript with private messages. Treat as confidential. |
| `last_msg_sent` | Last msg sent | string |  | instance, plugin: [Conversational Messaging](../plugins/customer-service-management.md) | Technical sequence ID of the latest message. |
| `live_handoff_time` | Live Handoff Time | glide_date_time |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | When the conversation was passed to a live agent. |
| `location` | Location | reference | `cmn_location` | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Place of the contact, for example a walk-up desk. |
| `number` | Number | string |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Readable ID of the conversation. |
| `opened_at` | Opened | glide_date_time |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | When the conversation started. |
| `opened_by` | Opened by | reference | `sys_user` | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Account that created the record. Often not the requester. |
| `opened_for` | Opened for | reference | `sys_user` | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Person who needed help. Use this column to count by requester. |
| `opened_for_email` | Opened for email | email |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | Email address for reaching the requester. |
| `opened_for_phone_number` | Opened for phone number | ph_number |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | Phone number for reaching the requester. |
| `parent` | Parent | reference | `interaction` | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Parent conversation, if this one belongs to another. |
| `provider_application` | Provider application | reference | `sys_cs_provider_application` | instance, plugin: [Conversational Custom Chat Integration](../plugins/features-active-by-default.md) | Messaging provider setup that carried the conversation. |
| `recording_url` | Recording URL | url |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Link to the recording. |
| `requester_average_response_time` | Requester Average Response Time | glide_duration |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | Average time the requester took to reply. |
| `resiliency_mode` | Resiliency mode | boolean |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Technical flag for a fallback mode (inferred). |
| `sentiment` | Sentiment | decimal |  | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Sentiment score as a number. Its scale was not checked. |
| `short_description` | Short description | string |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | One-line subject of the conversation. |
| `state` | State | string (choice) |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Progress, as text values. Closed has two values: complete and abandoned. |
| `state_changed_on` | State Changed On | glide_date_time |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | When the state last changed. |
| `state_reason` | State Reason | string (choice) |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Why it has this state, for example ended by the user or no activity. |
| `subcategory` | Subcategory | string (choice) |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Subcategory, as text. |
| `subtype` | Subtype | string |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Finer kind of contact below type. |
| `supervisor_joined_conversation` | Supervisor joined conversation | boolean |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | Whether a supervisor joined. |
| `system_wrap_up` | System Wrap Up | boolean |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Technical flag for the wrap-up phase. |
| `transcript` | Transcript | string |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Conversation text without private messages. |
| `transcript_downloaded` | Transcript downloaded by requester | boolean |  | instance, plugin: [Agent Chat](../plugins/features-active-by-default.md) | Whether the requester saved a copy of the transcript. |
| `type` | Type | string (choice) |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Channel: chat, phone, email, walk-up and so on. |
| `user_language` | User language | string |  | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Language of the requester. |
| `verified` | Verified | boolean |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Whether the requester's identity was confirmed (inferred). |
| `virtual_agent` | Virtual agent | boolean |  | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Whether the virtual agent took part. |
| `voice_used` | Voice used | boolean |  | instance, plugin: [Glide Conversation Server](../plugins/features-active-by-default.md) | Whether voice was used. |
| `wait_time` | Wait time | glide_duration |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | How long the requester waited. |
| `work_notes` | Work notes | journal_input |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Internal entries. Journal text is kept in sys_journal_field. |
| `wrap_up_duration` | Wrap Up Duration | glide_duration |  | instance, plugin: [Interactions Management](../plugins/customer-service-management.md) | Time spent on follow-up work after the conversation. |

## Inherited columns available on `interaction`

These come from parent classes (or are platform system fields) and can be queried directly on `interaction`.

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

### Choice values for `interaction.direction`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `inbound` | Inbound |
| `outbound` | Outbound |

### Choice values for `interaction.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `on_hold` | On Hold |
| `new` | New |
| `work_in_progress` | Work in Progress |
| `closed_complete` | Closed Complete |
| `closed_abandoned` | Closed Abandoned |
| `wrap_up` | Wrap Up |

### Choice values for `interaction.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `chat` | Chat |
| `email` | Email |
| `messaging` | Messaging |
| `phone` | Phone |
| `video` | Video |
| `walkup` | Walk-up |

## Outgoing references from `interaction` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `account` | `customer_account` | `account.?` |
| `application` | `sys_scope` | `application.?` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `channel_user_profile` | `sys_cs_channel_user_profile` | `channel_user_profile.?` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `company` | `core_company` | `company.name` |
| `consumer` | `csm_consumer` | `consumer.?` |
| `consumer_profile` | `sn_csm_consumer_profile` | `consumer_profile.?` |
| `contact` | `customer_contact` | `contact.?` |
| `context` | `v_interaction_context` | `context.?` |
| `location` | `cmn_location` | `location.name` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `opened_for` | `sys_user` | `opened_for.name` |
| `parent` | `interaction` | `parent.number` |
| `provider_application` | `sys_cs_provider_application` | `provider_application.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `interaction` or its parents)

| From table | Column | Points at |
|---|---|---|
| `interaction` | `parent` | `interaction` |
| `sc_request` | `parent_interaction` | `interaction` |

## Related tables and join paths

- `sys_user` — via interaction.opened_for -> sys_user. Person who needed help.
- `sys_user_group` — via interaction.assignment_group -> sys_user_group. Group that handled it.
- `sc_request` — via sc_request.parent_interaction -> interaction. Request that came from it.
- `task` — via interaction_related_record.task -> task. Ticket, through the link table interaction_related_record.

## Notes for models

- Link to the ticket: interaction_related_record.interaction = interaction.sys_id. That row holds the ticket in task, or any record in document_table plus document_id. type tells task from knowledge.
- One interaction can lead to several records and one ticket can have several interactions, so count distinct sys_ids.
- For requests, sc_request.parent_interaction gives the conversation directly.
- No related row means no ticket: the question was solved at once or the person left. Read state and state_reason to tell these apart.
- Not a task: it has no row in task, and the state values are text.
- context_document is technical data for the channel, not the ticket.
- The checked instance has one row, so nothing about typical content was tested.
- Durations are stored as a date-time counted from 1970-01-01 00:00:00. Convert to seconds before you average or compare.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/api-reference/rest-apis/interaction-management-api.html
