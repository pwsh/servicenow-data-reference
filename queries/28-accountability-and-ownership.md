---
title: "Who is responsible and who is accountable for each CI and asset: person, cost center and business unit"
kind: query
release: brazil
base_table: cmdb_ci
tags: [accountability, responsibility, ownership, RACI, cost_center, business_unit, cmn_department, assigned_to, owned_by, cmdb_ci, alm_asset, chargeback, billing]
uses:
  - alm_asset.sys_id
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - alm_asset.asset_tag
  - alm_asset.assigned_to
  - cmdb_ci.assigned_to
  - alm_asset.owned_by
  - cmdb_ci.owned_by
  - alm_asset.managed_by
  - cmdb_ci.managed_by
  - cmdb_ci.support_group
  - alm_asset.support_group
  - alm_asset.department
  - cmdb_ci.department
  - cmdb_ci.business_unit
  - alm_asset.cost_center
  - cmdb_ci.cost_center
  - cmdb_ci.operational_status
  - cmdb_ci.install_status
  - alm_asset.install_status
  - cmdb_ci.asset
  - alm_asset.ci
  - alm_asset.display_name
  - alm_asset.sys_class_name
  - sys_user.cost_center
  - cmn_department.cost_center
  - cmn_department.business_unit
  - sys_user.department
  - sys_user.sys_id
  - cmn_department.sys_id
  - cmn_cost_center.manager
  - cmn_department.dept_head
  - business_unit.bu_head
  - cmn_cost_center.sys_id
  - business_unit.sys_id
  - sys_user.name
  - sys_user.active
  - cmn_cost_center.code
  - cmn_cost_center.name
  - cmn_department.name
  - business_unit.name
  - sys_user_group.name
  - sys_user.manager
  - sys_user_group.sys_id
  - sys_user_group.manager
  - business_unit.parent
  - cmdb_ci_business_app.it_application_owner
  - cmdb_ci_business_app.application_manager
rest_paths:
  - cmdb_ci:assigned_to.name
  - cmdb_ci:assigned_to.cost_center
  - cmdb_ci:assigned_to.cost_center.code
  - cmdb_ci:assigned_to.department.name
  - cmdb_ci:assigned_to.department.cost_center
  - cmdb_ci:assigned_to.department.business_unit.name
  - cmdb_ci:assigned_to.manager.name
  - cmdb_ci:owned_by.name
  - cmdb_ci:managed_by.name
  - cmdb_ci:support_group.name
  - cmdb_ci:support_group.manager.name
  - cmdb_ci:cost_center.code
  - cmdb_ci:cost_center.manager.name
  - cmdb_ci:business_unit.name
  - cmdb_ci:business_unit.bu_head.name
  - cmdb_ci:department.name
  - cmdb_ci:department.business_unit.name
  - cmdb_ci:department.dept_head.name
  - alm_asset:assigned_to.name
  - alm_asset:assigned_to.cost_center.code
  - alm_asset:assigned_to.department.business_unit.name
  - alm_asset:cost_center.code
  - alm_asset:cost_center.manager.name
  - alm_asset:owned_by.name
  - alm_asset:managed_by.name
  - alm_asset:department.name
  - alm_asset:department.business_unit.name
  - alm_asset:department.business_unit.bu_head.name
  - alm_asset:department.dept_head.name
  - alm_asset:ci.business_unit.name
---

# Accountability and ownership of CIs and assets

**TL;DR for models:** The person who **uses** an item and the person who **pays** for it are often different. ServiceNow has no "accountable" column, so this page works it out. *Responsible* is the person it is assigned to. *Accountable* is the manager of the cost center it is billed to (`cost_center` → `cmn_cost_center.manager`). If the item has no cost center, the query looks at the assigned user's cost center, then at departments, and always says where the answer came from. One row per item (CI with asset, CI alone, asset alone). Keys: `item_id`, `ci_sys_id`, `asset_sys_id`.

The columns and choice values were checked on a Brazil instance. The SQL was tested on a small made-up dataset, not yet on a real replica. The REST calls have not been run.

`status_group` is worked out by these queries, it is not a ServiceNow column: **Active** (including on order and in stock, because those statuses can lag behind real use), **Inactive** (absent, stolen, missing, non-operational, consumed) or **Retired**. The rule is in [concepts/cmdb-identification-and-lifecycle.md](../concepts/cmdb-identification-and-lifecycle.md#one-status-rule-for-reports).

## Who is who

| Role in the result | Taken from, first filled value wins | `*_from` column |
|---|---|---|
| Responsible person | `assigned_to`, then `managed_by`, then `owned_by` | `responsible_from` |
| Billed cost center | asset `cost_center`, CI `cost_center`, the assigned user's `cost_center`, the cost center of that user's department, the cost center of the item's department | `cost_center_from` |
| Accountable person | manager of the billed cost center, then `owned_by`, then head of the department, then head of the business unit | `accountable_from` |
| Business unit | CI `business_unit`, the item's department, the assigned user's department (`cmn_department.business_unit`) | `business_unit_from` |
| Operations | `support_group` and its manager | — |

This order is a convention of this reference, not a ServiceNow rule. Change the `COALESCE` and `CASE` lists if your organisation decides otherwise. Only `Asset` and `CI` in `cost_center_from` are actual bookings. The other values are a best guess.

## How the records connect

| From | Column | To |
|---|---|---|
| `alm_asset`, `cmdb_ci` | `assigned_to`, `owned_by`, `managed_by` | `sys_user` |
| `alm_asset`, `cmdb_ci` | `cost_center` | `cmn_cost_center` |
| `cmn_cost_center` | `manager` | `sys_user` |
| `alm_asset`, `cmdb_ci` | `department` | `cmn_department` |
| `sys_user` | `department`, `cost_center`, `manager` | `cmn_department`, `cmn_cost_center`, `sys_user` |
| `cmn_department` | `dept_head`, `cost_center`, `business_unit` | `sys_user`, `cmn_cost_center`, `business_unit` |
| `cmdb_ci` | `business_unit` | `business_unit` |
| `business_unit` | `bu_head`, `parent` | `sys_user`, `business_unit` |

`alm_asset` has no `business_unit` and `cmn_cost_center` has none either, so the unit of an asset comes from its CI or a department.

## REST Table API

Every value can be dot-walked in one call per table. Apply the order above on the client.

```http
GET https://<instance>.service-now.com/api/now/table/alm_asset?sysparm_query=install_statusNOT%20IN7%2C8%2C10&sysparm_fields=sys_id,asset_tag,display_name,install_status,ci,ci.business_unit.name,assigned_to,assigned_to.name,assigned_to.cost_center.code,assigned_to.department.business_unit.name,owned_by.name,managed_by.name,cost_center,cost_center.code,cost_center.manager.name,department.name,department.dept_head.name,department.business_unit.name,department.business_unit.bu_head.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=install_statusNOT%20IN7%2C8%2C100%5Eoperational_statusNOT%20IN2%2C6%5Esys_class_name%21%3Dcmdb_ci_business_app%5EORinstall_status%21%3D3&sysparm_fields=sys_id,name,sys_class_name,install_status,operational_status,asset,assigned_to,assigned_to.name,assigned_to.manager.name,assigned_to.cost_center.code,assigned_to.department.name,assigned_to.department.business_unit.name,owned_by.name,managed_by.name,support_group.name,support_group.manager.name,cost_center,cost_center.code,cost_center.manager.name,department.name,department.dept_head.name,department.business_unit.name,business_unit.name,business_unit.bu_head.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Remove the `sysparm_query` value to include retired and inactive records. Items without a booked cost center: `cost_centerISEMPTY`.

## Database view (sys_db_view)

View `u_item_accountability_v`, based on assets. It shows the booked cost center only. The fallbacks need SQL or client code.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `alm_asset` | `ast` | *(blank)* | — |
| 200 | `cmdb_ci` | `ci` | `ci_sys_id=ast_ci` | true |
| 300 | `sys_user` | `asg` | `asg_sys_id=ast_assigned_to` | true |
| 310 | `sys_user` | `own` | `own_sys_id=ast_owned_by` | true |
| 400 | `cmn_cost_center` | `cc` | `cc_sys_id=ast_cost_center` | true |
| 410 | `sys_user` | `ccm` | `ccm_sys_id=cc_manager` | true |
| 500 | `cmn_department` | `dep` | `dep_sys_id=ast_department` | true |
| 510 | `business_unit` | `bu` | `bu_sys_id=dep_business_unit` | true |

Filter for items used by one cost center and billed to another: `asg_cost_centerNSAMEAScc_sys_id`.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/28-accountability-and-ownership.md](mssql/28-accountability-and-ownership.md), which has complete T-SQL statements.

### Every item with responsible person, accountable person, cost center and business unit

Set `include_inactive` to `no` to leave out retired and inactive items. To report on one cost center, business unit or person, use one of the commented lines at the end.

```sql
WITH params AS (
  SELECT 'yes' AS include_inactive
),
item AS (                                  -- one row per thing: CI with its asset, CI alone, asset alone
  SELECT CASE WHEN ast.sys_id IS NULL THEN 'CI only' ELSE 'CI and asset' END AS item_type,
         COALESCE(ast.sys_id, ci.sys_id) AS item_id,
         ci.sys_id AS ci_sys_id, ast.sys_id AS asset_sys_id,
         ci.name AS item_name, ci.sys_class_name AS class_name, ast.asset_tag,
         COALESCE(NULLIF(ast.assigned_to, ''), NULLIF(ci.assigned_to, '')) AS assigned_to,
         COALESCE(NULLIF(ast.owned_by, ''),    NULLIF(ci.owned_by, ''))    AS owned_by,
         COALESCE(NULLIF(ast.managed_by, ''),  NULLIF(ci.managed_by, ''))  AS managed_by,
         COALESCE(NULLIF(ci.support_group, ''), NULLIF(ast.support_group, '')) AS support_group,
         COALESCE(NULLIF(ast.department, ''),  NULLIF(ci.department, ''))  AS department,
         NULLIF(ci.business_unit, '')  AS business_unit,
         NULLIF(ast.cost_center, '')   AS asset_cost_center,
         NULLIF(ci.cost_center, '')    AS ci_cost_center,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS ci_status_group,
         CASE WHEN ast.sys_id IS NULL THEN NULL ELSE CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END END AS asset_status_group
  FROM cmdb_ci ci
  LEFT JOIN alm_asset ast ON ast.sys_id = ci.asset
  UNION ALL
  SELECT 'Asset only', ast.sys_id, NULLIF(ast.ci, ''), ast.sys_id,
         ast.display_name, ast.sys_class_name, ast.asset_tag,
         NULLIF(ast.assigned_to, ''), NULLIF(ast.owned_by, ''), NULLIF(ast.managed_by, ''),
         NULLIF(ast.support_group, ''), NULLIF(ast.department, ''), CAST(NULL AS VARCHAR(32)),
         NULLIF(ast.cost_center, ''), CAST(NULL AS VARCHAR(32)),
         CAST(NULL AS VARCHAR(20)),
         CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END
  FROM alm_asset ast
  WHERE NOT EXISTS (SELECT 1 FROM cmdb_ci bk WHERE bk.asset = ast.sys_id)
),
resolved AS (
  SELECT i.*,
         COALESCE(i.assigned_to, i.managed_by, i.owned_by) AS responsible_id,
         CASE WHEN i.assigned_to IS NOT NULL THEN 'Assigned to'
              WHEN i.managed_by  IS NOT NULL THEN 'Managed by'
              WHEN i.owned_by    IS NOT NULL THEN 'Owned by'
              ELSE 'None' END AS responsible_from,
         NULLIF(au.cost_center, '') AS user_cost_center,
         COALESCE(i.asset_cost_center, i.ci_cost_center, NULLIF(au.cost_center, ''),
                  NULLIF(ud.cost_center, ''), NULLIF(idp.cost_center, '')) AS billed_cost_center,
         CASE WHEN i.asset_cost_center IS NOT NULL          THEN 'Asset'
              WHEN i.ci_cost_center IS NOT NULL             THEN 'CI'
              WHEN NULLIF(au.cost_center, '') IS NOT NULL   THEN 'Assigned user'
              WHEN NULLIF(ud.cost_center, '') IS NOT NULL   THEN 'Department of assigned user'
              WHEN NULLIF(idp.cost_center, '') IS NOT NULL  THEN 'Department of item'
              ELSE 'None' END AS cost_center_from,
         COALESCE(i.business_unit, NULLIF(idp.business_unit, ''), NULLIF(ud.business_unit, '')) AS business_unit_id,
         CASE WHEN i.business_unit IS NOT NULL               THEN 'CI'
              WHEN NULLIF(idp.business_unit, '') IS NOT NULL THEN 'Department of item'
              WHEN NULLIF(ud.business_unit, '') IS NOT NULL  THEN 'Department of assigned user'
              ELSE 'None' END AS business_unit_from,
         COALESCE(i.department, NULLIF(au.department, ''))   AS department_id
  FROM item i
  CROSS JOIN params p
  LEFT JOIN sys_user au        ON au.sys_id  = i.assigned_to
  LEFT JOIN cmn_department ud  ON ud.sys_id  = au.department
  LEFT JOIN cmn_department idp ON idp.sys_id = i.department
  WHERE p.include_inactive = 'yes'
      OR i.ci_status_group    NOT IN ('Retired', 'Inactive')
      OR i.asset_status_group NOT IN ('Retired', 'Inactive')
),
accountable AS (
  SELECT q.*,
         COALESCE(NULLIF(qcc.manager, ''), q.owned_by, NULLIF(qd.dept_head, ''), NULLIF(qbu.bu_head, '')) AS accountable_id,
         CASE WHEN NULLIF(qcc.manager, '') IS NOT NULL  THEN 'Cost center manager'
              WHEN q.owned_by IS NOT NULL               THEN 'Owned by'
              WHEN NULLIF(qd.dept_head, '') IS NOT NULL THEN 'Department head'
              WHEN NULLIF(qbu.bu_head, '') IS NOT NULL  THEN 'Business unit head'
              ELSE 'None' END AS accountable_from
  FROM resolved q
  LEFT JOIN cmn_cost_center qcc ON qcc.sys_id = q.billed_cost_center
  LEFT JOIN cmn_department qd   ON qd.sys_id  = q.department_id
  LEFT JOIN business_unit qbu   ON qbu.sys_id = q.business_unit_id
)
SELECT
  a.item_type,
  a.item_id,
  a.ci_sys_id,
  a.asset_sys_id,
  a.item_name,
  a.class_name,
  a.asset_tag,
  a.ci_status_group,
  a.asset_status_group,
  rp.name                 AS responsible_person,
  a.responsible_from,
  rp.active               AS responsible_active,
  rm.name                 AS responsible_manager,
  ap.name                 AS accountable_person,
  a.accountable_from,
  ap.active               AS accountable_active,
  ow.name                 AS owned_by_name,
  cc.code                 AS billed_cost_center_code,
  cc.name                 AS billed_cost_center_name,
  a.cost_center_from,
  ucc.code                AS assigned_user_cost_center_code,
  dp.name                 AS department_name,
  bu.name                 AS business_unit_name,
  a.business_unit_from,
  bh.name                 AS business_unit_head,
  sg.name                 AS support_group_name,
  sgm.name                AS support_group_manager,
  CASE WHEN a.accountable_id IS NULL                          THEN 'No accountable person'
       WHEN ap.active = false                                 THEN 'Accountable person is inactive'
       WHEN a.responsible_id IS NULL                          THEN 'No responsible person'
       WHEN rp.active = false                                 THEN 'Responsible person is inactive'
       WHEN a.cost_center_from NOT IN ('Asset', 'CI')         THEN 'No cost center booked'
       WHEN a.user_cost_center <> a.billed_cost_center        THEN 'Billed to another cost center than the user'
       ELSE 'OK' END      AS review
FROM accountable a
LEFT JOIN sys_user rp          ON rp.sys_id  = a.responsible_id
LEFT JOIN sys_user rm          ON rm.sys_id  = rp.manager
LEFT JOIN sys_user ap          ON ap.sys_id  = a.accountable_id
LEFT JOIN sys_user ow          ON ow.sys_id  = a.owned_by
LEFT JOIN cmn_cost_center cc   ON cc.sys_id  = a.billed_cost_center
LEFT JOIN cmn_cost_center ucc  ON ucc.sys_id = a.user_cost_center
LEFT JOIN cmn_department dp    ON dp.sys_id  = a.department_id
LEFT JOIN business_unit bu     ON bu.sys_id  = a.business_unit_id
LEFT JOIN sys_user bh          ON bh.sys_id  = bu.bu_head
LEFT JOIN sys_user_group sg    ON sg.sys_id  = a.support_group
LEFT JOIN sys_user sgm         ON sgm.sys_id = sg.manager
WHERE 1 = 1
-- AND cc.code = 'CC-4100'
-- AND bu.name = 'Finance'
-- AND (rp.user_name = 'jane.doe' OR ap.user_name = 'jane.doe')
ORDER BY bu.name, cc.code, a.item_name;
```

### Counts per business unit, cost center and accountable person

```sql
-- add after the CTEs of the first statement:
SELECT
  bu.name                 AS business_unit_name,
  cc.code                 AS billed_cost_center_code,
  cc.name                 AS billed_cost_center_name,
  ap.name                 AS accountable_person,
  a.accountable_from,
  COUNT(*)                AS items,
  COUNT(DISTINCT a.responsible_id) AS responsible_people,
  SUM(CASE WHEN a.responsible_id <> a.accountable_id THEN 1 ELSE 0 END)           AS items_responsible_differs,
  SUM(CASE WHEN a.user_cost_center <> a.billed_cost_center THEN 1 ELSE 0 END)     AS items_billed_elsewhere,
  SUM(CASE WHEN a.cost_center_from IN ('Asset', 'CI') THEN 0 ELSE 1 END)          AS items_without_booking
FROM accountable a
LEFT JOIN business_unit bu     ON bu.sys_id = a.business_unit_id
LEFT JOIN cmn_cost_center cc   ON cc.sys_id = a.billed_cost_center
LEFT JOIN sys_user ap          ON ap.sys_id = a.accountable_id
GROUP BY bu.name, cc.code, cc.name, ap.name, a.accountable_from
ORDER BY bu.name, cc.code, items DESC;
```

## Notes / pitfalls

- **`review` shows the first problem only.** An item can have several. "Billed to another cost center than the user" is often correct, for example for shared equipment.
- **`owned_by` is not always the payer.** The docs call it the financial owner on assets, but in practice it may hold a technical owner. That is why the cost center manager comes first here.
- **Assigned to is empty for stock.** ServiceNow clears `assigned_to` when an asset leaves "In use". Those items fall back to `managed_by`.
- **Status.** With `include_inactive` = `no`, an item is left out only when neither its CI nor its asset is still active or waiting for use.
- **Applications and services.** For business applications, `it_application_owner` and `application_manager` on `cmdb_ci_business_app` are better sources for the responsible person. See [query 06](06-business-app-to-infrastructure.md).
- **Business unit parents.** `business_unit.parent` allows the same tree walk as cost centers in [query 27](27-cost-center-cis-and-assets.md).

## Gaps

- The order of the fallbacks is our choice and should be agreed with the people who use the report.
