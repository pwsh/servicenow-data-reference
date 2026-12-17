---
title: "SQL Server (T-SQL): Controls and open issues of a CI, with owners (GRC: Policy and Compliance)"
kind: query
dialect: tsql
release: brazil
base_table: sn_compliance_control
source_query: queries/22-grc-controls-and-issues-for-ci.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Controls and open issues of a CI, with owners (GRC: Policy and Compliance)

Microsoft SQL Server version of the warehouse SQL in [22-grc-controls-and-issues-for-ci.md](../22-grc-controls-and-issues-for-ci.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Controls per CI with their open issues

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
issue_item AS (                            -- both ways an issue points to an item, without duplicates
  SELECT i.sys_id AS issue_sys_id, i.item AS item_sys_id
  FROM sn_grc_issue i
  WHERE i.item IS NOT NULL
  UNION
  SELECT m.sn_grc_issue, m.sn_grc_item
  FROM sn_grc_m2m_issue_item m
),
open_issue AS (
  SELECT x.item_sys_id, i.sys_id, i.number, i.short_description, i.state, i.due_date,
         i.issue_manager, i.assigned_to, i.assignment_group
  FROM issue_item x
  JOIN sn_grc_issue i ON i.sys_id = x.issue_sys_id
  WHERE i.active = 'true'
)
SELECT
  c.sys_id               AS control_sys_id,
  c.number               AS control_number,
  c.name                 AS control_name,
  obj.name               AS control_objective,
  cs.label               AS control_status,
  cst.label              AS control_state,
  c.exempt,
  c.key_control,
  co.name                AS control_owner,
  cg.name                AS control_owning_group,
  e.name                 AS entity_name,
  eo.name                AS entity_owner,
  ci.sys_id              AS ci_sys_id,
  ci.name                AS ci_name,
  ci.sys_class_name      AS ci_class,
  cio.name               AS ci_owner,
  sg.name                AS ci_support_group,
  oi.sys_id              AS issue_sys_id,
  oi.number              AS issue_number,
  oi.short_description   AS issue_short_description,
  ist.label              AS issue_state,
  oi.due_date            AS issue_due_date,
  im.name                AS issue_manager,
  ia.name                AS issue_assigned_to,
  ig.name                AS issue_assignment_group
FROM sn_compliance_control c
JOIN sn_grc_profile e            ON e.sys_id   = c.profile
JOIN cmdb_ci ci                  ON ci.sys_id  = e.cmdb_ci
LEFT JOIN sn_grc_content obj     ON obj.sys_id = c.content
LEFT JOIN sys_user co            ON co.sys_id  = c.owner
LEFT JOIN sys_user_group cg      ON cg.sys_id  = c.owning_group
LEFT JOIN sys_user eo            ON eo.sys_id  = e.owned_by
LEFT JOIN sys_user cio           ON cio.sys_id = ci.owned_by
LEFT JOIN sys_user_group sg      ON sg.sys_id  = ci.support_group
LEFT JOIN open_issue oi          ON oi.item_sys_id = c.sys_id
LEFT JOIN sys_user im            ON im.sys_id  = oi.issue_manager
LEFT JOIN sys_user ia            ON ia.sys_id  = oi.assigned_to
LEFT JOIN sys_user_group ig      ON ig.sys_id  = oi.assignment_group
LEFT JOIN choice_en cs           ON cs.name = 'sn_compliance_control' AND cs.element = 'status' AND cs.value = c.status
LEFT JOIN choice_en cst          ON cst.name = 'sn_compliance_control' AND cst.element = 'state' AND cst.value = c.state
LEFT JOIN choice_en ist          ON ist.name = 'sn_grc_issue' AND ist.element = 'state'
                                AND ist.value = CAST(oi.state AS nvarchar(40))
WHERE c.state <> 'retired'
ORDER BY ci.name, c.number, oi.number;
```

## 2. All open issues per CI

```sql
SELECT
  i.sys_id               AS issue_sys_id,
  i.number               AS issue_number,
  i.short_description    AS issue_short_description,
  i.state                AS issue_state,
  i.due_date,
  ci.sys_id              AS ci_sys_id,
  ci.name                AS ci_name,
  e.name                 AS entity_name,
  im.name                AS issue_manager,
  mg.name                AS issue_manager_group,
  ia.name                AS assigned_to,
  ig.name                AS assignment_group
FROM sn_grc_issue i
JOIN sn_grc_profile e            ON e.sys_id  = i.profile
JOIN cmdb_ci ci                  ON ci.sys_id = e.cmdb_ci
LEFT JOIN sys_user im            ON im.sys_id = i.issue_manager
LEFT JOIN sys_user_group mg      ON mg.sys_id = i.issue_manager_group
LEFT JOIN sys_user ia            ON ia.sys_id = i.assigned_to
LEFT JOIN sys_user_group ig      ON ig.sys_id = i.assignment_group
WHERE i.active = 'true'
ORDER BY ci.name, i.due_date;
```
