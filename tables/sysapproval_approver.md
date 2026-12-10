---
table: sysapproval_approver
label: "Approval"
extends: null
ancestors: []
group: task
display_field: approver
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
- Display field: `approver` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sysapproval_approver`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `approver` | Approver | reference | `sys_user` | documented (name inferred) | User who must approve or reject. |
| `state` | State | string (choice) |  | documented (name inferred) | Approval decision state. |
| `sysapproval` | Approval for | reference | `task` | documented | The record being approved, on any table. Typed as a reference to task, so it can be dot-walked (sysapproval.number); for approvals on non-task records use document_id + source_table instead (type: general platform knowledge — verify on instance). |
| `document_id` | Document | document_id |  | inferred (name inferred) | Approved record when the approval is set up with a generic document reference rather than sysapproval. |
| `source_table` | Source table | table_name |  | inferred (name inferred) | Table of the approved record. |
| `comments` | Comments | journal |  | documented (name inferred) | Comments left with the decision. |
| `group` | Group | reference | `sys_user_group` | inferred (name inferred) | Approval group when the approval came from a group approval. |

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

| Value | Label |
|---|---|
| `not requested` | Not Yet Requested |
| `requested` | Requested |
| `approved` | Approved |
| `rejected` | Rejected |
| `cancelled` | Cancelled |
| `not_required` | No Longer Required |

## Outgoing references from `sysapproval_approver` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `approver` | `sys_user` | `approver.name` |
| `sysapproval` | `task` | `sysapproval.number` |
| `group` | `sys_user_group` | `group.name` |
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

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/approvals/r_Approvals.html
- https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalStatus.html
- https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalEngines.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/state-model-activate-tasks.html
