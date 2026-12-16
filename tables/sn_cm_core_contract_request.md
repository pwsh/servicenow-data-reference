---
table: sn_cm_core_contract_request
label: "Contract Request"
extends: task
ancestors: [task]
group: asset
display_field: number
release: brazil
kind: table
availability: plugin (Contracts Core)
sources:
  - https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cncore-cr-state-status.html
  - https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-linking-parent-child.html
  - https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-cml-feature-compare.html
---

# Contract Request [`sn_cm_core_contract_request`]

> **Plugin table:** created by the **[Contracts Core](../plugins/contracts-core.md)** plugin; not on a base instance.

**TL;DR:** A request to create, amend or renew a contract, followed from draft to signature. Use it for contract workload; the contract itself is a separate record in ast_contract.

- Table name: `sn_cm_core_contract_request`  |  Label: Contract Request  |  Release: Brazil
- Class chain: `sn_cm_core_contract_request` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_cm_core_contract_request`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `amendment_effective_date` | Amendment effective date | glide_date |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Day from which the amendment applies. |
| `amendment_number` | Amendment number | string |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Number of the amendment, as text. |
| `changes_requested` | Changes requested | string (choice) |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Whether the requester asked for changes to the document, and whether they are done. |
| `contract_configuration` | Contract configuration | reference | `sn_cm_core_contract_configuration` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Setup record that decides how this request is processed. |
| `contract_status` | Contract status | string (choice) |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Progress of the contract document. Read it with state, which shows progress of the request. |
| `contract_type` | Contract type | glide_list | `sn_cm_core_contract_type` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Types of contract requested. A list, so use a contains filter. |
| `document_type` | Type of paper | string (choice) |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Whether our own template or the other party's paper is used. |
| `end_date` | End date | glide_date |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Planned last day of the contract. Once signed, use ends on ast_contract. |
| `folder_id` | Folder id | string |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Technical ID of the storage folder for the documents. |
| `is_agreement_prepared` | Is agreement prepared | boolean |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | True when the agreement has been prepared. |
| `is_signed_document_uploaded` | Is signed document uploaded | boolean |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | True when the signed document has been uploaded. |
| `is_standalone` | Is standalone | boolean |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | True when the request does not come from another record (inferred). |
| `lock_token` | Lock token | string |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Technical token, by its name for preventing parallel changes. |
| `parent_contract` | Parent contract record | reference | `ast_contract` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Existing contract above the requested one. |
| `parent_contract_request` | Parent contract request | reference | `sn_cm_core_contract_request` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Request above this one. Amendments sit under the original request. |
| `perpetual` | Perpetual | boolean |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | True when the contract has no end. Expect end_date to be empty. |
| `previous_contract` | Previous contract | reference | `ast_contract` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Contract that came before this one, for example the one being renewed. |
| `renewal_end_date` | Renewal end date | glide_date |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Last day of the renewed term. |
| `renewal_start_date` | Renewal start date | glide_date |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | First day of the renewed term. |
| `request_source` | Request source | string (choice) |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Whether the request came from a parent record or was raised directly. |
| `request_type` | Request type | string (choice) |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Whether a new contract, an amendment or a renewal is wanted. |
| `requested_for` | Requested for | reference | `sys_user` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Person who needs the contract. Join here for department and cost center. |
| `scope_application` | Scope application | reference | `sys_scope` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Technical link to the application the request belongs to. |
| `self_served` | Self served | boolean |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | True when the requester completes the contract without the contracts team (inferred). |
| `signature_form_url` | Signature form url | url |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Technical link to the signature form. |
| `signature_paused` | Signature paused | boolean |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | True while signing is stopped, for example to change the signers. |
| `signature_type` | Signature type | string (choice) |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | How the contract is signed. |
| `signer_rule` | Signer rule | reference | `sn_cm_core_signer_rule` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Rule that picks who signs for our company. |
| `start_date` | Start date | glide_date |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Planned first day of the contract. |
| `status_message` | Status message | string |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | System message about the current status. |
| `table_name` | Table name | table_name |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Table of the record in target_record (inferred). |
| `target_record` | Initial request | document_id |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Record from which the request was raised, from any table. |
| `template` | Template | reference | `sn_doc_word_template` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Word template used to build the document. |
| `template_rule` | Template rule | reference | `sn_cm_core_contract_template_rule` | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Rule that picked the template. |
| `type` | Type | string (choice) |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Whether the request covers one contract or several. |
| `widget_flow_context` | Widget flow context | string |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Technical link to a running flow. |

## Inherited columns available on `sn_cm_core_contract_request`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_cm_core_contract_request`.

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

### Choice values for `sn_cm_core_contract_request.changes_requested`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `not_requested` | Not requested |
| `requested` | Requested |
| `completed` | Completed |

### Choice values for `sn_cm_core_contract_request.contract_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `draft` | Draft |
| `new` | New |
| `work_in_progress` | Work in progress |
| `awaiting_approval` | Awaiting approval  |
| `document_approved` | Document approved |
| `document_approval_rejected` | Document approval rejected |
| `document_approval_cancelled` | Document approval cancelled |
| `awaiting_signature` | Awaiting signature |
| `preparing_for_signature` | Preparing for signature |
| `contract_signed` | Contract signed |
| `signing_declined` | Signing declined |
| `esign_invalid` | E-signature invalid |
| `signature_cancelled` | Signature cancelled |
| `contract_generation_failed` | Contract generation failed |
| `contract_generated` | Contract generated |
| `contract_cancelled` | Contract cancelled |
| `error` | Error |
| `changes_requested` | Changes requested |
| `document_ready` | Document ready |
| `awaiting_review` | Awaiting review |
| `awaiting_information` | Awaiting information |
| `review_completed` | Review completed |
| `review_cancelled` | Review cancelled |
| `signature_paused` | Signature paused |
| `signature_delivery_failed` | Signature delivery failed |

### Choice values for `sn_cm_core_contract_request.document_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `template_based_contract` | Own paper |
| `third_party_contract` | Third party paper |

### Choice values for `sn_cm_core_contract_request.request_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `parent_bu` | Parent |
| `contract_request` | Contract Request |

### Choice values for `sn_cm_core_contract_request.request_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `cmr` | New Contract |
| `amendment` | Amendment |
| `renewal` | Renewal |

### Choice values for `sn_cm_core_contract_request.signature_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `esign` | Electronic signature |
| `wet_signature` | Wet signature |
| `mixed_signature` | Mixed signature |
| `offline_signature` | Offline signature |

### Choice values for `sn_cm_core_contract_request.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `single_contract` | Single contract |
| `multiple_contracts` | Multiple contracts |

## Outgoing references from `sn_cm_core_contract_request` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `contract_configuration` | `sn_cm_core_contract_configuration` | `contract_configuration.?` |
| `contract_type` | `sn_cm_core_contract_type` | comma-separated sys_ids; split then join |
| `parent_contract` | `ast_contract` | `parent_contract.vendor_contract` |
| `parent_contract_request` | `sn_cm_core_contract_request` | `parent_contract_request.number` |
| `previous_contract` | `ast_contract` | `previous_contract.vendor_contract` |
| `requested_for` | `sys_user` | `requested_for.name` |
| `scope_application` | `sys_scope` | `scope_application.?` |
| `signer_rule` | `sn_cm_core_signer_rule` | `signer_rule.?` |
| `template` | `sn_doc_word_template` | `template.?` |
| `template_rule` | `sn_cm_core_contract_template_rule` | `template_rule.?` |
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

## Incoming references (tables that point at `sn_cm_core_contract_request` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_cm_core_contract_request` | `parent_contract_request` | `sn_cm_core_contract_request` |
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

- `task` — via sn_cm_core_contract_request.sys_id -> task. Parent table with number, state and assignment
- `ast_contract` — via sn_cm_core_contract_request.previous_contract -> ast_contract. Contract that came before
- `sys_user` — via sn_cm_core_contract_request.requested_for -> sys_user. Person who needs the contract
- `sn_cm_core_contract_request_m2m_contract_repository` — via sn_cm_core_contract_request_m2m_contract_repository.contract_request -> sn_cm_core_contract_request. Leads to the resulting contract

## Notes for models

- state values: 0 Draft, 1 New, 20 Work in progress, 25 Awaiting review, 30 Awaiting approval, 40 Awaiting signature, 50 Contract signed, 60 Closed complete, 70 Cancelled. Do not use the usual task state numbers.
- contract_status describes the document and is finer than state. A request with a rejected approval or declined signature is in state Work in progress.
- The docs list more contract_status values than this instance has, because they describe Contract Management Pro.
- The request is linked to its contract in sn_cm_core_contract_request_m2m_contract_repository (contract_request, contract_repository). parent_contract and previous_contract point to existing contracts, not to the result.
- In the docs, users see only related requests they are involved in, so totals can differ between users.
- The checked instance has no rows.
- Instance check: plugin: Not on a base instance; created by the Contracts Core plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cncore-cr-state-status.html
- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-linking-parent-child.html
- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-cml-feature-compare.html
