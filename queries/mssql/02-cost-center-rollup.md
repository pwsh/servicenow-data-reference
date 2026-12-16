---
title: "SQL Server (T-SQL): Cost center rollup: manager, parent, CI and asset counts, CIs with owners"
kind: query
dialect: tsql
release: brazil
base_table: cmn_cost_center
source_query: queries/02-cost-center-rollup.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Cost center rollup: manager, parent, CI and asset counts, CIs with owners

Microsoft SQL Server version of the warehouse SQL in [02-cost-center-rollup.md](../02-cost-center-rollup.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Cost centers with CI and asset counts

```sql
WITH ci_counts AS (
  SELECT cost_center, COUNT(*) AS ci_count
  FROM cmdb_ci
  WHERE install_status = 1
  GROUP BY cost_center
),
asset_counts AS (
  SELECT cost_center, COUNT(*) AS asset_count
  FROM alm_asset
  GROUP BY cost_center
)
SELECT
  cc.sys_id                       AS cost_center_sys_id,
  cc.code                         AS cost_center_code,
  cc.name                         AS cost_center_name,
  mgr.name                        AS manager_name,
  mgr.email                       AS manager_email,
  par.code                        AS parent_code,
  par.name                        AS parent_name,
  COALESCE(cic.ci_count, 0)       AS ci_count,
  COALESCE(ac.asset_count, 0)     AS asset_count
FROM cmn_cost_center cc
LEFT JOIN sys_user        mgr ON mgr.sys_id = cc.manager
LEFT JOIN cmn_cost_center par ON par.sys_id = cc.parent
LEFT JOIN ci_counts       cic ON cic.cost_center = cc.sys_id
LEFT JOIN asset_counts    ac  ON ac.cost_center  = cc.sys_id
WHERE cc.valid_to IS NULL OR cc.valid_to >= SYSUTCDATETIME()
ORDER BY cc.code;
```

## 2. CI counts including child cost centers

```sql
WITH cc_tree (ancestor_sys_id, descendant_sys_id) AS (
  SELECT CAST(sys_id AS nvarchar(32)), CAST(sys_id AS nvarchar(32)) FROM cmn_cost_center
  UNION ALL
  SELECT t.ancestor_sys_id, CAST(child.sys_id AS nvarchar(32))
  FROM cc_tree t
  JOIN cmn_cost_center child ON child.parent = t.descendant_sys_id
)
SELECT
  anc.sys_id     AS cost_center_sys_id,
  anc.code       AS cost_center_code,
  anc.name       AS cost_center_name,
  COUNT(ci.sys_id) AS ci_count_incl_children
FROM cc_tree t
JOIN cmn_cost_center anc ON anc.sys_id = t.ancestor_sys_id
LEFT JOIN cmdb_ci ci ON ci.cost_center = t.descendant_sys_id AND ci.install_status = 1
GROUP BY anc.sys_id, anc.code, anc.name;
```

## 3. CIs with effective cost center

```sql
SELECT
  ci.sys_id                                   AS ci_sys_id,
  ci.name                                     AS ci_name,
  ci.sys_class_name                           AS ci_class,
  cls.label                                   AS ci_class_label,
  own.name                                    AS owned_by_name,
  own.email                                   AS owned_by_email,
  mgd.name                                    AS managed_by_name,
  sg.name                                     AS support_group_name,
  ast.sys_id                                  AS asset_sys_id,
  ast.asset_tag                               AS asset_tag,
  ci_cc.code                                  AS ci_cost_center_code,
  ast_cc.code                                 AS asset_cost_center_code,
  COALESCE(ast_cc.code, ci_cc.code)           AS effective_cost_center_code,
  COALESCE(ast_cc.name, ci_cc.name)           AS effective_cost_center_name,
  CASE WHEN ast.sys_id IS NOT NULL
        AND COALESCE(ast.cost_center, '') <> COALESCE(ci.cost_center, '')
       THEN 1 ELSE 0 END                      AS cost_center_mismatch
FROM cmdb_ci ci
LEFT JOIN sys_db_object   cls    ON cls.name     = ci.sys_class_name
LEFT JOIN sys_user        own    ON own.sys_id   = ci.owned_by
LEFT JOIN sys_user        mgd    ON mgd.sys_id   = ci.managed_by
LEFT JOIN sys_user_group  sg     ON sg.sys_id    = ci.support_group
LEFT JOIN alm_asset       ast    ON ast.sys_id   = ci.asset
LEFT JOIN cmn_cost_center ci_cc  ON ci_cc.sys_id = ci.cost_center
LEFT JOIN cmn_cost_center ast_cc ON ast_cc.sys_id = ast.cost_center
WHERE ci.install_status = 1
ORDER BY effective_cost_center_code, ci.name;
```

## Notes

- The second statement is recursive. SQL Server stops with an error after 100 levels, which also catches a cost center that is its own ancestor.
