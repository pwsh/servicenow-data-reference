---
title: "SQL Server (T-SQL): Every CI and asset of a cost center and its child cost centers"
kind: query
dialect: tsql
release: brazil
base_table: cmn_cost_center
source_query: queries/27-cost-center-cis-and-assets.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Every CI and asset of a cost center and its child cost centers

Microsoft SQL Server version of the warehouse SQL in [27-cost-center-cis-and-assets.md](../27-cost-center-cis-and-assets.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Items of the cost center and its children

```sql
WITH params AS (
  SELECT 'CC-4100' AS cost_center_code, 'yes' AS include_children, 'yes' AS include_inactive
),
cc_tree (top_id, cost_center_id, cc_level) AS (
  SELECT tc.sys_id, tc.sys_id, 0
  FROM cmn_cost_center tc
  JOIN params p ON p.cost_center_code = tc.code
  UNION ALL
  SELECT t.top_id, ch.sys_id, t.cc_level + 1
  FROM cc_tree t
  JOIN cmn_cost_center ch ON ch.parent = t.cost_center_id
  JOIN params p           ON p.include_children = 'yes'
  WHERE ch.sys_id <> t.top_id             -- stops if a cost center is its own ancestor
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
cc_item AS (
  SELECT i.*, COALESCE(i.asset_cost_center, i.ci_cost_center) AS cost_center_id
  FROM item i
  CROSS JOIN params p
  WHERE p.include_inactive = 'yes'
      OR i.ci_status_group    NOT IN ('Retired', 'Inactive')
      OR i.asset_status_group NOT IN ('Retired', 'Inactive')
)
SELECT
  t.cc_level,
  cc.sys_id               AS cost_center_sys_id,
  cc.code                 AS cost_center_code,
  cc.name                 AS cost_center_name,
  par.code                AS parent_code,
  ccm.name                AS cost_center_manager,
  x.item_type,
  x.item_id,
  x.ci_sys_id,
  x.asset_sys_id,
  x.item_name,
  x.class_name,
  x.asset_tag,
  x.ci_status_group,
  x.asset_status_group,
  ow.name                 AS owned_by_name,
  asg.name                AS assigned_to_name,
  sg.name                 AS support_group_name,
  occ.code                AS ci_cost_center_code,
  CASE WHEN x.asset_cost_center IS NOT NULL THEN 'Asset' ELSE 'CI' END AS cost_center_from,
  CASE WHEN x.asset_cost_center <> x.ci_cost_center THEN 'yes' ELSE 'no' END AS ci_and_asset_differ
FROM cc_tree t
JOIN cmn_cost_center cc       ON cc.sys_id = t.cost_center_id
JOIN cc_item x                ON x.cost_center_id = t.cost_center_id
LEFT JOIN cmn_cost_center par ON par.sys_id = cc.parent
LEFT JOIN cmn_cost_center occ ON occ.sys_id = x.ci_cost_center
LEFT JOIN sys_user ccm        ON ccm.sys_id = cc.manager
LEFT JOIN sys_user ow         ON ow.sys_id  = x.owned_by
LEFT JOIN sys_user asg        ON asg.sys_id = x.assigned_to
LEFT JOIN sys_user_group sg   ON sg.sys_id  = x.support_group
ORDER BY t.cc_level, cc.code, x.item_name;
```

## 2. Counts per cost center in the tree

```sql
WITH params AS (
  SELECT 'CC-4100' AS cost_center_code, 'yes' AS include_children, 'yes' AS include_inactive
),
cc_tree (top_id, cost_center_id, cc_level) AS (
  SELECT tc.sys_id, tc.sys_id, 0
  FROM cmn_cost_center tc
  JOIN params p ON p.cost_center_code = tc.code
  UNION ALL
  SELECT t.top_id, ch.sys_id, t.cc_level + 1
  FROM cc_tree t
  JOIN cmn_cost_center ch ON ch.parent = t.cost_center_id
  JOIN params p           ON p.include_children = 'yes'
  WHERE ch.sys_id <> t.top_id             -- stops if a cost center is its own ancestor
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
cc_item AS (
  SELECT i.*, COALESCE(i.asset_cost_center, i.ci_cost_center) AS cost_center_id
  FROM item i
  CROSS JOIN params p
  WHERE p.include_inactive = 'yes'
      OR i.ci_status_group    NOT IN ('Retired', 'Inactive')
      OR i.asset_status_group NOT IN ('Retired', 'Inactive')
)
SELECT
  t.cc_level,
  cc.sys_id               AS cost_center_sys_id,
  cc.code                 AS cost_center_code,
  cc.name                 AS cost_center_name,
  par.code                AS parent_code,
  ccm.name                AS cost_center_manager,
  COUNT(x.item_id)        AS items,
  COUNT(x.ci_sys_id)      AS items_with_ci,
  COUNT(x.asset_sys_id)   AS items_with_asset,
  SUM(CASE WHEN x.asset_status_group = 'Retired' OR (x.asset_sys_id IS NULL AND x.ci_status_group = 'Retired')
           THEN 1 ELSE 0 END) AS items_retired
FROM cc_tree t
JOIN cmn_cost_center cc       ON cc.sys_id = t.cost_center_id
LEFT JOIN cmn_cost_center par ON par.sys_id = cc.parent
LEFT JOIN sys_user ccm        ON ccm.sys_id = cc.manager
LEFT JOIN cc_item x           ON x.cost_center_id = t.cost_center_id
GROUP BY t.cc_level, cc.sys_id, cc.code, cc.name, par.code, ccm.name
ORDER BY t.cc_level, cc.code;
```

## Notes

- The cost center tree is recursive. SQL Server stops after 100 levels.
