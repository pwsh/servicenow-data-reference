---
table: sn_bia_analysis
label: "Impact analysis"
extends: task
ancestors: [task]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Business Impact Analysis)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/bia-uib.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/create-new-impact-analysis-reference-form-bcm-uib-ws.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/states-ui-actions-bia.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-recovery-tiers.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-calculation.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/add-dependencies-automatically.html
---

# Impact analysis [`sn_bia_analysis`]

> **Plugin table:** created by the **[GRC: Business Impact Analysis](../plugins/business-impact-analysis.md)** plugin; not on a base instance.

**TL;DR:** One business impact analysis (BIA): an assessment of how badly a disruption of one business process, business application, location or other element would hurt the organisation, and how fast it must be recovered (RTO, RPO, MTPD, recovery tier). Extends task, so it has a number, state, owner and work notes.

- Table name: `sn_bia_analysis`  |  Label: Impact analysis  |  Release: Brazil
- Class chain: `sn_bia_analysis` → `task`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_bia_analysis`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `actions_blocked` | Actions blocked | boolean |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | System flag, true while form actions on the BIA are locked (for example during a background update); read-only (inferred). |
| `actions_blocked_on` | Actions blocked on | glide_date_time |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | When the actions were locked; read-only (inferred). |
| `adjusted_rpo` | Adjusted RPO | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Manual override of the calculated RPO (timeframe). When set, finalized_rpo takes this value. |
| `adjusted_rto` | Adjusted RTO | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Manual override of the calculated RTO (timeframe). When set, finalized_rto takes this value. |
| `applies_to` | Applies to | document_id |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | The record being analysed (document_id): usually a business process or business application CI, or a location. Pair with applies_to_table. Mandatory. |
| `applies_to_table` | Applies to table | table_name |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Table of the analysed record, filled from the template's primary element definition; read-only. |
| `assessment_type` | Assessment type | string (choice) |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Legacy (built-in impact grid) or smart assessment (Smart Assessment Engine questionnaires), copied from the template; read-only. |
| `availability` | Availability | string (choice) |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | CIA rating for availability of the data in the analysed element: low, medium or critical. Only used when the template includes CIA. |
| `bcm_lead` | BCM Lead | reference | `sys_user` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Business continuity lead who reviews the analysis. |
| `business_unit` | Business unit | reference | `business_unit` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Business unit the analysed element belongs to. |
| `confidentiality` | Confidentiality | string (choice) |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | CIA rating for confidentiality: low, medium or critical. Only used when the template includes CIA. |
| `department` | Department | reference | `cmn_department` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Department that uses the analysed process, usually within the chosen business unit. |
| `expires` | Expires | glide_date |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Date after which the analysis is out of date; set from the template's expires_in_days. Expired BIAs are archived by a weekly job. |
| `finalized_rpo` | Finalized RPO | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | RPO to report on: the adjusted RPO if set, otherwise the calculated one. Read-only, maintained by the application. |
| `finalized_rto` | Finalized RTO | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | RTO to report on: the adjusted RTO if set, otherwise the calculated one. Read-only, maintained by the application. |
| `integrity` | Integrity | string (choice) |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | CIA rating for integrity: low, medium or critical. Only used when the template includes CIA. |
| `maximum_tolerable_period_of_disruption` | Maximum tolerable period of disruption | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | MTPD: the longest the analysed function can be down before the harm becomes unacceptable (timeframe). |
| `name` | Name | string |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Name of the analysis; display field. |
| `owner_group` | BIA Owner group | reference | `sys_user_group` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | BIA owner group; its members may edit the BIA. Picker is limited to groups holding a BIA planner or manager role. |
| `reason_for_adjusted_rpo` | Reason for adjusted RPO | string |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Why the RPO was overridden. |
| `reason_for_adjusted_rto` | Reason for adjusted RTO | string |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Why the RTO was overridden. |
| `recovery_point_objective` | Recovery point objective | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Calculated RPO (timeframe): acceptable data loss measured back in time from the failure. |
| `recovery_tier` | Recovery tier | reference | `sn_bcm_recovery_tier` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Criticality tier (for example Mission Critical) that matches the RTO. |
| `recovery_time_objective` | Recovery time objective | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Calculated RTO (timeframe): how long until normal operation must be back. |
| `template` | Template | reference | `sn_bia_template` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | BIA template used; drives applies-to table, impact categories, dependency assessments and expiry. Mandatory. |

## Inherited columns available on `sn_bia_analysis`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_bia_analysis`.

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

### Choice values for `sn_bia_analysis.assessment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `legacy_assessment` | Legacy assessment |
| `smart_assessment` | Smart assessment |

### Choice values for `sn_bia_analysis.availability`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `low` | Low |
| `medium` | Medium |
| `critical` | Critical |

### Choice values for `sn_bia_analysis.confidentiality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `low` | Low |
| `medium` | Medium |
| `critical` | Critical |

### Choice values for `sn_bia_analysis.integrity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `low` | Low |
| `medium` | Medium |
| `critical` | Critical |

## Outgoing references from `sn_bia_analysis` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `adjusted_rpo` | `sn_bcm_timeframe` | `adjusted_rpo.name` |
| `adjusted_rto` | `sn_bcm_timeframe` | `adjusted_rto.name` |
| `bcm_lead` | `sys_user` | `bcm_lead.name` |
| `business_unit` | `business_unit` | `business_unit.name` |
| `department` | `cmn_department` | `department.name` |
| `finalized_rpo` | `sn_bcm_timeframe` | `finalized_rpo.name` |
| `finalized_rto` | `sn_bcm_timeframe` | `finalized_rto.name` |
| `maximum_tolerable_period_of_disruption` | `sn_bcm_timeframe` | `maximum_tolerable_period_of_disruption.name` |
| `owner_group` | `sys_user_group` | `owner_group.name` |
| `recovery_point_objective` | `sn_bcm_timeframe` | `recovery_point_objective.name` |
| `recovery_tier` | `sn_bcm_recovery_tier` | `recovery_tier.name` |
| `recovery_time_objective` | `sn_bcm_timeframe` | `recovery_time_objective.name` |
| `template` | `sn_bia_template` | `template.?` |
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

## Incoming references (tables that point at `sn_bia_analysis` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_bia_dependency` | `impact_analysis` | `sn_bia_analysis` |
| `sn_bia_dependency` | `related_item_bia` | `sn_bia_analysis` |
| `sn_bia_result` | `impact_analysis` | `sn_bia_analysis` |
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

- `sn_bia_template` — via sn_bia_analysis.template -> sn_bia_template. Template that set the primary element, impact categories and dependency assessments
- `sn_bcm_timeframe` — via sn_bia_analysis.finalized_rto / finalized_rpo / recovery_time_objective / recovery_point_objective / adjusted_rto / adjusted_rpo / maximum_tolerable_period_of_disruption -> sn_bcm_timeframe. Names and durations (starts_at) of RTO, RPO and MTPD
- `sn_bcm_recovery_tier` — via sn_bia_analysis.recovery_tier -> sn_bcm_recovery_tier. Criticality tier derived from the RTO
- `sn_bia_dependency` — via sn_bia_dependency.impact_analysis -> sn_bia_analysis. What the analysed element depends on (downstream)
- `sn_bia_dependency` — via sn_bia_dependency.related_item_bia -> sn_bia_analysis. Other analyses that depend on the element this BIA covers (upstream)
- `sn_bia_result` — via sn_bia_result.impact_analysis -> sn_bia_analysis. Impact rating per category and disruption duration
- `sn_bia_category_result` — via sn_bia_category_result.impact_analysis -> sn_bia_analysis. One row per impact category with its score and tolerable downtime
- `sn_bia_dependency_group` — via sn_bia_dependency_group.impact_analysis -> sn_bia_analysis. Dependency assessment sections and their completion state
- `sn_bia_impact_analysis_response` — via sn_bia_impact_analysis_response.impact_analysis -> sn_bia_analysis. Answers to impact analysis questions
- `sn_bia_approval` — via sn_bia_approval.impact_analysis -> sn_bia_analysis. Approval levels of this BIA (GRC Approver Configurator)
- `sysapproval_approver` — via sysapproval_approver.sysapproval -> sn_bia_analysis. Individual approver decisions
- `cmdb_ci_business_process` — via sn_bia_analysis.applies_to (document_id, applies_to_table = cmdb_ci_business_process) -> cmdb_ci_business_process. Business process being analysed
- `cmdb_ci_business_app` — via sn_bia_analysis.applies_to (document_id, applies_to_table = cmdb_ci_business_app) -> cmdb_ci_business_app. Business application being analysed
- `sys_user` — via sn_bia_analysis.bcm_lead -> sys_user; sn_bia_analysis.assigned_to (BIA Owner) -> sys_user. BCM lead and BIA owner
- `sys_user_group` — via sn_bia_analysis.owner_group -> sys_user_group. Group that owns and may edit the BIA
- `business_unit` — via sn_bia_analysis.business_unit -> business_unit. Organisational context
- `cmn_department` — via sn_bia_analysis.department -> cmn_department. Department using the analysed process

## Notes for models

- What is analysed: applies_to is a document_id (table + sys_id pair) with applies_to_table naming the table. It is not a cmdb_ci reference, so REST cannot dot-walk it. applies_to_table is filled from the template's primary element (sn_bia_template.primary_element_assessed -> sn_bcm_element_definition.source_table). Per the docs, typical primary elements are business processes (cmdb_ci_business_process), business applications (cmdb_ci_business_app) and locations (cmn_location), but any table can be configured. To join to the CMDB: applies_to = cmdb_ci.sys_id when applies_to_table is a CI class.
- Owner fields: the BIA owner is the inherited task.assigned_to (label overridden to 'BIA Owner' on this table) and contributors are task.additional_assignee_list (label 'Contributors'). owner_group is the BIA owner group, bcm_lead the reviewing BCM lead. Per the docs at least one of owner and owner group must be filled.
- State uses its own choice list on this table (sys_choice name = sn_bia_analysis, element = state): 10 Draft, 20 In review, 30 Returned, 40 Pending approval, 50 Approved, 60 Archived. Do not map with the task list. Approved analyses are read-only; per the docs a weekly scheduled job archives expired ones (expires date passed). Approved and not expired is what other apps (Operational Resilience, BCP) treat as the current BIA.
- Four flavours of the recovery objectives: recovery_time_objective / recovery_point_objective are calculated by the application from the assessment answers (read-only on the form); adjusted_rto / adjusted_rpo are manual overrides with reason_for_adjusted_rto / _rpo; finalized_rto / finalized_rpo hold the adjusted value when set, otherwise the calculated one. Report on finalized_rto / finalized_rpo. maximum_tolerable_period_of_disruption (MTPD) is a separate timeframe answer.
- Every RTO/RPO-like column here references sn_bcm_timeframe. A timeframe's name is free text ('4 Hours', '1 Week'), so never sort or compare by name: compare sn_bcm_timeframe.starts_at (glide_duration; smaller = shorter = stricter). The reference pickers on the instance are ordered by starts_at too.
- recovery_tier references sn_bcm_recovery_tier. A tier owns a list of timeframes (sn_bcm_recovery_tier.recovery_time_objectives, glide_list); per the docs the application picks the tier that contains the BIA's RTO. To check consistency, test whether ',' || tier.recovery_time_objectives || ',' contains finalized_rto.
- Results: per impact category one sn_bia_category_result row (impact_analysis -> this), and per category and disruption duration one sn_bia_result row with the chosen impact rating. Smart-assessment answers land in sn_bia_impact_analysis_response. RTO calculation per the docs: for each RTO category the 'tolerable downtime' is the first duration whose rating is not tolerable (or the category maximum), and the BIA's RTO is the lowest of these; RPO comes from the highest category score mapped through sn_bia_score_timeframe_mapping.
- Dependencies: sn_bia_dependency.impact_analysis -> this lists what the analysed element depends on (CIs, locations, other BIAs), grouped by sn_bia_dependency_group (one group per element definition from the template's dependency_assessments). Upstream: other analyses point here through sn_bia_dependency.related_item_bia.
- confidentiality / integrity / availability (CIA) are only shown when the template has include_cia = yes; values low, medium, critical.
- Approvals: approval levels are configured with GRC: Approver Configurator (sn_grc_appr_*); per-level approval rows for a BIA are sn_bia_approval (extends sn_grc_appr_approval, impact_analysis -> this), and the platform approvals are sysapproval_approver rows with sysapproval = this BIA and sn_grc_appr_approval -> the level row (the last link is inferred from the column; not tested with data).
- No number prefix is registered for this table in sys_db_object on the checked instance (number_ref empty); whether number is filled is not verified.
- Instance check: plugin: Not on a base instance; created by the GRC: Business Impact Analysis plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/bia-uib.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/create-new-impact-analysis-reference-form-bcm-uib-ws.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/states-ui-actions-bia.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-recovery-tiers.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-calculation.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/add-dependencies-automatically.html
