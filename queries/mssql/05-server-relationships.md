---
title: "SQL Server (T-SQL): Server relationships in both directions (cmdb_rel_ci) with type, names and classes"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_rel_ci
source_query: queries/05-server-relationships.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Server relationships in both directions (cmdb_rel_ci) with type, names and classes

Microsoft SQL Server version of the warehouse SQL in [05-server-relationships.md](../05-server-relationships.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Relationships of servers, both directions

```sql
-- Normalise every relationship to "from the CI's point of view".
WITH rel_sides AS (
  SELECT r.sys_id AS rel_sys_id, r.parent AS ci_sys_id, r.child  AS related_ci_sys_id,
         'parent' AS ci_side, t.name AS rel_type_name, t.parent_descriptor AS phrase
  FROM cmdb_rel_ci r
  LEFT JOIN cmdb_rel_type t ON t.sys_id = r.type
  UNION ALL
  SELECT r.sys_id, r.child, r.parent,
         'child', t.name, t.child_descriptor
  FROM cmdb_rel_ci r
  LEFT JOIN cmdb_rel_type t ON t.sys_id = r.type
)
SELECT
  s.sys_id              AS ci_sys_id,
  s.name                AS ci_name,
  s.sys_class_name      AS ci_class,
  scls.label            AS ci_class_label,
  rs.ci_side,                                  -- side the server is on
  rs.rel_type_name,                            -- e.g. 'Runs on::Runs'
  rs.phrase,                                   -- read: <server> <phrase> <related CI>
  o.sys_id              AS related_ci_sys_id,
  o.name                AS related_ci_name,
  o.sys_class_name      AS related_ci_class,
  ocls.label            AS related_ci_class_label,
  osg.name              AS related_support_group,
  rs.rel_sys_id
FROM cmdb_ci_server s
JOIN rel_sides rs            ON rs.ci_sys_id = s.sys_id
JOIN cmdb_ci o               ON o.sys_id     = rs.related_ci_sys_id
LEFT JOIN sys_db_object scls ON scls.name    = s.sys_class_name
LEFT JOIN sys_db_object ocls ON ocls.name    = o.sys_class_name
LEFT JOIN sys_user_group osg ON osg.sys_id   = o.support_group
WHERE s.install_status = 1
ORDER BY s.name, rs.rel_type_name, o.name;
```

## 2. Network adapters and IP addresses

```sql
SELECT
  s.sys_id          AS ci_sys_id,
  s.name            AS ci_name,
  n.sys_id          AS nic_sys_id,
  n.name            AS nic_name,
  n.mac_address,
  n.ip_address      AS nic_ip_address,
  ip.sys_id         AS ip_sys_id,
  ip.ip_address     AS ip_address,
  ip.ip_version
FROM cmdb_ci_server s
JOIN cmdb_ci_network_adapter n ON n.cmdb_ci = s.sys_id
LEFT JOIN cmdb_ci_ip_address ip ON ip.nic   = n.sys_id
ORDER BY s.name, n.name;
```
