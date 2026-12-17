---
title: "SQL Server (T-SQL): Who is responsible and who is accountable for each CI and asset: person, cost center and business unit"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci
source_query: queries/28-accountability-and-ownership.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Who is responsible and who is accountable for each CI and asset: person, cost center and business unit

Microsoft SQL Server version of the warehouse SQL in [28-accountability-and-ownership.md](../28-accountability-and-ownership.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Every item with responsible and accountable person

```sql
WITH params AS (
  SELECT 'yes' AS include_inactive
),
item AS (                                  -- one row per thing: CI with its asset, CI alone, asset alone
  SELECT CASE WHEN ast.sys_id IS NULL THEN 'CI only' ELSE 'CI and asset' END AS item_type,
         COALESCE(ast.sys_id, ci.sys_id) AS item_id,
         ci.sys_id AS ci_sys_id, ast.sys_id AS asset_sys_id,
         ci.name AS item_name, ci.sys_class_name AS class_name, ast.asset_tag,
         COALESCE(NULLIF(ast.assigned_to, ''), NULLIF(ci.assigned_to, '')) AS assigned_to,
         COALESCE(NULLIF(ast.owned_by, ''),    NULLIF(ci.owned_by, ''))    AS owned_by,
         COALESCE(NULLIF(ast.managed_by, ''),  NULLIF(ci.managed_by, ''))  AS managed_by,
         COALESCE(NULLIF(ci.support_group, ''), NULLIF(ast.support_group, '')) AS support_group,
         COALESCE(NULLIF(ast.department, ''),  NULLIF(ci.department, ''))  AS department,
         NULLIF(ci.business_unit, '')  AS business_unit,
         NULLIF(ast.cost_center, '')   AS asset_cost_center,
         NULLIF(ci.cost_center, '')    AS ci_cost_center,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS ci_status_group,
         CASE WHEN ast.sys_id IS NULL THEN NULL ELSE CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END END AS asset_status_group
  FROM cmdb_ci ci
  LEFT JOIN alm_asset ast ON ast.sys_id = ci.asset
  UNION ALL
  SELECT 'Asset only', ast.sys_id, NULLIF(ast.ci, ''), ast.sys_id,
         ast.display_name, ast.sys_class_name, ast.asset_tag,
         NULLIF(ast.assigned_to, ''), NULLIF(ast.owned_by, ''), NULLIF(ast.managed_by, ''),
         NULLIF(ast.support_group, ''), NULLIF(ast.department, ''), CAST(NULL AS nvarchar(32)),
         NULLIF(ast.cost_center, ''), CAST(NULL AS nvarchar(32)),
         CAST(NULL AS nvarchar(20)),
         CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END
  FROM alm_asset ast
  WHERE NOT EXISTS (SELECT 1 FROM cmdb_ci bk WHERE bk.asset = ast.sys_id)
),
resolved AS (
  SELECT i.*,
         COALESCE(i.assigned_to, i.managed_by, i.owned_by) AS responsible_id,
         CASE WHEN i.assigned_to IS NOT NULL THEN 'Assigned to'
              WHEN i.managed_by  IS NOT NULL THEN 'Managed by'
              WHEN i.owned_by    IS NOT NULL THEN 'Owned by'
              ELSE 'None' END AS responsible_from,
         NULLIF(au.cost_center, '') AS user_cost_center,
         COALESCE(i.asset_cost_center, i.ci_cost_center, NULLIF(au.cost_center, ''),
                  NULLIF(ud.cost_center, ''), NULLIF(idp.cost_center, '')) AS billed_cost_center,
         CASE WHEN i.asset_cost_center IS NOT NULL          THEN 'Asset'
              WHEN i.ci_cost_center IS NOT NULL             THEN 'CI'
              WHEN NULLIF(au.cost_center, '') IS NOT NULL   THEN 'Assigned user'
              WHEN NULLIF(ud.cost_center, '') IS NOT NULL   THEN 'Department of assigned user'
              WHEN NULLIF(idp.cost_center, '') IS NOT NULL  THEN 'Department of item'
              ELSE 'None' END AS cost_center_from,
         COALESCE(i.business_unit, NULLIF(idp.business_unit, ''), NULLIF(ud.business_unit, '')) AS business_unit_id,
         CASE WHEN i.business_unit IS NOT NULL               THEN 'CI'
              WHEN NULLIF(idp.business_unit, '') IS NOT NULL THEN 'Department of item'
              WHEN NULLIF(ud.business_unit, '') IS NOT NULL  THEN 'Department of assigned user'
              ELSE 'None' END AS business_unit_from,
         COALESCE(i.department, NULLIF(au.department, ''))   AS department_id
  FROM item i
  CROSS JOIN params p
  LEFT JOIN sys_user au        ON au.sys_id  = i.assigned_to
  LEFT JOIN cmn_department ud  ON ud.sys_id  = au.department
  LEFT JOIN cmn_department idp ON idp.sys_id = i.department
  WHERE p.include_inactive = 'yes'
      OR i.ci_status_group    NOT IN ('Retired', 'Inactive')
      OR i.asset_status_group NOT IN ('Retired', 'Inactive')
),
accountable AS (
  SELECT q.*,
         COALESCE(NULLIF(qcc.manager, ''), q.owned_by, NULLIF(qd.dept_head, ''), NULLIF(qbu.bu_head, '')) AS accountable_id,
         CASE WHEN NULLIF(qcc.manager, '') IS NOT NULL  THEN 'Cost center manager'
              WHEN q.owned_by IS NOT NULL               THEN 'Owned by'
              WHEN NULLIF(qd.dept_head, '') IS NOT NULL THEN 'Department head'
              WHEN NULLIF(qbu.bu_head, '') IS NOT NULL  THEN 'Business unit head'
              ELSE 'None' END AS accountable_from
  FROM resolved q
  LEFT JOIN cmn_cost_center qcc ON qcc.sys_id = q.billed_cost_center
  LEFT JOIN cmn_department qd   ON qd.sys_id  = q.department_id
  LEFT JOIN business_unit qbu   ON qbu.sys_id = q.business_unit_id
)
SELECT
  a.item_type,
  a.item_id,
  a.ci_sys_id,
  a.asset_sys_id,
  a.item_name,
  a.class_name,
  a.asset_tag,
  a.ci_status_group,
  a.asset_status_group,
  rp.name                 AS responsible_person,
  a.responsible_from,
  rp.active               AS responsible_active,
  rm.name                 AS responsible_manager,
  ap.name                 AS accountable_person,
  a.accountable_from,
  ap.active               AS accountable_active,
  ow.name                 AS owned_by_name,
  cc.code                 AS billed_cost_center_code,
  cc.name                 AS billed_cost_center_name,
  a.cost_center_from,
  ucc.code                AS assigned_user_cost_center_code,
  dp.name                 AS department_name,
  bu.name                 AS business_unit_name,
  a.business_unit_from,
  bh.name                 AS business_unit_head,
  sg.name                 AS support_group_name,
  sgm.name                AS support_group_manager,
  CASE WHEN a.accountable_id IS NULL                          THEN 'No accountable person'
       WHEN ap.active = 'false'                                 THEN 'Accountable person is inactive'
       WHEN a.responsible_id IS NULL                          THEN 'No responsible person'
       WHEN rp.active = 'false'                                 THEN 'Responsible person is inactive'
       WHEN a.cost_center_from NOT IN ('Asset', 'CI')         THEN 'No cost center booked'
       WHEN a.user_cost_center <> a.billed_cost_center        THEN 'Billed to another cost center than the user'
       ELSE 'OK' END      AS review
FROM accountable a
LEFT JOIN sys_user rp          ON rp.sys_id  = a.responsible_id
LEFT JOIN sys_user rm          ON rm.sys_id  = rp.manager
LEFT JOIN sys_user ap          ON ap.sys_id  = a.accountable_id
LEFT JOIN sys_user ow          ON ow.sys_id  = a.owned_by
LEFT JOIN cmn_cost_center cc   ON cc.sys_id  = a.billed_cost_center
LEFT JOIN cmn_cost_center ucc  ON ucc.sys_id = a.user_cost_center
LEFT JOIN cmn_department dp    ON dp.sys_id  = a.department_id
LEFT JOIN business_unit bu     ON bu.sys_id  = a.business_unit_id
LEFT JOIN sys_user bh          ON bh.sys_id  = bu.bu_head
LEFT JOIN sys_user_group sg    ON sg.sys_id  = a.support_group
LEFT JOIN sys_user sgm         ON sgm.sys_id = sg.manager
WHERE 1 = 1
-- AND cc.code = 'CC-4100'
-- AND bu.name = 'Finance'
-- AND (rp.user_name = 'jane.doe' OR ap.user_name = 'jane.doe')
ORDER BY bu.name, cc.code, a.item_name;
```

## 2. Counts per business unit, cost center and accountable person

```sql
WITH params AS (
  SELECT 'yes' AS include_inactive
),
item AS (                                  -- one row per thing: CI with its asset, CI alone, asset alone
  SELECT CASE WHEN ast.sys_id IS NULL THEN 'CI only' ELSE 'CI and asset' END AS item_type,
         COALESCE(ast.sys_id, ci.sys_id) AS item_id,
         ci.sys_id AS ci_sys_id, ast.sys_id AS asset_sys_id,
         ci.name AS item_name, ci.sys_class_name AS class_name, ast.asset_tag,
         COALESCE(NULLIF(ast.assigned_to, ''), NULLIF(ci.assigned_to, '')) AS assigned_to,
         COALESCE(NULLIF(ast.owned_by, ''),    NULLIF(ci.owned_by, ''))    AS owned_by,
         COALESCE(NULLIF(ast.managed_by, ''),  NULLIF(ci.managed_by, ''))  AS managed_by,
         COALESCE(NULLIF(ci.support_group, ''), NULLIF(ast.support_group, '')) AS support_group,
         COALESCE(NULLIF(ast.department, ''),  NULLIF(ci.department, ''))  AS department,
         NULLIF(ci.business_unit, '')  AS business_unit,
         NULLIF(ast.cost_center, '')   AS asset_cost_center,
         NULLIF(ci.cost_center, '')    AS ci_cost_center,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS ci_status_group,
         CASE WHEN ast.sys_id IS NULL THEN NULL ELSE CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END END AS asset_status_group
  FROM cmdb_ci ci
  LEFT JOIN alm_asset ast ON ast.sys_id = ci.asset
  UNION ALL
  SELECT 'Asset only', ast.sys_id, NULLIF(ast.ci, ''), ast.sys_id,
         ast.display_name, ast.sys_class_name, ast.asset_tag,
         NULLIF(ast.assigned_to, ''), NULLIF(ast.owned_by, ''), NULLIF(ast.managed_by, ''),
         NULLIF(ast.support_group, ''), NULLIF(ast.department, ''), CAST(NULL AS nvarchar(32)),
         NULLIF(ast.cost_center, ''), CAST(NULL AS nvarchar(32)),
         CAST(NULL AS nvarchar(20)),
         CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END
  FROM alm_asset ast
  WHERE NOT EXISTS (SELECT 1 FROM cmdb_ci bk WHERE bk.asset = ast.sys_id)
),
resolved AS (
  SELECT i.*,
         COALESCE(i.assigned_to, i.managed_by, i.owned_by) AS responsible_id,
         CASE WHEN i.assigned_to IS NOT NULL THEN 'Assigned to'
              WHEN i.managed_by  IS NOT NULL THEN 'Managed by'
              WHEN i.owned_by    IS NOT NULL THEN 'Owned by'
              ELSE 'None' END AS responsible_from,
         NULLIF(au.cost_center, '') AS user_cost_center,
         COALESCE(i.asset_cost_center, i.ci_cost_center, NULLIF(au.cost_center, ''),
                  NULLIF(ud.cost_center, ''), NULLIF(idp.cost_center, '')) AS billed_cost_center,
         CASE WHEN i.asset_cost_center IS NOT NULL          THEN 'Asset'
              WHEN i.ci_cost_center IS NOT NULL             THEN 'CI'
              WHEN NULLIF(au.cost_center, '') IS NOT NULL   THEN 'Assigned user'
              WHEN NULLIF(ud.cost_center, '') IS NOT NULL   THEN 'Department of assigned user'
              WHEN NULLIF(idp.cost_center, '') IS NOT NULL  THEN 'Department of item'
              ELSE 'None' END AS cost_center_from,
         COALESCE(i.business_unit, NULLIF(idp.business_unit, ''), NULLIF(ud.business_unit, '')) AS business_unit_id,
         CASE WHEN i.business_unit IS NOT NULL               THEN 'CI'
              WHEN NULLIF(idp.business_unit, '') IS NOT NULL THEN 'Department of item'
              WHEN NULLIF(ud.business_unit, '') IS NOT NULL  THEN 'Department of assigned user'
              ELSE 'None' END AS business_unit_from,
         COALESCE(i.department, NULLIF(au.department, ''))   AS department_id
  FROM item i
  CROSS JOIN params p
  LEFT JOIN sys_user au        ON au.sys_id  = i.assigned_to
  LEFT JOIN cmn_department ud  ON ud.sys_id  = au.department
  LEFT JOIN cmn_department idp ON idp.sys_id = i.department
  WHERE p.include_inactive = 'yes'
      OR i.ci_status_group    NOT IN ('Retired', 'Inactive')
      OR i.asset_status_group NOT IN ('Retired', 'Inactive')
),
accountable AS (
  SELECT q.*,
         COALESCE(NULLIF(qcc.manager, ''), q.owned_by, NULLIF(qd.dept_head, ''), NULLIF(qbu.bu_head, '')) AS accountable_id,
         CASE WHEN NULLIF(qcc.manager, '') IS NOT NULL  THEN 'Cost center manager'
              WHEN q.owned_by IS NOT NULL               THEN 'Owned by'
              WHEN NULLIF(qd.dept_head, '') IS NOT NULL THEN 'Department head'
              WHEN NULLIF(qbu.bu_head, '') IS NOT NULL  THEN 'Business unit head'
              ELSE 'None' END AS accountable_from
  FROM resolved q
  LEFT JOIN cmn_cost_center qcc ON qcc.sys_id = q.billed_cost_center
  LEFT JOIN cmn_department qd   ON qd.sys_id  = q.department_id
  LEFT JOIN business_unit qbu   ON qbu.sys_id = q.business_unit_id
)
SELECT
  bu.name                 AS business_unit_name,
  cc.code                 AS billed_cost_center_code,
  cc.name                 AS billed_cost_center_name,
  ap.name                 AS accountable_person,
  a.accountable_from,
  COUNT(*)                AS items,
  COUNT(DISTINCT a.responsible_id) AS responsible_people,
  SUM(CASE WHEN a.responsible_id <> a.accountable_id THEN 1 ELSE 0 END)           AS items_responsible_differs,
  SUM(CASE WHEN a.user_cost_center <> a.billed_cost_center THEN 1 ELSE 0 END)     AS items_billed_elsewhere,
  SUM(CASE WHEN a.cost_center_from IN ('Asset', 'CI') THEN 0 ELSE 1 END)          AS items_without_booking
FROM accountable a
LEFT JOIN business_unit bu     ON bu.sys_id = a.business_unit_id
LEFT JOIN cmn_cost_center cc   ON cc.sys_id = a.billed_cost_center
LEFT JOIN sys_user ap          ON ap.sys_id = a.accountable_id
GROUP BY bu.name, cc.code, cc.name, ap.name, a.accountable_from
ORDER BY bu.name, cc.code, items DESC;
```
