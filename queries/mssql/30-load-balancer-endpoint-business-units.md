---
title: "SQL Server (T-SQL): Load balancer endpoints with their backend servers and the business unit that owns each endpoint"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci_lb_service
source_query: queries/30-load-balancer-endpoint-business-units.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Load balancer endpoints with their backend servers and the business unit that owns each endpoint

Microsoft SQL Server version of the warehouse SQL in [30-load-balancer-endpoint-business-units.md](../30-load-balancer-endpoint-business-units.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Every endpoint with its backend servers and owning business unit

```sql
WITH params AS (
  SELECT 'yes' AS include_inactive
),
rel AS (
  SELECT r.parent, r.child, t.name AS type_name,
         p.sys_class_name AS parent_class, c.sys_class_name AS child_class
  FROM cmdb_rel_ci r
  JOIN cmdb_rel_type t ON t.sys_id = r.type
  JOIN cmdb_ci p       ON p.sys_id = r.parent
  JOIN cmdb_ci c       ON c.sys_id = r.child
),
device AS (                                -- reference first, then a relationship to the load balancer
  SELECT v.sys_id AS endpoint_id, COALESCE(NULLIF(v.load_balancer, ''), MIN(dr.child)) AS lb_id
  FROM cmdb_ci_lb_service v
  LEFT JOIN rel dr ON dr.parent = v.sys_id AND dr.type_name IN ('Runs on::Runs', 'Hosted on::Hosts')
  GROUP BY v.sys_id, v.load_balancer
),
endpoint_pool AS (                         -- reference first, relationship in either direction
  SELECT v.sys_id AS endpoint_id, v.pool AS pool_id
  FROM cmdb_ci_lb_service v WHERE NULLIF(v.pool, '') IS NOT NULL
  UNION
  SELECT parent, child FROM rel WHERE parent_class = 'cmdb_ci_lb_service' AND child_class = 'cmdb_ci_lb_pool'
  UNION
  SELECT child, parent FROM rel WHERE parent_class = 'cmdb_ci_lb_pool' AND child_class = 'cmdb_ci_lb_service'
),
pool_member AS (
  SELECT m.sys_id AS member_id, m.pool AS pool_id
  FROM cmdb_ci_lb_pool_member m WHERE NULLIF(m.pool, '') IS NOT NULL
  UNION
  SELECT child, parent FROM rel WHERE parent_class = 'cmdb_ci_lb_pool' AND child_class = 'cmdb_ci_lb_pool_member'
  UNION
  SELECT parent, child FROM rel WHERE parent_class = 'cmdb_ci_lb_pool_member' AND child_class = 'cmdb_ci_lb_pool'
),
server_match AS (                          -- 1 relationship, 2 server IP, 3 IP of a network adapter
  SELECT m.sys_id AS member_id, s.sys_id AS server_id, 1 AS match_rank
  FROM cmdb_ci_lb_pool_member m
  JOIN rel sr          ON sr.parent = m.sys_id
  JOIN cmdb_ci_server s ON s.sys_id = sr.child
  UNION
  SELECT m.sys_id, s.sys_id, 1
  FROM cmdb_ci_lb_pool_member m
  JOIN rel sr          ON sr.child = m.sys_id
  JOIN cmdb_ci_server s ON s.sys_id = sr.parent
  UNION
  SELECT m.sys_id, s.sys_id, 2
  FROM cmdb_ci_lb_pool_member m
  JOIN cmdb_ci_server s ON s.ip_address = m.ip_address
  WHERE NULLIF(m.ip_address, '') IS NOT NULL
  UNION
  SELECT m.sys_id, s.sys_id, 3
  FROM cmdb_ci_lb_pool_member m
  JOIN cmdb_ci_ip_address ip     ON ip.ip_address = m.ip_address
  JOIN cmdb_ci_network_adapter n ON n.sys_id = ip.nic
  JOIN cmdb_ci_server s          ON s.sys_id = n.cmdb_ci
  WHERE NULLIF(m.ip_address, '') IS NOT NULL
),
best_match AS (
  SELECT member_id, MIN(match_rank) AS match_rank FROM server_match GROUP BY member_id
),
backend AS (                               -- one row per endpoint, pool, member and server
  SELECT ep.endpoint_id, ep.pool_id, pmb.member_id, sm.server_id, sm.match_rank
  FROM endpoint_pool ep
  LEFT JOIN pool_member pmb ON pmb.pool_id = ep.pool_id
  LEFT JOIN best_match bm   ON bm.member_id = pmb.member_id
  LEFT JOIN server_match sm ON sm.member_id = bm.member_id AND sm.match_rank = bm.match_rank
),
ci_unit AS (                               -- business unit booked on a CI, and the unit of its owner
  SELECT x.sys_id AS ci_id,
         COALESCE(NULLIF(x.business_unit, ''), NULLIF(xd.business_unit, '')) AS booked_unit,
         NULLIF(od.business_unit, '') AS owner_unit
  FROM cmdb_ci x
  LEFT JOIN cmn_department xd ON xd.sys_id = x.department
  LEFT JOIN sys_user xo       ON xo.sys_id = x.owned_by
  LEFT JOIN cmn_department od ON od.sys_id = xo.department
),
ci_service AS (                            -- services that contain a CI
  SELECT sa.ci_id, sa.service_id FROM svc_ci_assoc sa
  UNION
  SELECT cr.child, sv.sys_id FROM rel cr JOIN cmdb_ci_service sv ON sv.sys_id = cr.parent
),
ci_app AS (                                -- business applications above a CI, directly or through a service
  SELECT cs.ci_id, ba.sys_id AS app_id
  FROM ci_service cs
  JOIN rel ar                  ON ar.child = cs.service_id
  JOIN cmdb_ci_business_app ba ON ba.sys_id = ar.parent
  UNION
  SELECT ar.child, ba.sys_id FROM rel ar JOIN cmdb_ci_business_app ba ON ba.sys_id = ar.parent
),
unit_evidence AS (                         -- every hint about the owner of an endpoint
  SELECT v.sys_id AS endpoint_id, u.booked_unit AS unit_id, 1 AS source_rank, 'Endpoint' AS unit_source, v.sys_id AS source_ci
  FROM cmdb_ci_lb_service v JOIN ci_unit u ON u.ci_id = v.sys_id
  WHERE u.booked_unit IS NOT NULL
  UNION
  SELECT v.sys_id, COALESCE(u.booked_unit, u.owner_unit), 2, 'Business application', ca.app_id
  FROM cmdb_ci_lb_service v JOIN ci_app ca ON ca.ci_id = v.sys_id JOIN ci_unit u ON u.ci_id = ca.app_id
  WHERE COALESCE(u.booked_unit, u.owner_unit) IS NOT NULL
  UNION
  SELECT v.sys_id, u.booked_unit, 3, 'Service', cs.service_id
  FROM cmdb_ci_lb_service v JOIN ci_service cs ON cs.ci_id = v.sys_id JOIN ci_unit u ON u.ci_id = cs.service_id
  WHERE u.booked_unit IS NOT NULL
  UNION
  SELECT v.sys_id, u.owner_unit, 4, 'Endpoint owner', v.sys_id
  FROM cmdb_ci_lb_service v JOIN ci_unit u ON u.ci_id = v.sys_id
  WHERE u.owner_unit IS NOT NULL
  UNION
  SELECT b.endpoint_id, COALESCE(u.booked_unit, u.owner_unit), 5, 'Application of backend server', ca.app_id
  FROM backend b JOIN ci_app ca ON ca.ci_id = b.server_id JOIN ci_unit u ON u.ci_id = ca.app_id
  WHERE COALESCE(u.booked_unit, u.owner_unit) IS NOT NULL
  UNION
  SELECT b.endpoint_id, COALESCE(u.booked_unit, u.owner_unit), 6, 'Backend server', b.server_id
  FROM backend b JOIN ci_unit u ON u.ci_id = b.server_id
  WHERE COALESCE(u.booked_unit, u.owner_unit) IS NOT NULL
),
best_source AS (
  SELECT endpoint_id, MIN(source_rank) AS source_rank FROM unit_evidence GROUP BY endpoint_id
),
owning_unit AS (                           -- more than one unit is possible, for example on a shared endpoint
  SELECT e.endpoint_id, MIN(e.unit_source) AS unit_source,
         COUNT(DISTINCT e.unit_id) AS unit_count, MIN(e.unit_id) AS first_unit_id
  FROM unit_evidence e
  JOIN best_source bs ON bs.endpoint_id = e.endpoint_id AND bs.source_rank = e.source_rank
  GROUP BY e.endpoint_id
)
SELECT
  vs.sys_id             AS ci_sys_id,              -- the endpoint
  lb.sys_id             AS lb_sys_id,
  lb.name               AS lb_name,
  lb.sys_class_name     AS lb_class,
  vs.name               AS endpoint_name,
  vs.ip_address         AS endpoint_ip,
  vs.port               AS endpoint_port,
  CASE
    WHEN vs.operational_status = 6 OR vs.install_status = 7          THEN 'Retired'
    WHEN vs.operational_status = 2 OR vs.install_status IN (8, 100)  THEN 'Inactive'
    ELSE 'Active'
  END                   AS endpoint_status_group,
  CASE WHEN ou.unit_count > 1 THEN 'Several, see the second statement'
       ELSE obu.name END AS owning_business_unit,
  COALESCE(ou.unit_source, 'None') AS owning_unit_from,
  COALESCE(ou.unit_count, 0)       AS owning_unit_count,
  CASE WHEN ou.unit_count > 1 THEN NULL ELSE obh.name END AS business_unit_head,
  pl.sys_id             AS pool_sys_id,
  pl.name               AS pool_name,
  pm.sys_id             AS member_sys_id,
  pm.name               AS member_name,
  pm.ip_address         AS member_ip,
  pm.service_port       AS member_port,
  be.sys_id             AS backend_sys_id,
  be.name               AS backend_name,
  be.sys_class_name     AS backend_class,
  CASE b.match_rank WHEN 1 THEN 'Relationship' WHEN 2 THEN 'Server IP address'
                    WHEN 3 THEN 'Network adapter IP address' ELSE 'No server found' END AS backend_found_by,
  CASE
    WHEN be.sys_id IS NULL                                           THEN NULL
    WHEN be.operational_status = 6 OR be.install_status = 7          THEN 'Retired'
    WHEN be.operational_status = 2 OR be.install_status IN (8, 100)  THEN 'Inactive'
    ELSE 'Active'
  END                   AS backend_status_group,
  bbu.name              AS backend_business_unit,
  lbu.name              AS lb_business_unit
FROM cmdb_ci_lb_service vs
CROSS JOIN params pa
LEFT JOIN device dv          ON dv.endpoint_id = vs.sys_id
LEFT JOIN cmdb_ci lb         ON lb.sys_id  = dv.lb_id
LEFT JOIN ci_unit lu         ON lu.ci_id   = lb.sys_id
LEFT JOIN business_unit lbu  ON lbu.sys_id = COALESCE(lu.booked_unit, lu.owner_unit)
LEFT JOIN owning_unit ou     ON ou.endpoint_id = vs.sys_id
LEFT JOIN business_unit obu  ON obu.sys_id = ou.first_unit_id
LEFT JOIN sys_user obh       ON obh.sys_id = obu.bu_head
LEFT JOIN backend b          ON b.endpoint_id = vs.sys_id
LEFT JOIN cmdb_ci_lb_pool pl ON pl.sys_id  = b.pool_id
LEFT JOIN cmdb_ci_lb_pool_member pm ON pm.sys_id = b.member_id
LEFT JOIN cmdb_ci_server be  ON be.sys_id  = b.server_id
LEFT JOIN ci_unit su         ON su.ci_id   = be.sys_id
LEFT JOIN business_unit bbu  ON bbu.sys_id = COALESCE(su.booked_unit, su.owner_unit)
WHERE (pa.include_inactive = 'yes'
       OR NOT (COALESCE(vs.operational_status, 0) IN (2, 6) OR COALESCE(vs.install_status, 0) IN (7, 8, 100)))
-- AND lb.name = 'f5-prod-01'
-- AND vs.ip_address = '10.10.0.50'
-- AND obu.name = 'Finance'
ORDER BY lb.name, vs.name, pl.name, pm.name, be.name;
```

## 2. Every business unit connected to an endpoint, with the evidence

```sql
WITH params AS (
  SELECT 'yes' AS include_inactive
),
rel AS (
  SELECT r.parent, r.child, t.name AS type_name,
         p.sys_class_name AS parent_class, c.sys_class_name AS child_class
  FROM cmdb_rel_ci r
  JOIN cmdb_rel_type t ON t.sys_id = r.type
  JOIN cmdb_ci p       ON p.sys_id = r.parent
  JOIN cmdb_ci c       ON c.sys_id = r.child
),
device AS (                                -- reference first, then a relationship to the load balancer
  SELECT v.sys_id AS endpoint_id, COALESCE(NULLIF(v.load_balancer, ''), MIN(dr.child)) AS lb_id
  FROM cmdb_ci_lb_service v
  LEFT JOIN rel dr ON dr.parent = v.sys_id AND dr.type_name IN ('Runs on::Runs', 'Hosted on::Hosts')
  GROUP BY v.sys_id, v.load_balancer
),
endpoint_pool AS (                         -- reference first, relationship in either direction
  SELECT v.sys_id AS endpoint_id, v.pool AS pool_id
  FROM cmdb_ci_lb_service v WHERE NULLIF(v.pool, '') IS NOT NULL
  UNION
  SELECT parent, child FROM rel WHERE parent_class = 'cmdb_ci_lb_service' AND child_class = 'cmdb_ci_lb_pool'
  UNION
  SELECT child, parent FROM rel WHERE parent_class = 'cmdb_ci_lb_pool' AND child_class = 'cmdb_ci_lb_service'
),
pool_member AS (
  SELECT m.sys_id AS member_id, m.pool AS pool_id
  FROM cmdb_ci_lb_pool_member m WHERE NULLIF(m.pool, '') IS NOT NULL
  UNION
  SELECT child, parent FROM rel WHERE parent_class = 'cmdb_ci_lb_pool' AND child_class = 'cmdb_ci_lb_pool_member'
  UNION
  SELECT parent, child FROM rel WHERE parent_class = 'cmdb_ci_lb_pool_member' AND child_class = 'cmdb_ci_lb_pool'
),
server_match AS (                          -- 1 relationship, 2 server IP, 3 IP of a network adapter
  SELECT m.sys_id AS member_id, s.sys_id AS server_id, 1 AS match_rank
  FROM cmdb_ci_lb_pool_member m
  JOIN rel sr          ON sr.parent = m.sys_id
  JOIN cmdb_ci_server s ON s.sys_id = sr.child
  UNION
  SELECT m.sys_id, s.sys_id, 1
  FROM cmdb_ci_lb_pool_member m
  JOIN rel sr          ON sr.child = m.sys_id
  JOIN cmdb_ci_server s ON s.sys_id = sr.parent
  UNION
  SELECT m.sys_id, s.sys_id, 2
  FROM cmdb_ci_lb_pool_member m
  JOIN cmdb_ci_server s ON s.ip_address = m.ip_address
  WHERE NULLIF(m.ip_address, '') IS NOT NULL
  UNION
  SELECT m.sys_id, s.sys_id, 3
  FROM cmdb_ci_lb_pool_member m
  JOIN cmdb_ci_ip_address ip     ON ip.ip_address = m.ip_address
  JOIN cmdb_ci_network_adapter n ON n.sys_id = ip.nic
  JOIN cmdb_ci_server s          ON s.sys_id = n.cmdb_ci
  WHERE NULLIF(m.ip_address, '') IS NOT NULL
),
best_match AS (
  SELECT member_id, MIN(match_rank) AS match_rank FROM server_match GROUP BY member_id
),
backend AS (                               -- one row per endpoint, pool, member and server
  SELECT ep.endpoint_id, ep.pool_id, pmb.member_id, sm.server_id, sm.match_rank
  FROM endpoint_pool ep
  LEFT JOIN pool_member pmb ON pmb.pool_id = ep.pool_id
  LEFT JOIN best_match bm   ON bm.member_id = pmb.member_id
  LEFT JOIN server_match sm ON sm.member_id = bm.member_id AND sm.match_rank = bm.match_rank
),
ci_unit AS (                               -- business unit booked on a CI, and the unit of its owner
  SELECT x.sys_id AS ci_id,
         COALESCE(NULLIF(x.business_unit, ''), NULLIF(xd.business_unit, '')) AS booked_unit,
         NULLIF(od.business_unit, '') AS owner_unit
  FROM cmdb_ci x
  LEFT JOIN cmn_department xd ON xd.sys_id = x.department
  LEFT JOIN sys_user xo       ON xo.sys_id = x.owned_by
  LEFT JOIN cmn_department od ON od.sys_id = xo.department
),
ci_service AS (                            -- services that contain a CI
  SELECT sa.ci_id, sa.service_id FROM svc_ci_assoc sa
  UNION
  SELECT cr.child, sv.sys_id FROM rel cr JOIN cmdb_ci_service sv ON sv.sys_id = cr.parent
),
ci_app AS (                                -- business applications above a CI, directly or through a service
  SELECT cs.ci_id, ba.sys_id AS app_id
  FROM ci_service cs
  JOIN rel ar                  ON ar.child = cs.service_id
  JOIN cmdb_ci_business_app ba ON ba.sys_id = ar.parent
  UNION
  SELECT ar.child, ba.sys_id FROM rel ar JOIN cmdb_ci_business_app ba ON ba.sys_id = ar.parent
),
unit_evidence AS (                         -- every hint about the owner of an endpoint
  SELECT v.sys_id AS endpoint_id, u.booked_unit AS unit_id, 1 AS source_rank, 'Endpoint' AS unit_source, v.sys_id AS source_ci
  FROM cmdb_ci_lb_service v JOIN ci_unit u ON u.ci_id = v.sys_id
  WHERE u.booked_unit IS NOT NULL
  UNION
  SELECT v.sys_id, COALESCE(u.booked_unit, u.owner_unit), 2, 'Business application', ca.app_id
  FROM cmdb_ci_lb_service v JOIN ci_app ca ON ca.ci_id = v.sys_id JOIN ci_unit u ON u.ci_id = ca.app_id
  WHERE COALESCE(u.booked_unit, u.owner_unit) IS NOT NULL
  UNION
  SELECT v.sys_id, u.booked_unit, 3, 'Service', cs.service_id
  FROM cmdb_ci_lb_service v JOIN ci_service cs ON cs.ci_id = v.sys_id JOIN ci_unit u ON u.ci_id = cs.service_id
  WHERE u.booked_unit IS NOT NULL
  UNION
  SELECT v.sys_id, u.owner_unit, 4, 'Endpoint owner', v.sys_id
  FROM cmdb_ci_lb_service v JOIN ci_unit u ON u.ci_id = v.sys_id
  WHERE u.owner_unit IS NOT NULL
  UNION
  SELECT b.endpoint_id, COALESCE(u.booked_unit, u.owner_unit), 5, 'Application of backend server', ca.app_id
  FROM backend b JOIN ci_app ca ON ca.ci_id = b.server_id JOIN ci_unit u ON u.ci_id = ca.app_id
  WHERE COALESCE(u.booked_unit, u.owner_unit) IS NOT NULL
  UNION
  SELECT b.endpoint_id, COALESCE(u.booked_unit, u.owner_unit), 6, 'Backend server', b.server_id
  FROM backend b JOIN ci_unit u ON u.ci_id = b.server_id
  WHERE COALESCE(u.booked_unit, u.owner_unit) IS NOT NULL
),
best_source AS (
  SELECT endpoint_id, MIN(source_rank) AS source_rank FROM unit_evidence GROUP BY endpoint_id
),
owning_unit AS (                           -- more than one unit is possible, for example on a shared endpoint
  SELECT e.endpoint_id, MIN(e.unit_source) AS unit_source,
         COUNT(DISTINCT e.unit_id) AS unit_count, MIN(e.unit_id) AS first_unit_id
  FROM unit_evidence e
  JOIN best_source bs ON bs.endpoint_id = e.endpoint_id AND bs.source_rank = e.source_rank
  GROUP BY e.endpoint_id
)
SELECT
  vs.sys_id             AS ci_sys_id,
  lb.name               AS lb_name,
  vs.name               AS endpoint_name,
  vs.ip_address         AS endpoint_ip,
  vs.port               AS endpoint_port,
  bu.sys_id             AS business_unit_sys_id,
  bu.name               AS business_unit_name,
  bh.name               AS business_unit_head,
  e.unit_source,
  e.source_rank,
  CASE WHEN e.source_rank = bs.source_rank THEN 'yes' ELSE 'no' END AS is_owner,
  COUNT(DISTINCT e.source_ci) AS evidence_records,
  MIN(sc.name)          AS example_record
FROM unit_evidence e
JOIN best_source bs         ON bs.endpoint_id = e.endpoint_id
JOIN cmdb_ci_lb_service vs  ON vs.sys_id = e.endpoint_id
LEFT JOIN device dv         ON dv.endpoint_id = vs.sys_id
LEFT JOIN cmdb_ci lb        ON lb.sys_id = dv.lb_id
LEFT JOIN business_unit bu  ON bu.sys_id = e.unit_id
LEFT JOIN sys_user bh       ON bh.sys_id = bu.bu_head
LEFT JOIN cmdb_ci sc        ON sc.sys_id = e.source_ci
GROUP BY vs.sys_id, lb.name, vs.name, vs.ip_address, vs.port, bu.sys_id, bu.name, bh.name,
         e.unit_source, e.source_rank, bs.source_rank
ORDER BY lb.name, vs.name, e.source_rank, bu.name;
```

## Notes

- For a large CMDB, write `ci_unit`, `ci_service` and `ci_app` to indexed temporary tables first.
