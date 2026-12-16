---
title: "Controls and open issues of a CI, with owners (GRC: Policy and Compliance)"
kind: query
release: brazil
base_table: sn_compliance_control
tags: [grc, compliance, sn_compliance_control, sn_grc_issue, sn_grc_profile, sn_grc_item, sn_grc_m2m_issue_item, cmdb_ci, control, issue, entity, ownership, store-app]
uses:
  - sn_compliance_control.sys_id
  - sn_compliance_control.number
  - sn_compliance_control.name
  - sn_compliance_control.state
  - sn_compliance_control.status
  - sn_compliance_control.exempt
  - sn_compliance_control.key_control
  - sn_compliance_control.owner
  - sn_compliance_control.owning_group
  - sn_compliance_control.content
  - sn_compliance_control.profile
  - sn_grc_profile.sys_id
  - sn_grc_profile.name
  - sn_grc_profile.cmdb_ci
  - sn_grc_profile.owned_by
  - sn_grc_content.sys_id
  - sn_grc_content.name
  - sn_grc_issue.sys_id
  - sn_grc_issue.number
  - sn_grc_issue.short_description
  - sn_grc_issue.state
  - sn_grc_issue.active
  - sn_grc_issue.due_date
  - sn_grc_issue.item
  - sn_grc_issue.profile
  - sn_grc_issue.issue_manager
  - sn_grc_issue.issue_manager_group
  - sn_grc_issue.assigned_to
  - sn_grc_issue.assignment_group
  - sn_grc_m2m_issue_item.sn_grc_issue
  - sn_grc_m2m_issue_item.sn_grc_item
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.owned_by
  - cmdb_ci.support_group
  - sys_user.sys_id
  - sys_user.name
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
rest_paths:
  - sn_compliance_control:profile.name
  - sn_compliance_control:profile.cmdb_ci
  - sn_compliance_control:profile.cmdb_ci.name
  - sn_compliance_control:profile.cmdb_ci.sys_class_name
  - sn_compliance_control:profile.cmdb_ci.owned_by.name
  - sn_compliance_control:profile.cmdb_ci.support_group.name
  - sn_compliance_control:content.name
  - sn_compliance_control:owner.name
  - sn_compliance_control:owning_group.name
  - sn_grc_issue:profile.cmdb_ci
  - sn_grc_issue:profile.name
  - sn_grc_issue:item.number
  - sn_grc_issue:issue_manager.name
  - sn_grc_issue:issue_manager_group.name
  - sn_grc_issue:assigned_to.name
  - sn_grc_issue:assignment_group.name
  - sn_grc_m2m_issue_item:sn_grc_item.profile.cmdb_ci
  - sn_grc_m2m_issue_item:sn_grc_issue.active
  - sn_grc_m2m_issue_item:sn_grc_issue.number
---

# Controls and open issues of a CI, with owners

> **Store app.** `sn_compliance_*` comes from GRC: Policy and Compliance Management and `sn_grc_*` from GRC: Profiles. Neither is on a base instance; see [plugins/grc-policy-and-compliance.md](../plugins/grc-policy-and-compliance.md). The columns and choice values were checked on a Brazil instance with demo data loaded. The queries themselves have not been run.

**TL;DR for models:** GRC tables do not point at a CI directly. A control or issue belongs to an **entity** (`sn_grc_profile`), and the entity has `cmdb_ci`. So the path is `sn_compliance_control.profile` → `sn_grc_profile.cmdb_ci` → `cmdb_ci`. `sn_grc_issue` does inherit `cmdb_ci` from `task`, but use the entity path. Non-compliant controls have `status = 'non_compliant'`. `state` is the lifecycle and says nothing about compliance. Issues reach a control by `sn_grc_issue.item` or through `sn_grc_m2m_issue_item`; read both. Keys: `control_sys_id`, `issue_sys_id`, `ci_sys_id`.

## Join map

| From | Column | To | Note |
|---|---|---|---|
| `sn_compliance_control` | `profile` (from `sn_grc_item`) | `sn_grc_profile` | The entity. The label is Entity, the table name says profile |
| `sn_grc_profile` | `cmdb_ci` | `cmdb_ci` | Empty when the entity stands for something else, such as a department |
| `sn_compliance_control` | `content` | `sn_grc_content` | The control objective (`sn_compliance_policy_statement`) |
| `sn_compliance_control` | `owner`, `owning_group` | `sys_user`, `sys_user_group` | Who answers for the control |
| `sn_grc_issue` | `item` | `sn_grc_item` | The item on the issue form. It can be a control or a risk |
| `sn_grc_m2m_issue_item` | `sn_grc_issue`, `sn_grc_item` | issue, item | Further items of the same issue |
| `sn_grc_issue` | `profile` | `sn_grc_profile` | An issue can be on the entity with no control |

## Values to map

| Column | Values (`sys_choice`) |
|---|---|
| `sn_compliance_control.status` | `compliant`, `non_compliant`, `not_applicable` |
| `sn_compliance_control.state` | `draft`, `attest`, `review`, `monitor`, `retired` |
| `sn_grc_issue.state` | 1 New, 2 Analyze, 5 Respond, 0 Review, 3 Closed Complete, 4 Cancelled. The choices are stored under name = `sn_grc_issue` |

## REST Table API

### Step 1: controls of the CI

```text
profile.cmdb_ci=<ci sys_id>^state!=retired^ORDERBYstatus
```

```http
GET https://<instance>.service-now.com/api/now/table/sn_compliance_control?sysparm_query=profile.cmdb_ci%3D<ci_sys_id>%5Estate%21%3Dretired%5EORDERBYstatus&sysparm_fields=sys_id,number,name,state,status,exempt,key_control,content,content.name,owner.name,owning_group.name,profile,profile.name,profile.cmdb_ci,profile.cmdb_ci.name,profile.cmdb_ci.sys_class_name,profile.cmdb_ci.owned_by.name,profile.cmdb_ci.support_group.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

- `sys_id.value` is `control_sys_id` and `profile.cmdb_ci.value` is `ci_sys_id`.
- Only failures: add `^status=non_compliant`. All CIs: replace the first condition with `profile.cmdb_ciISNOTEMPTY`.

### Step 2: open issues of the CI's entity

```http
GET https://<instance>.service-now.com/api/now/table/sn_grc_issue?sysparm_query=active%3Dtrue%5Eprofile.cmdb_ci%3D<ci_sys_id>%5EORDERBYdue_date&sysparm_fields=sys_id,number,short_description,state,due_date,item,item.number,profile,profile.name,issue_manager.name,issue_manager_group.name,assigned_to.name,assignment_group.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

`item.value` matches the control's `sys_id`. If `item` is empty or a risk, show the issue on the CI, not on a control.

### Step 3: further issue links of those controls

```http
GET https://<instance>.service-now.com/api/now/table/sn_grc_m2m_issue_item?sysparm_query=sn_grc_item.profile.cmdb_ci%3D<ci_sys_id>%5Esn_grc_issue.active%3Dtrue&sysparm_fields=sn_grc_issue,sn_grc_issue.number,sn_grc_item&sysparm_display_value=false&sysparm_exclude_reference_link=true&sysparm_limit=10000
```

Merge with step 2 on the issue and item sys_ids and remove duplicates. Fetch any issue that step 2 did not return with `sys_idIN`.

## Database view (sys_db_view)

View `u_grc_control_ci_v`: one row per control × open issue, using the direct `item` link only.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sn_compliance_control` | `ctl` | *(blank)* | — |
| 200 | `sn_grc_profile` | `ent` | `ent_sys_id=ctl_profile` | false |
| 300 | `cmdb_ci` | `ci` | `ci_sys_id=ent_cmdb_ci` | false |
| 400 | `sys_user` | `own` | `own_sys_id=ctl_owner` | true |
| 500 | `sys_user_group` | `sg` | `sg_sys_id=ci_support_group` | true |
| 600 | `sn_grc_issue` | `iss` | `iss_item=ctl_sys_id && iss_active=true` | true |

```http
GET https://<instance>.service-now.com/api/now/table/u_grc_control_ci_v?sysparm_query=ci_sys_id%3D<ci_sys_id>%5Ectl_state%21%3Dretired&sysparm_fields=ctl_sys_id,ctl_number,ctl_name,ctl_status,ctl_state,own_name,ent_name,ci_sys_id,ci_name,ci_sys_class_name,sg_name,iss_sys_id,iss_number,iss_state,iss_due_date&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

For the many-to-many links build a second view that starts from `sn_grc_m2m_issue_item`.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/22-grc-controls-and-issues-for-ci.md](mssql/22-grc-controls-and-issues-for-ci.md), which has complete T-SQL statements.

### Controls per CI with their open issues

One row per control and open issue. Controls without an open issue appear once. Add `AND ci.sys_id = '<ci sys_id>'` for one CI.

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
issue_item AS (                            -- both ways an issue points to an item, without duplicates
  SELECT i.sys_id AS issue_sys_id, i.item AS item_sys_id
  FROM sn_grc_issue i
  WHERE i.item IS NOT NULL
  UNION
  SELECT m.sn_grc_issue, m.sn_grc_item
  FROM sn_grc_m2m_issue_item m
),
open_issue AS (
  SELECT x.item_sys_id, i.sys_id, i.number, i.short_description, i.state, i.due_date,
         i.issue_manager, i.assigned_to, i.assignment_group
  FROM issue_item x
  JOIN sn_grc_issue i ON i.sys_id = x.issue_sys_id
  WHERE i.active = true
)
SELECT
  c.sys_id               AS control_sys_id,
  c.number               AS control_number,
  c.name                 AS control_name,
  obj.name               AS control_objective,
  cs.label               AS control_status,
  cst.label              AS control_state,
  c.exempt,
  c.key_control,
  co.name                AS control_owner,
  cg.name                AS control_owning_group,
  e.name                 AS entity_name,
  eo.name                AS entity_owner,
  ci.sys_id              AS ci_sys_id,
  ci.name                AS ci_name,
  ci.sys_class_name      AS ci_class,
  cio.name               AS ci_owner,
  sg.name                AS ci_support_group,
  oi.sys_id              AS issue_sys_id,
  oi.number              AS issue_number,
  oi.short_description   AS issue_short_description,
  ist.label              AS issue_state,
  oi.due_date            AS issue_due_date,
  im.name                AS issue_manager,
  ia.name                AS issue_assigned_to,
  ig.name                AS issue_assignment_group
FROM sn_compliance_control c
JOIN sn_grc_profile e            ON e.sys_id   = c.profile
JOIN cmdb_ci ci                  ON ci.sys_id  = e.cmdb_ci
LEFT JOIN sn_grc_content obj     ON obj.sys_id = c.content
LEFT JOIN sys_user co            ON co.sys_id  = c.owner
LEFT JOIN sys_user_group cg      ON cg.sys_id  = c.owning_group
LEFT JOIN sys_user eo            ON eo.sys_id  = e.owned_by
LEFT JOIN sys_user cio           ON cio.sys_id = ci.owned_by
LEFT JOIN sys_user_group sg      ON sg.sys_id  = ci.support_group
LEFT JOIN open_issue oi          ON oi.item_sys_id = c.sys_id
LEFT JOIN sys_user im            ON im.sys_id  = oi.issue_manager
LEFT JOIN sys_user ia            ON ia.sys_id  = oi.assigned_to
LEFT JOIN sys_user_group ig      ON ig.sys_id  = oi.assignment_group
LEFT JOIN choice_en cs           ON cs.name = 'sn_compliance_control' AND cs.element = 'status' AND cs.value = c.status
LEFT JOIN choice_en cst          ON cst.name = 'sn_compliance_control' AND cst.element = 'state' AND cst.value = c.state
LEFT JOIN choice_en ist          ON ist.name = 'sn_grc_issue' AND ist.element = 'state'
                                AND ist.value = CAST(oi.state AS VARCHAR(40))
WHERE c.state <> 'retired'
ORDER BY ci.name, c.number, oi.number;
```

### All open issues per CI, including those without a control

```sql
SELECT
  i.sys_id               AS issue_sys_id,
  i.number               AS issue_number,
  i.short_description    AS issue_short_description,
  i.state                AS issue_state,
  i.due_date,
  ci.sys_id              AS ci_sys_id,
  ci.name                AS ci_name,
  e.name                 AS entity_name,
  im.name                AS issue_manager,
  mg.name                AS issue_manager_group,
  ia.name                AS assigned_to,
  ig.name                AS assignment_group
FROM sn_grc_issue i
JOIN sn_grc_profile e            ON e.sys_id  = i.profile
JOIN cmdb_ci ci                  ON ci.sys_id = e.cmdb_ci
LEFT JOIN sys_user im            ON im.sys_id = i.issue_manager
LEFT JOIN sys_user_group mg      ON mg.sys_id = i.issue_manager_group
LEFT JOIN sys_user ia            ON ia.sys_id = i.assigned_to
LEFT JOIN sys_user_group ig      ON ig.sys_id = i.assignment_group
WHERE i.active = true
ORDER BY ci.name, i.due_date;
```

### Replicator notes

- **Per-class tables.** `profile`, `owner`, `status` and the other shared columns of a control are defined on `sn_grc_item`. If your replica keeps only a class's own columns in `sn_compliance_control`, join `sn_grc_item` on `sys_id` for them. The same applies to `sn_grc_issue` and `task`.
- **Empty references.** Some replicas store an empty reference as an empty string. Then change `i.item IS NOT NULL` to `i.item <> ''`.

## Notes / pitfalls

- **Count controls with `COUNT(DISTINCT control_sys_id)`.** A control with three open issues gives three rows.
- **Four owners.** Control owner, entity owner, CI owner and issue manager are separate fields and can be four people. `assigned_to` on the issue is the person who fixes it.
- **Other entities.** This finds the entity of this exact CI. Controls on the application or service the CI supports belong to another entity. Find those CIs first with [queries/09](09-impact-upward-from-ci.md), then run this query for them.
- **Exempt controls** (`exempt = true`) may still show as non-compliant, so show the flag next to the status.
- **Confidential issues** (`is_confidential`) are limited to the allowed users and groups, so REST counts can be lower than warehouse counts.

## Gaps

- The queries have not been run on rows. Whether the item in `sn_grc_issue.item` also has a row in `sn_grc_m2m_issue_item` was not checked; the `UNION` gives the right result either way.
- `sys_choice` is a platform table, not covered by schema/.
