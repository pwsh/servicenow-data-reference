---
plugin: customer-service-management
title: "Customer Service Management"
plugin_id: "sn_customerservice"
kind: store_app
labels: ["Case Management Core", "CRM Base Entities", "Customer Central", "Customer Service integration with Social Media Store", "Openframe", "Lookup Verify", "Special Handling Notes", "Enterprise Service Management Integrations Framework", "Query rules", "Conversational Messaging", "Targeted Communications", "Interactions Management"]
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
- Packages (`sys_package` names used in `plugin` tags): Case Management Core, CRM Base Entities, Customer Central, Customer Service integration with Social Media Store, Openframe, Lookup Verify, Special Handling Notes, Enterprise Service Management Integrations Framework, Query rules, Conversational Messaging, Targeted Communications, Interactions Management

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
| [`sn_customerservice_case`](../tables/sn_customerservice_case.md) | Case | [`task`](../tables/task.md) | yes | A customer service case: a question or problem reported by a customer of the organisation. |
| [`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md) | Escalation | [`task`](../tables/task.md) | yes | An escalation of a customer service case or a customer account, with its reason, manager and approval. |
| `sn_customerservice_task` | Task | [`task`](../tables/task.md) | no | Task within a case. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [customer-service-management-catalog.md](customer-service-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| CRM Base Entities | 8 | 94 |  |
| Case Management Core | 21 | 239 | [`sn_customerservice_case`](../tables/sn_customerservice_case.md), [`sn_customerservice_escalation`](../tables/sn_customerservice_escalation.md) |
| Conversational Messaging | 3 | 28 |  |
| Customer Central | 7 | 21 |  |
| Customer Service integration with Social Media Store | 3 | 25 |  |
| Enterprise Service Management Integrations Framework | 9 | 107 |  |
| Interactions Management | 2 | 10 |  |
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
| [`cmdb_model`](../tables/cmdb_model.md) | `company` | Company | reference | [`core_company`](../tables/core_company.md) | Company the model record belongs to. |
| [`cmdb_model`](../tables/cmdb_model.md) | `customer_visible` | Customer Visible | boolean |  | If true, the model is visible to customers. |
| [`cmn_department`](../tables/cmn_department.md) | `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | Integration source of the record. |
| [`cmn_location`](../tables/cmn_location.md) | `consumer` | Consumer | reference | `csm_consumer` | Private customer the location belongs to. |
| [`cmn_location`](../tables/cmn_location.md) | `primary` | Primary | boolean |  | True for a main location. |
| [`cmn_location`](../tables/cmn_location.md) | `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | Integration source of the record. |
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
