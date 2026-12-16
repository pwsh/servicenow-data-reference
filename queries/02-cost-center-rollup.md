---
title: "Cost center rollup: manager, parent, CI and asset counts, CIs with owners"
kind: query
release: brazil
base_table: cmn_cost_center
tags: [cost_center, finance, rollup, aggregate, alm_asset, cmdb_ci, hierarchy, authority]
uses:
  - cmn_cost_center.sys_id
  - cmn_cost_center.name
  - cmn_cost_center.code
  - cmn_cost_center.manager
  - cmn_cost_center.parent
  - cmn_cost_center.valid_from
  - cmn_cost_center.valid_to
  - sys_user.sys_id
  - sys_user.name
  - sys_user.email
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.cost_center
  - cmdb_ci.owned_by
  - cmdb_ci.managed_by
  - cmdb_ci.support_group
  - cmdb_ci.install_status
  - cmdb_ci.asset
  - alm_asset.sys_id
  - alm_asset.asset_tag
  - alm_asset.display_name
  - alm_asset.cost_center
  - alm_asset.ci
  - alm_asset.owned_by
  - sys_user_group.sys_id
  - sys_user_group.name
  - alm_asset.quantity
  - sys_user.cost_center
  - sys_user_group.cost_center
  - cmn_department.cost_center
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - cmn_cost_center:manager.email
  - cmn_cost_center:parent.code
  - cmdb_ci:cost_center.code
  - cmdb_ci:owned_by.email
  - cmdb_ci:asset.cost_center
  - alm_asset:cost_center.code
  - alm_asset:ci.cost_center
---

# Cost center rollup

**TL;DR for models:** Per cost center (`cmn_cost_center`), return its name and code, manager (`manager` → `sys_user.name`), parent cost center (`parent` → `cmn_cost_center`), and the number of CIs (`cmdb_ci.cost_center`) and assets (`alm_asset.cost_center`) charged to it. A detail query lists the CIs per cost center with owners, keyed by `ci_sys_id`. When a CI has an asset, the **asset's** `cost_center` is authoritative (it syncs both ways with the CI). The detail query flags any disagreement.

Column confidence: every `cmn_cost_center` column is `crosscheck`. `cmdb_ci` and `alm_asset` columns are `documented`. `sys_user.name` / `.email` are `crosscheck`.

## REST Table API

### 1. Cost centers with manager and parent

Un-encoded query: current cost centers only (empty `valid_to` or `valid_to` in the future), sorted by code.

```text
valid_toISEMPTY^ORvalid_to>=javascript:gs.beginningOfToday()^ORDERBYcode
```

```http
GET https://<instance>.service-now.com/api/now/table/cmn_cost_center?sysparm_query=valid_toISEMPTY%5EORvalid_to%3E%3Djavascript%3Ags.beginningOfToday()%5EORDERBYcode&sysparm_fields=sys_id,code,name,manager,manager.email,parent,parent.code,valid_from,valid_to&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000&sysparm_offset=0
```

```json
{ "result": [
  { "sys_id": "5f3c...", "code": "CC-4100", "name": "IT Infrastructure",
    "manager": "Maria Lopez", "manager.email": "maria.lopez@example.com",
    "parent": "Information Technology", "parent.code": "CC-4000",
    "valid_from": "2024-01-01 00:00:00", "valid_to": "" } ] }
```

`sys_id` here is the cost center key. Call it `cost_center_sys_id`. Use `sysparm_display_value=all` if you need the parent's sys_id to build the hierarchy client-side (`"parent": {"display_value": "...", "value": "<sys_id>"}`).

### 2. Counts per cost center (Aggregate API)

CIs (installed only):

```text
install_status=1
```

```http
GET https://<instance>.service-now.com/api/now/stats/cmdb_ci?sysparm_query=install_status%3D1&sysparm_count=true&sysparm_group_by=cost_center&sysparm_display_value=all
```

Assets:

```http
GET https://<instance>.service-now.com/api/now/stats/alm_asset?sysparm_count=true&sysparm_group_by=cost_center&sysparm_display_value=all
```

Response shape (one element per group; `sysparm_display_value=all` gives both the sys_id and the cost center name for the group key):

```json
{ "result": [
  { "stats": { "count": "412" },
    "groupby_fields": [ { "field": "cost_center", "value": "5f3c...", "display_value": "IT Infrastructure" } ] },
  { "stats": { "count": "37" },
    "groupby_fields": [ { "field": "cost_center", "value": "", "display_value": "" } ] } ] }
```

The group with an empty value counts CIs or assets that have **no** cost center. Join the two count results to call 1 on the cost center sys_id. Group by the sys_id and not the name, because names are not unique.

### 3. CIs of one cost center, with owners and the asset's cost center

```text
cost_center.code=CC-4100^install_status=1^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=cost_center.code%3DCC-4100%5Einstall_status%3D1%5EORDERBYname&sysparm_fields=sys_id,name,sys_class_name,cost_center,cost_center.code,owned_by,owned_by.email,managed_by,support_group,asset,asset.cost_center&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0
```

`asset.cost_center` dot-walks from the CI to its asset record. If it differs from `cost_center`, treat the asset value as authoritative.

### 4. Assets of one cost center, with linked CI

```text
cost_center.code=CC-4100
```

```http
GET https://<instance>.service-now.com/api/now/table/alm_asset?sysparm_query=cost_center.code%3DCC-4100&sysparm_fields=sys_id,asset_tag,display_name,cost_center,cost_center.code,owned_by,ci,ci.cost_center&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

With `display_value=all`, `ci.value` is the CI sys_id. Keep it as `ci_sys_id`.

## Database view (sys_db_view)

View `u_ci_cost_center_v`. The CI is the base table, so every row is a CI and `ci_sys_id` is the key.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci` | `ci` | *(blank)* | — |
| 200 | `cmn_cost_center` | `cc` | `ci_cost_center=cc_sys_id` | true |
| 210 | `sys_user` | `ccm` | `cc_manager=ccm_sys_id` | true |
| 220 | `cmn_cost_center` | `par` | `cc_parent=par_sys_id` | true |
| 300 | `sys_user` | `own` | `ci_owned_by=own_sys_id` | true |
| 400 | `alm_asset` | `ast` | `ci_asset=ast_sys_id` | true |
| 410 | `cmn_cost_center` | `acc` | `ast_cost_center=acc_sys_id` | true |

Fields: `ci_sys_id`, `ci_name`, `ci_sys_class_name`, `ci_install_status`, `ci_cost_center`, `cc_code`, `cc_name`, `ccm_name` (cost center manager), `par_code`, `par_name` (parent), `own_name`, `own_email`, `ast_sys_id`, `ast_asset_tag`, `ast_cost_center`, `acc_code`, `acc_name` (asset's cost center).

List CIs whose CI cost center differs from the asset cost center. `NSAMEAS` is the documented "is different" field-to-field operator.

```text
ast_sys_idISNOTEMPTY^ci_cost_centerNSAMEASast_cost_center
```

```http
GET https://<instance>.service-now.com/api/now/table/u_ci_cost_center_v?sysparm_query=ast_sys_idISNOTEMPTY%5Eci_cost_centerNSAMEASast_cost_center&sysparm_fields=ci_sys_id,ci_name,cc_code,cc_name,acc_code,acc_name,own_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Counts on the view: views are read-only pseudo-tables used for reporting. Grouping the view by `cc_code` in a report gives the CI count per cost center. The Aggregate API (`/api/now/stats/u_ci_cost_center_v?sysparm_count=true&sysparm_group_by=cc_code`) should work the same way, but the harvested docs do not say so for views. Verify it. A view cannot hold an aggregate itself.

As in every view, the raw reference columns (`ci_cost_center`, `ast_cost_center`) are sys_ids. Ask for `cc_name` / `acc_name`, or pass `sysparm_display_value=true`.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/02-cost-center-rollup.md](mssql/02-cost-center-rollup.md), which has complete T-SQL statements.

### Rollup per cost center

```sql
WITH ci_counts AS (
  SELECT cost_center, COUNT(*) AS ci_count
  FROM cmdb_ci
  WHERE install_status = 1
  GROUP BY cost_center
),
asset_counts AS (
  SELECT cost_center, COUNT(*) AS asset_count
  FROM alm_asset
  GROUP BY cost_center
)
SELECT
  cc.sys_id                       AS cost_center_sys_id,
  cc.code                         AS cost_center_code,
  cc.name                         AS cost_center_name,
  mgr.name                        AS manager_name,
  mgr.email                       AS manager_email,
  par.code                        AS parent_code,
  par.name                        AS parent_name,
  COALESCE(cic.ci_count, 0)       AS ci_count,
  COALESCE(ac.asset_count, 0)     AS asset_count
FROM cmn_cost_center cc
LEFT JOIN sys_user        mgr ON mgr.sys_id = cc.manager
LEFT JOIN cmn_cost_center par ON par.sys_id = cc.parent
LEFT JOIN ci_counts       cic ON cic.cost_center = cc.sys_id
LEFT JOIN asset_counts    ac  ON ac.cost_center  = cc.sys_id
WHERE cc.valid_to IS NULL OR cc.valid_to >= CURRENT_TIMESTAMP
ORDER BY cc.code;
```

CIs and assets with no cost center fall out of this join. Count them separately with `WHERE cost_center IS NULL`.

### Rollup up the hierarchy (descendants counted at every ancestor)

```sql
WITH RECURSIVE cc_tree (ancestor_sys_id, descendant_sys_id) AS (
  SELECT sys_id, sys_id FROM cmn_cost_center
  UNION ALL
  SELECT t.ancestor_sys_id, child.sys_id
  FROM cc_tree t
  JOIN cmn_cost_center child ON child.parent = t.descendant_sys_id
)
SELECT
  anc.sys_id     AS cost_center_sys_id,
  anc.code       AS cost_center_code,
  anc.name       AS cost_center_name,
  COUNT(ci.sys_id) AS ci_count_incl_children
FROM cc_tree t
JOIN cmn_cost_center anc ON anc.sys_id = t.ancestor_sys_id
LEFT JOIN cmdb_ci ci ON ci.cost_center = t.descendant_sys_id AND ci.install_status = 1
GROUP BY anc.sys_id, anc.code, anc.name;
```

(Some engines spell it `WITH` without `RECURSIVE`. Guard against cycles in bad data with a depth column if needed.)

### CIs per cost center with owners, asset authority applied

```sql
SELECT
  ci.sys_id                                   AS ci_sys_id,
  ci.name                                     AS ci_name,
  ci.sys_class_name                           AS ci_class,
  cls.label                                   AS ci_class_label,
  own.name                                    AS owned_by_name,
  own.email                                   AS owned_by_email,
  mgd.name                                    AS managed_by_name,
  sg.name                                     AS support_group_name,
  ast.sys_id                                  AS asset_sys_id,
  ast.asset_tag                               AS asset_tag,
  ci_cc.code                                  AS ci_cost_center_code,
  ast_cc.code                                 AS asset_cost_center_code,
  COALESCE(ast_cc.code, ci_cc.code)           AS effective_cost_center_code,
  COALESCE(ast_cc.name, ci_cc.name)           AS effective_cost_center_name,
  CASE WHEN ast.sys_id IS NOT NULL
        AND COALESCE(ast.cost_center, '') <> COALESCE(ci.cost_center, '')
       THEN 1 ELSE 0 END                      AS cost_center_mismatch
FROM cmdb_ci ci
LEFT JOIN sys_db_object   cls    ON cls.name     = ci.sys_class_name
LEFT JOIN sys_user        own    ON own.sys_id   = ci.owned_by
LEFT JOIN sys_user        mgd    ON mgd.sys_id   = ci.managed_by
LEFT JOIN sys_user_group  sg     ON sg.sys_id    = ci.support_group
LEFT JOIN alm_asset       ast    ON ast.sys_id   = ci.asset
LEFT JOIN cmn_cost_center ci_cc  ON ci_cc.sys_id = ci.cost_center
LEFT JOIN cmn_cost_center ast_cc ON ast_cc.sys_id = ast.cost_center
WHERE ci.install_status = 1
ORDER BY effective_cost_center_code, ci.name;
```

The CI → asset link is `cmdb_ci.asset`. The reverse is `alm_asset.ci`. Both should point at each other. If you join from the asset side (`ast.ci = ci.sys_id`) you may find assets whose CI does not point back. That is a data-quality signal.

No choice labels are needed here except `install_status`, which is used only as a filter. Join `sys_choice` as in query 01 if you need its label.

### Replicator notes

- If the replicator writes per-class tables, `cmdb_ci` must hold all CI rows for the counts to cover every class. Otherwise `UNION ALL` the class tables you need.
- `dv_cost_center` / `dv_owned_by` columns (where present) already hold the names. Group by the raw `cost_center` sys_id anyway.
- If references arrive as `{link, value}` JSON, extract `value` before joining and grouping.
- `valid_to` may be stored as text in UTC. Compare as a timestamp.

## Notes / pitfalls

- **Authority.** The asset `cost_center` is the financial owner of the asset. It is in the documented asset ↔ CI two-way sync set, so edit it on the asset (tables/alm_asset.md, tables/cmn_cost_center.md). A user's, group's or department's cost center (`sys_user.cost_center`, `sys_user_group.cost_center`, `cmn_department.cost_center`) says where that person or team is charged. It is **not** copied to assets or CIs (inferred), so do not use it to allocate CI cost.
- **Double counting.** An asset and its CI are two records. If you add CI counts and asset counts together, you count most hardware twice. Report them side by side.
- **Group-managed assets** (`alm_asset.quantity` > 1) are one row for many units. Sum `quantity` instead of counting rows if you need unit counts.
- **Hierarchy.** `parent` builds the tree. Filter on `valid_from` / `valid_to` to drop expired cost centers.
- **Names are not unique.** Group and join on `sys_id` (or `code`), and only display `name`.

## Gaps

- No "active" flag is listed for `cmn_cost_center` in schema/. Validity is by `valid_from` / `valid_to` only.
- `cmn_cost_center` has no documented "owner group" or "budget" column in this reference.
- `sys_db_object` (class label) is a metadata table not covered in schema/. Its `name` / `label` columns are general platform knowledge.
- Whether the Aggregate API accepts a database view as `tableName` is not stated in the harvested docs.
