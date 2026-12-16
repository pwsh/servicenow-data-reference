---
table: sc_req_item
label: "Requested Item"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
  - https://www.servicenow.com/docs/r/it-service-management/request-management/state-closure-request.html
  - https://www.servicenow.com/docs/r/it-service-management/request-management/req-item-state-mapping.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/state-model-activate-tasks.html
---

# Requested Item [`sc_req_item`]

**TL;DR:** One ordered catalog item inside a request (RITM number). It is the record that carries the item's variables, is approved and fulfilled, and spawns catalog tasks.

- Table name: `sc_req_item`  |  Label: Requested Item  |  Release: Brazil
- Class chain: `sc_req_item` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sc_req_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `request` | Request | reference | `sc_request` | instance | Parent request (REQ) this item belongs to. |
| `cat_item` | Item | reference | `sc_cat_item` | instance | Catalog item that was ordered. |
| `requested_for` | Requested for | reference | `sys_user` | instance | User the item is ordered for; may differ from opened_by. |
| `quantity` | Quantity | integer |  | instance | Number of units ordered. |
| `price` | Price | currency |  | instance | One-time price of this item (times quantity). |
| `recurring_price` | Recurring price | price |  | instance | Recurring charge for the item, if any. |
| `stage` | Stage | workflow (choice) |  | instance | Progress label from the fulfillment or approval process; not a state. |
| `configuration_item` | Configuration item | reference | `cmdb_ci` | instance | Optional CI the item relates to; separate from the inherited cmdb_ci. |
| `order_guide` | Order Guide | reference | `sc_cat_item_guide` | instance | Order guide the item was ordered through, if any. |
| `backordered` | Backordered | boolean |  | instance | True if the item is waiting on stock. |
| `context` | Context | reference | `wf_context` | instance | Workflow context driving fulfillment of this item. |
| `billable` | Billable | boolean |  | instance | Whether the item is billable. |
| `estimated_delivery` | Estimated delivery | glide_date_time |  | instance | Expected delivery date and time. |
| `flow_context` | Flow Context | reference | `sys_flow_context` | instance | Technical link to the flow run that fulfills the item. |
| `recurring_frequency` | Recurring price frequency | string (choice) |  | instance | How often the recurring price is charged, for example monthly. |
| `sc_catalog` | Catalog | reference | `sc_catalog` | instance | Catalog from which the item was ordered. |
| `quantity_sourced` | Quantity Sourced | integer |  | instance, plugin: [Procurement](../plugins/procurement.md) | How many units procurement has already provided for. Added by Procurement. |
| `received` | Received | boolean |  | instance, plugin: [Procurement](../plugins/procurement.md) | Whether the ordered goods have arrived. |
| `sourced` | Sourced | boolean |  | instance, plugin: [Procurement](../plugins/procurement.md) | Whether procurement has provided for the whole item. |

## Inherited columns available on `sc_req_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sc_req_item`.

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

### Choice values for `sc_req_item.stage`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `waiting_for_approval` | Waiting for Approval |
| `fulfillment` | Fulfillment |
| `delivery` | Delivery |

## Outgoing references from `sc_req_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `request` | `sc_request` | `request.number` |
| `cat_item` | `sc_cat_item` | `cat_item.name` |
| `requested_for` | `sys_user` | `requested_for.name` |
| `configuration_item` | `cmdb_ci` | `configuration_item.name` |
| `order_guide` | `sc_cat_item_guide` | `order_guide.name` |
| `context` | `wf_context` | `context.?` |
| `flow_context` | `sys_flow_context` | `flow_context.?` |
| `sc_catalog` | `sc_catalog` | `sc_catalog.?` |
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

## Incoming references (tables that point at `sc_req_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `request_line` | `sc_req_item` |
| `proc_po_item` | `request_line` | `sc_req_item` |
| `sc_item_option_mtom` | `request_item` | `sc_req_item` |
| `sc_task` | `request_item` | `sc_req_item` |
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

- `sc_request` — via sc_req_item.request -> sc_request. Parent request
- `sc_cat_item` — via sc_req_item.cat_item -> sc_cat_item. The ordered catalog item
- `sc_task` — via sc_task.request_item -> sc_req_item. Catalog tasks of this item
- `sc_item_option_mtom` — via sc_item_option_mtom.request_item -> sc_req_item (inferred). Links the RITM to its variable answers
- `sc_item_option` — via via sc_item_option_mtom.sc_item_option. Stored variable values
- `sysapproval_approver` — via sysapproval_approver.sysapproval -> sc_req_item. Approvals on the item
- `task_sla` — via task_sla.task -> sc_req_item. SLAs on the item

## Notes for models

- Hierarchy: sc_request 1..n sc_req_item 1..n sc_task. sc_req_item.request -> sc_request; sc_req_item.cat_item -> sc_cat_item; sc_task.request_item -> this table.
- Variables are tied only to this table (docs: variables are associated only with sc_req_item, not extensions). Answers live in sc_item_option, linked through sc_item_option_mtom (inferred join columns). There is no column per variable; use the variables / dot-walk (variables.<name>) mechanism or query sc_item_option_mtom.
- requested_for is who the item is for; opened_by is who submitted the order. cmdb_ci (inherited from task) is the general CI link; configuration_item is a second, RITM-specific CI column in many instances - check both (inferred).
- State values (documented through the Brazil state-model migration script and the RITM state-mapping page): -5 Pending, 1 Open, 3 Closed Complete, 4 Closed Incomplete, 7 Closed Skipped. 2 Work in Progress is inferred (the mapping page lists Work in Progress). The numbers are the stored values; the labels are what the UI shows.
- RITM state -> Universal Request state (documented defaults): Open, Work in Progress, Pending -> In Progress; Closed Complete, Closed Skipped, Closed Incomplete -> Closed.
- RITM close rolls up from sc_task: all tasks Closed Complete -> RITM Closed Complete; any Closed Incomplete -> Closed Incomplete; all Closed Skipped -> Closed Skipped. RITM closure then rolls up into sc_request the same way.
- stage is a workflow/flow progress label (for example approval, fulfillment, delivery), not a state; do not use it for open/closed reporting. Stage values are not listed in the Brazil docs and depend on the fulfillment method.
- The RITM's process engine is chosen on sc_cat_item (flow, workflow or execution plan, only one).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
- https://www.servicenow.com/docs/r/it-service-management/request-management/state-closure-request.html
- https://www.servicenow.com/docs/r/it-service-management/request-management/req-item-state-mapping.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/state-model-activate-tasks.html
