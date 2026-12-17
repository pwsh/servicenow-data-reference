---
title: "SQL Server (T-SQL): CI ownership, support and cost center (any CI, plus server-only variant)"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci
source_query: queries/01-ci-ownership-and-cost-center.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): CI ownership, support and cost center (any CI, plus server-only variant)

Microsoft SQL Server version of the warehouse SQL in [01-ci-ownership-and-cost-center.md](../01-ci-ownership-and-cost-center.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. CIs with owner, groups, cost center and labels

```sql
-- One label per (table, column, value) in English. Dedupe, because sys_choice can hold
-- several rows for the same value (dependent values, overrides).
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
)
SELECT
  ci.sys_id                     AS ci_sys_id,
  ci.name                       AS ci_name,
  ci.sys_class_name             AS ci_class,
  cls.label                     AS ci_class_label,
  own.name                      AS owned_by_name,
  own.user_name                 AS owned_by_user_name,
  own.email                     AS owned_by_email,
  mgr.name                      AS managed_by_name,
  asg.name                      AS assigned_to_name,
  sup.name                      AS supported_by_name,
  sg.name                       AS support_group_name,
  ag.name                       AS assignment_group_name,
  cc.name                       AS cost_center_name,
  cc.code                       AS cost_center_code,
  dep.name                      AS department_name,
  co.name                       AS company_name,
  loc.name                      AS location_name,
  mfr.name                      AS manufacturer_name,
  mdl.display_name              AS model_name,
  ci.install_status             AS install_status_value,
  COALESCE(is_cls.label, is_base.label)  AS install_status_label,
  ci.operational_status         AS operational_status_value,
  COALESCE(os_cls.label, os_base.label)  AS operational_status_label
FROM cmdb_ci ci
LEFT JOIN sys_db_object  cls ON cls.name   = ci.sys_class_name
LEFT JOIN sys_user       own ON own.sys_id = ci.owned_by
LEFT JOIN sys_user       mgr ON mgr.sys_id = ci.managed_by
LEFT JOIN sys_user       asg ON asg.sys_id = ci.assigned_to
LEFT JOIN sys_user       sup ON sup.sys_id = ci.supported_by
LEFT JOIN sys_user_group sg  ON sg.sys_id  = ci.support_group
LEFT JOIN sys_user_group ag  ON ag.sys_id  = ci.assignment_group
LEFT JOIN cmn_cost_center cc ON cc.sys_id  = ci.cost_center
LEFT JOIN cmn_department dep ON dep.sys_id = ci.department
LEFT JOIN core_company   co  ON co.sys_id  = ci.company
LEFT JOIN core_company   mfr ON mfr.sys_id = ci.manufacturer
LEFT JOIN cmn_location   loc ON loc.sys_id = ci.location
LEFT JOIN cmdb_model     mdl ON mdl.sys_id = ci.model_id
-- Choice labels: a class may override the list (name = the class), else fall back to the
-- table that defines the column (cmdb_ci).
LEFT JOIN choice_en is_cls  ON is_cls.name = ci.sys_class_name AND is_cls.element = 'install_status'
                           AND is_cls.value = CAST(ci.install_status AS nvarchar(40))
LEFT JOIN choice_en is_base ON is_base.name = 'cmdb_ci' AND is_base.element = 'install_status'
                           AND is_base.value = CAST(ci.install_status AS nvarchar(40))
LEFT JOIN choice_en os_cls  ON os_cls.name = ci.sys_class_name AND os_cls.element = 'operational_status'
                           AND os_cls.value = CAST(ci.operational_status AS nvarchar(40))
LEFT JOIN choice_en os_base ON os_base.name = 'cmdb_ci' AND os_base.element = 'operational_status'
                           AND os_base.value = CAST(ci.operational_status AS nvarchar(40))
WHERE ci.install_status = 1;
```

## 2. Servers only, with server columns

```sql
-- One label per (table, column, value) in English. Dedupe, because sys_choice can hold
-- several rows for the same value (dependent values, overrides).
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
ci_ownership AS (
  SELECT
    ci.sys_id                     AS ci_sys_id,
    ci.name                       AS ci_name,
    ci.sys_class_name             AS ci_class,
    cls.label                     AS ci_class_label,
    own.name                      AS owned_by_name,
    own.user_name                 AS owned_by_user_name,
    own.email                     AS owned_by_email,
    mgr.name                      AS managed_by_name,
    asg.name                      AS assigned_to_name,
    sup.name                      AS supported_by_name,
    sg.name                       AS support_group_name,
    ag.name                       AS assignment_group_name,
    cc.name                       AS cost_center_name,
    cc.code                       AS cost_center_code,
    dep.name                      AS department_name,
    co.name                       AS company_name,
    loc.name                      AS location_name,
    mfr.name                      AS manufacturer_name,
    mdl.display_name              AS model_name,
    ci.install_status             AS install_status_value,
    COALESCE(is_cls.label, is_base.label)  AS install_status_label,
    ci.operational_status         AS operational_status_value,
    COALESCE(os_cls.label, os_base.label)  AS operational_status_label
  FROM cmdb_ci ci
  LEFT JOIN sys_db_object  cls ON cls.name   = ci.sys_class_name
  LEFT JOIN sys_user       own ON own.sys_id = ci.owned_by
  LEFT JOIN sys_user       mgr ON mgr.sys_id = ci.managed_by
  LEFT JOIN sys_user       asg ON asg.sys_id = ci.assigned_to
  LEFT JOIN sys_user       sup ON sup.sys_id = ci.supported_by
  LEFT JOIN sys_user_group sg  ON sg.sys_id  = ci.support_group
  LEFT JOIN sys_user_group ag  ON ag.sys_id  = ci.assignment_group
  LEFT JOIN cmn_cost_center cc ON cc.sys_id  = ci.cost_center
  LEFT JOIN cmn_department dep ON dep.sys_id = ci.department
  LEFT JOIN core_company   co  ON co.sys_id  = ci.company
  LEFT JOIN core_company   mfr ON mfr.sys_id = ci.manufacturer
  LEFT JOIN cmn_location   loc ON loc.sys_id = ci.location
  LEFT JOIN cmdb_model     mdl ON mdl.sys_id = ci.model_id
  -- Choice labels: a class may override the list (name = the class), else fall back to the
  -- table that defines the column (cmdb_ci).
  LEFT JOIN choice_en is_cls  ON is_cls.name = ci.sys_class_name AND is_cls.element = 'install_status'
                             AND is_cls.value = CAST(ci.install_status AS nvarchar(40))
  LEFT JOIN choice_en is_base ON is_base.name = 'cmdb_ci' AND is_base.element = 'install_status'
                             AND is_base.value = CAST(ci.install_status AS nvarchar(40))
  LEFT JOIN choice_en os_cls  ON os_cls.name = ci.sys_class_name AND os_cls.element = 'operational_status'
                             AND os_cls.value = CAST(ci.operational_status AS nvarchar(40))
  LEFT JOIN choice_en os_base ON os_base.name = 'cmdb_ci' AND os_base.element = 'operational_status'
                             AND os_base.value = CAST(ci.operational_status AS nvarchar(40))
  WHERE ci.install_status = 1
)
SELECT o.*,
       srv.host_name,
       srv.fqdn,
       srv.ip_address,
       srv.os,            -- choice column; label via choice_en (name='cmdb_ci_computer', element='os') if needed
       srv.os_version
FROM ci_ownership o
JOIN cmdb_ci_server srv ON srv.sys_id = o.ci_sys_id;
```
