---
title: "Load balancer topology: device → VIP/service → pool → pool member → backend server, with support groups"
kind: query
release: brazil
base_table: cmdb_ci_lb_service
tags: [load-balancer, cmdb_ci_lb, cmdb_ci_lb_service, cmdb_ci_lb_pool, cmdb_ci_lb_pool_member, vip, backend, cmdb_rel_ci, support_group]
uses:
  - cmdb_ci_lb.sys_id
  - cmdb_ci_lb.name
  - cmdb_ci_lb.sys_class_name
  - cmdb_ci_lb.support_group
  - cmdb_ci_lb.owned_by
  - cmdb_ci_lb_service.sys_id
  - cmdb_ci_lb_service.name
  - cmdb_ci_lb_service.ip_address
  - cmdb_ci_lb_service.port
  - cmdb_ci_lb_service.server_protocol
  - cmdb_ci_lb_service.load_balancer
  - cmdb_ci_lb_service.pool
  - cmdb_ci_lb_service.support_group
  - cmdb_ci_lb_service.owned_by
  - cmdb_ci_lb_service.operational_status
  - cmdb_ci_lb_pool.sys_id
  - cmdb_ci_lb_pool.name
  - cmdb_ci_lb_pool.load_balancer
  - cmdb_ci_lb_pool.load_balancing_method
  - cmdb_ci_lb_pool_member.sys_id
  - cmdb_ci_lb_pool_member.name
  - cmdb_ci_lb_pool_member.pool
  - cmdb_ci_lb_pool_member.load_balancer
  - cmdb_ci_lb_pool_member.ip_address
  - cmdb_ci_lb_pool_member.service_port
  - cmdb_ci_lb_pool_member.operational_status
  - cmdb_ci_server.sys_id
  - cmdb_ci_server.name
  - cmdb_ci_server.sys_class_name
  - cmdb_ci_server.ip_address
  - cmdb_ci_server.support_group
  - cmdb_ci_server.owned_by
  - cmdb_ci_ip_address.sys_id
  - cmdb_ci_ip_address.ip_address
  - cmdb_ci_ip_address.nic
  - cmdb_ci_network_adapter.sys_id
  - cmdb_ci_network_adapter.cmdb_ci
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.support_group
  - cmdb_ci.ip_address
  - cmdb_ci_lb_pool.support_group
  - cmdb_ci_lb_pool_member.object_id
  - cmdb_rel_ci.parent
  - cmdb_rel_ci.child
  - cmdb_rel_ci.type
  - cmdb_rel_type.sys_id
  - cmdb_rel_type.name
  - sys_user.sys_id
  - sys_user.name
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - cmdb_ci_lb_service:load_balancer.sys_id
  - cmdb_ci_lb_service:load_balancer.sys_class_name
  - cmdb_ci_lb_service:load_balancer.support_group
  - cmdb_ci_lb_service:pool.sys_id
  - cmdb_ci_lb_service:pool.load_balancing_method
  - cmdb_ci_lb_pool_member:pool.sys_id
  - cmdb_ci_ip_address:nic.cmdb_ci
  - cmdb_ci_ip_address:nic.cmdb_ci.name
  - cmdb_ci_ip_address:nic.cmdb_ci.support_group
  - cmdb_rel_ci:type.name
  - cmdb_rel_ci:parent.sys_id
  - cmdb_rel_ci:parent.name
  - cmdb_rel_ci:parent.sys_class_name
  - cmdb_rel_ci:child.sys_id
  - cmdb_rel_ci:child.name
  - cmdb_rel_ci:child.sys_class_name
---

# Load balancer topology

**TL;DR for models:** Use the **reference columns** first:

- `cmdb_ci_lb_service.load_balancer` → device. On the instance the column references `cmdb_ci`, not `cmdb_ci_lb`, so it can also hold a software LB (`cmdb_ci_lb_appl`) or another CI; check `load_balancer.sys_class_name`.
- `cmdb_ci_lb_service.pool` → `cmdb_ci_lb_pool`
- `cmdb_ci_lb_pool_member.pool` → pool (also `cmdb_ci_lb_pool.load_balancer` and `cmdb_ci_lb_pool_member.load_balancer` → device)

All five are `documented`. When a discovery pattern did not fill a reference, fall back to `cmdb_rel_ci` rows: service `Uses::Used by` pool, pool `Owns::Owned by` member, service `Runs on::Runs` device. There is **no** reference or documented relationship from a pool member to its backend server. Match `cmdb_ci_lb_pool_member.ip_address` to the server's IP (heuristic). The root key `ci_sys_id` is the **load balancer device**, and every level keeps its own sys_id.

**Confidence:** the LB columns used are `documented`. `cmdb_rel_ci` / `cmdb_rel_type` columns are `inferred`. `cmdb_ci_network_adapter.cmdb_ci` is `documented` with the name inferred.

## Structure and relationship variants (from tables/cmdb_ci_lb*.md)

| Link | Reference column | Relationship row(s) seen in discovery docs |
|---|---|---|
| VIP → device | `cmdb_ci_lb_service.load_balancer` | service `Runs on::Runs` device (NSX, NetScaler); cloud: `Hosted on::Hosts` cloud LB |
| VIP → pool | `cmdb_ci_lb_service.pool` | service `Uses::Used by` pool (NSX, GCP, Avi, A10). A10 page writes `Used by::Uses`. HAProxy: pool `Allocated to::Allocated from` service. |
| pool → device | `cmdb_ci_lb_pool.load_balancer` | NetScaler device `Owns::Owned by` pool; NSX/cloud pool `Hosted on::Hosts` LB |
| member → pool | `cmdb_ci_lb_pool_member.pool` | pool `Owns::Owned by` member. The A10 page lists member `Owns::Owned by` pool (reversed). |
| member → backend server | *(none)* | *(none documented)*. Match on IP. |

## REST Table API

Step 1: VIPs with device and pool (one call, dot-walked).

```text
operational_status=1^ORDERBYname
```

(`operational_status=1` is assumed to mean Operational. That value is not in the harvested sources. Drop the filter if unsure.)

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_lb_service?sysparm_query=operational_status%3D1%5EORDERBYname&sysparm_fields=sys_id,name,ip_address,port,server_protocol,support_group,owned_by,load_balancer,load_balancer.sys_id,load_balancer.sys_class_name,load_balancer.support_group,pool,pool.sys_id,pool.load_balancing_method&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0
```

```json
{ "result": [
  { "sys_id": "c1d2...", "name": "f5-prod-01:443", "ip_address": "10.10.0.50", "port": "443",
    "server_protocol": "HTTPS", "support_group": "Network LB Team", "owned_by": "Ahmed Khan",
    "load_balancer": "f5-prod-01", "load_balancer.sys_id": "e9f0...", "load_balancer.sys_class_name": "F5 BigIP LTM",
    "load_balancer.support_group": "Network LB Team",
    "pool": "pool_web_443", "pool.sys_id": "7a8b...", "pool.load_balancing_method": "Round Robin" } ] }
```

`load_balancer.sys_id` and `pool.sys_id` keep the GUIDs while everything else is labels. `sys_id` is the VIP's own key.

Step 2: members of those pools.

```text
poolIN7a8b...,5c6d...^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_lb_pool_member?sysparm_query=poolIN7a8b...,5c6d...%5EORDERBYname&sysparm_fields=sys_id,name,ip_address,service_port,operational_status,pool,pool.sys_id,load_balancer&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Step 3: backend servers by member IP (heuristic).

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_server?sysparm_query=ip_addressIN10.10.1.11,10.10.1.12&sysparm_fields=sys_id,name,sys_class_name,ip_address,support_group,owned_by&sysparm_display_value=true&sysparm_exclude_reference_link=true
```

`cmdb_ci.ip_address` holds only the primary IP. To also match secondary IPs, go through the IP address CIs (IP → NIC → CI):

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_ip_address?sysparm_query=ip_addressIN10.10.1.11,10.10.1.12&sysparm_fields=sys_id,ip_address,nic,nic.cmdb_ci,nic.cmdb_ci.name,nic.cmdb_ci.support_group&sysparm_display_value=all&sysparm_exclude_reference_link=true
```

With `display_value=all`, `nic.cmdb_ci.value` is the backend CI's sys_id.

Step 4 (fallback when `pool` / `load_balancer` references are empty): read the relationships between LB classes, in either direction. `^NQ` starts a second OR-ed condition group.

```text
parent.sys_class_name=cmdb_ci_lb_service^child.sys_class_name=cmdb_ci_lb_pool^NQparent.sys_class_name=cmdb_ci_lb_pool^child.sys_class_name=cmdb_ci_lb_service^NQparent.sys_class_name=cmdb_ci_lb_pool^child.sys_class_name=cmdb_ci_lb_pool_member^NQparent.sys_class_name=cmdb_ci_lb_pool_member^child.sys_class_name=cmdb_ci_lb_pool
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_rel_ci?sysparm_query=parent.sys_class_name%3Dcmdb_ci_lb_service%5Echild.sys_class_name%3Dcmdb_ci_lb_pool%5ENQparent.sys_class_name%3Dcmdb_ci_lb_pool%5Echild.sys_class_name%3Dcmdb_ci_lb_service%5ENQparent.sys_class_name%3Dcmdb_ci_lb_pool%5Echild.sys_class_name%3Dcmdb_ci_lb_pool_member%5ENQparent.sys_class_name%3Dcmdb_ci_lb_pool_member%5Echild.sys_class_name%3Dcmdb_ci_lb_pool&sysparm_fields=type.name,parent.sys_id,parent.name,parent.sys_class_name,child.sys_id,child.name,child.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000&sysparm_offset=0
```

Use `display_value=all` here. The class filter compares technical names, and you want to read `parent.sys_class_name.value` to know which side is the pool.

## Database view (sys_db_view)

View `u_lb_topology_v`. The device is the base, so `ci_sys_id` = load balancer device.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci_lb` | `ci` | *(blank)* | — |
| 200 | `cmdb_ci_lb_service` | `vs` | `vs_load_balancer=ci_sys_id` | true |
| 300 | `cmdb_ci_lb_pool` | `pl` | `vs_pool=pl_sys_id` | true |
| 400 | `cmdb_ci_lb_pool_member` | `pm` | `pm_pool=pl_sys_id` | true |
| 500 | `cmdb_ci_server` | `bs` | `pm_ip_address=bs_ip_address` | true |
| 600 | `sys_user_group` | `bsg` | `bs_support_group=bsg_sys_id` | true |

Fields:

- `ci_sys_id`, `ci_name`, `ci_sys_class_name`, `ci_support_group`
- `vs_sys_id`, `vs_name`, `vs_ip_address`, `vs_port`, `vs_server_protocol`, `vs_support_group`
- `pl_sys_id`, `pl_name`, `pl_load_balancing_method`
- `pm_sys_id`, `pm_name`, `pm_ip_address`, `pm_service_port`
- `bs_sys_id`, `bs_name`, `bsg_name`

```http
GET https://<instance>.service-now.com/api/now/table/u_lb_topology_v?sysparm_query=ci_name%3Df5-prod-01%5EORDERBYvs_name&sysparm_fields=ci_sys_id,ci_name,ci_sys_class_name,ci_support_group,vs_sys_id,vs_name,vs_ip_address,vs_port,vs_server_protocol,vs_support_group,pl_name,pl_load_balancing_method,pm_name,pm_ip_address,pm_service_port,bs_sys_id,bs_name,bsg_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

- Order 500 joins on **IP address, not sys_id**. It is a heuristic, and `ip_address` may not be indexed, which the docs warn makes views slow. Drop that row (and 600) if performance suffers, and resolve the backend in a second call.
- `ci_support_group` and `vs_support_group` are raw sys_ids in the view. `sysparm_display_value=true` shows group names. `bsg_name` is already a name.
- Relationship-only topologies (empty `pool` reference) do not appear in this view. Use step 4 or the SQL fallback.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/07-load-balancer-topology.md](mssql/07-load-balancer-topology.md), which has complete T-SQL statements.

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

Software load balancers (HAProxy, NGINX, mod_jk, mod_proxy) are `cmdb_ci_lb_appl` subclasses, **not** `cmdb_ci_lb`. To include them, start `FROM cmdb_ci lb WHERE lb.sys_class_name IN (...)` or `UNION` a second root on `cmdb_ci_lb_appl`. The HAProxy docs show `load_balancer` on pools and members pointing at the HAProxy CI.

VIPs whose `load_balancer` is empty but that have a `Runs on::Runs` row to the device: add `UNION SELECT parent, child FROM rel WHERE parent_class = 'cmdb_ci_lb_service' AND type_name = 'Runs on::Runs'` as a `vip_device` CTE, and join through it instead of `vs.load_balancer`.

### Replicator notes

- The class tables `cmdb_ci_lb`, `cmdb_ci_lb_service`, `cmdb_ci_lb_pool` and `cmdb_ci_lb_pool_member` must include subclass rows (for example F5 LTM rows in `cmdb_ci_lb`). If they do not, root on `cmdb_ci` with a `sys_class_name` filter.
- IP columns are plain text. Normalise them (trim, IPv6 case) before matching.
- `dv_pool` / `dv_load_balancer` give names but not sys_ids. Keep the raw columns for joins.
- `{link, value}` JSON references: extract `value` first.

## Notes / pitfalls

- **Backend server is a guess.** The IP match can hit several CIs (a VM and its host, or duplicates) or none (NAT, cloud targets). AWS pool members are named by target id (instance id, IP or ARN), and `cmdb_ci_lb_pool_member.object_id` is `<target>#<port>`. Report `backend_ci_sys_id` as "candidate".
- **Two places for the same link.** A pool can be linked by both the reference and a relationship row. `UNION` (not `UNION ALL`) removes the duplicate.
- **Direction differs by vendor pattern.** The fallback CTEs accept both directions and filter on classes instead of type names.
- **`operational_status` / `server_protocol` / `load_balancing_method`** are choice columns. Labels need `sysparm_display_value=true` (REST/view) or a `sys_choice` join (SQL, `name` = the defining table, for example `cmdb_ci_lb_service`).

## Gaps

- No column or documented relationship links `cmdb_ci_lb_pool_member` to its backend server CI. The IP match is a heuristic.
- `cmdb_ci_lb_pool` has no `support_group` of its own in the docs beyond the inherited `cmdb_ci.support_group`. It is not shown, but it is available as `cmdb_ci_lb_pool.support_group` if needed.
- The stored value for `operational_status` = Operational is not in the harvested sources (assumed `1`).
- `cmdb_rel_ci` / `cmdb_rel_type` columns are `inferred`. `sys_db_object` is not covered in schema/.
