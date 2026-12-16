---
title: "Contracts that end soon, with notice dates, owners, cost and covered assets"
kind: query
release: brazil
base_table: ast_contract
tags: [contract, renewal, notice, expiry, vendor, cost_center, asset]
uses:
  - clm_m2m_contract_asset.contract
  - clm_m2m_contract_asset.asset
  - clm_m2m_contract_asset.removed
  - contract_rel_ci.contract
  - contract_rel_ci.ci_item
  - alm_asset.ci
  - alm_asset.sys_id
  - ast_contract.sys_id
  - ast_contract.number
  - ast_contract.short_description
  - core_company.name
  - ast_contract.starts
  - ast_contract.ends
  - ast_contract.renewal_notice_period
  - ast_contract.termination_notice_period
  - ast_contract.renewable
  - ast_contract.has_auto_renewal_clause
  - ast_contract.total_cost
  - ast_contract.yearly_cost
  - sys_user.name
  - cmn_cost_center.code
  - cmn_cost_center.name
  - core_company.sys_id
  - ast_contract.vendor
  - sys_user.sys_id
  - ast_contract.contract_administrator
  - ast_contract.business_owner
  - cmn_cost_center.sys_id
  - ast_contract.cost_center
  - cmn_cost_center.manager
  - ast_contract.parent_contract
  - ast_contract.state
  - alm_asset.asset_tag
  - alm_asset.display_name
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - sys_user_group.name
  - sys_user_group.sys_id
  - cmdb_ci.support_group
  - alm_asset.cost_center
  - cmdb_ci.cost_center
rest_paths:
  - ast_contract:vendor.name
  - ast_contract:contract_administrator.name
  - ast_contract:business_owner.name
  - ast_contract:cost_center.code
  - ast_contract:cost_center.name
  - ast_contract:cost_center.manager.name
  - ast_contract:parent_contract.number
  - clm_m2m_contract_asset:asset.asset_tag
  - clm_m2m_contract_asset:asset.display_name
  - clm_m2m_contract_asset:asset.ci
  - clm_m2m_contract_asset:asset.ci.name
  - clm_m2m_contract_asset:asset.cost_center.code
  - contract_rel_ci:ci_item.name
  - contract_rel_ci:ci_item.support_group.name
---

# Contracts that end soon, with the last day to act

**TL;DR for models:** One row per running contract that ends before a date you choose. `ends` is the last day of the contract, `renewal_notice_period` the days of notice needed to renew, and `termination_notice_period` the days needed to stop a renewal. This page subtracts them to get the last day to act. Filter on `state` = `active`, never on the `active` column, which is already true for drafts. Key: `contract_sys_id`. The second statement lists the covered assets and CIs with `ci_sys_id`.

The columns and choice values were checked on a Brazil instance. The SQL was tested on a small made-up dataset, not yet on a real replica. The REST calls have not been run.

## REST Table API

```http
GET https://<instance>.service-now.com/api/now/table/ast_contract?sysparm_query=state=active^endsISNOTEMPTY^ends<=2027-03-31^ORDERBYends&sysparm_fields=sys_id,number,short_description,vendor.name,ends,renewal_notice_period,termination_notice_period,renewable,has_auto_renewal_clause,total_cost,yearly_cost,contract_administrator.name,business_owner.name,cost_center.code,cost_center.name,cost_center.manager.name,parent_contract.number&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/clm_m2m_contract_asset?sysparm_query=contractIN<contract sys_ids>^removedISEMPTY&sysparm_fields=contract,asset,asset.asset_tag,asset.display_name,asset.ci,asset.ci.name,asset.cost_center.code&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/contract_rel_ci?sysparm_query=contractIN<contract sys_ids>&sysparm_fields=contract,ci_item,ci_item.name,ci_item.support_group.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

REST cannot subtract the notice period. Do that in your own code.

## Database view (sys_db_view)

View `u_contract_asset_v`: one row per contract × covered asset. The contract repeats, so do not add up its cost.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `ast_contract` | `con` | *(blank)* | — |
| 200 | `clm_m2m_contract_asset` | `lnk` | `lnk_contract=con_sys_id` | true |
| 300 | `alm_asset` | `ast` | `ast_sys_id=lnk_asset` | true |
| 400 | `cmdb_ci` | `ci` | `ci_sys_id=ast_ci` | true |

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/31-contracts-ending-soon.md](mssql/31-contracts-ending-soon.md), which has complete T-SQL statements.

`TIMESTAMPADD` works on Snowflake, Databricks and MySQL. On PostgreSQL write `c.ends - c.renewal_notice_period * INTERVAL '1 day'` instead. Set the end date in `params`.

### One row per contract

```sql
WITH params AS (
  SELECT CURRENT_DATE AS today, CAST('2027-03-31' AS DATE) AS ends_until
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
  TIMESTAMPADD(DAY, -COALESCE(c.renewal_notice_period, 0), c.ends)     AS last_day_to_renew,
  TIMESTAMPADD(DAY, -COALESCE(c.termination_notice_period, 0), c.ends) AS last_day_to_stop_renewal,
  CASE
    WHEN c.ends < p.today THEN 'Ended, still marked active'
    WHEN TIMESTAMPADD(DAY, -COALESCE(c.renewal_notice_period, 0), c.ends) < p.today
      OR TIMESTAMPADD(DAY, -COALESCE(c.termination_notice_period, 0), c.ends) < p.today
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

### What each of these contracts covers

One row per covered asset or CI. An asset and its CI share one row. The contract cost is left out on purpose, because it would repeat.

```sql
-- add after the CTEs of the first statement:
, covered AS (
  SELECT al.contract, al.asset AS asset_id, NULLIF(ast.ci, '') AS ci_id
  FROM asset_link al
  JOIN alm_asset ast ON ast.sys_id = al.asset
  UNION
  SELECT r.contract, CAST(NULL AS VARCHAR(32)), r.ci_item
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

## Notes / pitfalls

- **Contracts past their end date stay in the result.** `state` can lag behind the dates. These rows are usually worth fixing.
- **`renewable` starts as true** on every new contract, so it does not prove that somebody decided to renew. `has_auto_renewal_clause` describes the contract text.
- **Notice periods of 0** are shown as *No notice period recorded*. Read the contract before you rely on them.
- **Money.** `total_cost` covers the whole term, `yearly_cost` one year. Never add them. Amounts can be in different currencies.
- **Parent and child contracts** can both carry a cost. Decide which level to count.
- **Covered assets can belong to another cost center** than the contract.

## Gaps

- A third table, `ast_contract_instance`, also links contracts and CIs. It is not used here, because its meaning was not checked.
- Contracts without an end date are not listed. Find them with `state=active^endsISEMPTY`.
