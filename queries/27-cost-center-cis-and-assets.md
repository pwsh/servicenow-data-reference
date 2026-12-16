---
title: "Every CI and asset of a cost center and its child cost centers"
kind: query
release: brazil
base_table: cmn_cost_center
tags: [cmn_cost_center, cost_center, hierarchy, child-cost-centers, cmdb_ci, alm_asset, finance, chargeback, retired, status]
uses:
  - cmn_cost_center.sys_id
  - cmn_cost_center.code
  - cmn_cost_center.parent
  - alm_asset.sys_id
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - alm_asset.asset_tag
  - alm_asset.assigned_to
  - cmdb_ci.assigned_to
  - alm_asset.owned_by
  - cmdb_ci.owned_by
  - alm_asset.managed_by
  - cmdb_ci.managed_by
  - cmdb_ci.support_group
  - alm_asset.support_group
  - alm_asset.department
  - cmdb_ci.department
  - cmdb_ci.business_unit
  - alm_asset.cost_center
  - cmdb_ci.cost_center
  - cmdb_ci.operational_status
  - cmdb_ci.install_status
  - alm_asset.install_status
  - cmdb_ci.asset
  - alm_asset.ci
  - alm_asset.display_name
  - alm_asset.sys_class_name
  - cmn_cost_center.name
  - sys_user.name
  - sys_user_group.name
  - sys_user.sys_id
  - cmn_cost_center.manager
  - sys_user_group.sys_id
  - cmn_cost_center.valid_to
rest_paths:
  - cmdb_ci:cost_center.code
  - cmdb_ci:cost_center.parent.code
  - cmdb_ci:cost_center.manager.name
  - cmdb_ci:owned_by.name
  - cmdb_ci:assigned_to.name
  - cmdb_ci:support_group.name
  - cmdb_ci:asset.cost_center
  - cmdb_ci:asset.cost_center.code
  - alm_asset:cost_center.code
  - alm_asset:cost_center.parent.code
  - alm_asset:cost_center.manager.name
  - alm_asset:owned_by.name
  - alm_asset:assigned_to.name
  - alm_asset:ci.name
  - cmn_cost_center:parent.code
  - cmn_cost_center:manager.name
---

# Every CI and asset of a cost center and its children

**TL;DR for models:** CIs and assets each have their own `cost_center`. The hierarchy is `cmn_cost_center.parent`. One row here is one **item**: a CI with its asset, a CI alone, or an asset alone, so nothing counts twice. When both records have a cost center and they differ, the asset's value wins and the row is marked. Keys: `item_id`, `ci_sys_id`, `asset_sys_id`, `cost_center_sys_id`. Counts for all cost centers at once are in [query 02](02-cost-center-rollup.md).

The columns and choice values were checked on a Brazil instance. The SQL was tested on a small made-up dataset, not yet on a real replica. The REST calls have not been run.

`status_group` is worked out by these queries, it is not a ServiceNow column: **Active** (including on order and in stock, because those statuses can lag behind real use), **Inactive** (absent, stolen, missing, non-operational, consumed) or **Retired**. The rule is in [concepts/cmdb-identification-and-lifecycle.md](../concepts/cmdb-identification-and-lifecycle.md#one-status-rule-for-reports).

## REST Table API

### Step 1: the child cost centers

```http
GET https://<instance>.service-now.com/api/now/table/cmn_cost_center?sysparm_query=parentIN<ids of the level above>&sysparm_fields=sys_id,code,name,parent,parent.code,manager.name,valid_to&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Start with the sys_id of the cost center. Repeat with the sys_ids just found until nothing comes back. No result on the first call means it has no children.

### Step 2: the items

```http
GET https://<instance>.service-now.com/api/now/table/alm_asset?sysparm_query=cost_centerIN<ids>&sysparm_fields=sys_id,asset_tag,display_name,install_status,cost_center,cost_center.code,cost_center.manager.name,owned_by.name,assigned_to.name,ci,ci.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=cost_centerIN<ids>&sysparm_fields=sys_id,name,sys_class_name,install_status,operational_status,cost_center,cost_center.code,owned_by.name,assigned_to.name,support_group.name,asset,asset.cost_center,asset.cost_center.code&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

- Join the two answers on `cmdb_ci.asset` = `alm_asset.sys_id`.
- Drop a CI when `asset.cost_center` is filled and is not in your list: it is billed elsewhere.
- Leave out retired and inactive records with `^install_statusNOT IN7,8,100^operational_statusNOT IN2,6^sys_class_name!=cmdb_ci_business_app^ORinstall_status!=3` (CIs) and `^install_statusNOT IN7,8,10` (assets).

One level of children in a single call: `cost_center.code=<code>^ORcost_center.parent.code=<code>`.

## Database view (sys_db_view)

Use `u_ci_cost_center_v` from [query 02](02-cost-center-rollup.md) and filter on the cost center and its direct children:

```text
cc_code=<code>^ORpar_code=<code>
```

A view cannot go deeper than the levels you join.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/27-cost-center-cis-and-assets.md](mssql/27-cost-center-cis-and-assets.md), which has complete T-SQL statements.

Set `params`: the cost center code, whether children count (`yes` / `no`), and whether retired and inactive items are shown (`yes` / `no`).

### Items of the cost center

```sql
WITH RECURSIVE params AS (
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
         NULLIF(ast.support_group, ''), NULLIF(ast.department, ''), CAST(NULL AS VARCHAR(32)),
         NULLIF(ast.cost_center, ''), CAST(NULL AS VARCHAR(32)),
         CAST(NULL AS VARCHAR(20)),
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

### Counts per cost center in the tree

Each item counts only for its own cost center, so these rows can be added up. Cost centers without items show zeros.

```sql
-- add after the CTEs of the first statement:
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

## Notes / pitfalls

- **Status of a pair.** The CI and the asset each have a status. With `include_inactive` = `no`, an item is left out only when neither of its records is active or waiting for use. An active CI on a retired asset therefore stays visible, which is usually an error worth finding.
- **Items without a cost center** are in no tree. [Query 28](28-accountability-and-ownership.md) lists them and looks for a cost center through the user or the department.
- **One-way links.** An asset that names a CI, while the CI does not name the asset, appears as two items. Query 04 shows how to find these.
- **Expired cost centers** are not filtered out, because items may still be booked on them. Check `valid_to`.
- **Codes may not be unique.** Use the sys_id in `cc_tree` to be exact.

## Gaps

- Whether your cost centers have children depends on your data. An empty `parent` everywhere means no hierarchy.
