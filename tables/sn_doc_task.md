---
table: sn_doc_task
label: "Document Task"
extends: task
ancestors: [task]
group: grc
display_field: number
release: brazil
kind: table
availability: plugin (Document Templates)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/generate-pdf-for-bia.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
---

# Document Task [`sn_doc_task`]

> **Plugin table:** created by the **[Document Templates](../plugins/business-impact-analysis.md)** plugin; not on a base instance.

**TL;DR:** A task asking one participant to fill in, review or sign a document generated from a Document Templates template (for example a BIA or plan report). Extends task.

- Table name: `sn_doc_task`  |  Label: Document Task  |  Release: Brazil
- Class chain: `sn_doc_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_doc_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `body` | Body | string |  | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Message text shown to the participant (inferred). |
| `checked_notes` | Checked notes | glide_list | `sn_doc_task_note` | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Review notes (sn_doc_task_note) the participant has checked off. |
| `decline_reason` | Rejected reason | string |  | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Why the participant rejected the document (label 'Rejected reason'). |
| `document_task_execution` | Document task execution | reference | `sn_doc_task_execution` | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Run of the document flow this task belongs to; read-only. |
| `document_task_type` | Document task type | string (choice) |  | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | How the participant works on the document: default (in the platform), url or dynamic_url (external link) (inferred). |
| `document_template` | Document template | reference | `sn_doc_template` | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Document template the task is based on. |
| `filled_fields` | Filled fields | json |  | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | JSON of the field values the participant entered. |
| `last_filled_task` | Last filled task | reference | `sn_doc_task` | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Most recent earlier task whose filled values this one builds on (inferred). |
| `participant` | Participant | reference | `sn_doc_participant` | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Participant definition this task was created for. |
| `participant_email` | Participant email | string |  | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Email address of the participant. |
| `participant_name` | Participant name | string |  | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Name of the participant. |
| `pdf_document` | PDF document | reference | `sys_attachment` | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Attachment holding the generated or signed PDF. |
| `previous_task` | Previous task | reference | `sn_doc_task` | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Preceding task in the signing or review order (inferred). |
| `signing_url` | Signing URL | url |  | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Link the participant uses to sign or open the document. |
| `task_retriggered_by` | Task retriggered by | reference | `sn_doc_task` | instance, plugin: [Document Templates](../plugins/business-impact-analysis.md) | Task that caused this one to be created again, for example after a rejection (inferred). |

## Inherited columns available on `sn_doc_task`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_doc_task`.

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

### Choice values for `sn_doc_task.document_task_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `default` | Default |
| `url` | URL |
| `dynamic_url` | Dynamic URL |

## Outgoing references from `sn_doc_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `checked_notes` | `sn_doc_task_note` | comma-separated sys_ids; split then join |
| `document_task_execution` | `sn_doc_task_execution` | `document_task_execution.?` |
| `document_template` | `sn_doc_template` | `document_template.?` |
| `last_filled_task` | `sn_doc_task` | `last_filled_task.number` |
| `participant` | `sn_doc_participant` | `participant.?` |
| `pdf_document` | `sys_attachment` | `pdf_document.file_name` |
| `previous_task` | `sn_doc_task` | `previous_task.number` |
| `task_retriggered_by` | `sn_doc_task` | `task_retriggered_by.number` |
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

## Incoming references (tables that point at `sn_doc_task` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_doc_task` | `last_filled_task` | `sn_doc_task` |
| `sn_doc_task` | `previous_task` | `sn_doc_task` |
| `sn_doc_task` | `task_retriggered_by` | `sn_doc_task` |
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

- `sn_doc_task_execution` — via sn_doc_task.document_task_execution -> sn_doc_task_execution. Run that created the task and its business record
- `sn_doc_participant` — via sn_doc_task.participant -> sn_doc_participant. Participant definition (fill, review, sign)
- `sn_doc_template` — via sn_doc_task.document_template -> sn_doc_template. Template the document comes from
- `sn_doc_task_note` — via sn_doc_task_note.source_document_task -> sn_doc_task. Review notes
- `sys_attachment` — via sn_doc_task.pdf_document -> sys_attachment. Generated PDF

## Notes for models

- Comes from the Document Templates plugin (scope sn_doc), installed with BCM so BIAs, plans and events can be turned into PDF or Word documents and sent for fill, review or signature.
- One sn_doc_task per participant per run: document_task_execution -> sn_doc_task_execution groups the tasks of one run, and sn_doc_task_execution.task points at the business record (for example the sn_bia_analysis). The participant definition is sn_doc_participant (action fill, review or sign; signing order).
- State uses its own choice list (name = sn_doc_task): 10 Draft, 1 Ready, 18 Work in progress, 3 Closed, 4 Closed Approved, 7 Closed Rejected, 19 Expired, 21 Canceled.
- Review comments are sn_doc_task_note rows; the generated or signed file is a sys_attachment (pdf_document).
- The checked PDI had 0 rows.
- Instance check: plugin: Not on a base instance; created by the Document Templates plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/generate-pdf-for-bia.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
