---
title: "Upward impact: from a server (or any CI) to the applications, service instances and business applications that depend on it"
kind: query
release: brazil
base_table: cmdb_ci_server
tags: [impact, reverse, bottom-up, cmdb_rel_ci, csdm, cmdb_ci_business_app, cmdb_ci_service_auto, cmdb_ci_appl, recursive-cte]
uses:
  - cmdb_ci_server.sys_id
  - cmdb_ci_server.name
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.owned_by
  - cmdb_ci.support_group
  - cmdb_ci.cost_center
  - cmdb_rel_ci.parent
  - cmdb_rel_ci.child
  - cmdb_rel_ci.type
  - cmdb_rel_type.sys_id
  - cmdb_rel_type.name
  - sys_user.sys_id
  - sys_user.name
  - sys_user_group.sys_id
  - sys_user_group.name
  - cmn_cost_center.sys_id
  - cmn_cost_center.code
rest_paths:
  - cmdb_rel_ci:parent.name
  - cmdb_rel_ci:parent.sys_class_name
  - cmdb_rel_ci:parent.owned_by
  - cmdb_rel_ci:parent.support_group
  - cmdb_rel_ci:parent.cost_center
  - cmdb_rel_ci:type.name
  - cmdb_rel_ci:child.name
---

# Upward impact from a CI: what depends on this server?

**TL;DR for models:** This is the reverse of [06](06-business-app-to-infrastructure.md). Start at the server's `sys_id` and repeatedly select `cmdb_rel_ci` rows where `child = <current CIs>`. Each `parent` is the next level up. Stop when the parent class is `cmdb_ci_business_app` or after N hops. Keep `ci_sys_id` (the starting server) and `dependent_sys_id` on every row.

## Direction rule

In `cmdb_rel_ci`, `type.name` reads "*parent descriptor*::*child descriptor*". On the CSDM path the **consumer or upper layer is the parent**:

| Hop (bottom → top) | Parent (upper) | Child (lower) | Typical `cmdb_rel_type.name` |
|---|---|---|---|
| 1 | Application (`cmdb_ci_appl`) | Server | `Runs on::Runs` |
| 2 | Service instance (`cmdb_ci_service_auto` and children) | Application | `Depends on::Used by` |
| 3 | Business application (`cmdb_ci_business_app`) | Service instance | `Uses::Used by` (CSDM 5) or `Consumes::Consumed by` (older data) |

So walking **upward means following `child → parent`**. Some data uses `Depends on::Used by` with the opposite orientation, so if a hop returns nothing, also try `parent = <current>` and read `child`. The `cmdb_rel_ci` and `cmdb_rel_type` columns are **inferred** in this reference (see [tables/cmdb_rel_ci.md](../tables/cmdb_rel_ci.md)). Type names can differ in case ("Used by" / "Used By"), so compare case-insensitively.

## REST Table API (iterate one hop per call)

Step 0: resolve the server.

```
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_server?sysparm_query=name=web01&sysparm_fields=sys_id,name
```

Step 1..n: everything directly above the current set of CIs (`<ids>` = comma-separated sys_ids from the previous step).

```
GET https://<instance>.service-now.com/api/now/table/cmdb_rel_ci
    ?sysparm_query=childIN<ids>
    &sysparm_fields=parent,parent.name,parent.sys_class_name,parent.owned_by,parent.support_group,parent.cost_center,type.name,child.name
    &sysparm_display_value=all
    &sysparm_exclude_reference_link=true
    &sysparm_limit=1000
```

- With `display_value=all`, `parent.value` is the next sys_id to feed back in, and `parent.display_value` is the name.
- To keep only the CSDM path, add `^type.nameINRuns on::Runs,Depends on::Used by,Uses::Used by,Consumes::Consumed by`. URL-encode `::` as `%3A%3A` and spaces as `%20`.
- Stop when every new parent has `sys_class_name = cmdb_ci_business_app`, or after 4 hops. Keep a visited set: relationship graphs can contain cycles.

## Warehouse SQL (recursive CTE)

**Microsoft SQL Server:** use [mssql/09-impact-upward-from-ci.md](mssql/09-impact-upward-from-ci.md), which has complete T-SQL statements.

ANSI `WITH RECURSIVE`. Snowflake, Postgres and Databricks SQL accept it. SQL Server spells it `WITH` and also needs matching casts in both halves; see the T-SQL version.

```sql
WITH RECURSIVE up (ci_sys_id, dependent_sys_id, depth, path) AS (
  SELECT s.sys_id, s.sys_id, 0, CAST(s.sys_id AS VARCHAR(4000))
  FROM cmdb_ci_server s
  WHERE s.name = 'web01'
  UNION ALL
  SELECT up.ci_sys_id, r.parent, up.depth + 1, up.path || '>' || r.parent
  FROM up
  JOIN cmdb_rel_ci   r ON r.child = up.dependent_sys_id
  JOIN cmdb_rel_type t ON t.sys_id = r.type
  WHERE up.depth < 4
    AND LOWER(t.name) IN ('runs on::runs', 'depends on::used by', 'uses::used by', 'consumes::consumed by')
    AND up.path NOT LIKE '%' || r.parent || '%'          -- cycle guard
)
SELECT
  up.ci_sys_id,                                          -- the starting server (key)
  up.dependent_sys_id,
  up.depth,
  ci.name              AS dependent_name,
  ci.sys_class_name    AS dependent_class,
  own.name             AS owned_by_name,
  sg.name              AS support_group_name,
  cc.code              AS cost_center_code
FROM up
JOIN cmdb_ci ci             ON ci.sys_id  = up.dependent_sys_id
LEFT JOIN sys_user own      ON own.sys_id = ci.owned_by
LEFT JOIN sys_user_group sg ON sg.sys_id  = ci.support_group
LEFT JOIN cmn_cost_center cc ON cc.sys_id = ci.cost_center
WHERE up.depth > 0
ORDER BY up.depth, ci.sys_class_name, ci.name;
-- Business applications only: add  AND ci.sys_class_name = 'cmdb_ci_business_app'
```

Replicator notes: if subclasses land in separate tables, `cmdb_ci` may only hold base columns. Join the per-class table for class-specific columns, as in [06](06-business-app-to-infrastructure.md).

## Database view

A `sys_db_view` cannot recurse. Build a fixed 3-hop view instead: `cmdb_rel_ci` (r1, child = server) → `cmdb_rel_ci` (r2, child = r1_parent) → `cmdb_rel_ci` (r3, child = r2_parent), each with **left join**. Alternatively, use REST iteration (above) or SQL.

## Notes / pitfalls

- An application can also reach a server through a VM (`Virtualized by::Virtualizes`) or a cluster. Widen the type filter if hop 1 returns nothing.
- Dynamic CI groups (`cmdb_ci_query_based_service`) attach CIs by query, not by `cmdb_rel_ci`. They are invisible to this walk; see [concepts/csdm-overview.md](../concepts/csdm-overview.md).
- Filter on `sys_id`s and type values, and display names only. Labels depend on the session language.

## Gaps

- `cmdb_rel_ci` and `cmdb_rel_type` column names are inferred, not documented.
- Relationship orientation varies by data source (Discovery pattern vs manual entry). Verify on your data with a quick count per `type.name`.
