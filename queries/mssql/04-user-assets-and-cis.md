---
title: "SQL Server (T-SQL): One person's CIs (owned, managed, assigned, supported) and assets with linked CI"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci
source_query: queries/04-user-assets-and-cis.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): One person's CIs (owned, managed, assigned, supported) and assets with linked CI

Microsoft SQL Server version of the warehouse SQL in [04-user-assets-and-cis.md](../04-user-assets-and-cis.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. CIs of one person, by role

```sql
WITH params AS (
  SELECT 'jane.doe' AS user_name, 'yes' AS include_inactive
),
person AS (
  SELECT pu.sys_id, pu.name, pu.email FROM sys_user pu JOIN params p ON p.user_name = pu.user_name
),
choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
ci_state AS (
  SELECT ci.sys_id AS ci_sys_id,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM cmdb_ci ci
),
ci_role AS (
  SELECT ci.sys_id AS ci_sys_id, 'owned_by'     AS role FROM cmdb_ci ci JOIN person p ON ci.owned_by     = p.sys_id
  UNION ALL
  SELECT ci.sys_id, 'managed_by'   FROM cmdb_ci ci JOIN person p ON ci.managed_by   = p.sys_id
  UNION ALL
  SELECT ci.sys_id, 'assigned_to'  FROM cmdb_ci ci JOIN person p ON ci.assigned_to  = p.sys_id
  UNION ALL
  SELECT ci.sys_id, 'supported_by' FROM cmdb_ci ci JOIN person p ON ci.supported_by = p.sys_id
)
SELECT
  r.ci_sys_id,
  r.role,
  ci.name              AS ci_name,
  ci.sys_class_name    AS ci_class,
  cls.label            AS ci_class_label,
  ci.serial_number     AS ci_serial_number,
  cst.status_group,
  CASE WHEN cst.status_group = 'Retired' THEN 'yes' ELSE 'no' END AS is_retired,
  ci.install_status    AS ci_status_value,
  COALESCE(stc.label, stb.label) AS ci_status_label,
  opl.label            AS ci_operational_status_label,
  sg.name              AS support_group_name,
  ast.asset_tag        AS asset_tag
FROM ci_role r
JOIN cmdb_ci ci            ON ci.sys_id  = r.ci_sys_id
JOIN ci_state cst          ON cst.ci_sys_id = r.ci_sys_id
CROSS JOIN params prm
LEFT JOIN sys_db_object  cls ON cls.name   = ci.sys_class_name
LEFT JOIN sys_user_group sg  ON sg.sys_id  = ci.support_group
LEFT JOIN alm_asset      ast ON ast.sys_id = ci.asset
LEFT JOIN choice_en stc      ON stc.name = ci.sys_class_name AND stc.element = 'install_status'
                            AND stc.value = CAST(ci.install_status AS nvarchar(40))
LEFT JOIN choice_en stb      ON stb.name = 'cmdb_ci' AND stb.element = 'install_status'
                            AND stb.value = CAST(ci.install_status AS nvarchar(40))
LEFT JOIN choice_en opl      ON opl.name = 'cmdb_ci' AND opl.element = 'operational_status'
                            AND opl.value = CAST(ci.operational_status AS nvarchar(40))
WHERE prm.include_inactive = 'yes' OR cst.status_group NOT IN ('Retired', 'Inactive')
ORDER BY ci.name, r.role;
```

## 2. Assets of one person, with the linked CI

```sql
WITH params AS (
  SELECT 'jane.doe' AS user_name, 'yes' AS include_inactive
),
choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
ci_state AS (
  SELECT ci.sys_id AS ci_sys_id,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM cmdb_ci ci
),
asset_state AS (
  SELECT ast.sys_id AS asset_sys_id,
         CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM alm_asset ast
)
SELECT
  ast.sys_id                  AS asset_sys_id,
  ast.sys_class_name          AS asset_class,
  ast.asset_tag,
  ast.display_name            AS asset_display_name,
  ast.serial_number,
  mdl.display_name            AS model_name,
  mc.name                     AS model_category_name,
  ass.status_group            AS asset_status_group,
  CASE WHEN ass.status_group = 'Retired' THEN 'yes' ELSE 'no' END AS asset_is_retired,
  ast.retired                 AS asset_retired_date,
  cst.status_group            AS ci_status_group,
  ast.install_status          AS asset_state_value,
  st.label                    AS asset_state_label,
  ast.substatus               AS asset_substatus_value,
  sst.label                   AS asset_substatus_label,
  asg.name                    AS assigned_to_name,
  own.name                    AS owned_by_name,
  mgd.name                    AS managed_by_name,
  rsv.name                    AS reserved_for_name,
  cc.code                     AS cost_center_code,
  loc.name                    AS location_name,
  ci.sys_id                   AS ci_sys_id,
  ci.name                     AS ci_name,
  ci.sys_class_name           AS ci_class,
  CASE WHEN ci.sys_id IS NOT NULL AND COALESCE(ci.asset, '') <> ast.sys_id
       THEN 1 ELSE 0 END      AS ci_backlink_broken
FROM alm_asset ast
JOIN asset_state ass            ON ass.asset_sys_id = ast.sys_id
CROSS JOIN params prm
JOIN sys_user u                 ON u.user_name = prm.user_name
                               AND (ast.assigned_to = u.sys_id OR ast.owned_by = u.sys_id OR ast.managed_by = u.sys_id OR ast.supported_by = u.sys_id)
LEFT JOIN cmdb_ci ci            ON ci.sys_id  = ast.ci
LEFT JOIN ci_state cst          ON cst.ci_sys_id = ci.sys_id
LEFT JOIN cmdb_model mdl        ON mdl.sys_id = ast.model
LEFT JOIN cmdb_model_category mc ON mc.sys_id = ast.model_category
LEFT JOIN sys_user asg          ON asg.sys_id = ast.assigned_to
LEFT JOIN sys_user own          ON own.sys_id = ast.owned_by
LEFT JOIN sys_user mgd          ON mgd.sys_id = ast.managed_by
LEFT JOIN sys_user rsv          ON rsv.sys_id = ast.reserved_for
LEFT JOIN cmn_cost_center cc    ON cc.sys_id  = ast.cost_center
LEFT JOIN cmn_location loc      ON loc.sys_id = ast.location
LEFT JOIN choice_en st          ON st.name = 'alm_asset' AND st.element = 'install_status'
                               AND st.value = CAST(ast.install_status AS nvarchar(40))
LEFT JOIN choice_en sst         ON sst.name = 'alm_asset' AND sst.element = 'substatus'
                               AND sst.value = ast.substatus
WHERE prm.include_inactive = 'yes' OR ass.status_group NOT IN ('Retired', 'Inactive')
ORDER BY ast.asset_tag;
```
