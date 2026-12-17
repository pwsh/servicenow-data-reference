---
title: "Groups: manager, parent, type, members (with user details) and the CIs each group supports"
kind: query
release: brazil
base_table: sys_user_group
tags: [groups, sys_user_group, sys_user_grmember, membership, support_group, glide_list, people]
uses:
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_user_group.manager
  - sys_user_group.parent
  - sys_user_group.type
  - sys_user_group.email
  - sys_user_group.active
  - sys_user_group.cost_center
  - sys_user_group_type.sys_id
  - sys_user_group_type.name
  - sys_user_group_type.description
  - sys_user_group.exclude_manager
  - sys_user_group.include_members
  - sys_user_grmember.sys_id
  - sys_user_grmember.group
  - sys_user_grmember.user
  - sys_user.sys_id
  - sys_user.name
  - sys_user.user_name
  - sys_user.email
  - sys_user.title
  - sys_user.department
  - sys_user.manager
  - sys_user.active
  - cmn_department.sys_id
  - cmn_department.name
  - cmn_cost_center.sys_id
  - cmn_cost_center.name
  - cmn_cost_center.code
  - sysrule_assignment.sys_id
  - sysrule_assignment.name
  - sysrule_assignment.order
  - sysrule_assignment.active
  - sysrule_assignment.group
  - sysrule_assignment.user
  - sysrule_assignment.table
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.support_group
  - cmdb_ci.assignment_group
  - cmdb_ci.install_status
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - sys_user_group:manager.email
  - sys_user_group:parent.name
  - sys_user_group:cost_center.code
  - sys_user_grmember:group.name
  - sys_user_grmember:group.manager
  - sys_user_grmember:user.name
  - sys_user_grmember:user.user_name
  - sys_user_grmember:user.email
  - sys_user_grmember:user.title
  - sys_user_grmember:user.department
  - sys_user_grmember:user.manager
  - sys_user_grmember:user.active
  - cmdb_ci:support_group.name
  - cmdb_ci:support_group.manager
  - cmdb_ci:support_group.email
---

# Groups, members and the CIs they support

**TL;DR for models:** Groups live in `sys_user_group`. Their manager is `manager` → `sys_user`, the parent group is `parent` → `sys_user_group`, and `type` is a **multi-value list** (`glide_list`) of `sys_user_group_type` sys_ids. Members are **not** stored on the group. Each membership is one `sys_user_grmember` row (`group`, `user`). There is **no stored primary group**: the member list derives `is_primary_group` from the assignment rules (`sysrule_assignment`). "Which group supports which CI" is the reference column `cmdb_ci.support_group`; `cmdb_ci.assignment_group` is the group that gets the work. The CI key is always `ci_sys_id`.

Column confidence: `sys_user_group` name, manager, parent, type, email and active are `documented`; `cost_center` is `crosscheck`. `sys_user_grmember.group` / `.user` and all `sys_user` columns used are `crosscheck`. `cmdb_ci` columns are `documented`.

## REST Table API

### 1. Groups with manager, parent, type, cost center

```text
active=true^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/sys_user_group?sysparm_query=active%3Dtrue%5EORDERBYname&sysparm_fields=sys_id,name,email,manager,manager.email,parent,parent.name,type,cost_center,cost_center.code&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000&sysparm_offset=0
```

```json
{ "result": [
  { "sys_id": "8a4dde73...", "name": "Linux Support", "email": "linux-support@example.com",
    "manager": "Raj Patel", "manager.email": "raj.patel@example.com",
    "parent": "Infrastructure Operations", "parent.name": "Infrastructure Operations",
    "type": "itil, Support", "cost_center": "IT Infrastructure", "cost_center.code": "CC-4100" } ] }
```

- With `display_value=true`, `type` returns the comma-separated **names** of the group types. With `display_value=false` it returns comma-separated sys_ids. Use `all` to get both.
- `parent.name` with `display_value=true` duplicates `parent`. It is shown so the same call works with `display_value=false` (sys_id in `parent`, label in `parent.name`).

### 2. Members of a group, with user details

```text
group.name=Linux Support^user.active=true^ORDERBYuser.name
```

```http
GET https://<instance>.service-now.com/api/now/table/sys_user_grmember?sysparm_query=group.name%3DLinux%20Support%5Euser.active%3Dtrue%5EORDERBYuser.name&sysparm_fields=sys_id,group,group.manager,user,user.user_name,user.email,user.title,user.department,user.manager&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

```json
{ "result": [
  { "sys_id": "f1e2...", "group": "Linux Support", "group.manager": "Raj Patel",
    "user": "Jane Doe", "user.user_name": "jane.doe", "user.email": "jane.doe@example.com",
    "user.title": "Senior Engineer", "user.department": "IT", "user.manager": "Raj Patel" } ] }
```

Dot-walked references (`user.department`, `user.manager`, `group.manager`) also return labels when `display_value=true`. Prefer filtering by group sys_id (`group=<sys_id>`) over `group.name`, because group names are not guaranteed unique.

Groups of one user: `user.user_name=jane.doe` on the same table.

### Assignment rules, to find the primary group

```http
GET https://<instance>.service-now.com/api/now/table/sysrule_assignment?sysparm_query=active%3Dtrue%5EgroupISNOTEMPTY%5EORDERBYorder&sysparm_fields=sys_id,name,order,table,group,user&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

REST cannot mark the primary group in one call. Read the memberships and these rules, then choose per person as described under [Members with user details](#members-with-user-details).

### 3. CIs per support group

```text
support_groupISNOTEMPTY^install_status=1^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=support_groupISNOTEMPTY%5Einstall_status%3D1%5EORDERBYname&sysparm_fields=sys_id,name,sys_class_name,support_group,support_group.name,support_group.manager,support_group.email,assignment_group&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0
```

Count of CIs per support group (Aggregate API):

```http
GET https://<instance>.service-now.com/api/now/stats/cmdb_ci?sysparm_query=install_status%3D1&sysparm_count=true&sysparm_group_by=support_group&sysparm_display_value=all
```

## Database view (sys_db_view)

### View A: memberships, `u_group_member_v`

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sys_user_grmember` | `gm` | *(blank)* | — |
| 200 | `sys_user_group` | `grp` | `gm_group=grp_sys_id` | false |
| 210 | `sys_user` | `gmgr` | `grp_manager=gmgr_sys_id` | true |
| 220 | `sys_user_group` | `par` | `grp_parent=par_sys_id` | true |
| 300 | `sys_user` | `usr` | `gm_user=usr_sys_id` | false |
| 310 | `cmn_department` | `dep` | `usr_department=dep_sys_id` | true |
| 320 | `sys_user` | `umgr` | `usr_manager=umgr_sys_id` | true |

Fields: `gm_sys_id`, `grp_sys_id`, `grp_name`, `grp_type`, `grp_active`, `gmgr_name`, `par_name`, `usr_sys_id`, `usr_name`, `usr_user_name`, `usr_email`, `usr_title`, `usr_active`, `dep_name`, `umgr_name`.

```http
GET https://<instance>.service-now.com/api/now/table/u_group_member_v?sysparm_query=grp_active%3Dtrue%5Eusr_active%3Dtrue%5EORDERBYgrp_name&sysparm_fields=grp_sys_id,grp_name,grp_type,gmgr_name,par_name,usr_sys_id,usr_name,usr_email,usr_title,dep_name,umgr_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

The view cannot show the primary group, because it cannot rank the assignment rules. Use the SQL for that.

`grp_type` is still a list of sys_ids in the view. `sysparm_display_value=true` turns it into type names. A view cannot join the individual list entries to `sys_user_group_type`.

### View B: CIs and their support group, `u_ci_support_group_v`

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci` | `ci` | *(blank)* | — |
| 200 | `sys_user_group` | `sg` | `ci_support_group=sg_sys_id` | false (only CIs that have a support group) |
| 210 | `sys_user` | `sgm` | `sg_manager=sgm_sys_id` | true |
| 300 | `sys_user_group` | `ag` | `ci_assignment_group=ag_sys_id` | true |

Fields: `ci_sys_id`, `ci_name`, `ci_sys_class_name`, `ci_install_status`, `sg_sys_id`, `sg_name`, `sg_email`, `sgm_name`, `ag_name`.

```http
GET https://<instance>.service-now.com/api/now/table/u_ci_support_group_v?sysparm_query=sg_name%3DLinux%20Support%5Eci_install_status%3D1&sysparm_fields=ci_sys_id,ci_name,ci_sys_class_name,sg_name,sgm_name,ag_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/03-group-membership.md](mssql/03-group-membership.md), which has complete T-SQL statements.

### Groups with manager, parent, cost center and type names

```sql
SELECT
  g.sys_id            AS group_sys_id,
  g.name              AS group_name,
  g.email             AS group_email,
  g.active            AS group_active,
  m.name              AS manager_name,
  m.email             AS manager_email,
  p.name              AS parent_group_name,
  cc.code             AS cost_center_code,
  cc.name             AS cost_center_name,
  gt.name             AS group_type_name      -- one row per type; NULL if no type
FROM sys_user_group g
LEFT JOIN sys_user            m  ON m.sys_id  = g.manager
LEFT JOIN sys_user_group      p  ON p.sys_id  = g.parent
LEFT JOIN cmn_cost_center     cc ON cc.sys_id = g.cost_center
-- type is a glide_list: comma-separated sys_ids in one string
LEFT JOIN sys_user_group_type gt
       ON (',' || g.type || ',') LIKE ('%,' || gt.sys_id || ',%')
WHERE g.active = true
ORDER BY g.name, gt.name;
```

To get one row per group, aggregate the type names (`STRING_AGG(gt.name, ', ')` / `LISTAGG`, depending on dialect).

### Members with user details

One row per membership. `is_primary_group` is true for at most one group per person. Among the active groups the person belongs to, the group comes from the first active assignment rule in this order:

1. A rule that assigns to this person by name.
2. The lowest execution order.
3. Group name, only to settle a tie.

`primary_group_rule` names the rule that decided it.

```sql
WITH ranked_rule AS (                      -- rules that assign to a group the person belongs to
  SELECT rm."user" AS user_id, rm."group" AS group_id, r.name AS rule_name,
         ROW_NUMBER() OVER (PARTITION BY rm."user"
                            ORDER BY CASE WHEN r."user" = rm."user" THEN 0 ELSE 1 END,
                                     COALESCE(r."order", 2147483647), rg.name, rg.sys_id, r.sys_id) AS rn
  FROM sys_user_grmember rm
  JOIN sys_user_group     rg ON rg.sys_id = rm."group" AND rg.active = true
  JOIN sysrule_assignment r  ON r."group" = rm."group" AND r.active = true
)
SELECT
  g.sys_id      AS group_sys_id,
  g.name        AS group_name,
  gm_mgr.name   AS group_manager_name,
  u.sys_id      AS user_sys_id,
  u.name        AS user_name,
  u.user_name   AS user_login,
  u.email       AS user_email,
  u.title       AS user_title,
  d.name        AS user_department,
  um.name       AS user_manager_name,
  CASE WHEN pr.user_id IS NULL THEN false ELSE true END AS is_primary_group,
  pr.rule_name  AS primary_group_rule     -- NULL on the other groups
FROM sys_user_grmember gm
JOIN sys_user_group     g      ON g.sys_id      = gm."group"
JOIN sys_user           u      ON u.sys_id      = gm."user"
LEFT JOIN sys_user      gm_mgr ON gm_mgr.sys_id = g.manager
LEFT JOIN cmn_department d     ON d.sys_id      = u.department
LEFT JOIN sys_user      um     ON um.sys_id     = u.manager
LEFT JOIN ranked_rule   pr     ON pr.user_id    = u.sys_id AND pr.group_id = g.sys_id AND pr.rn = 1
WHERE g.active = true AND u.active = true
ORDER BY g.name, u.name;
```

`group` and `user` are reserved words in ANSI SQL. Quote them (`"group"`, `"user"`) or use your dialect's quoting (`[group]`, `` `group` ``).

### Which groups support which CIs, and who is in them

```sql
SELECT
  ci.sys_id          AS ci_sys_id,
  ci.name            AS ci_name,
  ci.sys_class_name  AS ci_class,
  cls.label          AS ci_class_label,
  sg.sys_id          AS support_group_sys_id,
  sg.name            AS support_group_name,
  sgm.name           AS support_group_manager,
  ag.name            AS assignment_group_name,
  u.name             AS member_name,
  u.email            AS member_email
FROM cmdb_ci ci
JOIN sys_user_group          sg  ON sg.sys_id  = ci.support_group
LEFT JOIN sys_db_object      cls ON cls.name   = ci.sys_class_name
LEFT JOIN sys_user           sgm ON sgm.sys_id = sg.manager
LEFT JOIN sys_user_group     ag  ON ag.sys_id  = ci.assignment_group
LEFT JOIN sys_user_grmember  gm  ON gm."group" = sg.sys_id
LEFT JOIN sys_user           u   ON u.sys_id   = gm."user" AND u.active = true
WHERE ci.install_status = 1
ORDER BY sg.name, ci.name, u.name;
```

One row per CI × member. Drop the last two joins for one row per CI.

### Replicator notes

- `sys_user_group.type` is a glide_list. Most replicators store it as the raw comma-separated sys_id string. A `dv_type` column, if present, holds the comma-separated names.
- Some replicators rename reserved-word columns (for example `group_` / `user_`) in `sys_user_grmember`. Check the target schema.
- `{link, value}` JSON references: extract `value` before joining.
- `active` may be stored as `true/false`, `1/0` or `'true'/'false'`.

## Notes / pitfalls

- **Your own primary group field comes first.** Some instances add a custom reference field for it on `sys_user` (custom columns start with `u_`). If yours has one, compare that field with `g.sys_id` for `is_primary_group`, and keep the rule-based result only as a comparison.
- **Primary group is derived.** The docs say that one rule runs per record and the lowest order wins. Using that to choose one group per person is a convention of this page, not a ServiceNow feature.
- **No primary group.** If no active rule assigns to any of the person's groups, `is_primary_group` is false on all their rows, even if they are in only one group.
- **Order across tables.** Rules for incidents, changes and requests are ranked together. To use one process only, add `AND r."table" = 'incident'` to the join on `sysrule_assignment`.
- **General rules.** A low order on a catch-all group such as a service desk makes it the primary group of all its members. Check `primary_group_rule`.
- **Nested groups.** Members of a child group are **not** members of the parent group (docs). Only roles flow down from parent to child. To list everyone "under" a group, walk `parent` recursively and union the members of each child.
- **Group manager vs member.** The manager is not automatically a member. `exclude_manager` / `include_members` only affect notifications.
- **Type filters.** The default reference qualifier on task `assignment_group` filters on type `itil`, so groups with other types can be missing from pickers. That has no effect on the data shown here.
- **Support vs assignment group.** `support_group` = who supports the CI. `assignment_group` = the group that work on the CI gets routed to. Both are documented `cmdb_ci` columns.
- **Inactive groups** still appear on CIs that reference them. Filter `active` on the group if needed.

## Gaps

- Rules that set the group in `script`, data lookup rules and workflows also assign work. They are not used here, because their group is not in `sysrule_assignment.group`.
- `sys_user_grmember` has no documented "membership type" or "start/end date" columns in schema/. Only `group` and `user` are listed (crosscheck).
- `sys_user_group` has no `type` label table other than `sys_user_group_type.name`. A group type description exists (`sys_user_group_type.description`) but is not used here.
- `sys_db_object` (class label) is not covered in schema/.
