---
table: sysapproval_approver
label: "Approval"
extends: null
ancestors: []
group: task
display_field: document_id
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/approvals/r_Approvals.html
  - https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalStatus.html
  - https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalEngines.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/state-model-activate-tasks.html
---

# Approval [`sysapproval_approver`]

**TL;DR:** One approval record: a single approver (user) asked to approve or reject a specific record, often a task. A group approval creates one row per member plus a group link.

- Table name: `sysapproval_approver`  |  Label: Approval  |  Release: Brazil
- Class chain: `sysapproval_approver`
- Display field: `document_id` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sysapproval_approver`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `approver` | Approver | reference | `sys_user` | instance | User who must approve or reject. |
| `state` | State | string (choice) |  | instance | Approval decision state. |
| `sysapproval` | Approval for | reference | `task` | instance | The record being approved, on any table. Typed as a reference to task, so it can be dot-walked (sysapproval.number); for approvals on non-task records use document_id + source_table instead (type: general platform knowledge — verify on instance). |
| `document_id` | Approving | document_id |  | instance | Approved record when the approval is set up with a generic document reference rather than sysapproval. |
| `source_table` | Source table | table_name |  | instance | Table of the approved record. |
| `comments` | Comments | journal_input |  | instance | Comments left with the decision. |
| `group` | Group | reference | `sysapproval_group` | instance | Approval group when the approval came from a group approval. |
| `approval_column` | Approval Column | field_name |  | instance |  |
| `approval_journal_column` | Approval Journal Column | field_name |  | instance |  |
| `approval_reason` | Approval Reason | string |  | instance |  |
| `approval_source` | Approval source | string (choice) |  | instance |  |
| `due_date` | Due date | glide_date_time |  | instance |  |
| `expected_start` | Expected start | glide_date_time |  | instance |  |
| `iteration` | Iteration | integer |  | instance |  |
| `order` | Order | integer |  | instance |  |
| `process_step` | Process step | reference | `process_step` | instance |  |
| `state_binding` | State binding | reference | `state_binding` | instance |  |
| `sn_grc_appr_approval` | GRC approval level | reference | `sn_grc_appr_approval` | instance, plugin: [GRC: Approver Configurator](../plugins/business-impact-analysis.md) | Approval level row of GRC: Approver Configurator (sn_grc_appr_approval, or a child such as sn_bia_approval for a BIA) that produced this approver record; read-only. Groups the approvals of a GRC or BCM document by level. Empty for other approvals. |
| `register_account` | Register account | string |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Account given in a customer registration. |
| `register_email` | Register email | string |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Email address given in a customer registration. |
| `register_name` | Register name | string |  | instance, plugin: [Case Management Core](../plugins/customer-service-management.md) | Name given in a customer registration. |

## Inherited columns available on `sysapproval_approver`

These come from parent classes (or are platform system fields) and can be queried directly on `sysapproval_approver`.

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

### Choice values for `sysapproval_approver.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label | Added by |
|---|---|---|
| `not requested` | Not Yet Requested | base |
| `requested` | Requested | base |
| `approved` | Approved | base |
| `rejected` | Rejected | base |
| `cancelled` | Cancelled | base |
| `not_required` | No Longer Required | base |
| `more_info_required` | More Information Required | [Security Incident Response Dependencies](../plugins/security-incident-response-dependencies.md) |
| `duplicate` | Duplicate | [Security Incident Response Dependencies](../plugins/security-incident-response-dependencies.md) |

### Choice values for `sysapproval_approver.approval_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `email` | Email |
| `ui.mobile` | Mobile UI |
| `ui.tablet` | Tablet UI |
| `ui.desktop` | Desktop UI |

## Outgoing references from `sysapproval_approver` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `approver` | `sys_user` | `approver.name` |
| `sysapproval` | `task` | `sysapproval.number` |
| `group` | `sysapproval_group` | `group.number` |
| `process_step` | `process_step` | `process_step.?` |
| `state_binding` | `state_binding` | `state_binding.?` |
| `sn_grc_appr_approval` | `sn_grc_appr_approval` | `sn_grc_appr_approval.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `task` — via sysapproval_approver.sysapproval -> task. Record being approved
- `sys_user` — via sysapproval_approver.approver -> sys_user. The approver

## Notes for models

- The approved record is referenced by sysapproval (a document-style reference that can point to any table, typically task or a child such as sc_req_item or change_request). Filter by sysapproval = <record sys_id>; the source table name is available in the document's table column (source_table, inferred).
- The Brazil docs list the state choices: Not Yet Requested, Requested, Approved, Rejected. Stored values are inferred: not requested, requested, approved, rejected; cancelled and not_required also exist on typical instances (inferred).
- Rollup (documented for change requests): any Rejected -> approval Rejected; all Approved -> Approved; all Not Requested or no approvers -> Not Requested; otherwise Requested. The rolled-up value lives in the task's approval column (inherited from task), not here.
- Approvals are normally created by flows (Ask for Approval action) or classic workflows; classic approval rules are replaced by Workflow Studio. Requested-item approval is thus tied to the RITM, not the REQ unless the flow targets it.
- This table does not extend task here; verify against sys_db_object on your instance.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/approvals/r_Approvals.html
- https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalStatus.html
- https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalEngines.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/state-model-activate-tasks.html
