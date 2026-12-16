---
table: incident
label: "Incident"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/c_IncidentManagementStateModel.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/def-prio-lookup-rules.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/r_CategorizingIncidents.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/resolve-and-close-an-incident.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/copy-incident-or-create-child-incident.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/track-ci.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/parent-child-state-sync.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
  - https://www.servicenow.com/docs/r/platform-administration/c_BPForStateFieldChoiceValues.html
  - https://www.servicenow.com/docs/r/platform-administration/c_IntValsForDfltChoiceList.html
  - https://cdn.cdata.com/help/BNN/cis/pg_table-incident.htm
---

# Incident [`incident`]

**TL;DR:** One record per unplanned interruption or degradation of an IT service; use for break/fix tracking with caller, priority and resolution data.

- Table name: `incident`  |  Label: Incident  |  Release: Brazil
- Class chain: `incident` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `incident`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `caller_id` | Caller | reference | `sys_user` | instance | User on whose behalf the incident is raised. |
| `category` | Category | string (choice) |  | instance | Classification of the incident. Base values listed; admins can add more. |
| `subcategory` | Subcategory | string (choice) |  | instance | Finer classification depending on category. Base pairs: Inquiry/Help: Antivirus, Email, Internal Application; Software: Email, Operating System; Hardware: CPU, Disk, Keyboard, Memory, Monitor, Mouse; Network: DHCP, DNS, IP Address, VPN, Wireless; Database: DB2, MS SQL Server, Oracle. |
| `incident_state` | Incident state | integer (choice) |  | instance | Legacy lifecycle field that drives active and state rules (not the reverse). Documented values: Active 2, Resolved 6, Closed 7; values >= 7 are inactive. New 1, On Hold 3, Canceled 8 are inferred. |
| `severity` | Severity | integer (choice) |  | instance | Severity of the incident (1 High, 2 Medium, 3 Low by common default; values not in sources). |
| `hold_reason` | On hold reason | integer (choice) |  | instance | Why the incident is On Hold. Documented labels: Awaiting Caller, Awaiting Change, Awaiting Problem, Awaiting Vendor; integer values are not in sources. |
| `problem_id` | Problem | reference | `problem` | instance, plugin: [SOW ITSM Advanced Applications](../plugins/itsm-applications.md) | The problem record this incident is linked to (Problem on the form), the main incident-to-problem link. Filled when an agent picks a problem on the incident, or when incidents are added through the problem's Incidents related list (verified on the instance: all added incidents got problem_id, none got parent). Use it, not parent, to find the incidents of a problem. |
| `rfc` | Change Request | reference | `change_request` | instance, plugin: [SOW ITSM Advanced Applications](../plugins/itsm-applications.md) | Change request raised to fix this incident (Change Request on the form). Create Normal Change on the incident fills it (verified: INC0008111 to CHG0030002). One change per incident; for the reverse direction read the change's own links. |
| `caused_by` | Caused by Change | reference | `change_request` | instance, plugin: [SOW ITSM Advanced Applications](../plugins/itsm-applications.md) | Change request that caused this incident (Caused by Change on the form). Entered by hand by the agent after root-cause work; no automation fills it (verified: set to CHG0040018 on INC0000014). Different from rfc, which is the change that fixes it. |
| `parent_incident` | Parent Incident | reference | `incident` | instance | Parent of this child incident; the child follows the parent state in most cases. |
| `child_incidents` | Child Incidents | integer |  | instance | Count of child incidents. |
| `close_code` | Resolution code | string (choice) |  | instance | Category of resolution (form label Resolution code). Only 'Resolved - No response from caller' is documented (set by auto-resolve); other choices are instance-defined. |
| `resolved_by` | Resolved by | reference | `sys_user` | instance | User who resolved the incident. |
| `resolved_at` | Resolved | glide_date_time |  | instance | When the incident was resolved. |
| `reopen_count` | Reopen count | integer |  | instance | How many times the incident was reopened. |
| `reopened_by` | Last reopened by | reference | `sys_user` | instance | User who last reopened the incident. |
| `reopened_time` | Last reopened at | glide_date_time |  | instance | When the incident was last reopened. |
| `business_impact` | Business impact | string |  | instance | Free-text business impact. |
| `cause` | Probable cause | string |  | instance | Recorded cause of the incident. |
| `notify` | Notify | integer (choice) |  | instance | Notification preference; values not in sources. |
| `origin_table` | Origin table | table_name |  | instance | Table of the record the incident was created from (e.g. an interaction). |
| `origin_id` | Origin | document_id |  | instance | sys_id of the record the incident was created from. |
| `calendar_stc` | Resolve time | integer |  | instance | Seconds from open to resolve (calendar). |
| `business_stc` | Business resolve time | integer |  | instance | Business seconds from open to resolve. |
| `actions_taken` | Actions taken | journal_input |  | instance, plugin: [Major Incident Management](../plugins/major-incident-management.md) | Log of updates on the major incident. Journal text is kept in sys_journal_field. |
| `lessons_learned` | Findings | html |  | instance, plugin: [Major Incident Management](../plugins/major-incident-management.md) | Findings for the review after a major incident, as HTML. |
| `major_incident_state` | Major incident state | string (choice) |  | instance, plugin: [Major Incident Management](../plugins/major-incident-management.md) | Step in the major incident process. Use accepted to list real major incidents; empty means ordinary. |
| `overview` | Overview | html |  | instance, plugin: [Major Incident Management](../plugins/major-incident-management.md) | Overview text for the major incident, as HTML. |
| `promoted_by` | Promoted by | reference | `sys_user` | instance, plugin: [Major Incident Management](../plugins/major-incident-management.md) | Person who turned it into a major incident. |
| `promoted_on` | Promoted | glide_date_time |  | instance, plugin: [Major Incident Management](../plugins/major-incident-management.md) | When it became a major incident. |
| `proposed_by` | Proposed by | reference | `sys_user` | instance, plugin: [Major Incident Management](../plugins/major-incident-management.md) | Person who suggested it as a candidate. |
| `proposed_on` | Proposed | glide_date_time |  | instance, plugin: [Major Incident Management](../plugins/major-incident-management.md) | When it was suggested as a candidate. |
| `timeline` | Timeline | html |  | instance, plugin: [Major Incident Management](../plugins/major-incident-management.md) | Course of events of the major incident, as HTML. |
| `trigger_rule` | Trigger Rule | reference | `major_incident_trigger_rule` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Major incident rule that matched this incident. Empty if none did. |

## Inherited columns available on `incident`

These come from parent classes (or are platform system fields) and can be queried directly on `incident`.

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

### Choice values for `incident.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `access` | Access & Password |
| `cloud_services` | Cloud Services |
| `collaboration_tools` | Collaboration Tools |
| `database` | Database |
| `hardware` | Hardware |
| `inquiry` | Inquiry |
| `internal_applications` | Internal Applications |
| `network` | Network |
| `performance` | Performance |
| `security` | Security |
| `service_requests` | Service Requests |
| `software` | Software |
| `vendor_outage` | Vendor/System Outage |

### Choice values for `incident.incident_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | New |
| `2` | In Progress |
| `3` | On Hold |
| `6` | Resolved |
| `7` | Closed |
| `8` | Canceled |

### Choice values for `incident.severity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - High |
| `2` | 2 - Medium |
| `3` | 3 - Low |

### Choice values for `incident.hold_reason`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Awaiting Caller |
| `5` | Awaiting Change |
| `3` | Awaiting Problem |
| `4` | Awaiting Vendor |

### Choice values for `incident.close_code`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Duplicate` | Duplicate |
| `Known error` | Known error |
| `Resolved by caller` | Resolved – Fixed by Caller |
| `Resolved by problem` | Resolved – Fixed by Problem |
| `Resolved – Fixed by Vendor` | Resolved – Fixed by Vendor |
| `Resolved – Fixed Without Action` | Resolved – Fixed Without Action |
| `Resolved – Permanent Fix Applied` | Resolved – Permanent Fix Applied |
| `Workaround provided` | Resolved – Workaround Applied |
| `Resolved - No response from caller` | Resolved – No response from caller |
| `Not Resolved – Not Reproducible` | Not Resolved – Not Reproducible |
| `Not Resolved – Problem Raised` | Not Resolved – Problem Raised |

### Choice values for `incident.notify`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Do Not Notify |
| `2` | Send Email |
| `3` | Telephone |

### Choice values for `incident.major_incident_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `proposed` | Proposed |
| `accepted` | Accepted |
| `rejected` | Rejected |
| `canceled` | Canceled |

## Outgoing references from `incident` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `caller_id` | `sys_user` | `caller_id.name` |
| `problem_id` | `problem` | `problem_id.number` |
| `rfc` | `change_request` | `rfc.number` |
| `caused_by` | `change_request` | `caused_by.number` |
| `parent_incident` | `incident` | `parent_incident.number` |
| `resolved_by` | `sys_user` | `resolved_by.name` |
| `reopened_by` | `sys_user` | `reopened_by.name` |
| `promoted_by` | `sys_user` | `promoted_by.name` |
| `proposed_by` | `sys_user` | `proposed_by.name` |
| `trigger_rule` | `major_incident_trigger_rule` | `trigger_rule.?` |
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

## Incoming references (tables that point at `incident` or its parents)

| From table | Column | Points at |
|---|---|---|
| `incident` | `parent_incident` | `incident` |
| `incident_alert` | `source_incident` | `incident` |
| `incident_task` | `incident` | `incident` |
| `sn_customerservice_case` | `incident` | `incident` |
| `sn_si_incident` | `incident` | `incident` |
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

- `problem` — via incident.problem_id -> problem. Root-cause record
- `change_request` — via incident.rfc / caused_by -> change_request. Change links
- `incident_task` — via incident_task.incident -> incident. Child work items
- `task_ci` — via task_ci.task -> incident. Affected CIs
- `task_cmdb_ci_service` — via task_cmdb_ci_service.task -> incident. Impacted services
- `sys_user` — via incident.caller_id. Caller

## Notes for models

- Number prefix INC. Extends task; impact, urgency, priority, assignment_group, cmdb_ci, work_notes etc. are inherited, not repeated here.
- State model: incident has BOTH state (task column) and incident_state (legacy). Docs say changes to incident_state drive active and related rules. Docs confirm Resolved=6, Closed=7, Active=2 and that values >= 7 are inactive. New=1, On Hold=3, Canceled=8 are the usual base values but not given numerically in the Brazil pages (inferred); lifecycle names New, In Progress, On Hold, Resolved, Closed, Canceled are documented. Use one of the two columns consistently.
- On Hold needs hold_reason: Awaiting Caller, Awaiting Change, Awaiting Problem, Awaiting Vendor. Awaiting Caller makes comments mandatory; after the configured number of unanswered attempts (default 3) the incident auto-resolves with resolution code 'Resolved - No response from caller'.
- Resolved incidents auto-close after glide.ui.autoclose.time business days. Resolving needs resolution code and notes (close_code, close_notes).
- priority = lookup(impact, urgency). Impact/urgency: 1 High, 2 Medium, 3 Low. Priority: 1 Critical, 2 High, 3 Moderate, 4 Low (5 Planning exists as a choice).
- Parent/child: a child follows the parent's state (In Progress, On Hold except Awaiting Caller, Resolved); Closed is NOT propagated. An ITIL user reopening a parent reopens children. Copy Incident / Create Child Incident copies category, subcategory, business service, CI, impact, urgency, assignment group, descriptions, problem, change request, caused-by, location, company and parent.
- Affected CIs are task_ci rows, not incident columns; cmdb_ci is the single primary CI. Incident tasks (incident_task) are separate child records for other groups.
- On closed/canceled incidents only admins can edit subcategory, service, description, contact type, watch lists, parent, problem, change request, caused-by, resolved by/at, reassignment count.
- Most incident column names come from the CData listing plus docs form labels (close_code = 'Resolution code'). hold_reason and notify integer values were not found in sources.
- ITSM apps: incident.problem_id, incident.rfc and incident.caused_by were missing on the checked Brazil PDI at first (the ITSM - Foundation app showed 'Installation blocked'). They appeared after installing SOW ITSM Advanced Applications (sn_sow_itsm_adv_ct 9.4.2), whose required apps include Problem Management, Change Management and Major Incident Management. Their sys_package is the generic 'Global', so which of those apps adds them is not recorded; they are tagged plugin 'SOW ITSM Advanced Applications'. The same install added the legacy problem_state choices 1 Open, 2 Known Error, 3 Pending Change, 4 Closed/Resolved. task_rel_task was still absent.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/incident-management/c_IncidentManagementStateModel.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/def-prio-lookup-rules.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/r_CategorizingIncidents.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/resolve-and-close-an-incident.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/copy-incident-or-create-child-incident.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/track-ci.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/parent-child-state-sync.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
- https://www.servicenow.com/docs/r/platform-administration/c_BPForStateFieldChoiceValues.html
- https://www.servicenow.com/docs/r/platform-administration/c_IntValsForDfltChoiceList.html
- https://cdn.cdata.com/help/BNN/cis/pg_table-incident.htm
