---
title: "SQL Server (T-SQL): Contracts that end soon, with notice dates, owners, cost and covered assets"
kind: query
dialect: tsql
release: brazil
base_table: ast_contract
source_query: queries/31-contracts-ending-soon.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Contracts that end soon, with notice dates, owners, cost and covered assets

Microsoft SQL Server version of the warehouse SQL in [31-contracts-ending-soon.md](../31-contracts-ending-soon.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. One row per contract

```sql
WITH params AS (
  SELECT CAST(SYSUTCDATETIME() AS date) AS today, CAST('2027-03-31' AS DATE) AS ends_until
),
asset_link AS (                            -- assets covered today
  SELECT DISTINCT l.contract, l.asset
  FROM clm_m2m_contract_asset l
  CROSS JOIN params p
  WHERE l.removed IS NULL OR l.removed > p.today
),
ci_link AS (                               -- CIs linked directly or through a covered asset
  SELECT r.contract, r.ci_item AS ci_id
  FROM contract_rel_ci r
  WHERE r.ci_item IS NOT NULL
  UNION
  SELECT al.contract, ast.ci
  FROM asset_link al
  JOIN alm_asset ast ON ast.sys_id = al.asset
  WHERE ast.ci IS NOT NULL AND ast.ci <> ''
),
asset_count AS (
  SELECT al.contract, COUNT(*) AS assets FROM asset_link al GROUP BY al.contract
),
ci_count AS (
  SELECT cl.contract, COUNT(*) AS cis FROM ci_link cl GROUP BY cl.contract
)
SELECT
  c.sys_id                AS contract_sys_id,
  c.number                AS contract_number,
  c.short_description,
  ven.name                AS vendor_name,
  c.starts,
  c.ends,
  DATEADD(day, -COALESCE(c.renewal_notice_period, 0), c.ends)     AS last_day_to_renew,
  DATEADD(day, -COALESCE(c.termination_notice_period, 0), c.ends) AS last_day_to_stop_renewal,
  CASE
    WHEN c.ends < p.today THEN 'Ended, still marked active'
    WHEN DATEADD(day, -COALESCE(c.renewal_notice_period, 0), c.ends) < p.today
      OR DATEADD(day, -COALESCE(c.termination_notice_period, 0), c.ends) < p.today
      THEN 'A notice date has passed'
    WHEN COALESCE(c.renewal_notice_period, 0) = 0 AND COALESCE(c.termination_notice_period, 0) = 0
      THEN 'No notice period recorded'
    ELSE 'In time'
  END                     AS deadline_status,
  c.renewable,
  c.has_auto_renewal_clause,
  c.total_cost,
  c.yearly_cost,
  adm.name                AS contract_administrator_name,
  bo.name                 AS business_owner_name,
  cc.code                 AS cost_center_code,
  cc.name                 AS cost_center_name,
  ccm.name                AS cost_center_manager,
  par.number              AS parent_contract_number,
  COALESCE(ac.assets, 0)  AS covered_assets,
  COALESCE(cx.cis, 0)     AS covered_cis
FROM ast_contract c
CROSS JOIN params p
LEFT JOIN core_company ven    ON ven.sys_id = c.vendor
LEFT JOIN sys_user adm        ON adm.sys_id = c.contract_administrator
LEFT JOIN sys_user bo         ON bo.sys_id = c.business_owner
LEFT JOIN cmn_cost_center cc  ON cc.sys_id = c.cost_center
LEFT JOIN sys_user ccm        ON ccm.sys_id = cc.manager
LEFT JOIN ast_contract par    ON par.sys_id = c.parent_contract
LEFT JOIN asset_count ac      ON ac.contract = c.sys_id
LEFT JOIN ci_count cx         ON cx.contract = c.sys_id
WHERE c.state = 'active'
  AND c.ends <= p.ends_until
ORDER BY c.ends, c.number;
```

## 2. What each of these contracts covers

```sql
WITH params AS (
  SELECT CAST(SYSUTCDATETIME() AS date) AS today, CAST('2027-03-31' AS DATE) AS ends_until
),
asset_link AS (                            -- assets covered today
  SELECT DISTINCT l.contract, l.asset
  FROM clm_m2m_contract_asset l
  CROSS JOIN params p
  WHERE l.removed IS NULL OR l.removed > p.today
),
ci_link AS (                               -- CIs linked directly or through a covered asset
  SELECT r.contract, r.ci_item AS ci_id
  FROM contract_rel_ci r
  WHERE r.ci_item IS NOT NULL
  UNION
  SELECT al.contract, ast.ci
  FROM asset_link al
  JOIN alm_asset ast ON ast.sys_id = al.asset
  WHERE ast.ci IS NOT NULL AND ast.ci <> ''
),
asset_count AS (
  SELECT al.contract, COUNT(*) AS assets FROM asset_link al GROUP BY al.contract
),
ci_count AS (
  SELECT cl.contract, COUNT(*) AS cis FROM ci_link cl GROUP BY cl.contract
),
covered AS (
  SELECT al.contract, al.asset AS asset_id, NULLIF(ast.ci, '') AS ci_id
  FROM asset_link al
  JOIN alm_asset ast ON ast.sys_id = al.asset
  UNION
  SELECT r.contract, CAST(NULL AS nvarchar(32)), r.ci_item
  FROM contract_rel_ci r
  WHERE r.ci_item IS NOT NULL
    AND NOT EXISTS (SELECT 1 FROM asset_link ax JOIN alm_asset aa ON aa.sys_id = ax.asset
                    WHERE ax.contract = r.contract AND aa.ci = r.ci_item)
)
SELECT
  c.sys_id                AS contract_sys_id,
  c.number                AS contract_number,
  c.ends,
  ast.sys_id              AS asset_sys_id,
  ast.asset_tag,
  ast.display_name        AS asset_name,
  ci.sys_id               AS ci_sys_id,
  ci.name                 AS ci_name,
  ci.sys_class_name       AS ci_class,
  sg.name                 AS support_group_name,
  COALESCE(acc.code, occ.code) AS item_cost_center_code
FROM ast_contract c
CROSS JOIN params p
JOIN covered v                ON v.contract = c.sys_id
LEFT JOIN alm_asset ast       ON ast.sys_id = v.asset_id
LEFT JOIN cmdb_ci ci          ON ci.sys_id = v.ci_id
LEFT JOIN sys_user_group sg   ON sg.sys_id = ci.support_group
LEFT JOIN cmn_cost_center acc ON acc.sys_id = ast.cost_center
LEFT JOIN cmn_cost_center occ ON occ.sys_id = ci.cost_center
WHERE c.state = 'active'
  AND c.ends <= p.ends_until
ORDER BY c.ends, c.number, ci.name, ast.asset_tag;
```
