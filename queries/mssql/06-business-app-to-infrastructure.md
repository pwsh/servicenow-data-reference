---
title: "SQL Server (T-SQL): Business application → service instance → application → server, with owners, support groups and cost centers per level"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci_business_app
source_query: queries/06-business-app-to-infrastructure.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Business application → service instance → application → server, with owners, support groups and cost centers per level

Microsoft SQL Server version of the warehouse SQL in [06-business-app-to-infrastructure.md](../06-business-app-to-infrastructure.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Business application to server

```sql
WITH rel AS (
  SELECT r.parent, r.child, t.name AS type_name
  FROM cmdb_rel_ci r
  JOIN cmdb_rel_type t ON t.sys_id = r.type
),
hop1 AS (            -- business app -> service instance
  SELECT r.parent AS ba_sys_id, r.child AS si_sys_id, r.type_name
  FROM rel r
  JOIN cmdb_ci_service_auto si ON si.sys_id = r.child
  WHERE r.type_name IN ('Uses::Used by', 'Consumes::Consumed by')
),
hop2 AS (            -- service instance -> application
  SELECT r.parent AS si_sys_id, r.child AS app_sys_id
  FROM rel r
  JOIN cmdb_ci_appl ap ON ap.sys_id = r.child
  WHERE r.type_name = 'Depends on::Used by'
),
hop3 AS (            -- application -> server
  SELECT r.parent AS app_sys_id, r.child AS srv_sys_id
  FROM rel r
  JOIN cmdb_ci_server srv ON srv.sys_id = r.child
  WHERE r.type_name = 'Runs on::Runs'
)
SELECT
  ba.sys_id            AS ci_sys_id,
  ba.name              AS business_app_name,
  ba.number            AS business_app_number,        -- inferred column
  bu.name              AS business_unit_name,         -- inferred column
  ba_own.name          AS business_app_owner,
  ba_sg.name           AS business_app_support_group,
  ba_cc.code           AS business_app_cost_center_code,
  h1.type_name         AS ba_to_si_rel_type,
  si.sys_id            AS service_instance_sys_id,
  si.name              AS service_instance_name,
  si_cls.label         AS service_instance_class_label,
  si_own.name          AS service_instance_owner,
  si_sg.name           AS service_instance_support_group,
  si_cc.code           AS service_instance_cost_center_code,
  ap.sys_id            AS application_sys_id,
  ap.name              AS application_name,
  ap_cls.label         AS application_class_label,
  ap.version           AS application_version,        -- inferred column
  ap_own.name          AS application_owner,
  ap_sg.name           AS application_support_group,
  ap_cc.code           AS application_cost_center_code,
  srv.sys_id           AS server_sys_id,
  srv.name             AS server_name,
  srv_cls.label        AS server_class_label,
  srv_own.name         AS server_owner,
  srv_sg.name          AS server_support_group,
  srv_cc.code          AS server_cost_center_code
FROM cmdb_ci_business_app ba
LEFT JOIN business_unit   bu      ON bu.sys_id      = ba.business_unit
LEFT JOIN sys_user        ba_own  ON ba_own.sys_id  = ba.owned_by
LEFT JOIN sys_user_group  ba_sg   ON ba_sg.sys_id   = ba.support_group
LEFT JOIN cmn_cost_center ba_cc   ON ba_cc.sys_id   = ba.cost_center
LEFT JOIN hop1 h1                 ON h1.ba_sys_id   = ba.sys_id
LEFT JOIN cmdb_ci_service_auto si ON si.sys_id      = h1.si_sys_id
LEFT JOIN sys_db_object   si_cls  ON si_cls.name    = si.sys_class_name
LEFT JOIN sys_user        si_own  ON si_own.sys_id  = si.owned_by
LEFT JOIN sys_user_group  si_sg   ON si_sg.sys_id   = si.support_group
LEFT JOIN cmn_cost_center si_cc   ON si_cc.sys_id   = si.cost_center
LEFT JOIN hop2 h2                 ON h2.si_sys_id   = si.sys_id
LEFT JOIN cmdb_ci_appl    ap      ON ap.sys_id      = h2.app_sys_id
LEFT JOIN sys_db_object   ap_cls  ON ap_cls.name    = ap.sys_class_name
LEFT JOIN sys_user        ap_own  ON ap_own.sys_id  = ap.owned_by
LEFT JOIN sys_user_group  ap_sg   ON ap_sg.sys_id   = ap.support_group
LEFT JOIN cmn_cost_center ap_cc   ON ap_cc.sys_id   = ap.cost_center
LEFT JOIN hop3 h3                 ON h3.app_sys_id  = ap.sys_id
LEFT JOIN cmdb_ci_server  srv     ON srv.sys_id     = h3.srv_sys_id
LEFT JOIN sys_db_object   srv_cls ON srv_cls.name   = srv.sys_class_name
LEFT JOIN sys_user        srv_own ON srv_own.sys_id = srv.owned_by
LEFT JOIN sys_user_group  srv_sg  ON srv_sg.sys_id  = srv.support_group
LEFT JOIN cmn_cost_center srv_cc  ON srv_cc.sys_id  = srv.cost_center
WHERE ba.install_status = 1
ORDER BY ba.name, si.name, ap.name, srv.name;
```
