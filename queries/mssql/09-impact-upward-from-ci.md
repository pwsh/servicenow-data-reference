---
title: "SQL Server (T-SQL): Upward impact: from a server (or any CI) to the applications, service instances and business applications that depend on it"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci_server
source_query: queries/09-impact-upward-from-ci.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Upward impact: from a server (or any CI) to the applications, service instances and business applications that depend on it

Microsoft SQL Server version of the warehouse SQL in [09-impact-upward-from-ci.md](../09-impact-upward-from-ci.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Everything that depends on a server, up to 4 levels

```sql
WITH up (ci_sys_id, dependent_sys_id, depth, path) AS (
  SELECT CAST(s.sys_id AS nvarchar(32)), CAST(s.sys_id AS nvarchar(32)), 0, CAST(s.sys_id AS nvarchar(4000))
  FROM cmdb_ci_server s
  WHERE s.name = 'web01'
  UNION ALL
  SELECT up.ci_sys_id, CAST(r.parent AS nvarchar(32)), up.depth + 1, CAST(up.path + '>' + r.parent AS nvarchar(4000))
  FROM up
  JOIN cmdb_rel_ci   r ON r.child = up.dependent_sys_id
  JOIN cmdb_rel_type t ON t.sys_id = r.type
  WHERE up.depth < 4
    AND LOWER(t.name) IN ('runs on::runs', 'depends on::used by', 'uses::used by', 'consumes::consumed by')
    AND up.path NOT LIKE '%' + r.parent + '%'          -- cycle guard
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

## Notes

- The recursive statement casts the sys_ids and `path` in both halves, because SQL Server requires identical types there. If your replica stores sys_ids as another type, change `nvarchar(32)` in both places.
