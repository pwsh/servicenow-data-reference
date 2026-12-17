---
title: "SQL Server (T-SQL): Every CI and asset under a manager and their reporting structure, by person and by group"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci
source_query: queries/26-manager-org-cis-and-assets.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Every CI and asset under a manager and their reporting structure, by person and by group

Microsoft SQL Server version of the warehouse SQL in [26-manager-org-cis-and-assets.md](../26-manager-org-cis-and-assets.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Every item with person, relation and group

```sql
WITH params AS (
  SELECT 'jane.doe' AS manager_id, 'yes' AS include_inactive
),
org_tree (top_id, person_id, branch_id, org_level) AS (
  SELECT tu.sys_id, tu.sys_id, tu.sys_id, 0
  FROM sys_user tu
  JOIN params p ON p.manager_id = tu.user_name OR p.manager_id = tu.employee_number OR p.manager_id = tu.sys_id
  UNION ALL
  SELECT o.top_id, ru.sys_id,
         CASE WHEN o.org_level = 0 THEN ru.sys_id ELSE o.branch_id END,   -- the direct report this person sits under
         o.org_level + 1
  FROM org_tree o
  JOIN sys_user ru ON ru.manager = o.person_id
  WHERE ru.sys_id <> o.top_id             -- stops if the reporting line runs in a circle
),
choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
item_record AS (                           -- one row per record: every CI and every asset
  SELECT 'CI' AS record_type,
         ci.sys_id AS record_sys_id,
         COALESCE(NULLIF(ci.asset, ''), ci.sys_id) AS item_id,
         ci.sys_id AS ci_sys_id, NULLIF(ci.asset, '') AS asset_sys_id,
         ci.name AS record_name, ci.sys_class_name AS class_name, ci.serial_number,
         ci.owned_by, ci.managed_by, ci.assigned_to, ci.supported_by,
         ci.support_group, ci.managed_by_group, ci.assignment_group, ci.change_control,
         ci.cost_center, ci.install_status, ci.operational_status,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM cmdb_ci ci
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.sys_id, NULLIF(ast.ci, ''), ast.sys_id,
         ast.display_name, ast.sys_class_name, ast.serial_number,
         ast.owned_by, ast.managed_by, ast.assigned_to, ast.supported_by,
         ast.support_group, CAST(NULL AS nvarchar(32)), CAST(NULL AS nvarchar(32)), CAST(NULL AS nvarchar(32)),
         ast.cost_center, ast.install_status, CAST(NULL AS INTEGER),
         CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END
  FROM alm_asset ast
),
relation AS (
  SELECT r.record_sys_id, 'Owned by' AS relation_name, 'Person' AS attribution, r.owned_by AS person_id, CAST(NULL AS nvarchar(32)) AS group_id
  FROM item_record r WHERE r.owned_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by', 'Person', r.managed_by, CAST(NULL AS nvarchar(32)) FROM item_record r WHERE r.managed_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assigned to', 'Person', r.assigned_to, CAST(NULL AS nvarchar(32)) FROM item_record r WHERE r.assigned_to IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Supported by', 'Person', r.supported_by, CAST(NULL AS nvarchar(32)) FROM item_record r WHERE r.supported_by IS NOT NULL
  UNION ALL                                -- groups count for the person who manages the group
  SELECT r.record_sys_id, 'Support group', 'Group', sgr.manager, sgr.sys_id
  FROM item_record r JOIN sys_user_group sgr ON sgr.sys_id = r.support_group
  UNION ALL
  SELECT r.record_sys_id, 'Managed by group', 'Group', mgr.manager, mgr.sys_id
  FROM item_record r JOIN sys_user_group mgr ON mgr.sys_id = r.managed_by_group
)
SELECT
  o.org_level,
  br.name                 AS direct_report_branch,
  u.sys_id                AS person_sys_id,
  u.name                  AS person_name,
  u.title                 AS person_title,
  u.active                AS person_active,
  um.name                 AS person_manager,
  rel.attribution,
  rel.relation_name,
  g.name                  AS via_group,
  r.record_type,
  r.record_sys_id,
  r.item_id,
  r.ci_sys_id,
  r.asset_sys_id,
  r.record_name,
  r.class_name,
  r.status_group,
  COALESCE(stc.label, stb.label) AS status_label,
  ow.name                 AS item_owner,
  isg.name                AS item_support_group,
  cc.code                 AS cost_center_code
FROM org_tree o
JOIN sys_user u            ON u.sys_id = o.person_id
JOIN relation rel          ON rel.person_id = o.person_id
JOIN item_record r         ON r.record_sys_id = rel.record_sys_id
CROSS JOIN params p
LEFT JOIN sys_user br      ON br.sys_id  = o.branch_id
LEFT JOIN sys_user um      ON um.sys_id  = u.manager
LEFT JOIN sys_user_group g ON g.sys_id   = rel.group_id
LEFT JOIN sys_user ow      ON ow.sys_id  = r.owned_by
LEFT JOIN sys_user_group isg ON isg.sys_id = r.support_group
LEFT JOIN cmn_cost_center cc ON cc.sys_id = r.cost_center
LEFT JOIN choice_en stc    ON stc.name = r.class_name AND stc.element = 'install_status'
                          AND stc.value = CAST(r.install_status AS nvarchar(40))
LEFT JOIN choice_en stb    ON stb.name = CASE WHEN r.record_type = 'CI' THEN 'cmdb_ci' ELSE 'alm_asset' END
                          AND stb.element = 'install_status'
                          AND stb.value = CAST(r.install_status AS nvarchar(40))
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
ORDER BY o.org_level, u.name, r.record_name, rel.relation_name;
```

## 2. Counts per person

```sql
WITH params AS (
  SELECT 'jane.doe' AS manager_id, 'yes' AS include_inactive
),
org_tree (top_id, person_id, branch_id, org_level) AS (
  SELECT tu.sys_id, tu.sys_id, tu.sys_id, 0
  FROM sys_user tu
  JOIN params p ON p.manager_id = tu.user_name OR p.manager_id = tu.employee_number OR p.manager_id = tu.sys_id
  UNION ALL
  SELECT o.top_id, ru.sys_id,
         CASE WHEN o.org_level = 0 THEN ru.sys_id ELSE o.branch_id END,   -- the direct report this person sits under
         o.org_level + 1
  FROM org_tree o
  JOIN sys_user ru ON ru.manager = o.person_id
  WHERE ru.sys_id <> o.top_id             -- stops if the reporting line runs in a circle
),
choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
item_record AS (                           -- one row per record: every CI and every asset
  SELECT 'CI' AS record_type,
         ci.sys_id AS record_sys_id,
         COALESCE(NULLIF(ci.asset, ''), ci.sys_id) AS item_id,
         ci.sys_id AS ci_sys_id, NULLIF(ci.asset, '') AS asset_sys_id,
         ci.name AS record_name, ci.sys_class_name AS class_name, ci.serial_number,
         ci.owned_by, ci.managed_by, ci.assigned_to, ci.supported_by,
         ci.support_group, ci.managed_by_group, ci.assignment_group, ci.change_control,
         ci.cost_center, ci.install_status, ci.operational_status,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM cmdb_ci ci
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.sys_id, NULLIF(ast.ci, ''), ast.sys_id,
         ast.display_name, ast.sys_class_name, ast.serial_number,
         ast.owned_by, ast.managed_by, ast.assigned_to, ast.supported_by,
         ast.support_group, CAST(NULL AS nvarchar(32)), CAST(NULL AS nvarchar(32)), CAST(NULL AS nvarchar(32)),
         ast.cost_center, ast.install_status, CAST(NULL AS INTEGER),
         CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END
  FROM alm_asset ast
),
relation AS (
  SELECT r.record_sys_id, 'Owned by' AS relation_name, 'Person' AS attribution, r.owned_by AS person_id, CAST(NULL AS nvarchar(32)) AS group_id
  FROM item_record r WHERE r.owned_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by', 'Person', r.managed_by, CAST(NULL AS nvarchar(32)) FROM item_record r WHERE r.managed_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assigned to', 'Person', r.assigned_to, CAST(NULL AS nvarchar(32)) FROM item_record r WHERE r.assigned_to IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Supported by', 'Person', r.supported_by, CAST(NULL AS nvarchar(32)) FROM item_record r WHERE r.supported_by IS NOT NULL
  UNION ALL                                -- groups count for the person who manages the group
  SELECT r.record_sys_id, 'Support group', 'Group', sgr.manager, sgr.sys_id
  FROM item_record r JOIN sys_user_group sgr ON sgr.sys_id = r.support_group
  UNION ALL
  SELECT r.record_sys_id, 'Managed by group', 'Group', mgr.manager, mgr.sys_id
  FROM item_record r JOIN sys_user_group mgr ON mgr.sys_id = r.managed_by_group
),
person_item AS (
  SELECT rel.person_id, rel.relation_name, rel.attribution, r.item_id, r.status_group
  FROM relation rel
  JOIN item_record r ON r.record_sys_id = rel.record_sys_id
  CROSS JOIN params p
  WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
)
SELECT
  o.org_level,
  br.name                 AS direct_report_branch,
  u.sys_id                AS person_sys_id,
  u.name                  AS person_name,
  u.active                AS person_active,
  um.name                 AS person_manager,
  COUNT(DISTINCT pi.item_id)                                                         AS items_total,
  COUNT(DISTINCT CASE WHEN pi.relation_name = 'Owned by'    THEN pi.item_id END)     AS items_owned,
  COUNT(DISTINCT CASE WHEN pi.relation_name = 'Managed by'  THEN pi.item_id END)     AS items_managed,
  COUNT(DISTINCT CASE WHEN pi.relation_name = 'Assigned to' THEN pi.item_id END)     AS items_assigned,
  COUNT(DISTINCT CASE WHEN pi.attribution = 'Group'         THEN pi.item_id END)     AS items_via_managed_groups,
  COUNT(DISTINCT CASE WHEN pi.status_group = 'Retired'      THEN pi.item_id END)     AS items_retired
FROM org_tree o
JOIN sys_user u            ON u.sys_id  = o.person_id
LEFT JOIN sys_user br      ON br.sys_id = o.branch_id
LEFT JOIN sys_user um      ON um.sys_id = u.manager
LEFT JOIN person_item pi   ON pi.person_id = o.person_id
GROUP BY o.org_level, br.name, u.sys_id, u.name, u.active, um.name
ORDER BY o.org_level, br.name, u.name;
```

## 3. Counts per direct report

```sql
WITH params AS (
  SELECT 'jane.doe' AS manager_id, 'yes' AS include_inactive
),
org_tree (top_id, person_id, branch_id, org_level) AS (
  SELECT tu.sys_id, tu.sys_id, tu.sys_id, 0
  FROM sys_user tu
  JOIN params p ON p.manager_id = tu.user_name OR p.manager_id = tu.employee_number OR p.manager_id = tu.sys_id
  UNION ALL
  SELECT o.top_id, ru.sys_id,
         CASE WHEN o.org_level = 0 THEN ru.sys_id ELSE o.branch_id END,   -- the direct report this person sits under
         o.org_level + 1
  FROM org_tree o
  JOIN sys_user ru ON ru.manager = o.person_id
  WHERE ru.sys_id <> o.top_id             -- stops if the reporting line runs in a circle
),
choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
item_record AS (                           -- one row per record: every CI and every asset
  SELECT 'CI' AS record_type,
         ci.sys_id AS record_sys_id,
         COALESCE(NULLIF(ci.asset, ''), ci.sys_id) AS item_id,
         ci.sys_id AS ci_sys_id, NULLIF(ci.asset, '') AS asset_sys_id,
         ci.name AS record_name, ci.sys_class_name AS class_name, ci.serial_number,
         ci.owned_by, ci.managed_by, ci.assigned_to, ci.supported_by,
         ci.support_group, ci.managed_by_group, ci.assignment_group, ci.change_control,
         ci.cost_center, ci.install_status, ci.operational_status,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM cmdb_ci ci
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.sys_id, NULLIF(ast.ci, ''), ast.sys_id,
         ast.display_name, ast.sys_class_name, ast.serial_number,
         ast.owned_by, ast.managed_by, ast.assigned_to, ast.supported_by,
         ast.support_group, CAST(NULL AS nvarchar(32)), CAST(NULL AS nvarchar(32)), CAST(NULL AS nvarchar(32)),
         ast.cost_center, ast.install_status, CAST(NULL AS INTEGER),
         CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END
  FROM alm_asset ast
),
relation AS (
  SELECT r.record_sys_id, 'Owned by' AS relation_name, 'Person' AS attribution, r.owned_by AS person_id, CAST(NULL AS nvarchar(32)) AS group_id
  FROM item_record r WHERE r.owned_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by', 'Person', r.managed_by, CAST(NULL AS nvarchar(32)) FROM item_record r WHERE r.managed_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assigned to', 'Person', r.assigned_to, CAST(NULL AS nvarchar(32)) FROM item_record r WHERE r.assigned_to IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Supported by', 'Person', r.supported_by, CAST(NULL AS nvarchar(32)) FROM item_record r WHERE r.supported_by IS NOT NULL
  UNION ALL                                -- groups count for the person who manages the group
  SELECT r.record_sys_id, 'Support group', 'Group', sgr.manager, sgr.sys_id
  FROM item_record r JOIN sys_user_group sgr ON sgr.sys_id = r.support_group
  UNION ALL
  SELECT r.record_sys_id, 'Managed by group', 'Group', mgr.manager, mgr.sys_id
  FROM item_record r JOIN sys_user_group mgr ON mgr.sys_id = r.managed_by_group
)
SELECT
  br.sys_id               AS branch_sys_id,
  br.name                 AS direct_report_branch,
  COUNT(DISTINCT o.person_id)    AS people_with_items,
  COUNT(DISTINCT r.item_id)      AS items_total,
  COUNT(DISTINCT CASE WHEN rel.attribution = 'Person' THEN r.item_id END) AS items_via_people,
  COUNT(DISTINCT CASE WHEN rel.attribution = 'Group'  THEN r.item_id END) AS items_via_groups
FROM org_tree o
JOIN sys_user br           ON br.sys_id = o.branch_id
JOIN relation rel          ON rel.person_id = o.person_id
JOIN item_record r         ON r.record_sys_id = rel.record_sys_id
CROSS JOIN params p
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
GROUP BY br.sys_id, br.name
ORDER BY items_total DESC;
```

## Notes

- The reporting line is recursive. SQL Server stops after 100 levels.
- For a large CMDB, write `item_record` and `relation` to indexed temporary tables first.
