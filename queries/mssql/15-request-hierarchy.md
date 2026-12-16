---
title: "SQL Server (T-SQL): Request hierarchy: REQ → RITM → SCTASK with catalog item, requested_for, assignment groups, approvals and CI"
kind: query
dialect: tsql
release: brazil
base_table: sc_req_item
source_query: queries/15-request-hierarchy.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Request hierarchy: REQ → RITM → SCTASK with catalog item, requested_for, assignment groups, approvals and CI

Microsoft SQL Server version of the warehouse SQL in [15-request-hierarchy.md](../15-request-hierarchy.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Request, item, catalog tasks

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

## 2. Pending approvals of one item

```sql
SELECT ritm.number, u.name AS approver_name, a.state, a.sys_updated_on
FROM sc_req_item ritm
JOIN sysapproval_approver a ON a.sysapproval = ritm.sys_id
LEFT JOIN sys_user u        ON u.sys_id = a.approver
WHERE ritm.number = 'RITM0010001' AND a.state = 'requested';
```
