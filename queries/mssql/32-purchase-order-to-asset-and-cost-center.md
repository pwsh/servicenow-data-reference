---
title: "SQL Server (T-SQL): From purchase order line to asset and cost center"
kind: query
dialect: tsql
release: brazil
base_table: proc_po_item
source_query: queries/32-purchase-order-to-asset-and-cost-center.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): From purchase order line to asset and cost center

Microsoft SQL Server version of the warehouse SQL in [32-purchase-order-to-asset-and-cost-center.md](../32-purchase-order-to-asset-and-cost-center.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Every order line with its assets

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

## 2. One row per order line: ordered, received, assets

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
),
slip_total AS (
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

## 3. Purchased assets per cost center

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
