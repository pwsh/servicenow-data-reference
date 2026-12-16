---
plugin: customer-service-management
title: "Customer Service Management"
plugin_id: "sn_customerservice"
kind: store_app
labels: ["Case Management Core", "CRM Base Entities", "Customer Central", "Customer Service integration with Social Media Store", "Openframe", "Lookup Verify", "Special Handling Notes", "Query rules", "Conversational Messaging", "Targeted Communications", "Interactions Management"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Customer Service Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [customer-service-management.md](customer-service-management.md).

## CRM Base Entities

9 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `account_address_relationship` | Account Address |  | 9 | `account`→[`customer_account`](../tables/customer_account.md), `location`→[`cmn_location`](../tables/cmn_location.md), `type`→`cmn_location_type` |  |
| `account_relationship` | Account Relationship |  | 12 | `from_company`→[`customer_account`](../tables/customer_account.md), `relationship_type`→`sn_customerservice_account_relationship_type`, `to_company`→[`customer_account`](../tables/customer_account.md) |  |
| `contract_rel_contact` | Contract Contact |  | 7 | `contact`→[`customer_contact`](../tables/customer_contact.md), `contract`→[`ast_contract`](../tables/ast_contract.md) |  |
| `csm_consumer` | Consumer |  | 42 | `household`→`csm_household`, `sys_domain`→[`sys_user_group`](../tables/sys_user_group.md), `user`→[`sys_user`](../tables/sys_user.md) | Private customer. |
| `csm_consumer_user` | Consumer User | [`sys_user`](../tables/sys_user.md) | 0 |  |  |
| `csm_household` | Household |  | 7 |  |  |
| `sn_csm_account_access` | Account Access |  | 7 | `account`→[`customer_account`](../tables/customer_account.md) |  |
| `sn_csm_consumer_profile` | Consumer Profile |  | 7 | `consumer`→`csm_consumer` |  |
| `sn_csm_consumer_profile_location` | Consumer Profile Location |  | 10 | `consumer_profile`→`sn_csm_consumer_profile`, `location`→[`cmn_location`](../tables/cmn_location.md), `location_type`→`cmn_location_type` |  |

## Case Management Core

21 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_customerservice_account_relationship_access` | Account Relationship Access |  | 10 | `relationship_type`→`sn_customerservice_account_relationship_type`, `role`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `sn_customerservice_account_relationship_type` | Account Relationship Type |  | 11 |  |  |
| `sn_customerservice_agent_token` | Agent Token |  | 9 | `agent`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_customerservice_appointment` | Appointment | `task_activity` | 1 |  |  |
| [`sn_customerservice_case`](../tables/sn_customerservice_case.md) | Case | [`task`](../tables/task.md) | 43 | `account`→[`customer_account`](../tables/customer_account.md), `active_account_escalation`→[`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md), `active_escalation`→[`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md), `asset`→[`alm_asset`](../tables/alm_asset.md), `case_report`→`sn_customerservice_case_report`, `caused_by`→[`change_request`](../tables/change_request.md), `change`→[`change_request`](../tables/change_request.md), `consumer`→`csm_consumer`, `consumer_profile`→`sn_csm_consumer_profile`, `contact`→[`customer_contact`](../tables/customer_contact.md), `contributor_groups`→[`sys_user_group`](../tables/sys_user_group.md), `contributor_users`→[`sys_user`](../tables/sys_user.md), `entitlement`→`service_entitlement`, `incident`→[`incident`](../tables/incident.md), `internal_user`→[`sys_user`](../tables/sys_user.md), `partner`→[`customer_account`](../tables/customer_account.md), `partner_contact`→[`customer_contact`](../tables/customer_contact.md), `problem`→[`problem`](../tables/problem.md), `product`→[`cmdb_model`](../tables/cmdb_model.md), `related_party_consumers`→`csm_consumer`, `related_party_users`→[`sys_user`](../tables/sys_user.md), `resolved_by`→[`sys_user`](../tables/sys_user.md), `sn_app_cs_social_social_profile`→`sn_app_cs_social_social_profile`, `support_manager`→[`sys_user`](../tables/sys_user.md) | A customer service case: a question or problem reported by a customer of the organisation. |
| `sn_customerservice_case_report` | Case Report |  | 13 | `case`→[`sn_customerservice_case`](../tables/sn_customerservice_case.md) |  |
| `sn_customerservice_channel_config` | Channel Configurations |  | 11 | `product`→[`cmdb_model`](../tables/cmdb_model.md) |  |
| `sn_customerservice_contact_relationship` | Contact Relationship |  | 10 | `company`→[`customer_account`](../tables/customer_account.md), `contact`→[`customer_contact`](../tables/customer_contact.md), `responsibility`→`sn_customerservice_responsibility_def`, `type`→`sn_customerservice_related_party_configuration` |  |
| `sn_customerservice_customer_interaction` | Customer Interaction |  | 17 | `account`→[`customer_account`](../tables/customer_account.md), `consumer`→`csm_consumer`, `contact`→[`customer_contact`](../tables/customer_contact.md), `product`→[`cmdb_model`](../tables/cmdb_model.md) |  |
| [`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md) | Escalation | [`task`](../tables/task.md) | 15 | `approved_by`→[`sys_user`](../tables/sys_user.md), `de_escalated_by`→[`sys_user`](../tables/sys_user.md), `declined_by`→[`sys_user`](../tables/sys_user.md), `escalation_manager`→[`sys_user`](../tables/sys_user.md), `escalation_severity`→`sn_customerservice_escalation_severity`, `requested_by`→[`sys_user`](../tables/sys_user.md), `type`→`sn_customerservice_escalation_template` | An escalation of a customer service case or a customer account, with its reason, manager and approval. |
| `sn_customerservice_escalation_severity` | Escalation Severity | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_customerservice_escalation_template` | Escalation Template | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `approval_group`→[`sys_user_group`](../tables/sys_user_group.md), `esc_approval_flow`→`sys_hub_flow`, `watch_list`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_customerservice_m2m_asset_contact` | Asset Contact |  | 9 | `asset`→[`alm_asset`](../tables/alm_asset.md), `contact`→[`customer_contact`](../tables/customer_contact.md), `contact_responsibility`→`sn_customerservice_responsibility_def` |  |
| `sn_customerservice_registration` | Registration Request |  | 13 | `account`→[`customer_account`](../tables/customer_account.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_customerservice_related_party` | Related Party |  | 13 | `account`→[`customer_account`](../tables/customer_account.md), `case_record`→[`sn_customerservice_case`](../tables/sn_customerservice_case.md), `consumer`→`csm_consumer`, `party_config`→`sn_customerservice_related_party_configuration`, `responsibility`→`sn_customerservice_responsibility_def`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_customerservice_related_party_configuration` | Related Party Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `default_responsibility`→`sn_customerservice_responsibility_def` |  |
| `sn_customerservice_responsibility_access_config` | Responsibility Access Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 17 | `responsibility`→`sn_customerservice_responsibility_def` |  |
| `sn_customerservice_responsibility_def` | Responsibility Definition | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |
| `sn_customerservice_sf_case` | Customer Service Case Flow | `sf_state_flow` | 0 |  |  |
| `sn_customerservice_task` | Task | [`task`](../tables/task.md) | 8 | `account`→[`customer_account`](../tables/customer_account.md), `consumer`→`csm_consumer`, `consumer_profile`→`sn_csm_consumer_profile`, `contact`→[`customer_contact`](../tables/customer_contact.md), `parent_case`→[`sn_customerservice_case`](../tables/sn_customerservice_case.md) | Task within a case. |
| `sn_customerservice_team_member` | Account Team Member |  | 13 | `account`→[`customer_account`](../tables/customer_account.md), `responsibility`→`sn_customerservice_responsibility_def`, `type`→`sn_customerservice_related_party_configuration`, `user`→[`sys_user`](../tables/sys_user.md) |  |

## Conversational Messaging

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `messaging_action` | Messaging Action | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `sys_overrides`→`messaging_action` |  |
| `messaging_action_timer` | Messaging Action Timer |  | 10 | `interaction`→[`interaction`](../tables/interaction.md), `messaging_action`→`messaging_action` |  |
| `messaging_unread` | Messaging Unread |  | 8 | `interaction`→[`interaction`](../tables/interaction.md) |  |

## Customer Central

7 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_customercentral_card_config` | Card Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_customercentral_cust_info_card` | Customer Information Card | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `card_config`→`sn_customercentral_card_config`, `cust_info_config`→`sn_customercentral_cust_info_config` |  |
| `sn_customercentral_cust_info_config` | Customer Information Context | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `sn_customercentral_list_config` | List Configuration | `sn_customercentral_card_config` | 3 | `relationship`→`sys_relationship`, `view`→`sys_ui_view` |  |
| `sn_customercentral_record_config` | Record Configuration | `sn_customercentral_card_config` | 2 | `relationship`→`sys_relationship` |  |
| `sn_customercentral_report_config` | Report Configuration | `sn_customercentral_card_config` | 2 | `relationship`→`sys_relationship`, `report`→`sys_report` |  |
| `sn_customercentral_report_group_config` | Report Group Configuration | `sn_customercentral_card_config` | 1 | `report_config_list`→`sn_customercentral_report_config` |  |

## Customer Service integration with Social Media Store

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_app_cs_social_social_channel` | Social Channel | [`sys_metadata`](../tables/sys_metadata.md) | 1 |  |  |
| `sn_app_cs_social_social_log` | Social Log |  | 11 | `agent`→[`sys_user`](../tables/sys_user.md), `document`→[`task`](../tables/task.md), `social_profile`→`sn_app_cs_social_social_profile` |  |
| `sn_app_cs_social_social_profile` | Social Profile |  | 13 | `account`→[`customer_account`](../tables/customer_account.md), `channel`→`sn_app_cs_social_social_channel`, `consumer`→`csm_consumer`, `contact`→[`customer_contact`](../tables/customer_contact.md) |  |

## Interactions Management

14 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `agent_chat_workspace` | Agent Chat Workspace | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `workspace_id`→`sys_ux_page_registry` |  |
| `agent_chat_workspace_feature` | Agent Chat Workspace Feature | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `workspace`→`agent_chat_workspace` |  |
| [`interaction`](../tables/interaction.md) | Interaction |  | 76 | `account`→[`customer_account`](../tables/customer_account.md), `application`→`sys_scope`, `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `channel_user_profile`→`sys_cs_channel_user_profile`, `closed_by`→[`sys_user`](../tables/sys_user.md), `company`→[`core_company`](../tables/core_company.md), `consumer`→`csm_consumer`, `consumer_profile`→`sn_csm_consumer_profile`, `contact`→[`customer_contact`](../tables/customer_contact.md), `context`→`v_interaction_context`, `location`→[`cmn_location`](../tables/cmn_location.md), `opened_by`→[`sys_user`](../tables/sys_user.md), `opened_for`→[`sys_user`](../tables/sys_user.md), `parent`→[`interaction`](../tables/interaction.md), `provider_application`→`sys_cs_provider_application` | One contact between a person and the service desk, such as a chat, call or walk-up visit. |
| `interaction_context` | Interaction Context |  | 8 | `interaction`→[`interaction`](../tables/interaction.md) |  |
| `interaction_help_request` | Interaction Help Request |  | 19 | `cancelled_by`→[`sys_user`](../tables/sys_user.md), `interaction`→[`interaction`](../tables/interaction.md), `provided_by`→[`sys_user`](../tables/sys_user.md), `reason_code`→`interaction_help_request_reason`, `requested_by`→[`sys_user`](../tables/sys_user.md) |  |
| `interaction_help_request_configuration` | Interaction Help Request Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |
| `interaction_help_request_reason` | Interaction Help Request Reason | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `interaction_json_blob` | JSON Blob |  | 6 |  |  |
| `interaction_log` | Interaction Log |  | 11 | `interaction`→[`interaction`](../tables/interaction.md) |  |
| `interaction_related_record` | Interaction Related Record |  | 12 | `interaction`→[`interaction`](../tables/interaction.md), `knowledge_article`→[`kb_knowledge`](../tables/kb_knowledge.md), `task`→[`task`](../tables/task.md) |  |
| `interaction_relationship_policy` | Interaction Relationship Policy | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `sys_overrides`→`interaction_relationship_policy` |  |
| `interaction_wrap_up_code` | Interaction Wrap Up Code | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `interaction_wrap_up_configuration` | Interaction Wrap Up Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 16 | `default_code`→`interaction_wrap_up_code` |  |
| `interaction_wrap_up_segment` | Interaction Wrap Up Segment |  | 26 | `agent`→[`sys_user`](../tables/sys_user.md), `ai_wrap_up_code`→`interaction_wrap_up_code`, `interaction`→[`interaction`](../tables/interaction.md), `wrap_up_code`→`interaction_wrap_up_code`, `wrap_up_configuration`→`interaction_wrap_up_configuration` |  |

## Lookup Verify

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_lookup_verify_config` | Lookup and Verify Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 11 | `sys_overrides`→`sn_lookup_verify_config` |  |
| `sn_lookup_verify_search_on_table` | Lookup Table | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `lookup_verify_config`→`sn_lookup_verify_config` |  |

## Openframe

3 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_openframe_agent_presence` | Openframe Agent Presence |  | 7 | `agent`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_openframe_configuration` | OpenFrame Configuration |  | 23 | `navbar_icon`→`st_sys_design_system_icon` |  |
| `sn_openframe_phone_log` | Phone Log |  | 25 | `agent`→[`sys_user`](../tables/sys_user.md), `contact`→[`sys_user`](../tables/sys_user.md), `task`→[`task`](../tables/task.md) |  |

## Query rules

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_query_rule` | Query rule | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |

## Special Handling Notes

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_shn_configuration` | Special Handling Notes Configuration |  | 10 | `sys_overrides`→`sn_shn_configuration` |  |
| `sn_shn_notes` | Special Handling Notes |  | 20 | `sys_overrides`→`sn_shn_notes` |  |

## Targeted Communications

8 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_publications_publication` | Publication |  | 27 | `notification`→`sysevent_email_action`, `publication_template`→`sn_publications_publication`, `recipient_lists`→`sn_publications_recipients_list`, `recurrence`→`sn_publications_recurrence`, `target_email_template`→`sysevent_email_template` |  |
| `sn_publications_publication_contact_m2m` | Publication Recipients |  | 13 | `consumer`→`csm_consumer`, `publication`→`sn_publications_publication`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_publications_recipients_list` | Recipients List |  | 21 | `additional_recipients`→[`sys_user`](../tables/sys_user.md), `additional_recipients_consumer`→`csm_consumer`, `additional_recipients_external`→[`customer_contact`](../tables/customer_contact.md) |  |
| `sn_publications_recipientslist_account_m2m` | Recipients |  | 9 | `account`→[`customer_account`](../tables/customer_account.md), `recipients_list`→`sn_publications_recipients_list` |  |
| `sn_publications_recipientslist_consumer_m2m` | Recipients |  | 9 | `consumer`→`csm_consumer`, `recipients_list`→`sn_publications_recipients_list` |  |
| `sn_publications_recipientslist_user_m2m` | Recipients |  | 9 | `recipients_list`→`sn_publications_recipients_list`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_publications_recurrence` | Recurrence |  | 11 | `publication_template`→`sn_publications_publication` |  |
| `sn_publications_workflow_config` | Workflow Config |  | 8 | `approvers`→[`sys_user`](../tables/sys_user.md), `process_workflow`→`sys_hub_flow`, `workflow`→`wf_workflow` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
