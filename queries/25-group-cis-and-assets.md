---
title: "A group's CIs and assets: supported, managed, or held by its members, with status"
kind: query
release: brazil
base_table: cmdb_ci
tags: [sys_user_group, sys_user_grmember, cmdb_ci, alm_asset, support_group, managed_by_group, assignment_group, ownership, group, retired, status, child-groups]
uses:
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_user_group.parent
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
  - sys_user.name
  - sys_user.sys_id
  - sys_user_group.manager
  - sys_user.active
  - sys_user_grmember.group
  - sys_user_grmember.user
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
  - alm_asset.substatus
  - alm_asset.asset_tag
rest_paths:
  - cmdb_ci:support_group.name
  - cmdb_ci:managed_by_group.name
  - cmdb_ci:assignment_group.name
  - cmdb_ci:change_control.name
  - cmdb_ci:support_group.parent.name
  - cmdb_ci:owned_by.name
  - cmdb_ci:managed_by.name
  - cmdb_ci:assigned_to.name
  - cmdb_ci:asset.asset_tag
  - alm_asset:support_group.name
  - alm_asset:owned_by.name
  - alm_asset:assigned_to.name
  - alm_asset:ci.name
  - sys_user_grmember:group.name
  - sys_user_grmember:user.name
  - sys_user_grmember:user.active
---

# A group's CIs and assets

**TL;DR for models:** ServiceNow has **no "owned by group" column**. A CI points at a group in four ways: `support_group`, `managed_by_group`, `assignment_group` and `change_control`. An asset has only `support_group`. Owners are always people (`owned_by`), so "owned by the group" means owned by the group's **members**, which is a second, indirect answer. Statement 1 gives the direct links, statement 2 the items of the members, statement 3 the counts. Child groups come from `sys_user_group.parent`. Keys: `record_sys_id`, `ci_sys_id`, `asset_sys_id`.

The columns and choice values were checked on a Brazil instance. The SQL was tested on a small made-up dataset, not yet on a real replica. The REST calls have not been run.

| Relation in the result | Column | Meaning |
|---|---|---|
| Support group | `cmdb_ci.support_group`, `alm_asset.support_group` | Supports the item |
| Managed by group | `cmdb_ci.managed_by_group` | Manages the CI. The closest thing to a group owner |
| Assignment group | `cmdb_ci.assignment_group` | Gets the CI's work or approvals |
| Change group | `cmdb_ci.change_control` | Handles changes to the CI |
| Owned by / Managed by / Assigned to member | `owned_by`, `managed_by`, `assigned_to` = a group member | Personal, not a group responsibility |

`status_group` is worked out by these queries, it is not a ServiceNow column: **Active** (including on order and in stock, because those statuses can lag behind real use), **Inactive** (absent, stolen, missing, non-operational, consumed) or **Retired**. The rule is in [concepts/cmdb-identification-and-lifecycle.md](../concepts/cmdb-identification-and-lifecycle.md#one-status-rule-for-reports).

## REST Table API

### CIs that point at the group

```text
support_group=<group>^ORmanaged_by_group=<group>^ORassignment_group=<group>^ORchange_control=<group>^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=support_group%3D<group>%5EORmanaged_by_group%3D<group>%5EORassignment_group%3D<group>%5EORchange_control%3D<group>%5EORDERBYname&sysparm_fields=sys_id,name,sys_class_name,install_status,operational_status,support_group,managed_by_group,assignment_group,change_control,owned_by.name,managed_by.name,assigned_to.name,asset,asset.asset_tag&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Compare each group column's `.value` with the group's sys_id to see which relation matched.

**Leave out retired and inactive CIs:** add this before `^ORDERBY`. The last OR pair is needed because 3 means Retired only on business applications.

```text
^install_statusNOT IN7,8,100^operational_statusNOT IN2,6^sys_class_name!=cmdb_ci_business_app^ORinstall_status!=3
```

**Direct child groups:** add `^ORsupport_group.parent=<group>` to the first OR list. For deeper levels, read `sys_user_group` by `parentIN<ids>` level by level.

### Assets that point at the group

```http
GET https://<instance>.service-now.com/api/now/table/alm_asset?sysparm_query=support_group%3D<group>%5Einstall_statusNOT%20IN7%2C8%2C10&sysparm_fields=sys_id,asset_tag,display_name,sys_class_name,install_status,substatus,support_group.name,owned_by.name,assigned_to.name,ci,ci.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Drop `^install_statusNOT IN7,8,10` to include retired, missing and consumed assets.

### Items of the members

Read the members, then use their sys_ids in [query 04](04-user-assets-and-cis.md) with `IN` instead of `=`:

```http
GET https://<instance>.service-now.com/api/now/table/sys_user_grmember?sysparm_query=group%3D<group>%5Euser.active%3Dtrue&sysparm_fields=user,user.name,group.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

## Database view (sys_db_view)

View `u_group_ci_v`: CIs with their support and managing group. One group only, no child groups, because a view cannot recurse.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci` | `ci` | *(blank)* | — |
| 200 | `sys_user_group` | `sg` | `sg_sys_id=ci_support_group` | true |
| 210 | `sys_user_group` | `mg` | `mg_sys_id=ci_managed_by_group` | true |
| 300 | `sys_user` | `own` | `own_sys_id=ci_owned_by` | true |
| 400 | `alm_asset` | `ast` | `ast_sys_id=ci_asset` | true |

Filter: `sg_name=<group>^ORmg_name=<group>`. `ci_sys_id` is the key.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/25-group-cis-and-assets.md](mssql/25-group-cis-and-assets.md), which has complete T-SQL statements.

Set the three values in `params`: the group name, whether child groups count (`yes` / `no`), and whether retired and inactive records are shown (`yes` / `no`).

### Items that point at the group

```sql
WITH RECURSIVE params AS (
  SELECT 'Network Support' AS group_name, 'yes' AS include_child_groups, 'yes' AS include_inactive
),
group_tree (top_group_id, group_id, group_level) AS (
  SELECT tg.sys_id, tg.sys_id, 0
  FROM sys_user_group tg
  JOIN params p ON p.group_name = tg.name
  UNION ALL
  SELECT t.top_group_id, cg.sys_id, t.group_level + 1
  FROM group_tree t
  JOIN sys_user_group cg ON cg.parent = t.group_id
  JOIN params p          ON p.include_child_groups = 'yes'
  WHERE cg.sys_id <> t.top_group_id       -- stops if a group is its own ancestor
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
  SELECT r.record_sys_id, 'Support group' AS relation_name, r.support_group AS group_id FROM item_record r WHERE r.support_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by group', r.managed_by_group FROM item_record r WHERE r.managed_by_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assignment group', r.assignment_group FROM item_record r WHERE r.assignment_group IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Change group', r.change_control FROM item_record r WHERE r.change_control IS NOT NULL
)
SELECT
  g.name                  AS group_name,
  t.group_level,
  gm.name                 AS group_manager,
  rel.relation_name,
  r.record_type,
  r.record_sys_id,
  r.item_id,
  r.ci_sys_id,
  r.asset_sys_id,
  r.record_name,
  r.class_name,
  r.serial_number,
  r.status_group,
  COALESCE(stc.label, stb.label) AS status_label,
  ow.name                 AS owned_by_name,
  mb.name                 AS managed_by_name,
  asg.name                AS assigned_to_name
FROM group_tree t
JOIN sys_user_group g    ON g.sys_id = t.group_id
JOIN relation rel        ON rel.group_id = t.group_id
JOIN item_record r       ON r.record_sys_id = rel.record_sys_id
CROSS JOIN params p
LEFT JOIN sys_user gm    ON gm.sys_id  = g.manager
LEFT JOIN sys_user ow    ON ow.sys_id  = r.owned_by
LEFT JOIN sys_user mb    ON mb.sys_id  = r.managed_by
LEFT JOIN sys_user asg   ON asg.sys_id = r.assigned_to
LEFT JOIN choice_en stc  ON stc.name = r.class_name AND stc.element = 'install_status'
                        AND stc.value = CAST(r.install_status AS VARCHAR(40))
LEFT JOIN choice_en stb  ON stb.name = CASE WHEN r.record_type = 'CI' THEN 'cmdb_ci' ELSE 'alm_asset' END
                        AND stb.element = 'install_status'
                        AND stb.value = CAST(r.install_status AS VARCHAR(40))
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
ORDER BY t.group_level, g.name, r.record_name, rel.relation_name;
```

### Items owned, managed or used by the group's members

```sql
-- add after the CTEs of the first statement:
person_relation AS (
  SELECT r.record_sys_id, 'Owned by member' AS relation_name, r.owned_by AS person_id FROM item_record r WHERE r.owned_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Managed by member', r.managed_by FROM item_record r WHERE r.managed_by IS NOT NULL
  UNION ALL
  SELECT r.record_sys_id, 'Assigned to member', r.assigned_to FROM item_record r WHERE r.assigned_to IS NOT NULL
)
SELECT
  g.name                  AS group_name,
  t.group_level,
  u.sys_id                AS person_sys_id,
  u.name                  AS person_name,
  u.active                AS person_active,
  pr.relation_name,
  r.record_type,
  r.record_sys_id,
  r.item_id,
  r.ci_sys_id,
  r.asset_sys_id,
  r.record_name,
  r.class_name,
  r.status_group
FROM group_tree t
JOIN sys_user_group g       ON g.sys_id = t.group_id
JOIN sys_user_grmember mem  ON mem."group" = t.group_id
JOIN sys_user u             ON u.sys_id = mem."user"
JOIN person_relation pr     ON pr.person_id = u.sys_id
JOIN item_record r          ON r.record_sys_id = pr.record_sys_id
CROSS JOIN params p
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
ORDER BY g.name, u.name, r.record_name, pr.relation_name;
```

### Counts per group, relation and status

```sql
-- add after the CTEs of the first statement:
SELECT
  g.sys_id                AS group_sys_id,
  g.name                  AS group_name,
  rel.relation_name,
  r.status_group,
  COUNT(DISTINCT r.item_id)      AS items,
  COUNT(DISTINCT CASE WHEN r.record_type = 'CI' THEN r.record_sys_id END)    AS ci_records,
  COUNT(DISTINCT CASE WHEN r.record_type = 'Asset' THEN r.record_sys_id END) AS asset_records
FROM group_tree t
JOIN sys_user_group g    ON g.sys_id = t.group_id
JOIN relation rel        ON rel.group_id = t.group_id
JOIN item_record r       ON r.record_sys_id = rel.record_sys_id
CROSS JOIN params p
WHERE p.include_inactive = 'yes' OR r.status_group NOT IN ('Retired', 'Inactive')
GROUP BY g.sys_id, g.name, rel.relation_name, r.status_group
ORDER BY g.name, rel.relation_name, r.status_group;
```

## Notes / pitfalls

- **Count `item_id`, not rows.** A laptop has a CI record and an asset record. Both carry the same `item_id` when `cmdb_ci.asset` is filled.
- **One item, several rows.** An item is listed once per relation. The same group can be both support and change group.
- **Members in two groups.** With child groups included, a person in two groups of the tree appears under both.
- **A child group is not a member of its parent.** Counting child groups is a reporting choice, not something the platform does.
- **Group names may not be unique.** Replace `p.group_name = tg.name` with a sys_id comparison to be exact.
- **Services** also have `cmdb_ci_service.user_group`, the group that uses the service. It is not a responsibility, so it is left out.

## Gaps

- On the checked instance `managed_by_group` exists on `cmdb_ci` but not on `alm_asset`.
- `sys_choice` is a platform table, not covered by schema/.
