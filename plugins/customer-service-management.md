---
plugin: customer-service-management
title: "Customer Service Management"
plugin_id: "sn_customerservice"
kind: store_app
labels: ["Case Management Core", "CRM Base Entities", "Customer Central", "Customer Service integration with Social Media Store", "Openframe", "Lookup Verify", "Special Handling Notes", "Query rules", "Conversational Messaging", "Targeted Communications", "Interactions Management"]
export: instance-modules
release: brazil
doc_type: plugin
---

# Customer Service Management

Handles questions and problems from customers outside the organisation: accounts, contacts and cases, with links to incidents, problems and changes.

## What it adds

- Cases and case tasks, escalations, special handling notes.
- Customer accounts (extend core_company), contacts (extend sys_user) and consumers.
- Customer columns on assets, locations and product models.

## Install and dependencies

- Name: Customer Service Management (`sn_customerservice`)
- Kind: store_app, version 30.0.10
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): Case Management Core, CRM Base Entities, Customer Central, Customer Service integration with Social Media Store, Openframe, Lookup Verify, Special Handling Notes, Query rules, Conversational Messaging, Targeted Communications, Interactions Management

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- 13 demo cases and one account are present.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_customerservice_case`](../tables/sn_customerservice_case.md) | One question or problem of a customer. | Customers in a portal, by email or chat, or agents. |
| [`customer_account`](../tables/customer_account.md) | One customer organisation. | Agents, or an import from a CRM system. |
| [`customer_contact`](../tables/customer_contact.md) | One person at a customer. | Registration in the portal, agents or an import. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`customer_account`](../tables/customer_account.md) | Account | [`core_company`](../tables/core_company.md) | yes | A customer organisation. |
| [`customer_contact`](../tables/customer_contact.md) | Contact | [`sys_user`](../tables/sys_user.md) | yes | A person at a customer organisation. |
| [`interaction`](../tables/interaction.md) | Interaction |  | yes | One contact between a person and the service desk, such as a chat, call or walk-up visit. |
| [`sn_customerservice_case`](../tables/sn_customerservice_case.md) | Case | [`task`](../tables/task.md) | yes | A customer service case: a question or problem reported by a customer of the organisation. |
| [`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md) | Escalation | [`task`](../tables/task.md) | yes | An escalation of a customer service case or a customer account, with its reason, manager and approval. |
| `sn_customerservice_task` | Task | [`task`](../tables/task.md) | no | Task within a case. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [customer-service-management-catalog.md](customer-service-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| CRM Base Entities | 9 | 101 |  |
| Case Management Core | 21 | 239 | [`sn_customerservice_case`](../tables/sn_customerservice_case.md), [`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md) |
| Conversational Messaging | 3 | 28 |  |
| Customer Central | 7 | 21 |  |
| Customer Service integration with Social Media Store | 3 | 25 |  |
| Interactions Management | 14 | 206 | [`interaction`](../tables/interaction.md) |
| Lookup Verify | 2 | 17 |  |
| Openframe | 3 | 55 |  |
| Query rules | 1 | 6 |  |
| Special Handling Notes | 2 | 30 |  |
| Targeted Communications | 8 | 107 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`alm_asset`](../tables/alm_asset.md) | `account` | Account | reference | [`customer_account`](../tables/customer_account.md) | Customer account the asset belongs to. |
| [`alm_asset`](../tables/alm_asset.md) | `consumer` | Consumer | reference | `csm_consumer` | Private customer the asset belongs to. |
| [`alm_asset`](../tables/alm_asset.md) | `primary_contact` | Primary Contact | reference | [`customer_contact`](../tables/customer_contact.md) | Main customer contact for the asset. |
| [`ast_contract`](../tables/ast_contract.md) | `account` | Account | reference | [`customer_account`](../tables/customer_account.md) | Customer account the contract is with, for contracts with customers. |
| [`ast_contract`](../tables/ast_contract.md) | `consumer` | Consumer | reference | `csm_consumer` | Private customer the contract is with. |
| [`ast_contract`](../tables/ast_contract.md) | `contract_composite` | Contract | composite_field |  | Technical display field built from other columns. Do not filter on it. |
| [`cmdb_model`](../tables/cmdb_model.md) | `company` | Company | reference | [`core_company`](../tables/core_company.md) | Company the model record belongs to. |
| [`cmdb_model`](../tables/cmdb_model.md) | `customer_visible` | Customer Visible | boolean |  | If true, the model is visible to customers. |
| [`cmn_location`](../tables/cmn_location.md) | `consumer` | Consumer | reference | `csm_consumer` | Private customer the location belongs to. |
| [`cmn_location`](../tables/cmn_location.md) | `primary` | Primary | boolean |  | True for a main location. |
| [`cmn_location`](../tables/cmn_location.md) | `type` | Type | glide_list | `cmn_location_type` | Types assigned to the location. |
| [`sysapproval_approver`](../tables/sysapproval_approver.md) | `register_account` | Register account | string |  | Account given in a customer registration. |
| [`sysapproval_approver`](../tables/sysapproval_approver.md) | `register_email` | Register email | string |  | Email address given in a customer registration. |
| [`sysapproval_approver`](../tables/sysapproval_approver.md) | `register_name` | Register name | string |  | Name given in a customer registration. |

## Choices added

### `sn_customerservice_case.category`

| Value | Label |
|---|---|
| `0` | Question |
| `1` | Issue |
| `2` | Feature |

### `sn_customerservice_case.contact_type`

| Value | Label |
|---|---|
| `chat` | Chat |
| `community` | Community |
| `e_bonding` | eBonding (inactive) |
| `email` | Email |
| `in_person` | In Person (inactive) |
| `phone` | Phone |
| `proactive` | Alert |
| `rest_api` | REST API |
| `social` | Social |
| `virtual_agent` | Virtual Agent |
| `web` | Web |

### `sn_customerservice_case.notify`

| Value | Label |
|---|---|
| `1` | Do Not Notify |
| `2` | Send Email |
| `3` | Telephone |

### `sn_customerservice_case.priority`

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Moderate |
| `4` | 4 - Low |

### `sn_customerservice_case.resolution_code`

| Value | Label |
|---|---|
| `1` | Solved – Fixed by Support/Guidance provided |
| `15` | Solved – Fixed by closing related Change Request |
| `16` | Solved – Fixed by closing related Incident |
| `2` | Solved – Fixed by closing related PRB |
| `21` | Solved – Related Request is Closed Complete |
| `3` | Solved – Workaround provided based on open PRB |
| `4` | Solved by Customer |
| `5` | Inconclusive – Out of scope |
| `6` | Inconclusive – Cannot reproduce |
| `7` | Inconclusive – No workaround |
| `8` | Duplicate Issue |
| `9` | Voided/Canceled |

### `sn_customerservice_case.state`

| Value | Label |
|---|---|
| `1` | New |
| `10` | Open |
| `18` | Awaiting Info |
| `3` | Closed |
| `6` | Resolved |
| `7` | Cancelled |

### `sn_customerservice_case.subcategory`

| Value | Label |
|---|---|
| `0` | Question |

### `sn_customerservice_escalation.reason`

| Value | Label |
|---|---|
| `0` | Inactivity |
| `1` | Lack of Progress |
| `2` | Customer Imposed Deadline |

### `sn_customerservice_escalation.request_source`

| Value | Label |
|---|---|
| `0` | Customer |
| `1` | Internal |

### `sn_customerservice_escalation.state`

| Value | Label |
|---|---|
| `100` | Requested |
| `101` | Escalated |
| `102` | Declined |
| `103` | Closed |
| `104` | De-escalation Requested |

### `sn_customerservice_escalation.trend`

| Value | Label |
|---|---|
| `0` | Improving |
| `1` | Same |
| `2` | Declining |

### `sn_customerservice_task.priority`

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Moderate |
| `4` | 4 - Low |

### `sn_customerservice_task.state`

| Value | Label |
|---|---|
| `1` | Open |
| `2` | In Progress (inactive) |
| `3` | Closed |
| `4` | Awaiting Info (inactive) |

## Columns of the new tables

### [`customer_account`](../tables/customer_account.md) Account

Extends [`core_company`](../tables/core_company.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `account_code` | Account Code | string |  | Internal code of the account in the hierarchy. |
| `account_health` | Account Health | float |  | Health score of the account. |
| `account_parent` | Parent Account | reference | [`customer_account`](../tables/customer_account.md) | Parent account. |
| `account_path` | Account Path | string |  | Path of codes from the top account down, for hierarchy queries. |
| `account_stage` | Account stage | string |  | Stage in the customer life cycle. |
| `account_status` | Account status | string |  | Status within the stage. |
| `active` | Active | boolean |  | True while the account is in use. |
| `active_escalation` | Active escalation | reference | [`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md) | Open escalation on the account. |
| `assumed_name` | Assumed name | string |  | Trading name. |
| `business_structure` | Business structure | string |  | Legal form of the business. |
| `customer_since` | Customer since | glide_date |  | Date the account became a customer. |
| `email` | Email | email |  | Email address of the account. |
| `external_id` | External ID | string |  | Identifier in an outside system, for matching. |
| `identification_number` | Identification number | string |  | Identification number of the company. |
| `incorporated_on` | Date of Incorporation | glide_date |  | Date the company was founded. |
| `industry` | Industry | string |  | Industry sector. |
| `legal_entity_name` | Legal entity name | string |  | Registered legal name. |
| `market_segment` | Market segment | string |  | Segment by size or type. |
| `minority_ownership_status` | Minority ownership status | string |  | Whether the company is minority-owned. |
| `number` | Number | string |  | Account number. |
| `partner` | Partner | boolean |  | True if the account is a partner. |
| `primary_contact` | Primary Contact | reference | [`customer_contact`](../tables/customer_contact.md) | Main contact person. |
| `registration_code` | Registration Code | string |  | Code used when contacts register. |
| `relationship_tier` | Relationship tier | string |  | Importance of the relationship. |
| `rural_based_status` | Rural based status | string |  | Whether the company is based in a rural area. |
| `tax_id` | Tax ID | string |  | Tax number. |
| `total_acv` | Total ACV | currency |  | Yearly contract value. |
| `trademark` | Trademark | user_image |  | Logo image. |
| `tribal_affiliation_status` | Tribal affiliation status | string |  | Whether the company has a tribal affiliation. |
| `women_ownership_status` | Women ownership status | string |  | Whether the company is women-owned. |

### [`customer_contact`](../tables/customer_contact.md) Contact

Extends [`sys_user`](../tables/sys_user.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `account` | Account | reference | [`customer_account`](../tables/customer_account.md) | Account the contact belongs to. |
| `external_id` | External ID | string |  | Identifier in an outside system, for matching. |

### [`interaction`](../tables/interaction.md) Interaction

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `account` | Account | reference | [`customer_account`](../tables/customer_account.md) | Customer company, for customer service contacts. |
| `active` | Active | boolean |  | Whether the conversation is still open. |
| `agent_average_response_time` | Agent Average Response Time | glide_duration |  | Average time the agent took to reply. |
| `agent_chat` | Agent chat | boolean |  | Whether it was a chat with a live agent. |
| `application` | Application | reference | `sys_scope` | Application scope the conversation belongs to. |
| `assigned_at` | Assigned At | glide_date_time |  | When an agent got the conversation. |
| `assigned_to` | Assigned to | reference | [`sys_user`](../tables/sys_user.md) | Agent who handles the conversation. |
| `assignment_group` | Assignment group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that handles the conversation. |
| `auto_resolution` | Auto resolution | boolean |  | Whether automatic resolution was involved. |
| `caller_phone_number` | Caller Phone Number | phone_number_e164 |  | Number the call came from. |
| `category` | Category | string |  | Category, as text. |
| `channel_metadata_document` | Channel Metadata Record | document_id |  | Sys_id of the channel's technical record; its table is in channel_metadata_table. |
| `channel_metadata_table` | Channel Metadata Table | table_name |  | Table name that belongs to channel_metadata_document. |
| `channel_user_profile` | Channel user profile | reference | `sys_cs_channel_user_profile` | Profile of the person in the chat channel. |
| `chat_summary` | Chat Summary | string |  | Short account of what was said in the chat. |
| `client_host` | Client host | string |  | Technical host name of the client. |
| `client_session_id` | Client Session Id | string |  | Technical session ID of the client. |
| `closed_at` | Closed | glide_date_time |  | When the conversation ended. |
| `closed_by` | Closed by | reference | [`sys_user`](../tables/sys_user.md) | Person who closed the conversation. |
| `company` | Company | reference | [`core_company`](../tables/core_company.md) | Company the conversation is for. |
| `consumer` | Consumer | reference | `csm_consumer` | Private customer, when the contact is not from a company. |
| `consumer_profile` | Consumer Profile | reference | `sn_csm_consumer_profile` | Profile of the private customer. |
| `contact` | Contact | reference | [`customer_contact`](../tables/customer_contact.md) | Customer contact person, for company accounts. |
| `context` | Context | reference | `v_interaction_context` | Technical link to the conversation's context values. |
| `context_document` | Context Record | document_id |  | Sys_id of the record with context data. Not the resulting ticket. |
| `context_table` | Context Table | table_name |  | Table name that belongs to context_document. |
| `csat_score` | Customer Satisfaction Score | decimal |  | Satisfaction score stored on the conversation. |
| `direction` | Direction | string |  | Inbound when the requester made contact, outbound when the agent did. |
| `duration` | Duration | glide_duration |  | Total length of the conversation. |
| `first_response_wait_time` | First response wait time | glide_duration |  | How long the requester waited for the agent's first reply. |
| `handling_duration` | Handling duration | glide_duration |  | Time spent to complete the conversation. |
| `help_requested` | Help requested | boolean |  | Whether the agent asked for help. |
| `help_requested_conversation` | Help requested conversation | boolean |  | Marks a conversation in which help was asked for. |
| `hold_duration` | Hold Duration | glide_duration |  | Time the conversation spent on hold. |
| `internal_transcript` | Internal Transcript | string |  | Full transcript with private messages. Treat as confidential. |
| `last_msg_sent` | Last msg sent | string |  | Technical sequence ID of the latest message. |
| `live_handoff_time` | Live Handoff Time | glide_date_time |  | When the conversation was passed to a live agent. |
| `location` | Location | reference | [`cmn_location`](../tables/cmn_location.md) | Place of the contact, for example a walk-up desk. |
| `number` | Number | string |  | Readable ID of the conversation. |
| `opened_at` | Opened | glide_date_time |  | When the conversation started. |
| `opened_by` | Opened by | reference | [`sys_user`](../tables/sys_user.md) | Account that created the record. Often not the requester. |
| `opened_for` | Opened for | reference | [`sys_user`](../tables/sys_user.md) | Person who needed help. Use this column to count by requester. |
| `opened_for_email` | Opened for email | email |  | Email address for reaching the requester. |
| `opened_for_phone_number` | Opened for phone number | ph_number |  | Phone number for reaching the requester. |
| `parent` | Parent | reference | [`interaction`](../tables/interaction.md) | Parent conversation, if this one belongs to another. |
| `provider_application` | Provider application | reference | `sys_cs_provider_application` | Messaging provider setup that carried the conversation. |
| `recording_url` | Recording URL | url |  | Link to the recording. |
| `requester_average_response_time` | Requester Average Response Time | glide_duration |  | Average time the requester took to reply. |
| `resiliency_mode` | Resiliency mode | boolean |  | Technical flag for a fallback mode (inferred). |
| `sentiment` | Sentiment | decimal |  | Sentiment score as a number. Its scale was not checked. |
| `short_description` | Short description | string |  | One-line subject of the conversation. |
| `state` | State | string |  | Progress, as text values. Closed has two values: complete and abandoned. |
| `state_changed_on` | State Changed On | glide_date_time |  | When the state last changed. |
| `state_reason` | State Reason | string |  | Why it has this state, for example ended by the user or no activity. |
| `subcategory` | Subcategory | string |  | Subcategory, as text. |
| `subtype` | Subtype | string |  | Finer kind of contact below type. |
| `supervisor_joined_conversation` | Supervisor joined conversation | boolean |  | Whether a supervisor joined. |
| `system_wrap_up` | System Wrap Up | boolean |  | Technical flag for the wrap-up phase. |
| `transcript` | Transcript | string |  | Conversation text without private messages. |
| `transcript_downloaded` | Transcript downloaded by requester | boolean |  | Whether the requester saved a copy of the transcript. |
| `type` | Type | string |  | Channel: chat, phone, email, walk-up and so on. |
| `user_language` | User language | string |  | Language of the requester. |
| `verified` | Verified | boolean |  | Whether the requester's identity was confirmed (inferred). |
| `virtual_agent` | Virtual agent | boolean |  | Whether the virtual agent took part. |
| `voice_used` | Voice used | boolean |  | Whether voice was used. |
| `wait_time` | Wait time | glide_duration |  | How long the requester waited. |
| `work_notes` | Work notes | journal_input |  | Internal entries. Journal text is kept in sys_journal_field. |
| `wrap_up_duration` | Wrap Up Duration | glide_duration |  | Time spent on follow-up work after the conversation. |

### [`sn_customerservice_case`](../tables/sn_customerservice_case.md) Case

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `account` | Account | reference | [`customer_account`](../tables/customer_account.md) | Customer organisation the case belongs to (business customers). |
| `active_account_escalation` | Active account escalation | reference | [`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md) | Open escalation on the account. |
| `active_escalation` | Active escalation | reference | [`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md) | Open escalation on the case. |
| `asset` | Asset | reference | [`alm_asset`](../tables/alm_asset.md) | Asset the case is about. |
| `assigned_on` | Assigned on | glide_date_time |  | When the case was assigned. |
| `auto_close` | Auto close | boolean |  | Flag for closing the case automatically. |
| `case` | Case | composite_field |  | Form layout helper; holds no usable data. |
| `case_report` | Case Report | reference | `sn_customerservice_case_report` | Report record for the case. |
| `category` | Category | integer |  | Kind of case. |
| `cause` | Cause | string |  | Cause found, as text. |
| `caused_by` | Caused by Change | reference | [`change_request`](../tables/change_request.md) | Change that caused the problem. |
| `change` | Change Request | reference | [`change_request`](../tables/change_request.md) | Change linked to the case. |
| `consumer` | Consumer | reference | `csm_consumer` | Private customer the case belongs to (consumer business). |
| `consumer_profile` | Consumer Profile | reference | `sn_csm_consumer_profile` | Profile of the consumer. |
| `contact` | Contact | reference | [`customer_contact`](../tables/customer_contact.md) | Person at the customer who reported the case. |
| `contact_local_time` | Contact Local Time | string |  | Local time of the contact, for display. |
| `contact_time_zone` | Contact time zone | choice |  | Time zone of the contact for this case. |
| `contributor_groups` | Contributor Groups | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups that contribute to the case. |
| `contributor_users` | Contributor Users | glide_list | [`sys_user`](../tables/sys_user.md) | Users who contribute to the case. |
| `entitlement` | Entitlement | reference | `service_entitlement` | Service entitlement that applies. |
| `first_response_time` | First Response Time | glide_date_time |  | When the customer got the first response. |
| `follow_the_sun` | Follow the sun | boolean |  | If true, the case is handed to the next site at the end of the day. |
| `incident` | Incident | reference | [`incident`](../tables/incident.md) | Incident linked to the case. |
| `initiated_as_request` | Initiated as request | boolean |  | True if the case started as a customer request. |
| `internal_user` | Requested by | reference | [`sys_user`](../tables/sys_user.md) | Employee the case was requested by. |
| `notes_to_comments` | Add resolution notes to comments | boolean |  | If true, resolution notes are also added to the comments. |
| `notify` | Notify | integer |  | How the contact is informed. |
| `origin_id` | Origin | document_id |  | Record the case was created from; read it together with origin_table. |
| `origin_table` | Origin table | table_name |  | Table of the record in origin_id. |
| `partner` | Partner | reference | [`customer_account`](../tables/customer_account.md) | Partner organisation involved. |
| `partner_contact` | Partner Contact | reference | [`customer_contact`](../tables/customer_contact.md) | Person at the partner. |
| `proactive` | Proactive | boolean |  | True if the provider opened the case on its own initiative. |
| `problem` | Problem | reference | [`problem`](../tables/problem.md) | Problem linked to the case. |
| `product` | Product | reference | [`cmdb_model`](../tables/cmdb_model.md) | Product model the case is about. |
| `related_party_consumers` | Related Party Consumers | glide_list | `csm_consumer` | Other consumers who may read the case. |
| `related_party_users` | Related Party Users | glide_list | [`sys_user`](../tables/sys_user.md) | Other users who may read the case. |
| `resolution_code` | Resolution code | string |  | How the case was resolved. |
| `resolved_at` | Resolved | glide_date_time |  | When the case was resolved. |
| `resolved_by` | Resolved by | reference | [`sys_user`](../tables/sys_user.md) | Who resolved the case. |
| `sn_app_cs_social_social_profile` | Social Profile | reference | `sn_app_cs_social_social_profile` | Social media profile the case came from. |
| `subcategory` | Subcategory | integer |  | Sub-category; depends on category. |
| `support_manager` | Support Manager | reference | [`sys_user`](../tables/sys_user.md) | Support manager of the account. |
| `sync_driver` | Sync Driver | boolean |  | Internal flag for synchronising linked records. |

### [`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md) Escalation

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `add_account_team_members` | Add account team members to watch list | boolean |  | If true, the account team is added to the watch list. |
| `approved_by` | Approved By | reference | [`sys_user`](../tables/sys_user.md) | Who approved the escalation. |
| `de_escalated_by` | De-escalated By | reference | [`sys_user`](../tables/sys_user.md) | Who ended the escalation. |
| `de_escalation_justification` | De-escalation Justification | string |  | Reason for ending the escalation. |
| `declined_by` | Declined By | reference | [`sys_user`](../tables/sys_user.md) | Who declined the escalation. |
| `escalation_justification` | Escalation Justification | string |  | Reason for the escalation. |
| `escalation_manager` | Escalation Manager | reference | [`sys_user`](../tables/sys_user.md) | Person who manages the escalation. |
| `escalation_severity` | Escalation Severity | reference | `sn_customerservice_escalation_severity` | Severity of the escalation. |
| `reason` | Reason | integer |  | Reason code. |
| `request_source` | Request Source | integer |  | Whether the customer or an employee asked for it. |
| `requested_by` | Request By | reference | [`sys_user`](../tables/sys_user.md) | Who asked for it. |
| `source_record` | Source Record | document_id |  | The escalated record; read it together with source_table. |
| `source_table` | Source Table | table_name |  | Table of the record in source_record. |
| `trend` | Escalation Trend | integer |  | Direction the escalation is moving in. |
| `type` | Escalation Template | reference | `sn_customerservice_escalation_template` | Template that sets defaults for the escalation. |

### `sn_customerservice_task` Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `account` | Account | reference | [`customer_account`](../tables/customer_account.md) | Account |
| `associated_record` | Associated Record | document_id |  | Associated Record |
| `associated_table` | Associated Table | table_name |  | Associated Table |
| `consumer` | Consumer | reference | `csm_consumer` | Consumer |
| `consumer_profile` | Consumer Profile | reference | `sn_csm_consumer_profile` | Consumer Profile |
| `contact` | Contact | reference | [`customer_contact`](../tables/customer_contact.md) | Contact |
| `parent_case` | Parent case | reference | [`sn_customerservice_case`](../tables/sn_customerservice_case.md) | Parent case |
| `visible_to_customer` | Visible to customer | boolean |  | Visible to customer |

## Notes for models

- Accounts and contacts are also core_company and sys_user rows. Exclude them by sys_class_name when you report on suppliers or employees.

## Sources

- https://www.servicenow.com/docs/r/customer-service-management/r_CustomerServiceCaseForm.html
- https://www.servicenow.com/docs/r/customer-service-management/r_CustomerServiceCaseStates.html
- https://www.servicenow.com/docs/r/customer-service-management/customer-data-model.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
