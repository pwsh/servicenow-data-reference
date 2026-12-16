---
title: "Request hierarchy: REQ → RITM → SCTASK with catalog item, requested_for, assignment groups, approvals and CI"
kind: query
release: brazil
base_table: sc_req_item
tags: [request, sc_request, sc_req_item, sc_task, sc_cat_item, sysapproval_approver, ritm, catalog-task, approvals, requested_for]
uses:
  - sc_req_item.sys_id
  - sc_req_item.number
  - sc_req_item.state
  - sc_req_item.stage
  - sc_req_item.request
  - sc_req_item.cat_item
  - sc_req_item.requested_for
  - sc_req_item.cmdb_ci
  - sc_req_item.configuration_item
  - sc_req_item.assignment_group
  - sc_req_item.opened_at
  - sc_request.sys_id
  - sc_request.number
  - sc_request.request_state
  - sc_request.requested_for
  - sc_cat_item.sys_id
  - sc_cat_item.name
  - sc_task.sys_id
  - sc_task.number
  - sc_task.state
  - sc_task.request_item
  - sc_task.assignment_group
  - sc_task.assigned_to
  - sysapproval_approver.sys_id
  - sysapproval_approver.sysapproval
  - sysapproval_approver.approver
  - sysapproval_approver.state
  - sysapproval_approver.sys_updated_on
  - sys_user.sys_id
  - sys_user.name
  - sys_user_group.sys_id
  - sys_user_group.name
  - cmdb_ci.sys_id
  - cmdb_ci.name
rest_paths:
  - sc_req_item:request.number
  - sc_req_item:request.request_state
  - sc_req_item:cat_item.name
  - sc_req_item:requested_for.name
  - sc_req_item:assignment_group.name
  - sc_req_item:cmdb_ci.name
  - sc_task:request_item.number
  - sc_task:assignment_group.name
  - sc_task:assigned_to.name
  - sysapproval_approver:approver.name
  - sysapproval_approver:sysapproval.number
---

# Request hierarchy: REQ → RITM → SCTASK

**TL;DR for models:** A request (`sc_request`, REQ) holds one or more requested items (`sc_req_item`, RITM), one per catalog item ordered. Each RITM can have catalog tasks (`sc_task`, SCTASK). Links: `sc_req_item.request` → REQ, `sc_task.request_item` → RITM, `sc_req_item.cat_item` → `sc_cat_item`. Approvals are rows in `sysapproval_approver` with `sysapproval` = the RITM (or REQ) sys_id. Output keeps `task_sys_id`, `number` and, when a CI is set, `ci_sys_id`.

## Join map

| From | Column | To | Note |
|---|---|---|---|
| `sc_req_item` | `request` | `sc_request` | parent request (REQ) |
| `sc_req_item` | `cat_item` | `sc_cat_item` | what was ordered. Display with `name` |
| `sc_req_item` | `requested_for` | `sys_user` | who it is for. `opened_by` (inherited from task) is who submitted it |
| `sc_task` | `request_item` | `sc_req_item` | fulfilment tasks of the RITM |
| `sysapproval_approver` | `sysapproval` | `task` (RITM or REQ) | one row per approver. `state` = requested / approved / rejected (values inferred) |
| `sc_req_item` | `cmdb_ci` (inherited) / `configuration_item` | `cmdb_ci` | CI the request is about, when set. Check both (inferred) |

Catalog form answers (variables) are **not** columns. They live in `sc_item_option` / `sc_item_option_mtom` (see [tables/sc_req_item.md](../tables/sc_req_item.md)).

## REST Table API

1. The RITM, with its parent request and catalog item:

```
GET https://<instance>.service-now.com/api/now/table/sc_req_item
    ?sysparm_query=number=RITM0010001
    &sysparm_fields=sys_id,number,state,stage,request,request.number,request.request_state,cat_item,cat_item.name,requested_for,requested_for.name,assignment_group.name,cmdb_ci,cmdb_ci.name,opened_at
    &sysparm_display_value=all&sysparm_exclude_reference_link=true
```

2. Its catalog tasks (`<ritm>` = `sys_id.value` from step 1):

```
GET https://<instance>.service-now.com/api/now/table/sc_task
    ?sysparm_query=request_item=<ritm>^ORDERBYnumber
    &sysparm_fields=sys_id,number,state,request_item.number,assignment_group.name,assigned_to.name
    &sysparm_display_value=all&sysparm_exclude_reference_link=true
```

3. Its approvals (pending only: add `^state=requested`):

```
GET https://<instance>.service-now.com/api/now/table/sysapproval_approver
    ?sysparm_query=sysapproval=<ritm>^ORDERBYsys_updated_on
    &sysparm_fields=sys_id,state,approver.name,sysapproval.number,sys_updated_on
    &sysparm_display_value=all&sysparm_exclude_reference_link=true
```

To start from a REQ, query `sc_req_item?sysparm_query=request.number=REQ0010001` first, then repeat steps 2–3 with `request_itemIN<ritm ids>` / `sysapprovalIN<ritm ids>`.

## Database view (sys_db_view)

| Order | Table | Prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sc_req_item` | `ritm` | | |
| 200 | `sc_request` | `req` | `req_sys_id = ritm_request` | true |
| 300 | `sc_cat_item` | `cat` | `cat_sys_id = ritm_cat_item` | true |
| 400 | `sc_task` | `sct` | `sct_request_item = ritm_sys_id` | true |

This gives one row per RITM × SCTASK. Query it with `sysparm_display_value=true` to get labels for `sct_assignment_group` and `ritm_requested_for`. Approvals multiply rows, so fetch them separately (REST step 3).

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/15-request-hierarchy.md](mssql/15-request-hierarchy.md), which has complete T-SQL statements.

```sql
SELECT
  ritm.sys_id              AS task_sys_id,
  ritm.number              AS ritm_number,
  ritm.state               AS ritm_state_value,
  ritm.stage               AS ritm_stage,
  req.number               AS request_number,
  req.request_state        AS request_state_value,
  cat.name                 AS catalog_item,
  rf.name                  AS requested_for_name,
  ritm_grp.name            AS ritm_assignment_group,
  COALESCE(ritm.cmdb_ci, ritm.configuration_item) AS ci_sys_id,
  ci.name                  AS ci_name,
  sct.number               AS sctask_number,
  sct.state                AS sctask_state_value,
  sct_grp.name             AS sctask_assignment_group,
  sct_usr.name             AS sctask_assigned_to,
  (SELECT COUNT(*) FROM sysapproval_approver a
    WHERE a.sysapproval = ritm.sys_id AND a.state = 'requested') AS approvals_pending
FROM sc_req_item ritm
LEFT JOIN sc_request     req      ON req.sys_id      = ritm.request
LEFT JOIN sc_cat_item    cat      ON cat.sys_id      = ritm.cat_item
LEFT JOIN sys_user       rf       ON rf.sys_id       = ritm.requested_for
LEFT JOIN sys_user_group ritm_grp ON ritm_grp.sys_id = ritm.assignment_group
LEFT JOIN cmdb_ci        ci       ON ci.sys_id       = COALESCE(ritm.cmdb_ci, ritm.configuration_item)
LEFT JOIN sc_task        sct      ON sct.request_item = ritm.sys_id
LEFT JOIN sys_user_group sct_grp  ON sct_grp.sys_id  = sct.assignment_group
LEFT JOIN sys_user       sct_usr  ON sct_usr.sys_id  = sct.assigned_to
WHERE ritm.number = 'RITM0010001'
ORDER BY sct.number;
```

For pending approvers by name:

```sql
SELECT ritm.number, u.name AS approver_name, a.state, a.sys_updated_on
FROM sc_req_item ritm
JOIN sysapproval_approver a ON a.sysapproval = ritm.sys_id
LEFT JOIN sys_user u        ON u.sys_id = a.approver
WHERE ritm.number = 'RITM0010001' AND a.state = 'requested';
```

Get state labels with the `choice_en` pattern from [queries/10](10-task-with-related-cis.md) (`name = 'sc_req_item'` / `'sc_task'`, `element = 'state'`, falling back to `name = 'task'`).

## Notes / pitfalls

- RITM `state` values differ from incident and change states. See [concepts/task-model.md](../concepts/task-model.md). `stage` is the fulfilment stage, a separate field.
- The REQ's `request_state` rolls up from its RITMs when they close (see [tables/sc_req_item.md](../tables/sc_req_item.md) notes).
- Approvals can sit on the REQ, the RITM or both, depending on the catalog item's flow. Query `sysapprovalIN<req>,<ritm>` to see all of them.
- `requested_for` can differ from `opened_by`. Use `requested_for` for "whose request".

## Gaps

- `sc_task.request_item`, `sc_req_item.request`, `cat_item`, `requested_for` and `configuration_item` are inferred column names (no Brazil page names them). They are standard platform columns, but verify them in `sys_dictionary`.
- Approval `state` stored values (`requested`, `approved`, `rejected`) are inferred.
