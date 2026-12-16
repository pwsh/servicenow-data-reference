---
title: "SQL Server (T-SQL): Load balancer topology: device → VIP/service → pool → pool member → backend server, with support groups"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci_lb_service
source_query: queries/07-load-balancer-topology.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Load balancer topology: device → VIP/service → pool → pool member → backend server, with support groups

Microsoft SQL Server version of the warehouse SQL in [07-load-balancer-topology.md](../07-load-balancer-topology.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Load balancer to backend server

```sql
WITH rel AS (
  SELECT r.parent, r.child, t.name AS type_name,
         p.sys_class_name AS parent_class, c.sys_class_name AS child_class
  FROM cmdb_rel_ci r
  JOIN cmdb_rel_type t ON t.sys_id = r.type
  JOIN cmdb_ci p       ON p.sys_id = r.parent
  JOIN cmdb_ci c       ON c.sys_id = r.child
),
vip_pool AS (        -- reference first, relationship fallback (either direction)
  SELECT vs.sys_id AS vs_sys_id, vs.pool AS pool_sys_id
  FROM cmdb_ci_lb_service vs WHERE vs.pool IS NOT NULL
  UNION
  SELECT parent, child FROM rel WHERE parent_class = 'cmdb_ci_lb_service' AND child_class = 'cmdb_ci_lb_pool'
  UNION
  SELECT child, parent FROM rel WHERE parent_class = 'cmdb_ci_lb_pool' AND child_class = 'cmdb_ci_lb_service'
),
pool_member AS (
  SELECT pm.sys_id AS pm_sys_id, pm.pool AS pool_sys_id
  FROM cmdb_ci_lb_pool_member pm WHERE pm.pool IS NOT NULL
  UNION
  SELECT child, parent FROM rel WHERE parent_class = 'cmdb_ci_lb_pool' AND child_class = 'cmdb_ci_lb_pool_member'
  UNION
  SELECT parent, child FROM rel WHERE parent_class = 'cmdb_ci_lb_pool_member' AND child_class = 'cmdb_ci_lb_pool'
),
backend AS (         -- heuristic: member IP = server primary IP, or IP CI -> NIC -> CI
  SELECT pm.sys_id AS pm_sys_id, s.sys_id AS backend_sys_id
  FROM cmdb_ci_lb_pool_member pm
  JOIN cmdb_ci_server s ON s.ip_address = pm.ip_address
  UNION
  SELECT pm.sys_id, n.cmdb_ci
  FROM cmdb_ci_lb_pool_member pm
  JOIN cmdb_ci_ip_address ip     ON ip.ip_address = pm.ip_address
  JOIN cmdb_ci_network_adapter n ON n.sys_id      = ip.nic
)
SELECT
  lb.sys_id                 AS ci_sys_id,            -- load balancer device
  lb.name                   AS lb_name,
  lb_cls.label              AS lb_class_label,
  lb_sg.name                AS lb_support_group,
  vs.sys_id                 AS vip_sys_id,
  vs.name                   AS vip_name,
  vs.ip_address             AS vip_ip,
  vs.port                   AS vip_port,
  vs.server_protocol       AS vip_protocol,         -- choice value; join sys_choice for label
  vs_sg.name                AS vip_support_group,
  vs_own.name               AS vip_owner,
  pl.sys_id                 AS pool_sys_id,
  pl.name                   AS pool_name,
  pl.load_balancing_method  AS pool_method,          -- choice value
  pm.sys_id                 AS member_sys_id,
  pm.name                   AS member_name,
  pm.ip_address             AS member_ip,
  pm.service_port           AS member_port,
  be.sys_id                 AS backend_ci_sys_id,
  be.name                   AS backend_name,
  be.sys_class_name         AS backend_class,
  be_sg.name                AS backend_support_group
FROM cmdb_ci_lb lb
LEFT JOIN sys_db_object      lb_cls ON lb_cls.name   = lb.sys_class_name
LEFT JOIN sys_user_group     lb_sg  ON lb_sg.sys_id  = lb.support_group
LEFT JOIN cmdb_ci_lb_service vs     ON vs.load_balancer = lb.sys_id
LEFT JOIN sys_user_group     vs_sg  ON vs_sg.sys_id  = vs.support_group
LEFT JOIN sys_user           vs_own ON vs_own.sys_id = vs.owned_by
LEFT JOIN vip_pool           vp     ON vp.vs_sys_id  = vs.sys_id
LEFT JOIN cmdb_ci_lb_pool    pl     ON pl.sys_id     = vp.pool_sys_id
LEFT JOIN pool_member        pmx    ON pmx.pool_sys_id = pl.sys_id
LEFT JOIN cmdb_ci_lb_pool_member pm ON pm.sys_id     = pmx.pm_sys_id
LEFT JOIN backend            bk     ON bk.pm_sys_id  = pm.sys_id
LEFT JOIN cmdb_ci            be     ON be.sys_id     = bk.backend_sys_id
LEFT JOIN sys_user_group     be_sg  ON be_sg.sys_id  = be.support_group
ORDER BY lb.name, vs.name, pl.name, pm.name;
```
