---
title: "CI ownership, support and cost center (any CI, plus server-only variant)"
kind: query
release: brazil
base_table: cmdb_ci
tags: [cmdb, ownership, support_group, cost_center, display-values, choice-labels, class-label, server]
uses:
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.owned_by
  - cmdb_ci.managed_by
  - cmdb_ci.assigned_to
  - cmdb_ci.supported_by
  - cmdb_ci.support_group
  - cmdb_ci.assignment_group
  - cmdb_ci.cost_center
  - cmdb_ci.department
  - cmdb_ci.company
  - cmdb_ci.location
  - cmdb_ci.manufacturer
  - cmdb_ci.model_id
  - cmdb_ci.install_status
  - cmdb_ci.operational_status
  - cmdb_ci_server.sys_id
  - cmdb_ci_server.name
  - cmdb_ci_server.sys_class_name
  - cmdb_ci_server.owned_by
  - cmdb_ci_server.managed_by
  - cmdb_ci_server.assigned_to
  - cmdb_ci_server.supported_by
  - cmdb_ci_server.support_group
  - cmdb_ci_server.assignment_group
  - cmdb_ci_server.cost_center
  - cmdb_ci_server.department
  - cmdb_ci_server.company
  - cmdb_ci_server.location
  - cmdb_ci_server.manufacturer
  - cmdb_ci_server.model_id
  - cmdb_ci_server.install_status
  - cmdb_ci_server.operational_status
  - cmdb_ci_server.host_name
  - cmdb_ci_server.os
  - cmdb_ci_server.os_version
  - cmdb_ci_server.ip_address
  - cmdb_ci_server.fqdn
  - sys_user.sys_id
  - sys_user.name
  - sys_user.user_name
  - sys_user.email
  - sys_user_group.sys_id
  - sys_user_group.name
  - cmn_cost_center.sys_id
  - cmn_cost_center.name
  - cmn_cost_center.code
  - cmn_department.sys_id
  - cmn_department.name
  - core_company.sys_id
  - core_company.name
  - cmn_location.sys_id
  - cmn_location.name
  - cmdb_model.sys_id
  - cmdb_model.display_name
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
  - cmdb_ci:owned_by.email
  - cmdb_ci:cost_center.code
  - cmdb_ci_server:owned_by.user_name
  - cmdb_ci_server:owned_by.email
  - cmdb_ci_server:cost_center.code
---

# CI ownership, support and cost center

**TL;DR for models:** One row per CI (`cmdb_ci`, or `cmdb_ci_server` for servers only) with the CI `sys_id` kept as `ci_sys_id` and every reference resolved to a label: people (`owned_by`, `managed_by`, `assigned_to`, `supported_by` → `sys_user.name`), groups (`support_group`, `assignment_group` → `sys_user_group.name`), cost center (`cost_center` → `cmn_cost_center.name` + `.code`), department, company, location, manufacturer, model, class label and the `install_status` / `operational_status` choice labels. All links are **reference columns on the CI** (no `cmdb_rel_ci` needed).

Column sources: every CI column used here is `documented` on `cmdb_ci` (inherited by `cmdb_ci_server`). `cmn_cost_center.name` / `.code` and `sys_user.name` / `.user_name` / `.email` are `crosscheck`. `cmdb_model.display_name` is `documented`.

## REST Table API

### A. Labels only (any CI)

Un-encoded `sysparm_query`:

```text
install_status=1^ORDERBYname
```

(`install_status=1` = Installed is the documented example in the encoded-query docs.)

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=install_status%3D1%5EORDERBYname&sysparm_fields=sys_id,name,sys_class_name,owned_by,owned_by.user_name,owned_by.email,managed_by,assigned_to,supported_by,support_group,assignment_group,cost_center,cost_center.code,department,company,location,manufacturer,model_id,install_status,operational_status&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0
Accept: application/json
```

- `sysparm_display_value=true`: every reference column comes back as the referenced record's display value (`owned_by` → user name, `cost_center` → cost center name, `model_id` → model display name), choice columns as their label (`install_status` → "Installed"), and `sys_class_name` as the class label (for example "Linux Server").
- `sys_id` is the CI's own key and is returned as-is even with display values. Rename it to `ci_sys_id` in your client.
- Dot-walked fields (`cost_center.code`, `owned_by.user_name`, `owned_by.email`) add attributes of the referenced record that are not its display field. Keep chains at three levels or fewer (docs recommendation).
- `sysparm_exclude_reference_link=true` drops the `link` URL that the API otherwise adds to each reference field.
- Paging: `sysparm_limit` + `sysparm_offset` (increase the offset by the limit until fewer rows than the limit come back), or follow the `Link` response header. Keep an `ORDERBY` in the query so pages are stable.

Response shape (`display_value=true`):

```json
{
  "result": [
    {
      "sys_id": "a1b2c3d4e5f6...",
      "name": "lnx-web-01",
      "sys_class_name": "Linux Server",
      "owned_by": "Jane Doe",
      "owned_by.user_name": "jane.doe",
      "owned_by.email": "jane.doe@example.com",
      "managed_by": "Raj Patel",
      "assigned_to": "",
      "supported_by": "Ops Duty",
      "support_group": "Linux Support",
      "assignment_group": "Linux Support",
      "cost_center": "IT Infrastructure",
      "cost_center.code": "CC-4100",
      "department": "IT",
      "company": "ACME Corp",
      "location": "Frankfurt DC1",
      "manufacturer": "Dell Inc.",
      "model_id": "Dell Inc. PowerEdge R750",
      "install_status": "Installed",
      "operational_status": "Operational"
    }
  ]
}
```

### B. Labels **and** sys_ids of references

Use `sysparm_display_value=all` when you also need the referenced records' sys_ids (for joining to other extracts, or for filtering in a second call). Each field then becomes an object:

```json
"owned_by": { "display_value": "Jane Doe", "value": "62826bf03710200044e0bfc8bcbe5df1" },
"install_status": { "display_value": "Installed", "value": "1" },
"sys_class_name": { "display_value": "Linux Server", "value": "cmdb_ci_linux_server" }
```

`all` is also the only way to get both the class label and the technical class name in one call.

### C. Filter by owner or cost center code (dot-walk in the query)

```text
owned_by.user_name=jane.doe^ORcost_center.code=CC-4100
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=owned_by.user_name%3Djane.doe%5EORcost_center.code%3DCC-4100&sysparm_fields=sys_id,name,sys_class_name,owned_by,cost_center,cost_center.code,support_group&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Filter on values (user name, code, sys_id), not on display labels. Name-value pairs such as `&owned_by=Jane Doe` accept display values, but labels are not unique and can be translated.

### D. Server-only variant

```text
install_status=1^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_server?sysparm_query=install_status%3D1%5EORDERBYname&sysparm_fields=sys_id,name,sys_class_name,host_name,fqdn,ip_address,os,os_version,owned_by,owned_by.user_name,owned_by.email,managed_by,assigned_to,supported_by,support_group,assignment_group,cost_center,cost_center.code,department,company,location,manufacturer,model_id,install_status,operational_status&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0
```

Querying `cmdb_ci_server` returns every server subclass (Linux, Windows, ESX, load balancer appliances under `cmdb_ci_lb`...). Add `^sys_class_name=cmdb_ci_linux_server` to restrict to one class.

## Database view (sys_db_view)

View name (example): `u_ci_ownership_v`. Create under System Definition > Database Views, then add one View Table row per line below. The CI table gets the lowest order and prefix `ci`, so the CI key surfaces as `ci_sys_id` automatically.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci` | `ci` | *(blank)* | — |
| 200 | `sys_user` | `own` | `ci_owned_by=own_sys_id` | true |
| 210 | `sys_user` | `mgr` | `ci_managed_by=mgr_sys_id` | true |
| 220 | `sys_user` | `asg` | `ci_assigned_to=asg_sys_id` | true |
| 230 | `sys_user` | `sup` | `ci_supported_by=sup_sys_id` | true |
| 300 | `sys_user_group` | `sg` | `ci_support_group=sg_sys_id` | true |
| 310 | `sys_user_group` | `ag` | `ci_assignment_group=ag_sys_id` | true |
| 400 | `cmn_cost_center` | `cc` | `ci_cost_center=cc_sys_id` | true |
| 410 | `cmn_department` | `dep` | `ci_department=dep_sys_id` | true |
| 420 | `core_company` | `co` | `ci_company=co_sys_id` | true |
| 430 | `core_company` | `mfr` | `ci_manufacturer=mfr_sys_id` | true |
| 440 | `cmn_location` | `loc` | `ci_location=loc_sys_id` | true |
| 450 | `cmdb_model` | `mdl` | `ci_model_id=mdl_sys_id` | true |

Every joined table must be a **left join**, otherwise a CI with an empty `owned_by` (or any other empty reference) drops out of the view.

Resulting fields (`<prefix>_<field>`; restrict the returned fields with "Specify a field to return" to keep the view light):

| View field | Source |
|---|---|
| `ci_sys_id` | `cmdb_ci.sys_id` (primary key) |
| `ci_name`, `ci_sys_class_name`, `ci_install_status`, `ci_operational_status` | `cmdb_ci` |
| `own_name`, `own_user_name`, `own_email` | owner, `sys_user` |
| `mgr_name`, `asg_name`, `sup_name` | managed by / assigned to / supported by, `sys_user` |
| `sg_name`, `ag_name` | support / assignment group, `sys_user_group` |
| `cc_name`, `cc_code` | `cmn_cost_center` |
| `dep_name`, `co_name`, `mfr_name`, `loc_name`, `mdl_display_name` | department, company, manufacturer, location, model |

Query the view like a table:

```http
GET https://<instance>.service-now.com/api/now/table/u_ci_ownership_v?sysparm_query=ci_install_status%3D1%5EORDERBYci_name&sysparm_fields=ci_sys_id,ci_name,ci_sys_class_name,ci_install_status,ci_operational_status,own_name,own_email,mgr_name,asg_name,sup_name,sg_name,ag_name,cc_name,cc_code,dep_name,co_name,mfr_name,loc_name,mdl_display_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- The joined `*_name` fields are plain strings, so they are labels already.
- Choice and class fields that come from the CI (`ci_install_status`, `ci_operational_status`, `ci_sys_class_name`) are still raw values in the view. Pass `sysparm_display_value=true` to get their labels. A view cannot join `sys_choice`.
- Server variant: same view with `cmdb_ci_server` at order 100 (prefix `ci`), and add `ci_host_name`, `ci_os`, `ci_os_version`, `ci_ip_address`, `ci_fqdn` to the returned fields.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/01-ci-ownership-and-cost-center.md](mssql/01-ci-ownership-and-cost-center.md), which has complete T-SQL statements.

```sql
-- One label per (table, column, value) in English. Dedupe, because sys_choice can hold
-- several rows for the same value (dependent values, overrides).
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
)
SELECT
  ci.sys_id                     AS ci_sys_id,
  ci.name                       AS ci_name,
  ci.sys_class_name             AS ci_class,
  cls.label                     AS ci_class_label,
  own.name                      AS owned_by_name,
  own.user_name                 AS owned_by_user_name,
  own.email                     AS owned_by_email,
  mgr.name                      AS managed_by_name,
  asg.name                      AS assigned_to_name,
  sup.name                      AS supported_by_name,
  sg.name                       AS support_group_name,
  ag.name                       AS assignment_group_name,
  cc.name                       AS cost_center_name,
  cc.code                       AS cost_center_code,
  dep.name                      AS department_name,
  co.name                       AS company_name,
  loc.name                      AS location_name,
  mfr.name                      AS manufacturer_name,
  mdl.display_name              AS model_name,
  ci.install_status             AS install_status_value,
  COALESCE(is_cls.label, is_base.label)  AS install_status_label,
  ci.operational_status         AS operational_status_value,
  COALESCE(os_cls.label, os_base.label)  AS operational_status_label
FROM cmdb_ci ci
LEFT JOIN sys_db_object  cls ON cls.name   = ci.sys_class_name
LEFT JOIN sys_user       own ON own.sys_id = ci.owned_by
LEFT JOIN sys_user       mgr ON mgr.sys_id = ci.managed_by
LEFT JOIN sys_user       asg ON asg.sys_id = ci.assigned_to
LEFT JOIN sys_user       sup ON sup.sys_id = ci.supported_by
LEFT JOIN sys_user_group sg  ON sg.sys_id  = ci.support_group
LEFT JOIN sys_user_group ag  ON ag.sys_id  = ci.assignment_group
LEFT JOIN cmn_cost_center cc ON cc.sys_id  = ci.cost_center
LEFT JOIN cmn_department dep ON dep.sys_id = ci.department
LEFT JOIN core_company   co  ON co.sys_id  = ci.company
LEFT JOIN core_company   mfr ON mfr.sys_id = ci.manufacturer
LEFT JOIN cmn_location   loc ON loc.sys_id = ci.location
LEFT JOIN cmdb_model     mdl ON mdl.sys_id = ci.model_id
-- Choice labels: a class may override the list (name = the class), else fall back to the
-- table that defines the column (cmdb_ci).
LEFT JOIN choice_en is_cls  ON is_cls.name = ci.sys_class_name AND is_cls.element = 'install_status'
                           AND is_cls.value = CAST(ci.install_status AS VARCHAR(40))
LEFT JOIN choice_en is_base ON is_base.name = 'cmdb_ci' AND is_base.element = 'install_status'
                           AND is_base.value = CAST(ci.install_status AS VARCHAR(40))
LEFT JOIN choice_en os_cls  ON os_cls.name = ci.sys_class_name AND os_cls.element = 'operational_status'
                           AND os_cls.value = CAST(ci.operational_status AS VARCHAR(40))
LEFT JOIN choice_en os_base ON os_base.name = 'cmdb_ci' AND os_base.element = 'operational_status'
                           AND os_base.value = CAST(ci.operational_status AS VARCHAR(40))
WHERE ci.install_status = 1;
```

Server-only variant: save the query above as a view `ci_ownership` and add server columns.

```sql
SELECT o.*,
       srv.host_name,
       srv.fqdn,
       srv.ip_address,
       srv.os,            -- choice column; label via choice_en (name='cmdb_ci_computer', element='os') if needed
       srv.os_version
FROM ci_ownership o
JOIN cmdb_ci_server srv ON srv.sys_id = o.ci_sys_id;
```

Choice labels and language: `language = 'en'` returns English labels. For another language change the filter and fall back to `'en'` when no translated row exists. The stored value (`install_status_value`) is the same in every language, so filter on it.

Class label: `sys_db_object.label` is the label of the class (`cmdb_ci_linux_server` → "Linux Server"). It is the English label stored on the table record. Translated table labels live elsewhere (see concepts/localization-notes.md).

### Replicator notes

- **Per-class tables vs one table.** Some replicators write one table per class (`cmdb_ci`, `cmdb_ci_server`, `cmdb_ci_linux_server` ...). A subclass table may hold all inherited columns, or only its own columns plus `sys_id`, depending on the tool. Others write only `cmdb_ci` with all columns and `sys_class_name`. Check which you have before you join. The server variant above joins on `sys_id` and works in both layouts, as long as `cmdb_ci` holds every CI row.
- **Display-value columns.** Some replicators add `dv_<column>` columns (for example `dv_owned_by`, `dv_install_status`) that already hold the display value. If they are present, you can skip the joins for labels, but keep the raw column for filtering and joining.
- **Reference columns as JSON.** Some extracts store a reference as `{"link": "...", "value": "<sys_id>"}`. Extract `value` before joining, for example `JSON_VALUE(ci.owned_by, '$.value')`.
- `install_status` may arrive as text. The `CAST(... AS VARCHAR(40))` handles both integer and text storage.
- Boolean `inactive` may be stored as `0/1` or `'false'/'true'`. Adjust the predicate.

## Notes / pitfalls

- **Value vs label.** Filter on values (`install_status = 1`, `cost_center = <sys_id>`, `cost_center.code`), display labels only.
- **Hardware CIs.** For hardware CIs the lifecycle that syncs with the asset is `hardware_status` (on `cmdb_ci_hardware`), not `install_status`. See tables/alm_asset.md.
- **Cost center authority.** On a CI that has an asset, the asset's `cost_center` is authoritative and syncs to the CI. The CI's own value is what this query shows. See query 02.
- **Querying `cmdb_ci`** returns rows of every class, including non-hardware (applications, services, IP addresses). Add a `sys_class_name` filter, or use the server variant.
- **`sys_class_name` label.** With `display_value=true` you get the label only. Use `all`, or a second field, if you also need the technical name.
- **Display value of `cmdb_model`.** Its display field is `display_name` (built from manufacturer + name), not `name`.
- **Database view width.** Thirteen joined tables is a lot. The docs say performance falls as tables and rows increase and recommend `where` clauses on indexed fields. `sys_id` joins satisfy that. Return only the fields you need.

## Gaps

- `approval_group` and a "managed by group" column are mentioned in concept/table notes but are **not** in schema/cmdb_ci.json, so they are left out.
- `sys_choice` and `sys_db_object` are platform metadata tables that are **not covered in schema/**. Their column names (`name`, `element`, `value`, `label`, `language`, `inactive`; `name`, `label`) come from general platform knowledge. Verify them in your instance or warehouse.
- The stored integer values of `operational_status` (for example 1 = Operational) are not in the harvested sources. Only `install_status = 1` (Installed) is documented.
