---
title: "SQL Server (T-SQL): A group's CIs and assets: supported, managed, or held by its members, with status"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci
source_query: queries/25-group-cis-and-assets.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): A group's CIs and assets: supported, managed, or held by its members, with status

Microsoft SQL Server version of the warehouse SQL in [25-group-cis-and-assets.md](../25-group-cis-and-assets.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Items that point at the group

```sql
WITH params AS (
  SELECT 'Network Support' AS group_name, 'yes' AS include_child_groups, 'yes' AS include_inactive
),
group_tree (top_group_id, group_id, group_level) AS (
  SELECT tg.sys_id, tg.sys_id, 0
  FROM sys_user_group tg
  JOIN params p ON p.group_name = tg.name
  UNION ALL
  SELECT t.top_group_id, cg.sys_id, t.group_level + 1
  FROM group_tree t
  JOIN sys_user_group cg ON cg.parent = t.group_id
  JOIN params p          ON p.include_child_groups = 'yes'
  WHERE cg.sys_id <> t.top_group_id       -- stops if a group is its own ancestor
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
  SELECT r.record_sys_id, 'Support group' AS relation_name, r.support_group AS group_id FROM item_record r WHERE r.support_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by group', r.managed_by_group FROM item_record r WHERE r.managed_by_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assignment group', r.assignment_group FROM item_record r WHERE r.assignment_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Change group', r.change_control FROM item_record r WHERE r.change_control IS NOT NULL
)
SELECT
  g.name                  AS group_name,
  t.group_level,
  gm.name                 AS group_manager,
  rel.relation_name,
  r.record_type,
  r.record_sys_id,
  r.item_id,
  r.ci_sys_id,
  r.asset_sys_id,
  r.record_name,
  r.class_name,
  r.serial_number,
  r.status_group,
  COALESCE(stc.label, stb.label) AS status_label,
  ow.name                 AS owned_by_name,
  mb.name                 AS managed_by_name,
  asg.name                AS assigned_to_name
FROM group_tree t
JOIN sys_user_group g    ON g.sys_id = t.group_id
JOIN relation rel        ON rel.group_id = t.group_id
JOIN item_record r       ON r.record_sys_id = rel.record_sys_id
CROSS JOIN params p
LEFT JOIN sys_user gm    ON gm.sys_id  = g.manager
LEFT JOIN sys_user ow    ON ow.sys_id  = r.owned_by
LEFT JOIN sys_user mb    ON mb.sys_id  = r.managed_by
LEFT JOIN sys_user asg   ON asg.sys_id = r.assigned_to
LEFT JOIN choice_en stc  ON stc.name = r.class_name AND stc.element = 'install_status'
                        AND stc.value = CAST(r.install_status AS nvarchar(40))
LEFT JOIN choice_en stb  ON stb.name = CASE WHEN r.record_type = 'CI' THEN 'cmdb_ci' ELSE 'alm_asset' END
                        AND stb.element = 'install_status'
                        AND stb.value = CAST(r.install_status AS nvarchar(40))
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
ORDER BY t.group_level, g.name, r.record_name, rel.relation_name;
```

## 2. Items of the group's members

```sql
WITH params AS (
  SELECT 'Network Support' AS group_name, 'yes' AS include_child_groups, 'yes' AS include_inactive
),
group_tree (top_group_id, group_id, group_level) AS (
  SELECT tg.sys_id, tg.sys_id, 0
  FROM sys_user_group tg
  JOIN params p ON p.group_name = tg.name
  UNION ALL
  SELECT t.top_group_id, cg.sys_id, t.group_level + 1
  FROM group_tree t
  JOIN sys_user_group cg ON cg.parent = t.group_id
  JOIN params p          ON p.include_child_groups = 'yes'
  WHERE cg.sys_id <> t.top_group_id       -- stops if a group is its own ancestor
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
  SELECT r.record_sys_id, 'Support group' AS relation_name, r.support_group AS group_id FROM item_record r WHERE r.support_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by group', r.managed_by_group FROM item_record r WHERE r.managed_by_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assignment group', r.assignment_group FROM item_record r WHERE r.assignment_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Change group', r.change_control FROM item_record r WHERE r.change_control IS NOT NULL
),
person_relation AS (
  SELECT r.record_sys_id, 'Owned by member' AS relation_name, r.owned_by AS person_id FROM item_record r WHERE r.owned_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by member', r.managed_by FROM item_record r WHERE r.managed_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assigned to member', r.assigned_to FROM item_record r WHERE r.assigned_to IS NOT NULL
)
SELECT
  g.name                  AS group_name,
  t.group_level,
  u.sys_id                AS person_sys_id,
  u.name                  AS person_name,
  u.active                AS person_active,
  pr.relation_name,
  r.record_type,
  r.record_sys_id,
  r.item_id,
  r.ci_sys_id,
  r.asset_sys_id,
  r.record_name,
  r.class_name,
  r.status_group
FROM group_tree t
JOIN sys_user_group g       ON g.sys_id = t.group_id
JOIN sys_user_grmember mem  ON mem.[group] = t.group_id
JOIN sys_user u             ON u.sys_id = mem.[user]
JOIN person_relation pr     ON pr.person_id = u.sys_id
JOIN item_record r          ON r.record_sys_id = pr.record_sys_id
CROSS JOIN params p
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
ORDER BY g.name, u.name, r.record_name, pr.relation_name;
```

## 3. Counts per group, relation and status

```sql
WITH params AS (
  SELECT 'Network Support' AS group_name, 'yes' AS include_child_groups, 'yes' AS include_inactive
),
group_tree (top_group_id, group_id, group_level) AS (
  SELECT tg.sys_id, tg.sys_id, 0
  FROM sys_user_group tg
  JOIN params p ON p.group_name = tg.name
  UNION ALL
  SELECT t.top_group_id, cg.sys_id, t.group_level + 1
  FROM group_tree t
  JOIN sys_user_group cg ON cg.parent = t.group_id
  JOIN params p          ON p.include_child_groups = 'yes'
  WHERE cg.sys_id <> t.top_group_id       -- stops if a group is its own ancestor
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
  SELECT r.record_sys_id, 'Support group' AS relation_name, r.support_group AS group_id FROM item_record r WHERE r.support_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by group', r.managed_by_group FROM item_record r WHERE r.managed_by_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assignment group', r.assignment_group FROM item_record r WHERE r.assignment_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Change group', r.change_control FROM item_record r WHERE r.change_control IS NOT NULL
)
SELECT
  g.sys_id                AS group_sys_id,
  g.name                  AS group_name,
  rel.relation_name,
  r.status_group,
  COUNT(DISTINCT r.item_id)      AS items,
  COUNT(DISTINCT CASE WHEN r.record_type = 'CI' THEN r.record_sys_id END)    AS ci_records,
  COUNT(DISTINCT CASE WHEN r.record_type = 'Asset' THEN r.record_sys_id END) AS asset_records
FROM group_tree t
JOIN sys_user_group g    ON g.sys_id = t.group_id
JOIN relation rel        ON rel.group_id = t.group_id
JOIN item_record r       ON r.record_sys_id = rel.record_sys_id
CROSS JOIN params p
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
GROUP BY g.sys_id, g.name, rel.relation_name, r.status_group
ORDER BY g.name, rel.relation_name, r.status_group;
```

## Notes

- The group tree is recursive. SQL Server stops after 100 levels.
- For a large CMDB, write `item_record` to an indexed temporary table first.
