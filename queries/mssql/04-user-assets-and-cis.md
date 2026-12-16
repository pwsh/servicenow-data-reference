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

Microsoft SQL Server version of the warehouse SQL in [04-user-assets-and-cis.md](../04-user-assets-and-cis.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. CIs of one person, by role

```sql
WITH person AS (
  SELECT sys_id, name, email FROM sys_user WHERE user_name = 'jane.doe'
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
  sg.name              AS support_group_name,
  ast.asset_tag        AS asset_tag
FROM ci_role r
JOIN cmdb_ci ci            ON ci.sys_id  = r.ci_sys_id
LEFT JOIN sys_db_object  cls ON cls.name   = ci.sys_class_name
LEFT JOIN sys_user_group sg  ON sg.sys_id  = ci.support_group
LEFT JOIN alm_asset      ast ON ast.sys_id = ci.asset
ORDER BY ci.name, r.role;
```

## 2. Assets of one person, with the linked CI

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 0
  GROUP BY name, element, value
)
SELECT
  ast.sys_id                  AS asset_sys_id,
  ast.sys_class_name          AS asset_class,
  ast.asset_tag,
  ast.display_name            AS asset_display_name,
  ast.serial_number,
  mdl.display_name            AS model_name,
  mc.name                     AS model_category_name,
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
JOIN sys_user u                 ON u.user_name = 'jane.doe'
                               AND (ast.assigned_to = u.sys_id OR ast.owned_by = u.sys_id OR ast.managed_by = u.sys_id)
LEFT JOIN cmdb_ci ci            ON ci.sys_id  = ast.ci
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
ORDER BY ast.asset_tag;
```
