---
table: problem
label: "Problem"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-form.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/legacy-problem-form.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/understanding-state-mgmt-transitions.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/map-problem-state.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multiple-incidents-to-problem.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multi-change-req-to-prob.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multiple-cis-to-problem.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/sync-btwn-inci-prob.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-mgmt-properties.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/create-known-error-from-problem.html
---

# Problem [`problem`]

**TL;DR:** The underlying cause of one or more incidents. A problem coordinator investigates root cause, records workaround and fix, and links the incidents, changes and CIs affected.

- Table name: `problem`  |  Label: Problem  |  Release: Brazil
- Class chain: `problem` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `problem`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `first_reported_by_task` | Origin task | reference | `task` | instance | Task (often the originating incident) that first identified this problem. |
| `category` | Category | string (choice) |  | instance | Kind of problem, for example software or hardware; the subcategory depends on it. Categories are configurable. |
| `subcategory` | Subcategory | string (choice) |  | instance | Finer classification chosen after the category. |
| `state` | State | integer (choice) |  | instance | Lifecycle state. New model: 101 New, 104 Fix in Progress, 107 Closed documented; Assess, Root Cause Analysis, Resolved values inferred. Legacy: 1 Open, 2 Known Error, 3 Pending Change, 4 Closed/Resolved. Overrides task.state. |
| `problem_state` | Problem state | integer (choice) |  | instance | Legacy status column on older releases; superseded by state in the documented model. |
| `resolution_code` | Resolution code | string (choice) |  | instance | Why the problem was resolved or closed: fix applied, risk accepted, or duplicate. Only in the new state model. |
| `duplicate_of` | Duplicate of | reference | `problem` | instance | Problem this one duplicates when resolution_code is Duplicate; related records are moved to it. |
| `known_error` | Known error | boolean |  | instance | Flag marking the problem as a known error (root cause known, workaround available). Legacy states also encode this. |
| `major_problem` | Major problem | boolean |  | instance | Marks a problem needing special attention and review. |
| `rfc` | Change request | reference | `change_request` | instance | Single change request linked to the problem (form label Change Request). Create Normal Change / Create Emergency Change on the problem fill it (verified on the instance). |
| `related_incidents` | Related Incidents | integer |  | instance | Count of incidents linked to the problem (not a link; incidents point here via incident.problem_id). |
| `primary_known_error_article` | Primary Known Error article | reference | `kb_template_known_error_article` | instance | Main known error article for the problem; Create Known Error Article fills it (verified on the instance). While it is empty the Create Known Error Article link appears. (Docs/older name: `known_error_article`.) |
| `workaround` | Workaround | html |  | instance | Temporary way around the problem; shared with incidents through Communicate Workaround. |
| `workaround_communicated_by` | Workaround communicated by | reference | `sys_user` | instance | User who communicated the workaround to incidents. |
| `workaround_communicated_at` | Workaround communicated | glide_date_time |  | instance | When the workaround was communicated. |
| `cause_notes` | Cause notes | html |  | instance | Narrative on what caused the problem (root cause). |
| `fix_notes` | Fix notes | html |  | instance | How the problem was fixed; shared with incidents through Communicate Fix. |
| `fix_communicated_by` | Fix communicated by | reference | `sys_user` | instance | User who communicated the fix to incidents. |
| `fix_communicated_at` | Fix communicated | glide_date_time |  | instance | When the fix was communicated. |
| `fix_by` | Fix by | reference | `sys_user` | instance | User who started the fix (read-only). |
| `fix_at` | Fix | glide_date_time |  | instance | When the fix was started (read-only). |
| `confirmed_by` | Confirmed by | reference | `sys_user` | instance | User who confirmed the problem is valid and needs resolution (new state model). |
| `confirmed_at` | Confirmed | glide_date_time |  | instance | When the problem was confirmed. |
| `resolved_by` | Resolved by | reference | `sys_user` | instance | User who resolved the problem (new state model). |
| `resolved_at` | Resolved | glide_date_time |  | instance | When the problem was resolved. |
| `review_outcome` | Major problem review notes | string |  | instance | Review result and lessons learned for a major problem. |
| `reopen_count` | Reopen count | integer |  | instance | Number of re-analyses; not shown in the docs. |
| `prb_model` | Model | reference | `prb_model` | instance |  |
| `reopened_at` | Last reopened at | glide_date_time |  | instance |  |
| `reopened_by` | Last reopened by | reference | `sys_user` | instance |  |
| `workaround_applied` | Workaround applied | boolean |  | instance |  |

## Inherited columns available on `problem`

These come from parent classes (or are platform system fields) and can be queried directly on `problem`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `number` | string |  | `task` |
| `short_description` | string |  | `task` |
| `description` | string |  | `task` |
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

### Choice values for `problem.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `software` | Software |
| `hardware` | Hardware |
| `network` | Network |
| `database` | Database |

### Choice values for `problem.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `101` | New |
| `102` | Assess |
| `103` | Root Cause Analysis |
| `104` | Fix in Progress |
| `106` | Resolved |
| `107` | Closed |

### Choice values for `problem.problem_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label | Added by |
|---|---|---|
| `1` | Open | [SOW ITSM Advanced Applications](../plugins/itsm-applications.md) |
| `101` | New | base |
| `102` | Assess | base |
| `3` | Pending Change | [SOW ITSM Advanced Applications](../plugins/itsm-applications.md) |
| `103` | Root Cause Analysis | base |
| `2` | Known Error | [SOW ITSM Advanced Applications](../plugins/itsm-applications.md) |
| `104` | Fix in Progress | base |
| `4` | Closed/Resolved | [SOW ITSM Advanced Applications](../plugins/itsm-applications.md) |
| `106` | Resolved | base |
| `107` | Closed | base |

### Choice values for `problem.resolution_code`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `fix_applied` | Fix Applied |
| `risk_accepted` | Risk Accepted |
| `canceled` | Canceled |
| `duplicate` | Duplicate |

## Outgoing references from `problem` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `first_reported_by_task` | `task` | `first_reported_by_task.number` |
| `duplicate_of` | `problem` | `duplicate_of.number` |
| `rfc` | `change_request` | `rfc.number` |
| `primary_known_error_article` | `kb_template_known_error_article` | `primary_known_error_article.display_number` |
| `workaround_communicated_by` | `sys_user` | `workaround_communicated_by.name` |
| `fix_communicated_by` | `sys_user` | `fix_communicated_by.name` |
| `fix_by` | `sys_user` | `fix_by.name` |
| `confirmed_by` | `sys_user` | `confirmed_by.name` |
| `resolved_by` | `sys_user` | `resolved_by.name` |
| `prb_model` | `prb_model` | `prb_model.?` |
| `reopened_by` | `sys_user` | `reopened_by.name` |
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

## Incoming references (tables that point at `problem` or its parents)

| From table | Column | Points at |
|---|---|---|
| `incident` | `problem_id` | `problem` |
| `problem` | `duplicate_of` | `problem` |
| `problem_task` | `problem` | `problem` |
| `sn_customerservice_case` | `problem` | `problem` |
| `sn_si_incident` | `problem` | `problem` |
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

- `incident` — via incident.problem_id -> problem. Incidents caused by this problem (many incidents, one problem each)
- `problem_task` — via problem_task.problem -> problem. Investigation and general tasks
- `change_request` — via problem.rfc -> change_request (single); change_request.parent -> problem (multi, 'Change Requests' related list). Changes implementing the fix
- `task` — via problem.first_reported_by_task -> task. Task that first identified the problem
- `kb_knowledge` — via kb_knowledge.source -> problem; problem.known_error_article -> kb_knowledge. Known error and knowledge articles
- `task_ci` — via task_ci.task -> problem. Affected CIs related list
- `task_cmdb_ci_service` — via task_cmdb_ci_service.task -> problem. Impacted Services/CIs related list
- `sys_user` — via resolved_by, confirmed_by, fix_by, fix_communicated_by, workaround_communicated_by. People who performed the steps

## Notes for models

- Number prefix PRB is the usual default, stated in task.json; the Problem pages in the Brazil docs never show a prefix. Extends task: CI, business service, service offering, impact, urgency, priority, assignment group, assigned to, short_description, description, work notes, opened by/at are inherited.
- Incident -> problem: the link lives on the INCIDENT as incident.problem_id (single reference). One incident has at most one problem; one problem has many incidents. The 'Incidents' related list on a problem (Add / Add Selected / Add All) just sets incident.problem_id on the chosen rows (verified on the checked instance: 73 incidents added to PRB0040001 this way all had problem_id set and none had parent set). The docs confirm the column name through the property problem.duplicate.records_to_move (default incident.problem_id, sn_customerservice_case.problem, problem_task.problem). Count incidents with a query on incident where problem_id = <problem sys_id>; do not look for a list on problem.
- Problem -> change: (1) problem.rfc is a single change-request reference (form label 'Change Request'). Verified on the checked instance: 'Create Normal Change' on PRB0040001 created CHG0030001 and set problem.rfc; it did NOT set change_request.parent (no change has parent = PRB0040001). 4 problems had rfc set at that point. (2) The 'Change Requests' related list writes change_request.parent = the problem (many changes). Verified on the checked instance: CHG0030002 added to PRB0040001 through that list was returned by change_request_list filtered on parent.number=PRB0040001. The list does not show problem.rfc (CHG0030001, held in PRB0040001's rfc, does not appear in it). This matches the property problem.fix.records, which defaults to change_request.parent. Both mechanisms are verified in data and neither covers the other: read problem.rfc first, then change_request.parent. No separate link table exists on the instance.
- first_reported_by_task (form label 'Origin task') points at the TASK that first identified the problem, usually the incident it was created from. It is a reference to task, so it can hold any task class; it is not the same as incident.problem_id and a problem can have many incidents while only one origin task.
- Creating a problem from an incident copies the attributes listed in property com.snc.problem.create_from_incident.attributes (default: number, description, short_description, cmdb_ci, impact, urgency, priority, company, sys_domain, business_service, category, subcategory).
- CIs: the single primary CI is the inherited task.cmdb_ci ('Configuration item'). Multiple CIs go into the 'Affected CIs' related list, and 'Impacted Services/CIs' is a second related list. These are task-to-CI link tables (see task_ci and task_cmdb_ci_service); do not store several CIs on cmdb_ci.
- STATE MODEL, two worlds. New model (instances new from Madrid, plugin com.snc.best_practice.problem.madrid.state_model): New 101, Assess, Root Cause Analysis, Fix in Progress 104, Resolved, Closed 107. The docs give integer values only for 101, 104 and 107 (state mapping page); 102 Assess, 103 Root Cause Analysis and 106 Resolved are labels documented but values inferred. Legacy model (upgraded instances): 1 Open, 2 Known Error, 3 Pending Change, 4 Closed/Resolved. Migration maps 1->101, 2->107 (closed as risk accepted), 3->104, 4->107 (closed as fix applied). Always check the instance's sys_choice for problem.state.
- Closed states differ by resolution_code, not by state value: Closed/Resolved with Fix Applied, Risk Accepted or Duplicate (a cancel action also exists). property problem.acceptrisk.move_to_closed decides whether Accept Risk ends in Resolved or Closed. Re-analyze moves a closed problem back to Root Cause Analysis.
- problem_state: older platform releases kept a separate legacy status column of that name. The Brazil docs only talk about the single 'State' field, so problem_state is listed as inferred; prefer state.
- Known error: in the legacy model it is a STATE value (2 - Known Error, workaround exists and no fix is planned) and a known_error boolean flag is commonly present (inferred). In the new model there is no Known Error state; instead a known error ARTICLE is created from the problem (Create Known Error Article related link) and stored in kb_knowledge (concrete table kb_template_known_error_article, knowledge base 'Known Error'). The article points back via kb_knowledge.source = the problem; the problem points at its main article via the 'Primary Known Error article' field (problem.primary_known_error_article, verified on the instance). The link only shows while that field is empty. Verified on the checked instance: Create Known Error Article on PRB0040001 created KB0010001, set primary_known_error_article and set kb_knowledge.source = PRB0040001.
- Workaround and fix: Communicate Workaround copies problem.workaround into every related open incident (work notes / additional comments), Communicate Fix copies fix_notes into incident work notes or additional comments. Notifications go to the incident's assigned user and work notes list (and caller). The fix_communicated_* / workaround_communicated_* columns are inferred audit stamps for these actions; the docs describe the actions only.
- When a problem is Resolved/Closed with Fix Applied, incidents that are On Hold with hold reason 'Awaiting Problem' are set to Resolved with resolution code 'Resolved by problem' (State Model plugin). With Risk Accepted the risk reason is copied to the incident work notes and the assignee is notified instead. Legacy (Jakarta-London) had a Resolve Incidents UI action doing the same for On Hold / Awaiting Problem incidents.
- Closing or canceling a problem cancels its open problem tasks when problem.closed.cancel_open_tasks is true (default). Marking a problem duplicate moves related incidents, cases and problem tasks to the surviving problem (problem.duplicate.records_to_move).
- Major problem: check box that flags a problem for review; setting it makes work notes mandatory and exposes a review outcome field (Closure Information) or Major problem review (Resolution Information, Madrid). Added only by the Jakarta best practice plugin or later.
- Priority is derived from impact and urgency by data lookup table dl_problem_priority: High/High = 1 Critical ... Low/Low = 5 Planning. Priority is read-only on the form.
- ITSM apps: incident.problem_id, incident.rfc and incident.caused_by were missing on the checked Brazil PDI at first (the ITSM - Foundation app showed 'Installation blocked'). They appeared after installing SOW ITSM Advanced Applications (sn_sow_itsm_adv_ct 9.4.2), whose required apps include Problem Management, Change Management and Major Incident Management. Their sys_package is the generic 'Global', so which of those apps adds them is not recorded; they are tagged plugin 'SOW ITSM Advanced Applications'. The same install added the legacy problem_state choices 1 Open, 2 Known Error, 3 Pending Change, 4 Closed/Resolved. task_rel_task was still absent.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-form.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/legacy-problem-form.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/understanding-state-mgmt-transitions.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/map-problem-state.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multiple-incidents-to-problem.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multi-change-req-to-prob.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multiple-cis-to-problem.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/sync-btwn-inci-prob.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-mgmt-properties.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/create-known-error-from-problem.html
