---
title: "SQL Server (T-SQL): Groups: manager, parent, type, members (with user details) and the CIs each group supports"
kind: query
dialect: tsql
release: brazil
base_table: sys_user_group
source_query: queries/03-group-membership.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Groups: manager, parent, type, members (with user details) and the CIs each group supports

Microsoft SQL Server version of the warehouse SQL in [03-group-membership.md](../03-group-membership.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Groups with manager, parent, cost center and type

```sql
SELECT
  g.sys_id            AS group_sys_id,
  g.name              AS group_name,
  g.email             AS group_email,
  g.active            AS group_active,
  m.name              AS manager_name,
  m.email             AS manager_email,
  p.name              AS parent_group_name,
  cc.code             AS cost_center_code,
  cc.name             AS cost_center_name,
  gt.name             AS group_type_name      -- one row per type; NULL if no type
FROM sys_user_group g
LEFT JOIN sys_user            m  ON m.sys_id  = g.manager
LEFT JOIN sys_user_group      p  ON p.sys_id  = g.parent
LEFT JOIN cmn_cost_center     cc ON cc.sys_id = g.cost_center
-- type is a glide_list: comma-separated sys_ids in one string
LEFT JOIN sys_user_group_type gt
       ON (',' + g.type + ',') LIKE ('%,' + gt.sys_id + ',%')
WHERE g.active = 'true'
ORDER BY g.name, gt.name;
```

## 2. Group members

```sql
SELECT
  g.sys_id      AS group_sys_id,
  g.name        AS group_name,
  gm_mgr.name   AS group_manager_name,
  u.sys_id      AS user_sys_id,
  u.name        AS user_name,
  u.user_name   AS user_login,
  u.email       AS user_email,
  u.title       AS user_title,
  d.name        AS user_department,
  um.name       AS user_manager_name
FROM sys_user_grmember gm
JOIN sys_user_group     g      ON g.sys_id      = gm.[group]
JOIN sys_user           u      ON u.sys_id      = gm.[user]
LEFT JOIN sys_user      gm_mgr ON gm_mgr.sys_id = g.manager
LEFT JOIN cmn_department d     ON d.sys_id      = u.department
LEFT JOIN sys_user      um     ON um.sys_id     = u.manager
WHERE g.active = 'true' AND u.active = 'true'
ORDER BY g.name, u.name;
```

## 3. CIs per support group with members

```sql
SELECT
  ci.sys_id          AS ci_sys_id,
  ci.name            AS ci_name,
  ci.sys_class_name  AS ci_class,
  cls.label          AS ci_class_label,
  sg.sys_id          AS support_group_sys_id,
  sg.name            AS support_group_name,
  sgm.name           AS support_group_manager,
  ag.name            AS assignment_group_name,
  u.name             AS member_name,
  u.email            AS member_email
FROM cmdb_ci ci
JOIN sys_user_group          sg  ON sg.sys_id  = ci.support_group
LEFT JOIN sys_db_object      cls ON cls.name   = ci.sys_class_name
LEFT JOIN sys_user           sgm ON sgm.sys_id = sg.manager
LEFT JOIN sys_user_group     ag  ON ag.sys_id  = ci.assignment_group
LEFT JOIN sys_user_grmember  gm  ON gm.[group] = sg.sys_id
LEFT JOIN sys_user           u   ON u.sys_id   = gm.[user] AND u.active = 'true'
WHERE ci.install_status = 1
ORDER BY sg.name, ci.name, u.name;
```
