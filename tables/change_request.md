---
table: change_request
label: "Change Request"
extends: task
ancestors: [task]
group: task
display_field: number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/change-management/c_ChangeStateModel.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/change-types.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/t_ProcessAChangeRequest.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/c_AffectedCIsAndImpactedServices.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/change-model-attributes.html
  - https://cdn.cdata.com/help/BNN/cis/pg_table-changerequest.htm
---

# Change Request [`change_request`]

**TL;DR:** A request to add, modify or remove something in the environment, typed normal/standard/emergency and driven by the change state model.

- Table name: `change_request`  |  Label: Change Request  |  Release: Brazil
- Class chain: `change_request` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `change_request`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `type` | Type | string (choice) |  | instance | Change type: normal, standard or emergency; sets the state path and approvals. Changeable only in New with no approvals. Stored values assumed lower-case; docs give only the names. |
| `state` | State | integer (choice) |  | instance | Overrides task.state with the change state model; active states are negative. Normal uses all; Standard goes New -> Scheduled; Emergency goes to Authorize. Cancel is disabled in Review. |
| `phase` | Phase | string (choice) |  | instance | Process phase of the change. |
| `phase_state` | Phase state | string (choice) |  | instance | State within the phase. |
| `risk` | Risk | integer (choice) |  | instance | Risk level, set manually or by the risk calculator (highest engine result wins). Integer values not in sources. |
| `category` | Category | string (choice) |  | instance | Change category. |
| `start_date` | Planned start date | glide_date_time |  | instance | Planned start of the change window. |
| `end_date` | Planned end date | glide_date_time |  | instance | Planned end of the change window. |
| `requested_by` | Requested by | reference | `sys_user` | instance | User requesting the change. |
| `requested_by_date` | Requested by date | glide_date_time |  | instance | Date by which the change is requested. |
| `reason` | Reason | string (choice) |  | instance | Reason for the change. |
| `justification` | Justification | string |  | instance | Why the change is needed (shown to approvers). |
| `implementation_plan` | Implementation plan | string |  | instance | Steps to implement. |
| `backout_plan` | Backout plan | string |  | instance | How to roll back. |
| `test_plan` | Test plan | string |  | instance | How the change is verified. |
| `change_plan` | Change plan | string |  | instance | Overall change plan. |
| `risk_impact_analysis` | Risk and impact analysis | string |  | instance | Free-text risk/impact analysis. |
| `conflict_status` | Conflict status | string (choice) |  | instance | Result of conflict detection. |
| `conflict_last_run` | Conflict last run | glide_date_time |  | instance | When conflict detection last ran. |
| `on_hold` | On hold | boolean |  | instance | Whether the change is on hold. |
| `on_hold_reason` | On hold reason | string |  | instance | Reason for the hold. |
| `close_code` | Close code | string (choice) |  | instance | Closure outcome chosen when closing; choices not in sources. |
| `cab_date` | CAB date | glide_date_time |  | instance, inactive | Date of the CAB meeting for this change. |
| `cab_recommendation` | CAB recommendation | string |  | instance | CAB's recommendation. |
| `review_status` | Review status | integer (choice) |  | instance | Post-implementation review status. |
| `review_date` | Review date | glide_date |  | instance | Date of review. |
| `review_comments` | Review comments | string |  | instance | Review comments. |
| `scope` | Scope | integer (choice) |  | instance | Size/scope of the change. |
| `production_system` | Production system | boolean |  | instance | Whether production systems are affected. |
| `outside_maintenance_schedule` | Outside maintenance schedule | boolean |  | instance | True when the planned window falls outside the CI maintenance schedule. |
| `std_change_producer_version` | Standard Change Template version | reference | `std_change_producer_version` | instance | Standard change template version used to create the change. |
| `chg_model` | Model | reference | `chg_model` | instance | Change model governing states and approvals. Docs describe change models; the column name is not confirmed. |
| `cab_required` | CAB required | boolean |  | instance | Whether CAB approval is needed. Docs say CAB is required by type; the column is not confirmed. |
| `cab_date_time` | CAB date/time | glide_date_time |  | instance | Date and time of the CAB meeting. Compare with the similar column cab_date. |
| `cab_delegate` | CAB delegate | reference | `sys_user` | instance | Person who attends the CAB meeting for the assignee. |
| `change_manager` | Change manager | reference | `sys_user` | instance | Change manager responsible for this change. Not the assignee. |
| `chg_model_template` | Change Model Template | reference | `chg_template` | instance | Template of the change model used for this change. |
| `copied_from` | Copied from | reference | `change_request` | instance | Change request that this one was copied from. |
| `exclude_from_conflict_detection` | Exclude from conflict detection | boolean |  | instance | True when conflict checks skip this change. No conflict found then proves nothing. |
| `on_hold_task` | On Hold Change Tasks | glide_list | `change_task` | instance | Change tasks put on hold together with the change, as a list. |
| `risk_and_compliance_attributes` | Risk and compliance attributes | dynamic_attribute_store |  | instance | Risk and compliance details, all packed in one dynamic field. |
| `risk_and_compliance_category` | Risk and compliance category | reference | `dynamic_category` | instance | Category that decides which risk and compliance details apply. |
| `unauthorized` | Unauthorized | boolean |  | instance | True when the work was found without approval beforehand. |
| `devops_change` | DevOps change | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Marks a change handled through DevOps. Added by the DevOps data model. |
| `risk_value` | Risk value | integer |  | instance, plugin: [Change Management - Risk Assessment](../plugins/change-risk-assessment.md) | Total score of the risk questionnaire. The resulting level is in risk. |

## Inherited columns available on `change_request`

These come from parent classes (or are platform system fields) and can be queried directly on `change_request`.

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

### Choice values for `change_request.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `standard` | Standard |
| `normal` | Normal |
| `emergency` | Emergency |
| `model` | Model |

### Choice values for `change_request.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `-5` | New |
| `-4` | Assess |
| `-3` | Authorize |
| `-2` | Scheduled |
| `-1` | Implement |
| `0` | Review |
| `3` | Closed |
| `4` | Canceled |

### Choice values for `change_request.risk`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `2` | High |
| `3` | Moderate |
| `4` | Low |

### Choice values for `change_request.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label | Added by |
|---|---|---|
| `Hardware` | Hardware | base |
| `Software` | Software | base |
| `Service` | Service | base |
| `System Software` | System Software | base |
| `Applications Software` | Applications Software | base |
| `Network` | Network | base |
| `Telecom` | Telecom | base |
| `Documentation` | Documentation | base |
| `Other` | Other | base |
| `DevOps` | DevOps | [DevOps Data Model](../plugins/devops-change-velocity.md) |

### Choice values for `change_request.reason`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Problem resolution` | Problem resolution |
| `User requested` | User requested |
| `New or removed CI` | New or removed CI |
| `Hardware upgrade` | Hardware upgrade |
| `Software upgrade` | Software upgrade |
| `Network requirements` | Network requirements |
| `Business requirements` | Business requirements |
| `Legislation` | Legislation |
| `Location changed` | Location changed |
| `Product or service changed` | Product or service changed |
| `Other` | Other |

### Choice values for `change_request.conflict_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Not Run` | Not Run |
| `Conflict` | Conflict |
| `No Conflict` | No Conflict |

### Choice values for `change_request.close_code`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `successful` | Successful |
| `successful_issues` | Successful with issues |
| `unsuccessful` | Unsuccessful |

### Choice values for `change_request.review_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Success |
| `2` | Fail |

### Choice values for `change_request.scope`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Massive |
| `2` | Large |
| `3` | Medium |
| `4` | Small |
| `5` | Tiny |

## Outgoing references from `change_request` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `requested_by` | `sys_user` | `requested_by.name` |
| `std_change_producer_version` | `std_change_producer_version` | `std_change_producer_version.?` |
| `chg_model` | `chg_model` | `chg_model.?` |
| `cab_delegate` | `sys_user` | `cab_delegate.name` |
| `change_manager` | `sys_user` | `change_manager.name` |
| `chg_model_template` | `chg_template` | `chg_model_template.?` |
| `copied_from` | `change_request` | `copied_from.number` |
| `on_hold_task` | `change_task` | comma-separated sys_ids; split then join |
| `risk_and_compliance_category` | `dynamic_category` | `risk_and_compliance_category.?` |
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

## Incoming references (tables that point at `change_request` or its parents)

| From table | Column | Points at |
|---|---|---|
| `change_request` | `copied_from` | `change_request` |
| `change_risk_details` | `change_request` | `change_request` |
| `change_task` | `change_request` | `change_request` |
| `dmn_demand` | `change` | `change_request` |
| `incident` | `caused_by` | `change_request` |
| `incident` | `rfc` | `change_request` |
| `problem` | `rfc` | `change_request` |
| `sn_customerservice_case` | `caused_by` | `change_request` |
| `sn_customerservice_case` | `change` | `change_request` |
| `sn_devops_change_reference` | `change_request` | `change_request` |
| `sn_devops_step_execution` | `change_request` | `change_request` |
| `sn_si_incident` | `change_request` | `change_request` |
| `sn_vulc_result_group` | `change_request` | `change_request` |
| `std_change_proposal` | `change_requests` | `change_request` |
| `std_change_proposal` | `created_from_change` | `change_request` |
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

- `change_task` — via change_task.change_request -> change_request. Work items
- `task_ci` — via task_ci.task -> change_request. Affected CIs
- `task_cmdb_ci_service` — via task_cmdb_ci_service.task -> change_request. Impacted services
- `incident` — via incident.rfc / caused_by -> change_request. Related incidents

## Notes for models

- Number prefix CHG. Extends task. The planned window is start_date/end_date; work_start/work_end are inherited from task and hold actual times.
- state integers are documented and NEGATIVE for active states: -5 New, -4 Assess, -3 Authorize, -2 Scheduled, -1 Implement, 0 Review, 3 Closed, 4 Canceled. Do not use incident-style values. Upgraded instances may show old labels (-5 was Pending) until migrated.
- type: Normal goes through every state; Standard is pre-approved and skips Assess/Authorize (New -> Scheduled); Emergency skips Assess and goes to Authorize for CAB sign-off. Rejected changes return to New. Type can only change in New with no approvals.
- Entering Implement creates two change tasks (Implement, Post-implementation testing). Moving to Review cancels open change tasks; manually created tasks must be closed first.
- Affected CIs: task_ci; impacted services/CIs: task_cmdb_ci_service (filled by Refresh Impacted Services). cmdb_ci is the single primary CI and is editable only in states carrying the allow_ci_modification model attribute (default: New only).
- cab_required and chg_model are INFERRED names (docs describe the concepts, not columns); verify in sys_dictionary.
- Risk comes from impact and success probability via sn_chg_probability_risk_lookup (nine rows, bands High/Medium/Low); the highest engine result is used.
- Most column names come from the CData changerequest listing; the docs name only form labels (Requested by, Planned start/end date, Risk, Justification, Implementation plan, Risk and impact analysis, Backout plan, Close code, Close notes).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/change-management/c_ChangeStateModel.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/change-types.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/t_ProcessAChangeRequest.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/c_AffectedCIsAndImpactedServices.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/change-model-attributes.html
- https://cdn.cdata.com/help/BNN/cis/pg_table-changerequest.htm
