---
table: task
label: "Task"
extends: null
ancestors: []
group: task
display_field: number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_ImportantTaskTableFields.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTable.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTableFlattening.html
  - https://www.servicenow.com/docs/r/platform-administration/c_BPForStateFieldChoiceValues.html
  - https://www.servicenow.com/docs/r/platform-administration/c_IntValsForDfltChoiceList.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/def-prio-lookup-rules.html
  - https://cdn.cdata.com/help/BNN/cis/pg_table-task.htm
---

# Task [`task`]

**TL;DR:** Base table for all work-item records (incident, problem, change, requests, tasks); holds the shared fields such as number, state, priority and assignment.

- Table name: `task`  |  Label: Task  |  Release: Brazil
- Class chain: `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `asset_task`, `change_request`, `change_task`, `comm_task`, `incident_alert_task`, `incident`, `incident_task`, `planned_task`, `sn_audit_engagement`, `sn_grc_issue`, `sn_vdr_risk_asmt_assessment`, `sn_vdr_risk_asmt_vdr_tiering_assessment`, `problem`, `problem_task`, `roster_schedule_span_proposal`, `sc_req_item`, `sc_request`, `sc_task`, `sm_order`, `sn_si_incident`, `wm_order`, `sm_task`, `sn_si_task`, `wm_task`, `sn_bia_analysis`, `sn_cm_core_contract_request`, `sn_customerservice_case`, `sn_customerservice_escalation`, `sn_disco_certmgmt_certificate_task`, `sn_disco_certmgmt_task`, `sn_disco_firewall_audit_request`, `sn_disco_firewall_rule_task`, `sn_doc_task`, `sn_hr_core_case`, `sn_hr_er_case`, `sn_hr_le_case`, `sn_hr_core_task`, `sn_vul_vulnerability`, `sn_vulc_result_group`, `std_change_proposal`, `sysapproval_group`

## Columns defined on `task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `number` | Number | string |  | instance | System-generated identifier; the display value of the table. Prefix depends on the child table (see notes). |
| `short_description` | Short description | string (choice) |  | instance | One-line human-readable title. |
| `description` | Description | string |  | instance | Multi-line description of the work. |
| `state` | State | integer (choice) |  | instance | Task state as an integer. Base choices are Open, Work in Progress, Closed Complete, Closed Incomplete (docs also mention Pending and Closed Skipped, values not given), but every child table overrides the list. Always interpret per sys_class_name. |
| `active` | Active | boolean |  | instance | True while work is ongoing; business rules set it false when the task reaches a closed state. |
| `priority` | Priority | integer (choice) |  | instance | Calculated from impact and urgency (read-only by default through Data Lookup rules). 1 is most urgent. |
| `impact` | Impact | integer (choice) |  | instance | Effect on the business. 1 High, 2 Medium, 3 Low. |
| `urgency` | Urgency | integer (choice) |  | instance | How long resolution can wait. 1 High, 2 Medium, 3 Low. |
| `assignment_group` | Assignment group | reference | `sys_user_group` | instance | Group responsible for the task. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance | User assigned to do the work (default qualifier: users with the itil role). |
| `opened_by` | Opened by | reference | `sys_user` | instance | User who opened the record. |
| `opened_at` | Opened | glide_date_time |  | instance | When a human first opened the record. |
| `closed_by` | Closed by | reference | `sys_user` | instance | User who closed the task. |
| `closed_at` | Closed | glide_date_time |  | instance | When the task was closed. |
| `close_notes` | Close notes | string |  | instance | Notes recorded at closure. |
| `cmdb_ci` | Configuration item | reference | `cmdb_ci` | instance | The ONE primary CI of the task. Further affected CIs live in task_ci, impacted services/CIs in task_cmdb_ci_service. |
| `business_service` | Service | reference | `cmdb_ci_service` | instance | Service the task relates to (form label: Service). |
| `service_offering` | Service offering | reference | `service_offering` | instance | Service offering the task relates to. |
| `company` | Company | reference | `core_company` | instance | Company the task is for. |
| `location` | Location | reference | `cmn_location` | instance | Location the task relates to. |
| `parent` | Parent | reference | `task` | instance | Parent task in a generic task hierarchy. |
| `work_notes` | Work notes | journal_input |  | instance | Input for internal notes visible to itil users. Text is stored as journal entries in sys_journal_field, not as a column value. |
| `comments` | Additional comments | journal_input |  | instance | Input for customer-visible comments. Stored in sys_journal_field, not as a column value. |
| `work_notes_list` | Work notes list | glide_list | `sys_user` | instance | Users notified when work notes are added. |
| `watch_list` | Watch list | glide_list | `sys_user` | instance | Users notified of updates (email/SMS); by default only incident, change and catalog use it. |
| `comments_and_work_notes` | Comments and Work notes | journal_list |  | instance | Read-only combined journal view of comments and work notes. |
| `approval_history` | Approval history | journal |  | instance | History of approvals for the record. |
| `approval` | Approval | string (choice) |  | instance | Approval status of the task (choice: not requested, requested, approved, rejected style). |
| `due_date` | Due date | glide_date_time |  | instance | When the task is due. |
| `expected_start` | Expected start | glide_date_time |  | instance | Expected start of work. |
| `work_start` | Actual start | glide_date_time |  | instance | Actual start of work. |
| `work_end` | Actual end | glide_date_time |  | instance | Actual end of work. |
| `follow_up` | Follow up | glide_date_time |  | instance | Date for follow-up. |
| `sla_due` | SLA due | due_date |  | instance | Deadline from the SLA that breaches first. |
| `made_sla` | Made SLA | boolean |  | instance | Whether the task met its SLA. |
| `escalation` | Escalation | integer (choice) |  | instance | Escalation level driven by SLAs: Normal, Moderate, High, Overdue. |
| `time_worked` | Time worked | timer |  | instance | Timer of how long the record was open in the form. |
| `contact_type` | Contact type | string (choice) |  | instance | How the task was raised (phone, email, self-service...). |
| `correlation_id` | Correlation ID | string |  | instance | Identifier of the task in an external system. |
| `correlation_display` | Correlation display | string |  | instance | Display label for the correlation ID. |
| `upon_approval` | Upon approval | string (choice) |  | instance | What happens when approved (proceed / do nothing). |
| `upon_reject` | Upon reject | string (choice) |  | instance | What happens when rejected (cancel / go to). |
| `knowledge` | Knowledge | boolean |  | instance | Marks that a knowledge article is to be or was created from the task. |
| `reassignment_count` | Reassignment count | integer |  | instance | Number of reassignments. |
| `group_list` | Group list | glide_list | `sys_user_group` | instance | Additional groups on the task. |
| `additional_assignee_list` | Additional assignee list | glide_list | `sys_user` | instance | Additional assigned users. |
| `business_duration` | Business duration | glide_duration |  | instance | Elapsed business time open. |
| `calendar_duration` | Duration | glide_duration |  | instance | Elapsed calendar time open. |
| `order` | Order | integer |  | instance | Sort order of the task. |
| `delivery_plan` | Delivery plan | reference | `sc_cat_item_delivery_plan` | instance | Execution plan of the task. |
| `delivery_task` | Delivery task | reference | `sc_cat_item_delivery_task` | instance | Execution plan task. |
| `activity_due` | Activity due | due_date |  | instance | Due time of the current activity. |
| `approval_set` | Approval set | glide_date_time |  | instance | When approval was last set. |
| `user_input` | User input | user_input |  | instance | Workflow user-input storage. |
| `wf_activity` | Workflow activity | reference | `wf_activity` | instance, inactive | Workflow activity that created the task. |
| `rejection_goto` | Rejection goto | reference | `task` | instance, inactive | Task to go to on rejection. |
| `route_reason` | Transfer reason | integer (choice) |  | instance | Reason code for routing. |
| `contract` | Contract | reference | `ast_contract` | instance | Contract linked to the incident. |
| `task_effective_number` | Effective number | string |  | instance | Effective number used in universal request handling. |
| `universal_request` | Universal Request | reference | `task` | instance | Universal request the incident belongs to. |
| `skills` | Skills | glide_list | `cmn_skill` | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Skills (cmn_skill) needed to work this task. Skill-based routing and assignment rules compare them with the skills of candidate agents, so fill it with the minimum skill set, not nice-to-haves. Edited on the task form or set by routing rules and templates. Added by Skills Management; absent on instances without it. |
| `sn_esign_document` | E-signature document | reference | `sys_attachment` | instance, plugin: [E-Signature](../plugins/hr-service-delivery.md) | Attachment that has to be signed. |
| `sn_esign_esignature_configuration` | E-signature template | reference | `sn_esign_configuration` | instance, plugin: [E-Signature](../plugins/hr-service-delivery.md) | E-signature template used for the task. |
| `sn_hr_le_activity` | Activity | reference | `sn_hr_le_activity_base` | instance, plugin: [Human Resources: Lifecycle Events](../plugins/hr-service-delivery.md) | Lifecycle event activity that created the task. |
| `cmdb_ci_business_app` | Business Application | reference | `cmdb_ci_business_app` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Business application the task is about. Several per task are kept in task_cmdb_ci_business_app. |

## Inherited columns available on `task`

These come from parent classes (or are platform system fields) and can be queried directly on `task`.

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

### Choice values for `task.short_description`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Issue with a web page` | Issue with a web page |
| `Issue with email` | Issue with email |
| `Issue with networking` | Issue with networking |
| `New employee hire` | New employee hire |
| `Request for a Blackberry` | Request for a Blackberry |
| `Request for a new service` | Request for a new service |
| `Request for help` | Request for help |
| `Request for new or upgraded hardware` | Request for new or upgraded hardware |
| `Request for new or upgraded software` | Request for new or upgraded software |
| `Reset my password` | Reset my password |

### Choice values for `task.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `-5` | Pending |
| `1` | Open |
| `2` | Work in Progress |
| `3` | Closed Complete |
| `4` | Closed Incomplete |
| `7` | Closed Skipped |

### Choice values for `task.priority`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Moderate |
| `4` | 4 - Low |
| `5` | 5 - Planning |

### Choice values for `task.impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - High |
| `2` | 2 - Medium |
| `3` | 3 - Low |

### Choice values for `task.urgency`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - High |
| `2` | 2 - Medium |
| `3` | 3 - Low |

### Choice values for `task.approval`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `not requested` | Not Yet Requested |
| `requested` | Requested |
| `approved` | Approved |
| `rejected` | Rejected |

### Choice values for `task.escalation`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Normal |
| `1` | Moderate |
| `2` | High |
| `3` | Overdue |

### Choice values for `task.contact_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `email` | Email |
| `phone` | Phone |
| `self-service` | Self-service |
| `virtual_agent` | Virtual Agent |
| `walk-in` | Walk-in |

### Choice values for `task.upon_approval`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `proceed` | Proceed to Next Task |
| `do_nothing` | Wait for a User to Close this task |

### Choice values for `task.upon_reject`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `cancel` | Cancel all future Tasks |
| `goto` | Go to a previous Task |

### Choice values for `task.route_reason`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Transfer with Resolution |
| `2` | Transfer without Resolution |

## Outgoing references from `task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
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

## Incoming references (tables that point at `task` or its parents)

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

- `task_ci` — via task_ci.task -> task; task_ci.ci_item -> cmdb_ci. Affected CIs of a task
- `task_cmdb_ci_service` — via task_cmdb_ci_service.task -> task. Impacted services/CIs of a task
- `sys_journal_field` — via sys_journal_field.element_id = task.sys_id. Stored work notes / comments text
- `cmdb_ci` — via task.cmdb_ci -> cmdb_ci. Primary CI
- `sys_user` — via task.assigned_to / opened_by / closed_by. People

## Notes for models

- task is the parent of incident, problem, change_request, change_task, incident_task, sc_request, sc_req_item, sc_task and many more. Querying task returns ALL of them; filter on sys_class_name for one kind. Records are never created directly on task.
- Number prefixes (default numbering, customisable): INC incident, PRB problem, CHG change_request, CTASK change_task, REQ sc_request, RITM sc_req_item, SCTASK sc_task. Docs name only incident/problem/change as numbered tables; the other prefixes are inferred from platform knowledge.
- state is an integer whose meaning is per child table. Base choices: Open 1, Work in Progress 2, Closed Complete 3, Closed Incomplete 4. Incident overrides them and also has the legacy incident_state; change_request uses negative values for active states; sm4e request tasks have Draft/Pending/Assigned/Accepted/WIP/Closed Complete/Closed Incomplete/Canceled.
- priority is calculated from impact and urgency by Data Lookup rules (default matrix: 1/1 -> 1 Critical; 1/2 and 2/1 -> 2 High; 1/3, 2/2, 3/1 -> 3 Moderate; the rest -> 4 Low). Priority 5 Planning is not produced by the lookup. Do not write priority directly unless the lookup UI policy was removed.
- work_notes, comments and approval_history are journal fields: the text is stored as entries in sys_journal_field keyed by the task sys_id, not as a plain column value. comments_and_work_notes is a read-only combined view.
- cmdb_ci is ONE primary CI. Affected CIs are rows in task_ci (task, ci_item); impacted services/CIs are rows in task_cmdb_ci_service (many-to-many task <-> cmdb_ci); service offerings in task_service_offering; business applications in task_cmdb_ci_business_app.
- display_field is number, not short_description.
- The task hierarchy is stored as one flat physical table (table per hierarchy) on MySQL, so querying task is not a multi-table join.
- assignment_group here is the group working the task; on cmdb_ci a column with the same name means approval group. Do not confuse them.
- Columns confirmed only by the CData listing are marked crosscheck; some types (choice vs string, glide_duration) are our choice. A department or cost column on task was not confirmed by any source and is deliberately omitted.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_ImportantTaskTableFields.html
- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTable.html
- https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTableFlattening.html
- https://www.servicenow.com/docs/r/platform-administration/c_BPForStateFieldChoiceValues.html
- https://www.servicenow.com/docs/r/platform-administration/c_IntValsForDfltChoiceList.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/def-prio-lookup-rules.html
- https://cdn.cdata.com/help/BNN/cis/pg_table-task.htm
