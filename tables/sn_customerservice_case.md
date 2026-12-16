---
table: sn_customerservice_case
label: "Case"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
availability: plugin (Case Management Core)
sources:
  - https://www.servicenow.com/docs/r/customer-service-management/r_CustomerServiceCaseForm.html
  - https://www.servicenow.com/docs/r/customer-service-management/r_CustomerServiceCaseStates.html
---

# Case [`sn_customerservice_case`]

> **Plugin table:** created by the **[Case Management Core](../plugins/customer-service-management.md)** plugin; not on a base instance.

**TL;DR:** A customer service case: a question or problem reported by a customer of the organisation. It is the outside counterpart of an incident, which comes from employees.

- Table name: `sn_customerservice_case`  |  Label: Case  |  Release: Brazil
- Class chain: `sn_customerservice_case` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_customerservice_case`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `account` | Account | reference | `customer_account` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Customer organisation the case belongs to (business customers). |
| `active_account_escalation` | Active account escalation | reference | `sn_customerservice_escalation` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Open escalation on the account. |
| `active_escalation` | Active escalation | reference | `sn_customerservice_escalation` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Open escalation on the case. |
| `asset` | Asset | reference | `alm_asset` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Asset the case is about. |
| `assigned_on` | Assigned on | glide_date_time |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | When the case was assigned. |
| `auto_close` | Auto close | boolean |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Flag for closing the case automatically. |
| `case` | Case | composite_field |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Form layout helper; holds no usable data. |
| `case_report` | Case Report | reference | `sn_customerservice_case_report` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Report record for the case. |
| `category` | Category | integer (choice) |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Kind of case. |
| `cause` | Cause | string |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Cause found, as text. |
| `caused_by` | Caused by Change | reference | `change_request` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Change that caused the problem. |
| `change` | Change Request | reference | `change_request` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Change linked to the case. |
| `consumer` | Consumer | reference | `csm_consumer` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Private customer the case belongs to (consumer business). |
| `consumer_profile` | Consumer Profile | reference | `sn_csm_consumer_profile` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Profile of the consumer. |
| `contact` | Contact | reference | `customer_contact` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Person at the customer who reported the case. |
| `contact_local_time` | Contact Local Time | string |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Local time of the contact, for display. |
| `contact_time_zone` | Contact time zone | string (choice) |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Time zone of the contact for this case. |
| `contributor_groups` | Contributor Groups | glide_list | `sys_user_group` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Groups that contribute to the case. |
| `contributor_users` | Contributor Users | glide_list | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Users who contribute to the case. |
| `entitlement` | Entitlement | reference | `service_entitlement` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Service entitlement that applies. |
| `first_response_time` | First Response Time | glide_date_time |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | When the customer got the first response. |
| `follow_the_sun` | Follow the sun | boolean |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | If true, the case is handed to the next site at the end of the day. |
| `incident` | Incident | reference | `incident` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Incident linked to the case. |
| `initiated_as_request` | Initiated as request | boolean |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | True if the case started as a customer request. |
| `internal_user` | Requested by | reference | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Employee the case was requested by. |
| `notes_to_comments` | Add resolution notes to comments | boolean |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | If true, resolution notes are also added to the comments. |
| `notify` | Notify | integer (choice) |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | How the contact is informed. |
| `origin_id` | Origin | document_id |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Record the case was created from; read it together with origin_table. |
| `origin_table` | Origin table | table_name |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Table of the record in origin_id. |
| `partner` | Partner | reference | `customer_account` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Partner organisation involved. |
| `partner_contact` | Partner Contact | reference | `customer_contact` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Person at the partner. |
| `proactive` | Proactive | boolean |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | True if the provider opened the case on its own initiative. |
| `problem` | Problem | reference | `problem` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Problem linked to the case. |
| `product` | Product | reference | `cmdb_model` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Product model the case is about. |
| `related_party_consumers` | Related Party Consumers | glide_list | `csm_consumer` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Other consumers who may read the case. |
| `related_party_users` | Related Party Users | glide_list | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Other users who may read the case. |
| `resolution_code` | Resolution code | string (choice) |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | How the case was resolved. |
| `resolved_at` | Resolved | glide_date_time |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | When the case was resolved. |
| `resolved_by` | Resolved by | reference | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Who resolved the case. |
| `sn_app_cs_social_social_profile` | Social Profile | reference | `sn_app_cs_social_social_profile` | instance, plugin: [Customer Service integration with Social Media Store](../plugins/customer-service-management.md) | Social media profile the case came from. |
| `subcategory` | Subcategory | integer (choice) |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Sub-category; depends on category. |
| `support_manager` | Support Manager | reference | `sys_user` | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Support manager of the account. |
| `sync_driver` | Sync Driver | boolean |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Internal flag for synchronising linked records. |

## Inherited columns available on `sn_customerservice_case`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_customerservice_case`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `number` | string |  | `task` |
| `short_description` | string |  | `task` |
| `description` | string |  | `task` |
| `state` | integer |  | `task` |
| `active` | boolean |  | `task` |
| `priority` | integer |  | `task` |
| `impact` | integer |  | `task` |
| `urgency` | integer |  | `task` |
| `assignment_group` | reference | `sys_user_group` | `task` |
| `assigned_to` | reference | `sys_user` | `task` |
| `opened_by` | reference | `sys_user` | `task` |
| `opened_at` | glide_date_time |  | `task` |
| `closed_by` | reference | `sys_user` | `task` |
| `closed_at` | glide_date_time |  | `task` |
| `close_notes` | string |  | `task` |
| `cmdb_ci` | reference | `cmdb_ci` | `task` |
| `business_service` | reference | `cmdb_ci_service` | `task` |
| `service_offering` | reference | `service_offering` | `task` |
| `company` | reference | `core_company` | `task` |
| `location` | reference | `cmn_location` | `task` |
| `parent` | reference | `task` | `task` |
| `work_notes` | journal_input |  | `task` |
| `comments` | journal_input |  | `task` |
| `work_notes_list` | glide_list | `sys_user` | `task` |
| `watch_list` | glide_list | `sys_user` | `task` |
| `comments_and_work_notes` | journal_list |  | `task` |
| `approval_history` | journal |  | `task` |
| `approval` | string |  | `task` |
| `due_date` | glide_date_time |  | `task` |
| `expected_start` | glide_date_time |  | `task` |
| `work_start` | glide_date_time |  | `task` |
| `work_end` | glide_date_time |  | `task` |
| `follow_up` | glide_date_time |  | `task` |
| `sla_due` | due_date |  | `task` |
| `made_sla` | boolean |  | `task` |
| `escalation` | integer |  | `task` |
| `time_worked` | timer |  | `task` |
| `contact_type` | string |  | `task` |
| `correlation_id` | string |  | `task` |
| `correlation_display` | string |  | `task` |
| `upon_approval` | string |  | `task` |
| `upon_reject` | string |  | `task` |
| `knowledge` | boolean |  | `task` |
| `reassignment_count` | integer |  | `task` |
| `group_list` | glide_list | `sys_user_group` | `task` |
| `additional_assignee_list` | glide_list | `sys_user` | `task` |
| `business_duration` | glide_duration |  | `task` |
| `calendar_duration` | glide_duration |  | `task` |
| `order` | integer |  | `task` |
| `delivery_plan` | reference | `sc_cat_item_delivery_plan` | `task` |
| `delivery_task` | reference | `sc_cat_item_delivery_task` | `task` |
| `activity_due` | due_date |  | `task` |
| `approval_set` | glide_date_time |  | `task` |
| `user_input` | user_input |  | `task` |
| `wf_activity` | reference | `wf_activity` | `task` |
| `rejection_goto` | reference | `task` | `task` |
| `route_reason` | integer |  | `task` |
| `contract` | reference | `ast_contract` | `task` |
| `task_effective_number` | string |  | `task` |
| `universal_request` | reference | `task` | `task` |
| `skills` | glide_list | `cmn_skill` | `task` |
| `sn_esign_document` | reference | `sys_attachment` | `task` |
| `sn_esign_esignature_configuration` | reference | `sn_esign_configuration` | `task` |
| `sn_hr_le_activity` | reference | `sn_hr_le_activity_base` | `task` |
| `cmdb_ci_business_app` | reference | `cmdb_ci_business_app` | `task` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_customerservice_case.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Question |
| `1` | Issue |
| `2` | Feature |

### Choice values for `sn_customerservice_case.notify`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Do Not Notify |
| `2` | Send Email |
| `3` | Telephone |

### Choice values for `sn_customerservice_case.resolution_code`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Solved – Fixed by Support/Guidance provided |
| `2` | Solved – Fixed by closing related PRB |
| `3` | Solved – Workaround provided based on open PRB |
| `4` | Solved by Customer |
| `5` | Inconclusive – Out of scope |
| `6` | Inconclusive – Cannot reproduce |
| `7` | Inconclusive – No workaround |
| `8` | Duplicate Issue |
| `9` | Voided/Canceled |
| `15` | Solved – Fixed by closing related Change Request |
| `16` | Solved – Fixed by closing related Incident |
| `21` | Solved – Related Request is Closed Complete |

### Choice values for `sn_customerservice_case.subcategory`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Question |

## Outgoing references from `sn_customerservice_case` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `account` | `customer_account` | `account.?` |
| `active_account_escalation` | `sn_customerservice_escalation` | `active_account_escalation.number` |
| `active_escalation` | `sn_customerservice_escalation` | `active_escalation.number` |
| `asset` | `alm_asset` | `asset.display_name` |
| `case_report` | `sn_customerservice_case_report` | `case_report.?` |
| `caused_by` | `change_request` | `caused_by.number` |
| `change` | `change_request` | `change.number` |
| `consumer` | `csm_consumer` | `consumer.?` |
| `consumer_profile` | `sn_csm_consumer_profile` | `consumer_profile.?` |
| `contact` | `customer_contact` | `contact.?` |
| `contributor_groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `contributor_users` | `sys_user` | comma-separated sys_ids; split then join |
| `entitlement` | `service_entitlement` | `entitlement.?` |
| `incident` | `incident` | `incident.number` |
| `internal_user` | `sys_user` | `internal_user.name` |
| `partner` | `customer_account` | `partner.?` |
| `partner_contact` | `customer_contact` | `partner_contact.?` |
| `problem` | `problem` | `problem.number` |
| `product` | `cmdb_model` | `product.display_name` |
| `related_party_consumers` | `csm_consumer` | comma-separated sys_ids; split then join |
| `related_party_users` | `sys_user` | comma-separated sys_ids; split then join |
| `resolved_by` | `sys_user` | `resolved_by.name` |
| `sn_app_cs_social_social_profile` | `sn_app_cs_social_social_profile` | `sn_app_cs_social_social_profile.?` |
| `support_manager` | `sys_user` | `support_manager.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `business_service` | `cmdb_ci_service` | `business_service.name` |
| `service_offering` | `service_offering` | `service_offering.name` |
| `company` | `core_company` | `company.name` |
| `location` | `cmn_location` | `location.name` |
| `parent` | `task` | `parent.number` |
| `work_notes_list` | `sys_user` | comma-separated sys_ids; split then join |
| `watch_list` | `sys_user` | comma-separated sys_ids; split then join |
| `group_list` | `sys_user_group` | comma-separated sys_ids; split then join |
| `additional_assignee_list` | `sys_user` | comma-separated sys_ids; split then join |
| `delivery_plan` | `sc_cat_item_delivery_plan` | `delivery_plan.?` |
| `delivery_task` | `sc_cat_item_delivery_task` | `delivery_task.?` |
| `wf_activity` | `wf_activity` | `wf_activity.?` |
| `rejection_goto` | `task` | `rejection_goto.number` |
| `contract` | `ast_contract` | `contract.vendor_contract` |
| `universal_request` | `task` | `universal_request.number` |
| `skills` | `cmn_skill` | comma-separated sys_ids; split then join |
| `sn_esign_document` | `sys_attachment` | `sn_esign_document.file_name` |
| `sn_esign_esignature_configuration` | `sn_esign_configuration` | `sn_esign_esignature_configuration.?` |
| `sn_hr_le_activity` | `sn_hr_le_activity_base` | `sn_hr_le_activity.?` |
| `cmdb_ci_business_app` | `cmdb_ci_business_app` | `cmdb_ci_business_app.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_customerservice_case` or its parents)

| From table | Column | Points at |
|---|---|---|
| `asmt_assessment_instance` | `task_id` | `task` |
| `cmdb_ci_outage` | `task_number` | `task` |
| `cmdb_health_result` | `additional_tasks` | `task` |
| `cmdb_health_result` | `task` | `task` |
| `comm_plan` | `source` | `task` |
| `dmn_demand` | `related_records` | `task` |
| `fm_expense_line` | `task` | `task` |
| `kb_knowledge` | `source` | `task` |
| `problem` | `first_reported_by_task` | `task` |
| `resource_plan` | `task` | `task` |
| `sm_order` | `initiated_from` | `task` |
| `sm_task` | `initiated_from` | `task` |
| `sn_grc_profile` | `task` | `task` |
| `sn_hr_core_case` | `initiated_from` | `task` |
| `sn_hr_core_case` | `transferred_to` | `task` |
| `sn_hr_core_task` | `depends_on` | `task` |
| `sn_si_m2m_task_affected_user` | `task` | `task` |
| `sn_ti_m2m_task_observable` | `task` | `task` |
| `sysapproval_approver` | `sysapproval` | `task` |
| `task` | `parent` | `task` |
| `task` | `rejection_goto` | `task` |
| `task` | `universal_request` | `task` |
| `task_ci` | `task` | `task` |
| `task_cmdb_ci_business_app` | `task` | `task` |
| `task_cmdb_ci_service` | `task` | `task` |
| `task_outage` | `task` | `task` |
| `task_service_offering` | `task` | `task` |
| `task_sla` | `task` | `task` |
| `time_card` | `task` | `task` |

## Related tables and join paths

- `customer_account` — via sn_customerservice_case.account -> customer_account. Customer organisation
- `customer_contact` — via sn_customerservice_case.contact -> customer_contact. Person who reported it
- `incident` — via sn_customerservice_case.incident -> incident. Linked incident
- `problem` — via sn_customerservice_case.problem -> problem. Linked problem
- `change_request` — via sn_customerservice_case.change -> change_request. Linked change
- `csm_consumer` — via sn_customerservice_case.consumer -> csm_consumer. Private customer (not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Case Management Core plugin.
- State values (task.state on this table): 1 New, 10 Open, 18 Awaiting Info, 6 Resolved, 3 Closed, 7 Cancelled.
- The customer is account plus contact for business customers, or consumer for private ones. task.company is not a substitute for account.
- Links to ITSM are direct references: incident, problem, change, caused_by. A case can also have a CI through task.cmdb_ci.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/customer-service-management/r_CustomerServiceCaseForm.html
- https://www.servicenow.com/docs/r/customer-service-management/r_CustomerServiceCaseStates.html
