---
title: "Every CI and asset under a manager and their reporting structure, by person and by group"
kind: query
release: brazil
base_table: cmdb_ci
tags: [sys_user, manager, reporting-line, org-chart, hierarchy, cmdb_ci, alm_asset, sys_user_group, ownership, owned_by, support_group, retired, status]
uses:
  - sys_user.sys_id
  - sys_user.user_name
  - sys_user.employee_number
  - sys_user.manager
  - cmdb_ci.sys_id
  - cmdb_ci.asset
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.serial_number
  - cmdb_ci.owned_by
  - cmdb_ci.managed_by
  - cmdb_ci.assigned_to
  - cmdb_ci.supported_by
  - cmdb_ci.support_group
  - cmdb_ci.managed_by_group
  - cmdb_ci.assignment_group
  - cmdb_ci.change_control
  - cmdb_ci.cost_center
  - cmdb_ci.install_status
  - cmdb_ci.operational_status
  - alm_asset.sys_id
  - alm_asset.ci
  - alm_asset.display_name
  - alm_asset.sys_class_name
  - alm_asset.serial_number
  - alm_asset.owned_by
  - alm_asset.managed_by
  - alm_asset.assigned_to
  - alm_asset.supported_by
  - alm_asset.support_group
  - alm_asset.cost_center
  - alm_asset.install_status
  - sys_user_group.manager
  - sys_user_group.sys_id
  - sys_user.name
  - sys_user.title
  - sys_user.active
  - sys_user_group.name
  - cmn_cost_center.code
  - cmn_cost_center.sys_id
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
  - sys_user.department
  - sys_user.cost_center
  - sys_user_group.active
  - alm_asset.asset_tag
rest_paths:
  - sys_user:manager.name
  - sys_user:department.name
  - sys_user:cost_center.code
  - cmdb_ci:owned_by.manager
  - cmdb_ci:owned_by.manager.manager
  - cmdb_ci:owned_by.name
  - cmdb_ci:owned_by.manager.name
  - cmdb_ci:managed_by.name
  - cmdb_ci:assigned_to.name
  - cmdb_ci:support_group.name
  - cmdb_ci:support_group.manager
  - cmdb_ci:support_group.manager.name
  - cmdb_ci:managed_by_group.name
  - cmdb_ci:managed_by_group.manager
  - alm_asset:owned_by.manager
  - alm_asset:assigned_to.manager
  - alm_asset:owned_by.name
  - alm_asset:assigned_to.name
  - alm_asset:support_group.name
---

# CIs and assets under a manager and their reporting structure

**TL;DR for models:** The reporting line is `sys_user.manager`, a reference to another `sys_user`, with any number of levels. Walk it downwards from one manager (recursive SQL, or one REST call per level). An item belongs to the organisation in two ways: a **person** in it holds the item (`owned_by`, `managed_by`, `assigned_to`, `supported_by`), or a **group** managed by a person in it is responsible (`support_group`, `managed_by_group`, through `sys_user_group.manager`). Every row says which person, which relation and which group. Keys: `person_sys_id`, `record_sys_id`, `ci_sys_id`.

The columns and choice values were checked on a Brazil instance. The SQL was tested on a small made-up dataset, not yet on a real replica. The REST calls have not been run.

`status_group` is worked out by these queries, it is not a ServiceNow column: **Active** (including on order and in stock, because those statuses can lag behind real use), **Inactive** (absent, stolen, missing, non-operational, consumed) or **Retired**. The rule is in [concepts/cmdb-identification-and-lifecycle.md](../concepts/cmdb-identification-and-lifecycle.md#one-status-rule-for-reports).

## REST Table API

### Step 1: the people, level by level

```text
user_name=<id>^ORemployee_number=<id>^ORsys_id=<id>
```

```http
GET https://<instance>.service-now.com/api/now/table/sys_user?sysparm_query=managerIN<ids of the level above>&sysparm_fields=sys_id,name,user_name,active,title,manager,manager.name,department.name,cost_center.code&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=10000
```

Start with the manager's sys_id. Repeat with the sys_ids just found until a call returns nothing. Skip sys_ids you already have, so a loop in the data cannot run forever.

### Step 2: items held by those people

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=owned_byIN<ids>%5EORmanaged_byIN<ids>%5EORassigned_toIN<ids>%5EORsupported_byIN<ids>&sysparm_fields=sys_id,name,sys_class_name,install_status,operational_status,owned_by,managed_by,assigned_to,supported_by,support_group,support_group.name,asset&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/alm_asset?sysparm_query=owned_byIN<ids>%5EORmanaged_byIN<ids>%5EORassigned_toIN<ids>%5EORsupported_byIN<ids>&sysparm_fields=sys_id,asset_tag,display_name,install_status,owned_by,managed_by,assigned_to,supported_by,support_group.name,ci&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Split long `IN` lists into blocks of about 100 sys_ids. To leave out retired and inactive records, add `^install_statusNOT IN7,8,100^operational_statusNOT IN2,6^sys_class_name!=cmdb_ci_business_app^ORinstall_status!=3` to the CI call and `^install_statusNOT IN7,8,10` to the asset call.

### Step 3: items of the groups those people manage

```http
GET https://<instance>.service-now.com/api/now/table/sys_user_group?sysparm_query=managerIN<ids>&sysparm_fields=sys_id,name,manager,active&sysparm_display_value=all&sysparm_exclude_reference_link=true
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=support_groupIN<group ids>%5EORmanaged_by_groupIN<group ids>&sysparm_fields=sys_id,name,sys_class_name,install_status,operational_status,support_group,managed_by_group,owned_by.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

### Two levels in one call

For a small team, dot-walk instead of collecting people first:

```text
owned_by=<manager>^ORowned_by.manager=<manager>^ORowned_by.manager.manager=<manager>
```

## Database view (sys_db_view)

A view cannot follow an unknown number of levels. View `u_ci_owner_mgr_v` covers the owner and two managers above:

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci` | `ci` | *(blank)* | — |
| 200 | `sys_user` | `own` | `own_sys_id=ci_owned_by` | false |
| 300 | `sys_user` | `m1` | `m1_sys_id=own_manager` | true |
| 400 | `sys_user` | `m2` | `m2_sys_id=m1_manager` | true |
| 500 | `sys_user_group` | `sg` | `sg_sys_id=ci_support_group` | true |

Filter: `own_user_name=<id>^ORm1_user_name=<id>^ORm2_user_name=<id>`. `ci_sys_id` is the key.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/26-manager-org-cis-and-assets.md](mssql/26-manager-org-cis-and-assets.md), which has complete T-SQL statements.

Set `manager_id` in `params`. It accepts a user name, an employee number or a sys_id. `include_inactive` = `no` leaves out retired and inactive records.

### Detail: every item with person, relation and group

```sql
WITH RECURSIVE params AS (
  SELECT 'jane.doe' AS manager_id, 'yes' AS include_inactive
),
org_tree (top_id, person_id, branch_id, org_level) AS (
  SELECT tu.sys_id, tu.sys_id, tu.sys_id, 0
  FROM sys_user tu
  JOIN params p ON p.manager_id = tu.user_name OR p.manager_id = tu.employee_number OR p.manager_id = tu.sys_id
  UNION ALL
  SELECT o.top_id, ru.sys_id,
         CASE WHEN o.org_level = 0 THEN ru.sys_id ELSE o.branch_id END,   -- the direct report this person sits under
         o.org_level + 1
  FROM org_tree o
  JOIN sys_user ru ON ru.manager = o.person_id
  WHERE ru.sys_id <> o.top_id             -- stops if the reporting line runs in a circle
),
choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
item_record AS (                           -- one row per record: every CI and every asset
  SELECT 'CI' AS record_type,
         ci.sys_id AS record_sys_id,
         COALESCE(NULLIF(ci.asset, ''), ci.sys_id) AS item_id,
         ci.sys_id AS ci_sys_id, NULLIF(ci.asset, '') AS asset_sys_id,
         ci.name AS record_name, ci.sys_class_name AS class_name, ci.serial_number,
         ci.owned_by, ci.managed_by, ci.assigned_to, ci.supported_by,
         ci.support_group, ci.managed_by_group, ci.assignment_group, ci.change_control,
         ci.cost_center, ci.install_status, ci.operational_status,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM cmdb_ci ci
  UNION ALL
  SELECT 'Asset', ast.sys_id, ast.sys_id, NULLIF(ast.ci, ''), ast.sys_id,
         ast.display_name, ast.sys_class_name, ast.serial_number,
         ast.owned_by, ast.managed_by, ast.assigned_to, ast.supported_by,
         ast.support_group, CAST(NULL AS VARCHAR(32)), CAST(NULL AS VARCHAR(32)), CAST(NULL AS VARCHAR(32)),
         ast.cost_center, ast.install_status, CAST(NULL AS INTEGER),
         CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END
  FROM alm_asset ast
),
relation AS (
  SELECT r.record_sys_id, 'Owned by' AS relation_name, 'Person' AS attribution, r.owned_by AS person_id, CAST(NULL AS VARCHAR(32)) AS group_id
  FROM item_record r WHERE r.owned_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by', 'Person', r.managed_by, CAST(NULL AS VARCHAR(32)) FROM item_record r WHERE r.managed_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assigned to', 'Person', r.assigned_to, CAST(NULL AS VARCHAR(32)) FROM item_record r WHERE r.assigned_to IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Supported by', 'Person', r.supported_by, CAST(NULL AS VARCHAR(32)) FROM item_record r WHERE r.supported_by IS NOT NULL
  UNION ALL                                -- groups count for the person who manages the group
  SELECT r.record_sys_id, 'Support group', 'Group', sgr.manager, sgr.sys_id
  FROM item_record r JOIN sys_user_group sgr ON sgr.sys_id = r.support_group
  UNION ALL
  SELECT r.record_sys_id, 'Managed by group', 'Group', mgr.manager, mgr.sys_id
  FROM item_record r JOIN sys_user_group mgr ON mgr.sys_id = r.managed_by_group
)
SELECT
  o.org_level,
  br.name                 AS direct_report_branch,
  u.sys_id                AS person_sys_id,
  u.name                  AS person_name,
  u.title                 AS person_title,
  u.active                AS person_active,
  um.name                 AS person_manager,
  rel.attribution,
  rel.relation_name,
  g.name                  AS via_group,
  r.record_type,
  r.record_sys_id,
  r.item_id,
  r.ci_sys_id,
  r.asset_sys_id,
  r.record_name,
  r.class_name,
  r.status_group,
  COALESCE(stc.label, stb.label) AS status_label,
  ow.name                 AS item_owner,
  isg.name                AS item_support_group,
  cc.code                 AS cost_center_code
FROM org_tree o
JOIN sys_user u            ON u.sys_id = o.person_id
JOIN relation rel          ON rel.person_id = o.person_id
JOIN item_record r         ON r.record_sys_id = rel.record_sys_id
CROSS JOIN params p
LEFT JOIN sys_user br      ON br.sys_id  = o.branch_id
LEFT JOIN sys_user um      ON um.sys_id  = u.manager
LEFT JOIN sys_user_group g ON g.sys_id   = rel.group_id
LEFT JOIN sys_user ow      ON ow.sys_id  = r.owned_by
LEFT JOIN sys_user_group isg ON isg.sys_id = r.support_group
LEFT JOIN cmn_cost_center cc ON cc.sys_id = r.cost_center
LEFT JOIN choice_en stc    ON stc.name = r.class_name AND stc.element = 'install_status'
                          AND stc.value = CAST(r.install_status AS VARCHAR(40))
LEFT JOIN choice_en stb    ON stb.name = CASE WHEN r.record_type = 'CI' THEN 'cmdb_ci' ELSE 'alm_asset' END
                          AND stb.element = 'install_status'
                          AND stb.value = CAST(r.install_status AS VARCHAR(40))
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
ORDER BY o.org_level, u.name, r.record_name, rel.relation_name;
```

### Counts per person

People with nothing are listed with zeros, so the result is also the org chart.

```sql
-- add after the CTEs of the first statement:
person_item AS (
  SELECT rel.person_id, rel.relation_name, rel.attribution, r.item_id, r.status_group
  FROM relation rel
  JOIN item_record r ON r.record_sys_id = rel.record_sys_id
  CROSS JOIN params p
  WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
)
SELECT
  o.org_level,
  br.name                 AS direct_report_branch,
  u.sys_id                AS person_sys_id,
  u.name                  AS person_name,
  u.active                AS person_active,
  um.name                 AS person_manager,
  COUNT(DISTINCT pi.item_id)                                                         AS items_total,
  COUNT(DISTINCT CASE WHEN pi.relation_name = 'Owned by'    THEN pi.item_id END)     AS items_owned,
  COUNT(DISTINCT CASE WHEN pi.relation_name = 'Managed by'  THEN pi.item_id END)     AS items_managed,
  COUNT(DISTINCT CASE WHEN pi.relation_name = 'Assigned to' THEN pi.item_id END)     AS items_assigned,
  COUNT(DISTINCT CASE WHEN pi.attribution = 'Group'         THEN pi.item_id END)     AS items_via_managed_groups,
  COUNT(DISTINCT CASE WHEN pi.status_group = 'Retired'      THEN pi.item_id END)     AS items_retired
FROM org_tree o
JOIN sys_user u            ON u.sys_id  = o.person_id
LEFT JOIN sys_user br      ON br.sys_id = o.branch_id
LEFT JOIN sys_user um      ON um.sys_id = u.manager
LEFT JOIN person_item pi   ON pi.person_id = o.person_id
GROUP BY o.org_level, br.name, u.sys_id, u.name, u.active, um.name
ORDER BY o.org_level, br.name, u.name;
```

### Counts per direct report, including everyone below them

```sql
-- add after the CTEs of the first statement:
SELECT
  br.sys_id               AS branch_sys_id,
  br.name                 AS direct_report_branch,
  COUNT(DISTINCT o.person_id)    AS people_with_items,
  COUNT(DISTINCT r.item_id)      AS items_total,
  COUNT(DISTINCT CASE WHEN rel.attribution = 'Person' THEN r.item_id END) AS items_via_people,
  COUNT(DISTINCT CASE WHEN rel.attribution = 'Group'  THEN r.item_id END) AS items_via_groups
FROM org_tree o
JOIN sys_user br           ON br.sys_id = o.branch_id
JOIN relation rel          ON rel.person_id = o.person_id
JOIN item_record r         ON r.record_sys_id = rel.record_sys_id
CROSS JOIN params p
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
GROUP BY br.sys_id, br.name
ORDER BY items_total DESC;
```

The row with the manager's own name holds the items of the manager personally.

## Notes / pitfalls

- **Do not add up the counts.** One item can be owned by one person and supported by another, so it counts under both. `items_total` is right within its own row only.
- **Count `item_id`, not rows.** A CI and its asset are two records with the same `item_id` when `cmdb_ci.asset` is filled.
- **Inactive people stay in the tree** (`person_active`), because items of people who left are often what you are looking for.
- **A missing `manager` breaks the line.** People without a manager, and everyone below them, do not appear under anyone.
- **Group membership is not used here.** A group counts for its manager only. For items of the groups a person is a member of, see [query 25](25-group-cis-and-assets.md).
- **Cost center managers are a different line.** See [query 27](27-cost-center-cis-and-assets.md) and [query 28](28-accountability-and-ownership.md).

## Gaps

- `sys_choice` is a platform table, not covered by schema/.
