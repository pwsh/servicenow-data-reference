---
title: Approvals and SLAs on tasks (sysapproval_approver, task.approval, task_sla)
kind: concept
release: brazil
tags: [approval, sysapproval_approver, sysapproval_group, task.approval, approval_history, task_sla, contract_sla, has_breached, stage, planned_end_time, breach, sla-reporting, incident_sla]
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/approvals/r_Approvals.html
  - https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalStatus.html
  - https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalEngines.html
  - https://www.servicenow.com/docs/r/servicenow-platform/approvals/t_SelectAnApprovalTable.html
  - https://www.servicenow.com/docs/r/service-management-for-the-enterprise/c_RequestApprovals.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/change-approval-policy.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/state-model-activate-tasks.html
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_TaskSLATable.html
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_LegacySLAFields.html
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_SLATransitions.html
  - https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_SLAConditions.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DatabaseViewsInTheBaseSystem.html
updated: December 10, 2026
---

# Approvals and SLAs on tasks

**TL;DR for models:** Each approver decision is one row in `sysapproval_approver`. `approver` → `sys_user`, `state` = not requested / requested / approved / rejected, and the record being approved is held in `sysapproval` (→ `task`) and/or a document-id pair (`source_table` + `document_id`) that can point at **any** table. `task.approval` is the rolled-up status. Each SLA attached to a task is one row in `task_sla` (`task` → `task`), with `stage`, `has_breached` and `planned_end_time` (= breach time). Report breaches from `task_sla`, not from the legacy task fields `sla_due` / `made_sla`.

## sysapproval_approver (one row per approver)

| Column | Meaning | Provenance |
|---|---|---|
| `approver` | user who must approve (→ `sys_user`) | documented (label Approver) |
| `state` | Not Yet Requested, Requested, Approved, Rejected | documented labels. Values `not requested`, `requested`, `approved`, `rejected`, plus `cancelled`, `not_required` (general platform knowledge — verify on instance) |
| `sysapproval` | task being approved (→ `task`) | documented in the change state-update script (`addQuery('sysapproval', change.sys_id)`) |
| `document_id` + `source_table` | "Approving": document_id reference to a record on **any** table | label documented. Column names: general platform knowledge — verify on instance |
| `comments` | journal field for approval comments | documented |
| `group` | → `sysapproval_group` when the row comes from a group approval | general platform knowledge — verify on instance |
| `sys_created_on`, `sys_updated_on` | requested / decided timestamps (proxy) | general platform knowledge |

- Approvals work on non-task tables too. Then `sysapproval` is empty and only `source_table` / `document_id` are set. To find "all approvals for a record", match on either: `sysapproval=<id>^ORdocument_id=<id>`.
- Rows are created by Workflow Studio "Ask for Approval", classic workflow approval activities, approval rules (approval engine per task table: Approval Rules / Process Guides (deprecated) / Turn off engines), change approval policies, or added by hand.
- Group approvals: one `sysapproval_group` row per group, with child `sysapproval_approver` rows per member (general platform knowledge — verify on instance).
- **E-signature** approvals (plugin) are configured per table in the e-Signature Registry.

## task.approval (rolled-up status)

Documented rule (for change, and generally for tasks): any approver Rejected gives **Rejected**. All Approved gives **Approved**. All Not Requested, or no approvers, gives **Not Requested**. Anything else is **Requested**. `approval_history` (journal) holds the textual log. Change "Revert to New" cancels pending approvals.

Request approvals in Field Service / Facilities have extra outcomes (More information required → Draft, Duplicate → Cancelled). These are application states, not `sysapproval_approver` values.

## task_sla (one row per SLA per task)

| Column (label) | Meaning |
|---|---|
| `task` → `task` | the task (any class) |
| `sla` → `contract_sla` (SLA definition) | which SLA (general platform knowledge — verify on instance) |
| `stage` (Stage) | In progress, Paused, Completed, Cancelled. Breached appears only with the 2010 engine or compatibility mode. Values `in_progress`, `paused`, `completed`, `cancelled`, `breached` (inferred) |
| `has_breached` (Has breached) | true once the SLA breached. It is the opposite of the legacy `made_sla` |
| `start_time`, `end_time` (Start / Stop time) | when the SLA started / ended |
| `planned_end_time` (Breach time) | when it breaches / breached, adjusted for pauses. "Breach time is the same as Planned end time" |
| `original_breach_time` | breach time when first attached (may need adding to the form) |
| `duration`, `percentage`, `time_left` (Actual elapsed time / % / time left) | wall-clock measures minus pauses |
| `business_duration`, `business_percentage`, `business_time_left` | the same within the SLA schedule |
| `active` | true while not completed or cancelled (general platform knowledge) |

Column names other than `stage`, `has_breached` and `planned_end_time` follow the labels and are general platform knowledge — verify on instance.

- Lifecycle: Attach (start matches, stop and cancel don't) → Pause/Resume → Complete (stop) / Cancel / Reattach (reset + start). A task can have **several** `task_sla` rows, including completed and cancelled ones and re-attached copies.
- Legacy task fields `sla_due` (SLA due), `made_sla` (Made SLA) and `escalation` are **not** updated by the Task SLA engine (`com.snc.sla.run_old_sla_engine=false` stops the old engine).

## Reporting SLA breach per task and per CI

Base-system database views already join tasks to SLAs: `incident_sla`, `problem_sla`, `change_request_sla`, `change_task_sla`, `sc_request_sla`, `sc_req_item_sla`, `sc_task_sla` (see database-views.md).

Per task (warehouse SQL):

```sql
SELECT t.sys_id, t.number, t.sys_class_name,
       COUNT(s.sys_id)                                         AS sla_count,
       SUM(CASE WHEN s.has_breached THEN 1 ELSE 0 END)         AS breached_count,
       MIN(s.planned_end_time) FILTER (WHERE s.stage = 'in_progress') AS next_breach_at
FROM task t
LEFT JOIN task_sla s ON s.task = t.sys_id AND s.stage <> 'cancelled'
GROUP BY t.sys_id, t.number, t.sys_class_name;
```

Per CI: attach the task-level result to CIs through **every** task-CI path (`task.cmdb_ci`, `task_ci.ci_item`, `task_cmdb_ci_service.cmdb_ci_service`; see task-ci-links.md), then count distinct breached tasks per CI sys_id. Keep the `link_path` column so primary-CI breaches can be told apart from affected-CI ones.

REST: `GET /api/now/table/task_sla?sysparm_query=has_breached=true^task.cmdb_ci=<ci_sys_id>&sysparm_fields=task.number,sla.name,stage,planned_end_time,has_breached`.

- Exclude `stage=cancelled`, or decide explicitly how to count it. A reset creates a new row, so count tasks, not rows, for "tasks that breached".
- `has_breached` can be true while `stage` is still in progress, which means the SLA is already breached and still running.

## Sources

- Classic approvals — https://www.servicenow.com/docs/r/servicenow-platform/approvals/r_Approvals.html
- Approval status — https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalStatus.html
- Approval engines — https://www.servicenow.com/docs/r/servicenow-platform/approvals/c_ApprovalEngines.html
- Select an approval table (e-signature) — https://www.servicenow.com/docs/r/servicenow-platform/approvals/t_SelectAnApprovalTable.html
- Request approvals (Service Management) — https://www.servicenow.com/docs/r/service-management-for-the-enterprise/c_RequestApprovals.html
- Change approval policies — https://www.servicenow.com/docs/r/it-service-management/change-management/change-approval-policy.html
- Update change request states — https://www.servicenow.com/docs/r/it-service-management/change-management/state-model-activate-tasks.html
- Task SLA table — https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_TaskSLATable.html
- Legacy SLA fields — https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_LegacySLAFields.html
- SLA transitions — https://www.servicenow.com/docs/r/it-service-management/service-level-management/r_SLATransitions.html
- SLA conditions — https://www.servicenow.com/docs/r/it-service-management/service-level-management/c_SLAConditions.html
- Database views in the base system — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DatabaseViewsInTheBaseSystem.html
