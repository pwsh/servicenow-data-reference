---
table: sc_request
label: "Request"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
  - https://www.servicenow.com/docs/r/it-service-management/request-management/state-closure-request.html
  - https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestStates.html
---

# Request [`sc_request`]

**TL;DR:** Header record of a catalog order (REQ number). One request groups the requested items (RITMs) ordered together in one checkout; it carries who it is for and the overall request state.

- Table name: `sc_request`  |  Label: Request  |  Release: Brazil
- Class chain: `sc_request` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sc_request`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `requested_for` | Requested for | reference | `sys_user` | instance | User the request is made for; may differ from opened_by. |
| `request_state` | Request state | string (choice) |  | instance | Lifecycle state of the whole request, rolled up from its requested items. Values are inferred. |
| `stage` | Stage | workflow (choice) |  | instance | Progress label set by the fulfillment/approval process; free-ish text, not a reliable status. |
| `price` | Price | currency |  | instance | Total one-time price of the request. |
| `special_instructions` | Special instructions | string |  | instance | Free-text notes the requester typed at checkout. |
| `delivery_address` | Delivery address | string |  | instance | Address the requester wants the items delivered to. |
| `calendar_stc` | Resolve Time | integer |  | instance | Elapsed time to resolve as a number, probably seconds, like the same column on incident. |
| `parent_interaction` | Parent interaction | reference | `interaction` | instance | Conversation from which the request was created. |
| `requested_date` | Requested for date | glide_date |  | instance | Date by which the requester wants delivery. |
| `sourceable` | Sourceable | boolean |  | instance, plugin: [Procurement](../plugins/procurement.md) | Whether procurement can source items of this request. |
| `sourced` | Sourced | boolean |  | instance, plugin: [Procurement](../plugins/procurement.md) | Whether procurement has provided for the request. |

## Inherited columns available on `sc_request`

These come from parent classes (or are platform system fields) and can be queried directly on `sc_request`.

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

### Choice values for `sc_request.request_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `requested` | Pending Approval |
| `in_process` | Approved |
| `closed_complete` | Closed Complete |
| `closed_incomplete` | Closed Incomplete |
| `closed_cancelled` | Closed Cancelled |
| `closed_rejected` | Closed Rejected |
| `closed_skipped` | Closed Skipped |

### Choice values for `sc_request.stage`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `requested` | Requested |
| `approval` | Approval |
| `fulfillment` | Fulfillment |
| `delivery` | Delivery |
| `closed_complete` | Closed Complete |
| `closed_incomplete` | Closed Incomplete |
| `closed_skipped` | Closed Skipped |

## Outgoing references from `sc_request` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `requested_for` | `sys_user` | `requested_for.name` |
| `parent_interaction` | `interaction` | `parent_interaction.number` |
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

## Incoming references (tables that point at `sc_request` or its parents)

| From table | Column | Points at |
|---|---|---|
| `proc_po` | `init_request` | `sc_request` |
| `sc_req_item` | `request` | `sc_request` |
| `sc_task` | `request` | `sc_request` |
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

- `sc_req_item` — via sc_req_item.request -> sc_request. Requested items (RITMs) of the request
- `sysapproval_approver` — via sysapproval_approver.sysapproval -> sc_request. Approvals on the request
- `task_sla` — via task_sla.task -> sc_request. SLAs attached to the request

## Notes for models

- Hierarchy: sc_request (REQ) 1..n sc_req_item (RITM) 1..n sc_task (SCTASK). Links: sc_req_item.request -> sc_request; sc_task.request_item -> sc_req_item (and sc_task.request -> sc_request).
- Catalog item variables (the answers the user typed) are NOT columns here or on sc_req_item. They are stored as rows in sc_item_option (value) and sc_item_option_mtom (ownership by the RITM). Both table names are named in the Request Management architecture page; the join columns are inferred.
- The docs say not to create sc_request / sc_req_item / sc_task rows with record producers and not to write before business rules on sc_request, sc_req_item, sc_cart or sc_cart_item.
- requested_for is who the request is for; opened_by (inherited from task) is who submitted it. They differ when ordering on behalf of someone. Filter 'my requests' on requested_for, not opened_by.
- Three different status concepts: request_state (this table, request lifecycle), state (inherited from task, numeric, mostly read-only/derived here), stage (workflow/flow progress label such as approval or fulfillment). Report on request_state or state, not stage.
- Closure roll-up (documented): all RITMs Closed Complete -> request Closed Complete; at least one RITM Closed Incomplete -> request Closed Incomplete; all RITMs Closed Skipped -> request Closed Skipped. This applies to execution-plan fulfillment.
- The request_state choice values listed are INFERRED from general platform knowledge; the Brazil docs only give the roll-up outcomes above (and the Service Management request state list Draft, Work In Progress, Closed Complete, Closed Incomplete, Canceled for SM-application requests, a different request table).
- Approvals on a request are sysapproval_approver rows whose sysapproval points at the request (or its RITMs).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
- https://www.servicenow.com/docs/r/it-service-management/request-management/state-closure-request.html
- https://www.servicenow.com/docs/r/service-management-for-the-enterprise/r_SMRequestStates.html
