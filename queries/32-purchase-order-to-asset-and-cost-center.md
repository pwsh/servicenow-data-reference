---
title: "From purchase order line to asset and cost center"
kind: query
release: brazil
base_table: proc_po_item
tags: [procurement, purchase_order, proc_po, receiving, alm_asset, cost_center, spend]
uses:
  - proc_po_item.sys_id
  - proc_po_item.number
  - proc_po_item.status
  - proc_po_item.purchase_order
  - proc_po_item.model
  - proc_po_item.request_line
  - proc_po_item.requested_for
  - proc_po_item.ordered_quantity
  - proc_po_item.total_cost
  - proc_po_item.ordered
  - proc_po.ordered
  - proc_po.po_date
  - proc_po.sys_id
  - alm_asset.purchase_line
  - proc_rec_slip_item.purchase_line
  - alm_asset.sys_id
  - proc_rec_slip_item.sys_id
  - alm_asset.receiving_line
  - proc_po.number
  - core_company.name
  - cmdb_model.display_name
  - sc_req_item.number
  - sys_user.name
  - cmn_department.name
  - cmn_cost_center.code
  - proc_rec_slip.number
  - proc_rec_slip_item.received
  - alm_asset.asset_tag
  - alm_asset.cost
  - cmn_cost_center.name
  - cmn_cost_center.sys_id
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - core_company.sys_id
  - proc_po.vendor
  - cmn_department.sys_id
  - proc_po.department
  - cmn_department.cost_center
  - cmdb_model.sys_id
  - sc_req_item.sys_id
  - sys_user.sys_id
  - proc_rec_slip.sys_id
  - proc_rec_slip_item.receiving_slip
  - alm_asset.cost_center
  - cmn_cost_center.manager
  - alm_asset.ci
  - proc_rec_slip_item.quantity
  - proc_po_item.received_quantity
  - alm_asset.display_name
  - alm_asset.install_status
rest_paths:
  - proc_po_item:model.display_name
  - proc_po_item:request_line.number
  - proc_po_item:requested_for.name
  - proc_po_item:purchase_order.number
  - proc_po_item:purchase_order.vendor.name
  - proc_po_item:purchase_order.department.name
  - proc_po_item:purchase_order.department.cost_center.code
  - alm_asset:receiving_line.purchase_line
  - alm_asset:cost_center.code
  - alm_asset:cost_center.name
  - alm_asset:ci.name
---

# From purchase order to asset to cost center

**TL;DR for models:** The chain is `proc_po` ← `proc_po_item.purchase_order` ← `alm_asset.purchase_line`. When an asset has no `purchase_line`, its `receiving_line` leads to the receiving slip line and from there to the order line. An order has **no cost center of its own**: the ordering department gives one answer and the received asset another. This page shows both. Keys: `order_line_sys_id`, `asset_sys_id`, `ci_sys_id`.

The columns and choice values were checked on a Brazil instance. The SQL was tested on a small made-up dataset, not yet on a real replica. The REST calls have not been run. The tables come with the [Procurement](../plugins/procurement.md) plugin.

## REST Table API

```http
GET https://<instance>.service-now.com/api/now/table/proc_po_item?sysparm_query=status!=canceled^ordered>=2026-01-01 00:00:00^ordered<2027-01-01 00:00:00&sysparm_fields=sys_id,number,status,ordered_quantity,received_quantity,total_cost,model.display_name,request_line.number,requested_for.name,purchase_order,purchase_order.number,purchase_order.vendor.name,purchase_order.department.name,purchase_order.department.cost_center.code&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/alm_asset?sysparm_query=purchase_lineIN<order line sys_ids>^ORreceiving_line.purchase_lineIN<order line sys_ids>&sysparm_fields=sys_id,asset_tag,display_name,install_status,cost,purchase_line,receiving_line.purchase_line,cost_center.code,cost_center.name,ci,ci.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

## Database view (sys_db_view)

View `u_po_asset_v`: one row per order line × asset. It misses assets that only have a `receiving_line`.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `proc_po_item` | `pol` | *(blank)* | — |
| 200 | `proc_po` | `po` | `po_sys_id=pol_purchase_order` | true |
| 300 | `alm_asset` | `ast` | `ast_purchase_line=pol_sys_id` | true |
| 400 | `cmn_cost_center` | `cc` | `cc_sys_id=ast_cost_center` | true |

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/32-purchase-order-to-asset-and-cost-center.md](mssql/32-purchase-order-to-asset-and-cost-center.md), which has complete T-SQL statements.

Set the order dates in `params`. `date_to` is the first day after the period. Lines without any order date are left out.

### Every order line with its assets

One row per order line and asset. A line without an asset has one row. Do not add up `line_total_cost` here, because it repeats for every asset.

```sql
WITH params AS (
  SELECT CAST('2026-01-01' AS DATE) AS date_from, CAST('2027-01-01' AS DATE) AS date_to
),
po_line AS (
  SELECT pol.sys_id AS line_id, pol.number AS line_number, pol.status AS line_status, pol.purchase_order,
         pol.model, pol.request_line, pol.requested_for, pol.ordered_quantity, pol.total_cost,
         COALESCE(pol.ordered, po.ordered, po.po_date) AS ordered_on
  FROM proc_po_item pol
  LEFT JOIN proc_po po ON po.sys_id = pol.purchase_order
  CROSS JOIN params p
  WHERE COALESCE(pol.ordered, po.ordered, po.po_date) >= p.date_from
    AND COALESCE(pol.ordered, po.ordered, po.po_date) <  p.date_to
),
line_asset AS (                            -- direct link first, then through the receiving slip line
  SELECT COALESCE(NULLIF(ast.purchase_line, ''), rsl.purchase_line) AS line_id,
         ast.sys_id AS asset_id,
         CASE WHEN NULLIF(ast.purchase_line, '') IS NOT NULL THEN 'Order line' ELSE 'Receiving slip' END AS linked_by
  FROM alm_asset ast
  LEFT JOIN proc_rec_slip_item rsl ON rsl.sys_id = ast.receiving_line
  WHERE COALESCE(NULLIF(ast.purchase_line, ''), rsl.purchase_line) IS NOT NULL
)
SELECT
  l.line_id               AS order_line_sys_id,
  po.number               AS order_number,
  l.line_number,
  l.ordered_on,
  l.line_status,
  ven.name                AS vendor_name,
  m.display_name          AS model_name,
  ritm.number             AS request_item_number,
  rf.name                 AS requested_for_name,
  l.ordered_quantity,
  l.total_cost            AS line_total_cost,
  dep.name                AS order_department,
  dcc.code                AS order_department_cost_center,
  slip.number             AS receiving_slip_number,
  rsl.received            AS received_on,
  la.linked_by,
  ast.sys_id              AS asset_sys_id,
  ast.asset_tag,
  ast.cost                AS asset_cost,
  acc.code                AS asset_cost_center_code,
  acc.name                AS asset_cost_center_name,
  ccm.name                AS asset_cost_center_manager,
  CASE WHEN ast.sys_id IS NULL            THEN 'No asset yet'
       WHEN acc.sys_id IS NULL            THEN 'Asset has no cost center'
       WHEN dcc.sys_id IS NULL            THEN 'Order department has no cost center'
       WHEN acc.sys_id = dcc.sys_id       THEN 'Same'
       ELSE 'Different' END AS cost_center_check,
  ci.sys_id               AS ci_sys_id,
  ci.name                 AS ci_name
FROM po_line l
LEFT JOIN proc_po po              ON po.sys_id = l.purchase_order
LEFT JOIN core_company ven        ON ven.sys_id = po.vendor
LEFT JOIN cmn_department dep      ON dep.sys_id = po.department
LEFT JOIN cmn_cost_center dcc     ON dcc.sys_id = dep.cost_center
LEFT JOIN cmdb_model m            ON m.sys_id = l.model
LEFT JOIN sc_req_item ritm        ON ritm.sys_id = l.request_line
LEFT JOIN sys_user rf             ON rf.sys_id = l.requested_for
LEFT JOIN line_asset la           ON la.line_id = l.line_id
LEFT JOIN alm_asset ast           ON ast.sys_id = la.asset_id
LEFT JOIN proc_rec_slip_item rsl  ON rsl.sys_id = ast.receiving_line
LEFT JOIN proc_rec_slip slip      ON slip.sys_id = rsl.receiving_slip
LEFT JOIN cmn_cost_center acc     ON acc.sys_id = ast.cost_center
LEFT JOIN sys_user ccm            ON ccm.sys_id = acc.manager
LEFT JOIN cmdb_ci ci              ON ci.sys_id = ast.ci
ORDER BY po.number, l.line_number, ast.asset_tag;
```

### One row per order line: ordered, received, assets

Here `line_total_cost` appears once per line and can be added up.

```sql
-- add after the CTEs of the first statement:
, slip_total AS (
  SELECT rsl.purchase_line, SUM(rsl.quantity) AS received_quantity, MAX(rsl.received) AS last_received
  FROM proc_rec_slip_item rsl
  GROUP BY rsl.purchase_line
),
asset_total AS (
  SELECT la.line_id, COUNT(*) AS assets, COUNT(NULLIF(ast.cost_center, '')) AS assets_with_cost_center,
         COUNT(DISTINCT NULLIF(ast.cost_center, '')) AS cost_centers
  FROM line_asset la
  JOIN alm_asset ast ON ast.sys_id = la.asset_id
  GROUP BY la.line_id
)
SELECT
  l.line_id               AS order_line_sys_id,
  po.number               AS order_number,
  l.line_number,
  l.line_status,
  ven.name                AS vendor_name,
  m.display_name          AS model_name,
  l.total_cost            AS line_total_cost,
  l.ordered_quantity,
  COALESCE(st.received_quantity, 0)       AS received_quantity,
  st.last_received,
  COALESCE(t.assets, 0)                   AS assets,
  COALESCE(t.assets_with_cost_center, 0)  AS assets_with_cost_center,
  COALESCE(t.cost_centers, 0)             AS cost_centers,
  CASE WHEN l.line_status = 'canceled'                                        THEN 'Canceled'
       WHEN COALESCE(st.received_quantity, 0) = 0                             THEN 'Nothing received'
       WHEN COALESCE(st.received_quantity, 0) < COALESCE(l.ordered_quantity, 0) THEN 'Partly received'
       WHEN COALESCE(t.assets, 0) = 0                                         THEN 'Received, no asset'
       WHEN COALESCE(t.assets_with_cost_center, 0) < t.assets                 THEN 'Assets without cost center'
       ELSE 'OK' END AS line_check
FROM po_line l
LEFT JOIN proc_po po        ON po.sys_id = l.purchase_order
LEFT JOIN core_company ven  ON ven.sys_id = po.vendor
LEFT JOIN cmdb_model m      ON m.sys_id = l.model
LEFT JOIN slip_total st     ON st.purchase_line = l.line_id
LEFT JOIN asset_total t     ON t.line_id = l.line_id
ORDER BY po.number, l.line_number;
```

### Purchased assets per cost center

Counts each asset once and uses the cost on the asset.

```sql
-- add after the CTEs of the first statement:
SELECT
  acc.sys_id              AS cost_center_sys_id,
  COALESCE(acc.code, '(none)') AS cost_center_code,
  acc.name                AS cost_center_name,
  ccm.name                AS cost_center_manager,
  COUNT(*)                AS purchased_assets,
  COUNT(DISTINCT l.purchase_order) AS purchase_orders,
  SUM(ast.cost)           AS asset_cost
FROM po_line l
JOIN line_asset la            ON la.line_id = l.line_id
JOIN alm_asset ast            ON ast.sys_id = la.asset_id
LEFT JOIN cmn_cost_center acc ON acc.sys_id = ast.cost_center
LEFT JOIN sys_user ccm        ON ccm.sys_id = acc.manager
GROUP BY acc.sys_id, acc.code, acc.name, ccm.name
ORDER BY purchased_assets DESC, cost_center_code;
```

## Notes / pitfalls

- **The cost center of an asset is the one it has today**, not on the day of purchase. For costs booked at the time use [`fm_expense_line`](../tables/fm_expense_line.md).
- **Consumables and bundles.** One asset row can stand for many units, so fewer assets than received units is normal there.
- **Software licenses** are assets too (`alm_license`).
- **Money.** Amounts can be in different currencies. Use the converted value of your replica before you add them up.
- **`alm_asset.po_number`** is plain text. Use it only to search for assets that have neither link.

## Gaps

- Assets bought without the Procurement application are not in the result, because they have no order line.
