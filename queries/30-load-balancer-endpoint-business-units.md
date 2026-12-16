---
title: "Load balancer endpoints with their backend servers and the business unit that owns each endpoint"
kind: query
release: brazil
base_table: cmdb_ci_lb_service
tags: [load-balancer, endpoint, vip, virtual_server, cmdb_ci_lb_service, cmdb_ci_lb_pool, cmdb_ci_lb_pool_member, backend, server, business_unit, ownership, cmdb_ci_business_app, svc_ci_assoc]
uses:
  - cmdb_rel_ci.parent
  - cmdb_rel_ci.child
  - cmdb_rel_type.name
  - cmdb_ci.sys_class_name
  - cmdb_rel_type.sys_id
  - cmdb_rel_ci.type
  - cmdb_ci.sys_id
  - cmdb_ci_lb_service.sys_id
  - cmdb_ci_lb_service.load_balancer
  - cmdb_ci_lb_service.pool
  - cmdb_ci_lb_pool_member.sys_id
  - cmdb_ci_lb_pool_member.pool
  - cmdb_ci_server.sys_id
  - cmdb_ci_server.ip_address
  - cmdb_ci_lb_pool_member.ip_address
  - cmdb_ci_ip_address.ip_address
  - cmdb_ci_network_adapter.sys_id
  - cmdb_ci_ip_address.nic
  - cmdb_ci_network_adapter.cmdb_ci
  - cmdb_ci.business_unit
  - cmn_department.business_unit
  - cmn_department.sys_id
  - cmdb_ci.department
  - sys_user.sys_id
  - cmdb_ci.owned_by
  - sys_user.department
  - svc_ci_assoc.ci_id
  - svc_ci_assoc.service_id
  - cmdb_ci_service.sys_id
  - cmdb_ci_business_app.sys_id
  - cmdb_ci.name
  - cmdb_ci_lb_service.name
  - cmdb_ci_lb_service.ip_address
  - cmdb_ci_lb_service.port
  - cmdb_ci_lb_service.operational_status
  - cmdb_ci_lb_service.install_status
  - business_unit.name
  - sys_user.name
  - cmdb_ci_lb_pool.sys_id
  - cmdb_ci_lb_pool.name
  - cmdb_ci_lb_pool_member.name
  - cmdb_ci_lb_pool_member.service_port
  - cmdb_ci_server.name
  - cmdb_ci_server.sys_class_name
  - cmdb_ci_server.operational_status
  - cmdb_ci_server.install_status
  - business_unit.sys_id
  - business_unit.bu_head
  - cmdb_ci_lb_service.server_protocol
  - cmdb_ci_lb_service.business_unit
  - cmdb_ci_lb_service.department
  - cmdb_ci_lb_service.owned_by
  - cmdb_ci_server.business_unit
  - cmdb_ci_server.department
  - cmdb_ci_server.owned_by
rest_paths:
  - cmdb_ci_lb_service:load_balancer.name
  - cmdb_ci_lb_service:load_balancer.business_unit.name
  - cmdb_ci_lb_service:pool.name
  - cmdb_ci_lb_service:business_unit.name
  - cmdb_ci_lb_service:department.business_unit.name
  - cmdb_ci_lb_service:owned_by.name
  - cmdb_ci_lb_service:owned_by.department.business_unit.name
  - cmdb_ci_server:business_unit.name
  - cmdb_ci_server:department.business_unit.name
  - cmdb_ci_server:owned_by.name
  - cmdb_ci_server:owned_by.department.business_unit.name
  - svc_ci_assoc:service_id.name
  - svc_ci_assoc:service_id.business_unit.name
  - svc_ci_assoc:service_id.department.business_unit.name
  - cmdb_rel_ci:parent.name
  - cmdb_rel_ci:parent.business_unit.name
  - cmdb_rel_ci:parent.department.business_unit.name
  - cmdb_rel_ci:parent.sys_class_name
---

# Load balancer endpoints, their backend servers and owning business units

**TL;DR for models:** An *endpoint* is one `cmdb_ci_lb_service` record: the virtual IP and port (VIP, listener, virtual server) that clients connect to. The path is endpoint → pool → pool member → backend server. ServiceNow has no "endpoint owner" column, and the group that runs the load balancer is usually **not** the business owner. This page therefore works out the owning business unit from the best evidence available and says which one it used (`owning_unit_from`). Key: `ci_sys_id` = the endpoint. For the topology with support groups only, use [query 07](07-load-balancer-topology.md).

The columns were checked on a Brazil instance. The SQL was tested on a small made-up dataset. The checked instance has no load balancer pools or members, so it has not been run on real load balancer data. The REST calls have not been run.

## How the records connect

| From | Column or relationship | To |
|---|---|---|
| endpoint `cmdb_ci_lb_service` | `load_balancer` | load balancer (device or software, the column references `cmdb_ci`) |
| endpoint | `pool` | `cmdb_ci_lb_pool` |
| pool member `cmdb_ci_lb_pool_member` | `pool` | `cmdb_ci_lb_pool` |
| pool member | **no column**: relationship if there is one, otherwise same `ip_address` | `cmdb_ci_server` |
| service `cmdb_ci_service` | `svc_ci_assoc` (`service_id`, `ci_id`), or relationship with the service as parent | endpoint or server |
| business application `cmdb_ci_business_app` | relationship with the application as parent | service |
| any CI | `business_unit`, or `department` → `cmn_department.business_unit` | `business_unit` |

## Which business unit owns an endpoint

The first source that gives a result wins.

| Rank | `owning_unit_from` | Where the unit comes from |
|---|---|---|
| 1 | Endpoint | `business_unit` of the endpoint, else the unit of its `department` |
| 2 | Business application | Business applications above the service that contains the endpoint |
| 3 | Service | The service that contains the endpoint |
| 4 | Endpoint owner | Department of the person in `owned_by` |
| 5 | Application of backend server | Business applications above the services that contain the backend servers |
| 6 | Backend server | The backend servers themselves |

For applications and backend servers, the unit is `business_unit`, then the department, then the department of `owned_by`. This order is a convention of this reference, not a ServiceNow rule. Ranks 1 to 3 are statements about the endpoint. Ranks 4 to 6 are hints that someone should confirm. The unit of the load balancer itself is shown for information and never used as the owner.

## REST Table API

Step 1: endpoints with load balancer, pool and booked unit.

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_lb_service?sysparm_query=ORDERBYname&sysparm_fields=sys_id,name,ip_address,port,server_protocol,load_balancer,load_balancer.name,load_balancer.business_unit.name,pool,pool.name,business_unit.name,department.business_unit.name,owned_by.name,owned_by.department.business_unit.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Step 2: pool members, with the pool sys_ids from step 1.

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_lb_pool_member?sysparm_query=poolIN7a8b...,5c6d...&sysparm_fields=sys_id,name,ip_address,service_port,pool&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Step 3: backend servers, with the member IP addresses from step 2.

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_server?sysparm_query=ip_addressIN10.10.1.11,10.10.1.12&sysparm_fields=sys_id,name,sys_class_name,ip_address,business_unit.name,department.business_unit.name,owned_by.name,owned_by.department.business_unit.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Step 4: services that contain the endpoints or servers, then the business applications above those services.

```http
GET https://<instance>.service-now.com/api/now/table/svc_ci_assoc?sysparm_query=ci_idINc1d2...,9e8f...&sysparm_fields=ci_id,service_id,service_id.name,service_id.business_unit.name,service_id.department.business_unit.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/cmdb_rel_ci?sysparm_query=childIN4d5e...%5Eparent.sys_class_name%3Dcmdb_ci_business_app&sysparm_fields=child,parent,parent.name,parent.business_unit.name,parent.department.business_unit.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Put the results together on the client with the ranking above.

## Database view (sys_db_view)

View `u_lb_endpoint_unit_v`. It shows the units booked on the endpoint and on the server. It cannot apply the ranking.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci_lb_service` | `ci` | *(blank)* | — |
| 200 | `cmdb_ci` | `lb` | `lb_sys_id=ci_load_balancer` | true |
| 300 | `business_unit` | `ebu` | `ebu_sys_id=ci_business_unit` | true |
| 400 | `cmdb_ci_lb_pool_member` | `pm` | `pm_pool=ci_pool` | true |
| 500 | `cmdb_ci_server` | `bs` | `bs_ip_address=pm_ip_address` | true |
| 600 | `business_unit` | `sbu` | `sbu_sys_id=bs_business_unit` | true |

Order 500 joins on the IP address, which can be slow on a large CMDB.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/30-load-balancer-endpoint-business-units.md](mssql/30-load-balancer-endpoint-business-units.md), which has complete T-SQL statements.

### Every endpoint with its backend servers and owning business unit

One row per endpoint, pool member and backend server. Endpoints without a pool, member or server still appear once. Set `include_inactive` to `no` to leave out retired and inactive endpoints.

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

### Every business unit connected to an endpoint, with the evidence

One row per endpoint, business unit and source. `is_owner` is `yes` for the units that the first statement uses. Use this list for endpoints shared by several units, and to check the weak sources.

```sql
-- add after the CTEs of the first statement:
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

## Notes / pitfalls

- **The backend server is a guess unless `backend_found_by` is Relationship.** Address translation, reused IP addresses and cloud targets give wrong or missing matches. One member can match several servers, and then has several rows.
- **Do not count rows.** Use `COUNT(DISTINCT ci_sys_id)` for endpoints and `COUNT(DISTINCT backend_sys_id)` for servers.
- **Shared endpoints are normal.** One address can serve applications of several units, split by host name or path. `owning_unit_count` above 1 shows this.
- **Software load balancers are included**, because the query starts at the endpoint and `load_balancer` can hold any CI. A load balancer without endpoints does not appear. Start from `cmdb_ci_lb` to find those.
- **Cloud and container targets** that are not in `cmdb_ci_server` show "No server found". See [query 07](07-load-balancer-topology.md) for members identified by `object_id`.
- **Speed.** `ci_unit`, `ci_service` and `ci_app` read the whole CMDB. On a large one, write them to indexed temporary tables first.
- **Fix it at the source.** If most rows show rank 4 to 6, fill `business_unit` on the endpoint or link it to a service. That helps every other report as well.

## Gaps

- No documented column or relationship links a pool member to its server.
- The instance also has a `cmdb_ci_lb_listener` table (Load Balancer Listener). It is not in this query: it has no column for the device, the pool or the service port, it had no rows on the checked instance, and the load balancer patterns in the docs we read (including the one for AWS listeners) write to `cmdb_ci_lb_service`. If it has rows on your instance, see [its page](../tables/cmdb_ci_lb_listener.md) and look for the device in `cmdb_rel_ci`.
- The ranking of the sources is our choice and should be agreed with the people who use the report.
