---
title: "One person's CIs (owned, managed, assigned, supported) and assets with linked CI"
kind: query
release: brazil
base_table: cmdb_ci
tags: [sys_user, cmdb_ci, alm_asset, ownership, assigned_to, asset-ci-link, person, retired, inactive, status]
uses:
  - sys_user.sys_id
  - sys_user.name
  - sys_user.user_name
  - sys_user.email
  - sys_user.title
  - sys_user.department
  - sys_user.manager
  - sys_user.active
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.owned_by
  - cmdb_ci.managed_by
  - cmdb_ci.assigned_to
  - cmdb_ci.supported_by
  - cmdb_ci.support_group
  - cmdb_ci.install_status
  - cmdb_ci.operational_status
  - cmdb_ci.asset
  - cmdb_ci.serial_number
  - sys_user_group.sys_id
  - sys_user_group.name
  - alm_asset.sys_id
  - alm_asset.sys_class_name
  - alm_asset.asset_tag
  - alm_asset.display_name
  - alm_asset.serial_number
  - alm_asset.model
  - alm_asset.model_category
  - alm_asset.ci
  - alm_asset.install_status
  - alm_asset.substatus
  - alm_asset.assigned_to
  - alm_asset.owned_by
  - alm_asset.managed_by
  - alm_asset.supported_by
  - alm_asset.retired
  - alm_asset.reserved_for
  - alm_asset.cost_center
  - alm_asset.location
  - cmdb_model.sys_id
  - cmdb_model.display_name
  - cmdb_model_category.sys_id
  - cmdb_model_category.name
  - cmn_cost_center.sys_id
  - cmn_cost_center.code
  - cmn_location.sys_id
  - cmn_location.name
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - cmdb_ci:owned_by.user_name
  - cmdb_ci:managed_by.user_name
  - cmdb_ci:assigned_to.user_name
  - cmdb_ci:supported_by.user_name
  - cmdb_ci:asset.asset_tag
  - alm_asset:assigned_to.user_name
  - alm_asset:owned_by.user_name
  - alm_asset:ci.name
  - alm_asset:ci.sys_class_name
  - alm_asset:ci.install_status
  - alm_asset:ci.operational_status
  - alm_asset:ci.asset
  - alm_asset:cost_center.code
---

# A person's CIs and assets

**TL;DR for models:** Look up the user in `sys_user` by `user_name`. CIs come from `cmdb_ci`, where the user's sys_id appears in `owned_by`, `managed_by`, `assigned_to` or `supported_by`; return one row per CI × role. Assets come from `alm_asset` where `assigned_to` (or `owned_by` / `managed_by`) is the user, each with its linked CI via `alm_asset.ci` → `cmdb_ci` (the reverse pointer is `cmdb_ci.asset`). The CI key is always `ci_sys_id`; an asset without a CI has `ci_sys_id` NULL. Every row shows whether the record is retired or inactive, and retired and inactive records can be left out.

`status_group` is worked out by these queries, it is not a ServiceNow column: **Active** (including on order and in stock, because those statuses can lag behind real use), **Inactive** (absent, stolen, missing, non-operational, consumed) or **Retired**. The rule is in [concepts/cmdb-identification-and-lifecycle.md](../concepts/cmdb-identification-and-lifecycle.md#one-status-rule-for-reports).

**Related:** the same for a group is [query 25](25-group-cis-and-assets.md), and for a manager with everyone below them [query 26](26-manager-org-cis-and-assets.md).

Column confidence: `sys_user` columns are `crosscheck`. All `cmdb_ci` and `alm_asset` columns used are `documented`. `cmdb_model_category.name` and `cmdb_model.display_name` are `documented`.

## REST Table API

### Step 0. Resolve the person (keep the sys_id)

```http
GET https://<instance>.service-now.com/api/now/table/sys_user?sysparm_query=user_name%3Djane.doe&sysparm_fields=sys_id,name,user_name,email,title,department,manager,active&sysparm_display_value=true&sysparm_exclude_reference_link=true
```

Use the returned `sys_id` (here `62826bf0...`) in the filters below. Filtering on the sys_id is exact. Filtering on `owned_by.user_name` also works but adds a join per condition.

### 1. CIs where the person has any role

Un-encoded (four OR conditions on the same sys_id):

```text
owned_by=62826bf03710200044e0bfc8bcbe5df1^ORmanaged_by=62826bf03710200044e0bfc8bcbe5df1^ORassigned_to=62826bf03710200044e0bfc8bcbe5df1^ORsupported_by=62826bf03710200044e0bfc8bcbe5df1^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=owned_by%3D62826bf03710200044e0bfc8bcbe5df1%5EORmanaged_by%3D62826bf03710200044e0bfc8bcbe5df1%5EORassigned_to%3D62826bf03710200044e0bfc8bcbe5df1%5EORsupported_by%3D62826bf03710200044e0bfc8bcbe5df1%5EORDERBYname&sysparm_fields=sys_id,name,sys_class_name,install_status,operational_status,owned_by,managed_by,assigned_to,supported_by,support_group,asset,asset.asset_tag&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0
```

`display_value=all` is used here so the client can tell **which** role matched: compare `owned_by.value`, `managed_by.value` and so on to the person's sys_id. Labels are in `display_value`.

```json
{ "result": [
  { "sys_id": {"display_value": "a1b2...", "value": "a1b2..."},
    "name": {"display_value": "lnx-web-01", "value": "lnx-web-01"},
    "sys_class_name": {"display_value": "Linux Server", "value": "cmdb_ci_linux_server"},
    "owned_by": {"display_value": "Jane Doe", "value": "62826bf0..."},
    "managed_by": {"display_value": "Raj Patel", "value": "46d44a23..."},
    "asset": {"display_value": "P1000123 - Dell PowerEdge R750", "value": "00a96c0d..."},
    "asset.asset_tag": {"display_value": "P1000123", "value": "P1000123"} } ] }
```

Retired shows as `install_status` 7 or `operational_status` 6. On a business application, `install_status` 3 is Retired.

**Leave out retired and inactive CIs:** add this before `^ORDERBYname`. The OR pair at the end is needed because 3 means In Maintenance on every other class.

```text
^install_statusNOT IN7,8,100^operational_statusNOT IN2,6^sys_class_name!=cmdb_ci_business_app^ORinstall_status!=3
```

URL-encoded: `%5Einstall_statusNOT%20IN7%2C8%2C100%5Eoperational_statusNOT%20IN2%2C6%5Esys_class_name%21%3Dcmdb_ci_business_app%5EORinstall_status%21%3D3`

Equivalent query by login name, without step 0:

```text
owned_by.user_name=jane.doe^ORmanaged_by.user_name=jane.doe^ORassigned_to.user_name=jane.doe^ORsupported_by.user_name=jane.doe
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=owned_by.user_name%3Djane.doe%5EORmanaged_by.user_name%3Djane.doe%5EORassigned_to.user_name%3Djane.doe%5EORsupported_by.user_name%3Djane.doe&sysparm_fields=sys_id,name,sys_class_name,owned_by,managed_by,assigned_to,supported_by&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

### 2. Assets assigned to the person, with the linked CI

```text
assigned_to=62826bf03710200044e0bfc8bcbe5df1^ORDERBYasset_tag
```

```http
GET https://<instance>.service-now.com/api/now/table/alm_asset?sysparm_query=assigned_to%3D62826bf03710200044e0bfc8bcbe5df1%5EORDERBYasset_tag&sysparm_fields=sys_id,sys_class_name,asset_tag,display_name,serial_number,model,model_category,install_status,substatus,assigned_to,owned_by,managed_by,cost_center,cost_center.code,location,ci,ci.name,ci.sys_class_name,ci.install_status,ci.operational_status,ci.asset&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `ci.value` is the CI sys_id. Keep it as `ci_sys_id`. `ci.display_value` is the CI name.
- `ci.asset.value` should equal the asset's own `sys_id`. If it does not, the asset ↔ CI pair is out of sync.
- **Leave out retired, missing and consumed assets:** add `^install_statusNOT IN7,8,10` before `^ORDERBY` (URL-encoded `%5Einstall_statusNOT%20IN7%2C8%2C10`). Asset state 7 is Retired.
- To include assets the person owns or manages, use `assigned_to=<id>^ORowned_by=<id>^ORmanaged_by=<id>`. By login: `assigned_to.user_name=jane.doe^ORowned_by.user_name=jane.doe`.

```http
GET https://<instance>.service-now.com/api/now/table/alm_asset?sysparm_query=assigned_to.user_name%3Djane.doe%5EORowned_by.user_name%3Djane.doe&sysparm_fields=sys_id,asset_tag,display_name,assigned_to,owned_by,ci,ci.name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

## Database view (sys_db_view)

**CIs per person:** reuse `u_ci_ownership_v` from query 01 and filter on the joined user fields:

```text
own_user_name=jane.doe^ORmgr_user_name=jane.doe^ORasg_user_name=jane.doe^ORsup_user_name=jane.doe
```

(Add `user_name` to the returned fields of the `mgr`, `asg` and `sup` tables in that view.)

**Assets with linked CI:** `u_asset_ci_v`

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `alm_asset` | `ast` | *(blank)* | — |
| 200 | `cmdb_ci` | `ci` | `ast_ci=ci_sys_id` | true (assets without CI stay) |
| 300 | `sys_user` | `asg` | `ast_assigned_to=asg_sys_id` | true |
| 310 | `sys_user` | `own` | `ast_owned_by=own_sys_id` | true |
| 400 | `cmdb_model` | `mdl` | `ast_model=mdl_sys_id` | true |
| 410 | `cmn_cost_center` | `cc` | `ast_cost_center=cc_sys_id` | true |

Fields: `ast_sys_id`, `ast_asset_tag`, `ast_display_name`, `ast_install_status`, `ast_substatus`, `asg_name`, `asg_user_name`, `own_name`, `mdl_display_name`, `cc_code`, `ci_sys_id`, `ci_name`, `ci_sys_class_name`, `ci_install_status`, `ci_operational_status`, `ci_asset`.

Leave out retired and inactive assets with `^ast_install_statusNOT IN7,8,10`.

```http
GET https://<instance>.service-now.com/api/now/table/u_asset_ci_v?sysparm_query=asg_user_name%3Djane.doe%5EORown_user_name%3Djane.doe&sysparm_fields=ast_sys_id,ast_asset_tag,ast_display_name,ast_install_status,asg_name,own_name,mdl_display_name,cc_code,ci_sys_id,ci_name,ci_sys_class_name,ci_install_status&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

`ast_install_status`, `ci_install_status` and `ci_sys_class_name` need `sysparm_display_value=true` to show labels. Each table has its own choice list, so the same number can mean different states on the asset and the CI.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/04-user-assets-and-cis.md](mssql/04-user-assets-and-cis.md), which has complete T-SQL statements.

Set `user_name` in `params`. `include_inactive` = `no` leaves out retired and inactive records, `yes` shows everything.

### CIs of a person, one row per role

```sql
WITH params AS (
  SELECT 'jane.doe' AS user_name, 'yes' AS include_inactive
),
person AS (
  SELECT pu.sys_id, pu.name, pu.email FROM sys_user pu JOIN params p ON p.user_name = pu.user_name
),
choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
ci_state AS (
  SELECT ci.sys_id AS ci_sys_id,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM cmdb_ci ci
),
ci_role AS (
  SELECT ci.sys_id AS ci_sys_id, 'owned_by'     AS role FROM cmdb_ci ci JOIN person p ON ci.owned_by     = p.sys_id
  UNION ALL
  SELECT ci.sys_id, 'managed_by'   FROM cmdb_ci ci JOIN person p ON ci.managed_by   = p.sys_id
  UNION ALL
  SELECT ci.sys_id, 'assigned_to'  FROM cmdb_ci ci JOIN person p ON ci.assigned_to  = p.sys_id
  UNION ALL
  SELECT ci.sys_id, 'supported_by' FROM cmdb_ci ci JOIN person p ON ci.supported_by = p.sys_id
)
SELECT
  r.ci_sys_id,
  r.role,
  ci.name              AS ci_name,
  ci.sys_class_name    AS ci_class,
  cls.label            AS ci_class_label,
  ci.serial_number     AS ci_serial_number,
  cst.status_group,
  CASE WHEN cst.status_group = 'Retired' THEN 'yes' ELSE 'no' END AS is_retired,
  ci.install_status    AS ci_status_value,
  COALESCE(stc.label, stb.label) AS ci_status_label,
  opl.label            AS ci_operational_status_label,
  sg.name              AS support_group_name,
  ast.asset_tag        AS asset_tag
FROM ci_role r
JOIN cmdb_ci ci            ON ci.sys_id  = r.ci_sys_id
JOIN ci_state cst          ON cst.ci_sys_id = r.ci_sys_id
CROSS JOIN params prm
LEFT JOIN sys_db_object  cls ON cls.name   = ci.sys_class_name
LEFT JOIN sys_user_group sg  ON sg.sys_id  = ci.support_group
LEFT JOIN alm_asset      ast ON ast.sys_id = ci.asset
LEFT JOIN choice_en stc      ON stc.name = ci.sys_class_name AND stc.element = 'install_status'
                            AND stc.value = CAST(ci.install_status AS VARCHAR(40))
LEFT JOIN choice_en stb      ON stb.name = 'cmdb_ci' AND stb.element = 'install_status'
                            AND stb.value = CAST(ci.install_status AS VARCHAR(40))
LEFT JOIN choice_en opl      ON opl.name = 'cmdb_ci' AND opl.element = 'operational_status'
                            AND opl.value = CAST(ci.operational_status AS VARCHAR(40))
WHERE prm.include_inactive = 'yes' OR cst.status_group NOT IN ('Retired', 'Inactive')
ORDER BY ci.name, r.role;
```

### Assets of a person with linked CI and state labels

```sql
WITH params AS (
  SELECT 'jane.doe' AS user_name, 'yes' AS include_inactive
),
choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
ci_state AS (
  SELECT ci.sys_id AS ci_sys_id,
         CASE
           WHEN ci.operational_status = 6
             OR (ci.sys_class_name =  'cmdb_ci_business_app' AND ci.install_status = 3)
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status = 7)         THEN 'Retired'
           WHEN ci.operational_status = 2
             OR (ci.sys_class_name <> 'cmdb_ci_business_app' AND ci.install_status IN (8, 100)) THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM cmdb_ci ci
),
asset_state AS (
  SELECT ast.sys_id AS asset_sys_id,
         CASE
           WHEN ast.install_status = 7              THEN 'Retired'
           WHEN ast.install_status IN (8, 10)       THEN 'Inactive'
           ELSE 'Active'
         END AS status_group
  FROM alm_asset ast
)
SELECT
  ast.sys_id                  AS asset_sys_id,
  ast.sys_class_name          AS asset_class,
  ast.asset_tag,
  ast.display_name            AS asset_display_name,
  ast.serial_number,
  mdl.display_name            AS model_name,
  mc.name                     AS model_category_name,
  ass.status_group            AS asset_status_group,
  CASE WHEN ass.status_group = 'Retired' THEN 'yes' ELSE 'no' END AS asset_is_retired,
  ast.retired                 AS asset_retired_date,
  cst.status_group            AS ci_status_group,
  ast.install_status          AS asset_state_value,
  st.label                    AS asset_state_label,
  ast.substatus               AS asset_substatus_value,
  sst.label                   AS asset_substatus_label,
  asg.name                    AS assigned_to_name,
  own.name                    AS owned_by_name,
  mgd.name                    AS managed_by_name,
  rsv.name                    AS reserved_for_name,
  cc.code                     AS cost_center_code,
  loc.name                    AS location_name,
  ci.sys_id                   AS ci_sys_id,
  ci.name                     AS ci_name,
  ci.sys_class_name           AS ci_class,
  CASE WHEN ci.sys_id IS NOT NULL AND COALESCE(ci.asset, '') <> ast.sys_id
       THEN 1 ELSE 0 END      AS ci_backlink_broken
FROM alm_asset ast
JOIN asset_state ass            ON ass.asset_sys_id = ast.sys_id
CROSS JOIN params prm
JOIN sys_user u                 ON u.user_name = prm.user_name
                               AND (ast.assigned_to = u.sys_id OR ast.owned_by = u.sys_id OR ast.managed_by = u.sys_id OR ast.supported_by = u.sys_id)
LEFT JOIN cmdb_ci ci            ON ci.sys_id  = ast.ci
LEFT JOIN ci_state cst          ON cst.ci_sys_id = ci.sys_id
LEFT JOIN cmdb_model mdl        ON mdl.sys_id = ast.model
LEFT JOIN cmdb_model_category mc ON mc.sys_id = ast.model_category
LEFT JOIN sys_user asg          ON asg.sys_id = ast.assigned_to
LEFT JOIN sys_user own          ON own.sys_id = ast.owned_by
LEFT JOIN sys_user mgd          ON mgd.sys_id = ast.managed_by
LEFT JOIN sys_user rsv          ON rsv.sys_id = ast.reserved_for
LEFT JOIN cmn_cost_center cc    ON cc.sys_id  = ast.cost_center
LEFT JOIN cmn_location loc      ON loc.sys_id = ast.location
LEFT JOIN choice_en st          ON st.name = 'alm_asset' AND st.element = 'install_status'
                               AND st.value = CAST(ast.install_status AS VARCHAR(40))
LEFT JOIN choice_en sst         ON sst.name = 'alm_asset' AND sst.element = 'substatus'
                               AND sst.value = ast.substatus
WHERE prm.include_inactive = 'yes' OR ass.status_group NOT IN ('Retired', 'Inactive')
ORDER BY ast.asset_tag;
```

Choice labels: the asset state list is on `alm_asset` (column `install_status`, label "State"). Classes such as `alm_hardware` may override it. Add a second join on `name = ast.sys_class_name` and `COALESCE` the two, as in query 01. Use another `language` value for other locales.

### Replicator notes

- `alm_asset` subclasses (`alm_hardware` ...) may be replicated as separate tables. Use `alm_asset` if it holds all rows; otherwise `UNION ALL` the class tables.
- A `dv_ci` column, if present, holds the CI name, but you still need the raw `ci` sys_id for `ci_sys_id`.
- References stored as `{link, value}` JSON: extract `value` first.

## Notes / pitfalls

- **Two records.** The asset and the CI are separate rows linked both ways (`alm_asset.ci` ↔ `cmdb_ci.asset`). Fields such as `assigned_to`, `owned_by`, `managed_by`, `cost_center` and `location` are synchronised, so a person usually shows up on both. Do not add the two lists together as "things Jane has".
- **People roles.** `assigned_to` = the user who has the item (cleared when the asset leaves "In use"). `owned_by` = financial owner. `managed_by` = maintainer. `supported_by` = support contact (tables/alm_asset.md).
- **Inactive users** keep their references. Check `sys_user.active` if you need only current staff.
- **Non-hardware CIs** (applications, services) can be owned by a person but have no asset, so `asset` is empty.
- **Group responsibility.** CIs supported by the person's groups are a different question. See [query 25](25-group-cis-and-assets.md).
- **CI and asset can disagree.** The second statement shows `asset_status_group` and `ci_status_group` side by side. The filter uses the asset's. A retired asset with an active CI is usually an error.

## Gaps

- No CI-side "reserved for" column. `alm_asset.reserved_for` exists only on the asset.
- `sys_choice` / `sys_db_object` are not covered in schema/ (general platform knowledge).
- Asset state values were read from `sys_choice` on a Brazil instance. A customised instance can have other values. The SQL was tested on a small made-up dataset, not yet on a real replica.
