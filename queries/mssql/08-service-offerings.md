---
title: "SQL Server (T-SQL): Service offerings with parent business/technology service, owners, support groups and cost centers"
kind: query
dialect: tsql
release: brazil
base_table: service_offering
source_query: queries/08-service-offerings.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Service offerings with parent business/technology service, owners, support groups and cost centers

Microsoft SQL Server version of the warehouse SQL in [08-service-offerings.md](../08-service-offerings.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Offerings with parent service

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
)
SELECT
  so.sys_id                    AS ci_sys_id,
  so.name                      AS offering_name,
  so.service_classification    AS offering_classification_value,
  so_cl.label                  AS offering_classification_label,
  own.name                     AS offering_owner,
  own.email                    AS offering_owner_email,
  mgr.name                     AS offering_managed_by,
  sg.name                      AS offering_support_group,
  ag.name                      AS offering_assignment_group,
  chg.name                     AS offering_change_group,
  cc.code                      AS offering_cost_center_code,
  cc.name                      AS offering_cost_center_name,
  ps.sys_id                    AS parent_service_sys_id,
  ps.name                      AS parent_service_name,
  ps.sys_class_name            AS parent_service_class,
  ps_cls.label                 AS parent_service_class_label,
  ps_cl.label                  AS parent_service_classification_label,
  pown.name                    AS parent_service_owner,
  psg.name                     AS parent_service_support_group,
  pcc.code                     AS parent_service_cost_center_code
FROM service_offering so
LEFT JOIN sys_user        own    ON own.sys_id   = so.owned_by
LEFT JOIN sys_user        mgr    ON mgr.sys_id   = so.managed_by
LEFT JOIN sys_user_group  sg     ON sg.sys_id    = so.support_group
LEFT JOIN sys_user_group  ag     ON ag.sys_id    = so.assignment_group
LEFT JOIN sys_user_group  chg    ON chg.sys_id   = so.change_control
LEFT JOIN cmn_cost_center cc     ON cc.sys_id    = so.cost_center
LEFT JOIN cmdb_ci_service ps     ON ps.sys_id    = so.parent
LEFT JOIN sys_db_object   ps_cls ON ps_cls.name  = ps.sys_class_name
LEFT JOIN sys_user        pown   ON pown.sys_id  = ps.owned_by
LEFT JOIN sys_user_group  psg    ON psg.sys_id   = ps.support_group
LEFT JOIN cmn_cost_center pcc    ON pcc.sys_id   = ps.cost_center
-- service_classification is defined on cmdb_ci_service; its choice list is stored under that table
LEFT JOIN choice_en so_cl ON so_cl.name = 'cmdb_ci_service' AND so_cl.element = 'service_classification'
                         AND so_cl.value = so.service_classification
LEFT JOIN choice_en ps_cl ON ps_cl.name = 'cmdb_ci_service' AND ps_cl.element = 'service_classification'
                         AND ps_cl.value = ps.service_classification
WHERE so.install_status = 1
ORDER BY ps.name, so.name;
```

## 2. Offerings with service instances

```sql
SELECT so.sys_id AS ci_sys_id, so.name AS offering_name, t.name AS rel_type,
       si.sys_id AS service_instance_sys_id, si.name AS service_instance_name, si.sys_class_name AS service_instance_class
FROM service_offering so
JOIN cmdb_rel_ci r    ON r.parent = so.sys_id
JOIN cmdb_rel_type t  ON t.sys_id = r.type AND t.name IN ('Depends on::Used by', 'Contains::Contained by')
JOIN cmdb_ci si       ON si.sys_id = r.child;
```
