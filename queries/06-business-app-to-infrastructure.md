---
title: "Business application → service instance → application → server, with owners, support groups and cost centers per level"
kind: query
release: brazil
base_table: cmdb_ci_business_app
tags: [csdm, cmdb_ci_business_app, cmdb_ci_service_auto, cmdb_ci_appl, cmdb_ci_server, cmdb_rel_ci, uses, consumes, depends-on, runs-on, ownership]
uses:
  - cmdb_ci_business_app.sys_id
  - cmdb_ci_business_app.name
  - cmdb_ci_business_app.number
  - cmdb_ci_business_app.business_unit
  - cmdb_ci_business_app.owned_by
  - cmdb_ci_business_app.managed_by
  - cmdb_ci_business_app.support_group
  - cmdb_ci_business_app.cost_center
  - cmdb_ci_business_app.install_status
  - cmdb_ci_service_auto.sys_id
  - cmdb_ci_service_auto.name
  - cmdb_ci_service_auto.sys_class_name
  - cmdb_ci_service_auto.owned_by
  - cmdb_ci_service_auto.support_group
  - cmdb_ci_service_auto.cost_center
  - cmdb_ci_appl.sys_id
  - cmdb_ci_appl.name
  - cmdb_ci_appl.sys_class_name
  - cmdb_ci_appl.version
  - cmdb_ci_appl.owned_by
  - cmdb_ci_appl.support_group
  - cmdb_ci_appl.cost_center
  - cmdb_ci_server.sys_id
  - cmdb_ci_server.name
  - cmdb_ci_server.sys_class_name
  - cmdb_ci_server.owned_by
  - cmdb_ci_server.support_group
  - cmdb_ci_server.cost_center
  - cmdb_ci.sys_id
  - cmdb_ci.sys_class_name
  - cmdb_ci.owned_by
  - cmdb_ci.support_group
  - cmdb_ci.cost_center
  - cmdb_ci.name
  - cmdb_rel_ci.parent
  - cmdb_rel_ci.child
  - cmdb_rel_ci.type
  - cmdb_rel_type.sys_id
  - cmdb_rel_type.name
  - business_unit.sys_id
  - business_unit.name
  - sys_user.sys_id
  - sys_user.name
  - sys_user_group.sys_id
  - sys_user_group.name
  - cmn_cost_center.sys_id
  - cmn_cost_center.name
  - cmn_cost_center.code
  - svc_ci_assoc.service_id
  - svc_ci_assoc.ci_id
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - cmdb_ci_business_app:cost_center.code
  - cmdb_rel_ci:type.name
  - cmdb_rel_ci:parent.sys_id
  - cmdb_rel_ci:parent.name
  - cmdb_rel_ci:parent.sys_class_name
  - cmdb_rel_ci:child.sys_id
  - cmdb_rel_ci:child.name
  - cmdb_rel_ci:child.sys_class_name
  - cmdb_rel_ci:child.owned_by
  - cmdb_rel_ci:child.support_group
  - cmdb_rel_ci:child.cost_center
  - cmdb_rel_ci:child.cost_center.code
---

# Business application to infrastructure (CSDM chain)

**TL;DR for models:** Follow three `cmdb_rel_ci` hops downward from a business application (`cmdb_ci_business_app`): **(1)** to a service instance (`cmdb_ci_service_auto` or a subclass) via `Uses::Used by` (CSDM v5) or `Consumes::Consumed by` (earlier CSDM / Enterprise Architecture Workspace), business app = parent; **(2)** to an application (`cmdb_ci_appl` or a subclass) via `Depends on::Used by`, service instance = parent; **(3)** to a server via `Runs on::Runs`, application = parent, server = child. At each level, owner (`owned_by`), support group (`support_group`) and cost center (`cost_center`) are reference columns inherited from `cmdb_ci`. The business app's sys_id is `ci_sys_id`. Every level also keeps its own sys_id.

**Confidence:**

- Level columns `owned_by`, `support_group`, `cost_center`, `name` and `install_status` are `documented` on `cmdb_ci`.
- Business-app-specific columns (`number`, `business_unit`) are **`inferred`**: the docs give form labels only.
- `cmdb_ci_appl.version` is `inferred`.
- `cmdb_rel_ci` and `cmdb_rel_type` columns are `inferred`.
- `svc_ci_assoc` columns are `inferred`.

## Relationship types and variants

| Hop | Parent | Child | Type (`cmdb_rel_type.name`) | Variants seen in docs |
|---|---|---|---|---|
| 1 | business app | service instance | `Uses::Used by` (CSDM v5) | `Consumes::Consumed by` (pre-v5, EA Workspace). Some older data uses `Depends on::Used by`. |
| 2 | service instance | application | `Depends on::Used by` | Membership may also be tracked in `svc_ci_assoc` (`service_id`, `ci_id`). Dynamic/tag-based services contain only CIs reachable through `cmdb_rel_ci`. |
| 3 | application | server | `Runs on::Runs` | App on a VM: `Runs on::Runs` to `cmdb_ci_vm_instance` / a virtual server, then `Virtualized by::Virtualizes` or `Hosted on::Hosts` to the physical host. |

Descriptor casing varies (`Used by` / `Used By`). Resolve type sys_ids once from `cmdb_rel_type` and filter on those sys_ids.

## REST Table API

Step 1: business apps with owners, support group and cost center.

```text
install_status=1^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_business_app?sysparm_query=install_status%3D1%5EORDERBYname&sysparm_fields=sys_id,name,number,business_unit,owned_by,managed_by,support_group,cost_center,cost_center.code&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0
```

Step 2: hop 1, business app → service instance, in bulk for all business apps.

```text
parent.sys_class_name=cmdb_ci_business_app^type.nameINUses::Used by,Consumes::Consumed by
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_rel_ci?sysparm_query=parent.sys_class_name%3Dcmdb_ci_business_app%5Etype.nameINUses%3A%3AUsed%20by%2CConsumes%3A%3AConsumed%20by&sysparm_fields=type.name,parent.sys_id,parent.name,child.sys_id,child.name,child.sys_class_name,child.owned_by,child.support_group,child.cost_center,child.cost_center.code&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000&sysparm_offset=0
```

Keep only rows whose `child.sys_class_name` is a service instance class: Service Instance / Mapped / Calculated / Dynamic CI Group / Tag-based (tables `cmdb_ci_service_auto`, `cmdb_ci_service_discovered`, `cmdb_ci_service_calculated`, `cmdb_ci_query_based_service`, `cmdb_ci_service_by_tags`). Use `display_value=all` if you want to compare on the technical class name instead of the label.

Step 3: hop 2, service instance → application. Pass the service instance sys_ids from step 2.

```text
parentIN<si_id_1>,<si_id_2>^type.name=Depends on::Used by
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_rel_ci?sysparm_query=parentIN3f1a...,8c2b...%5Etype.name%3DDepends%20on%3A%3AUsed%20by&sysparm_fields=type.name,parent.sys_id,parent.name,child.sys_id,child.name,child.sys_class_name,child.owned_by,child.support_group,child.cost_center,child.cost_center.code&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

A service instance also "depends on" non-application CIs (databases, load balancer services, hosts). Keep the rows whose child class is an application class (`cmdb_ci_appl` and subclasses such as Tomcat, Apache, database instances), or keep all of them, depending on the question.

Step 4: hop 3, application → server.

```text
parentIN<app_id_1>,<app_id_2>^type.name=Runs on::Runs
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_rel_ci?sysparm_query=parentIN9a7e...,b4d1...%5Etype.name%3DRuns%20on%3A%3ARuns&sysparm_fields=type.name,parent.sys_id,parent.name,child.sys_id,child.name,child.sys_class_name,child.owned_by,child.support_group,child.cost_center,child.cost_center.code&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Response row shape (same for each hop):

```json
{ "type.name": "Runs on::Runs",
  "parent.sys_id": "9a7e...", "parent.name": "Tomcat@lnx-web-01:8080",
  "child.sys_id": "0c43...", "child.name": "lnx-web-01", "child.sys_class_name": "Linux Server",
  "child.owned_by": "Jane Doe", "child.support_group": "Linux Support",
  "child.cost_center": "IT Infrastructure", "child.cost_center.code": "CC-4100" }
```

Join the hops client-side on `child.sys_id` (hop n) = `parent.sys_id` (hop n+1). Keep `IN` lists to a few hundred sys_ids per call and page with `sysparm_offset`.

## Database view (sys_db_view)

View `u_bizapp_infra_v`. It is an inner-join chain, so a business app without a full chain does not appear. Use the SQL below, or set every table from order 200 on to left join, if you need partial chains.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci_business_app` | `ci` | *(blank)* | — |
| 200 | `cmdb_rel_ci` | `r1` | `r1_parent=ci_sys_id` | false |
| 210 | `cmdb_rel_type` | `t1` | `r1_type=t1_sys_id` | false |
| 220 | `cmdb_ci_service_auto` | `si` | `r1_child=si_sys_id` | false |
| 300 | `cmdb_rel_ci` | `r2` | `r2_parent=si_sys_id` | false |
| 310 | `cmdb_rel_type` | `t2` | `r2_type=t2_sys_id` | false |
| 320 | `cmdb_ci_appl` | `ap` | `r2_child=ap_sys_id` | false |
| 400 | `cmdb_rel_ci` | `r3` | `r3_parent=ap_sys_id` | false |
| 410 | `cmdb_rel_type` | `t3` | `r3_type=t3_sys_id` | false |
| 420 | `cmdb_ci_server` | `srv` | `r3_child=srv_sys_id` | false |

Joining the child table of the right class (`cmdb_ci_service_auto`, `cmdb_ci_appl`, `cmdb_ci_server`) already restricts each hop to that class. Filter on the type names in the query against the view.

Fields:

- Keys: `ci_sys_id` (business app), `si_sys_id`, `ap_sys_id`, `srv_sys_id`.
- Names: `ci_name`, `si_name`, `ap_name`, `srv_name`.
- Types: `t1_name`, `t2_name`, `t3_name`.
- Per level: `<prefix>_owned_by`, `<prefix>_support_group`, `<prefix>_cost_center` for `ci`, `si`, `ap` and `srv`.

```text
t1_nameINUses::Used by,Consumes::Consumed by^t2_name=Depends on::Used by^t3_name=Runs on::Runs^ORDERBYci_name
```

```http
GET https://<instance>.service-now.com/api/now/table/u_bizapp_infra_v?sysparm_query=t1_nameINUses%3A%3AUsed%20by%2CConsumes%3A%3AConsumed%20by%5Et2_name%3DDepends%20on%3A%3AUsed%20by%5Et3_name%3DRuns%20on%3A%3ARuns%5EORDERBYci_name&sysparm_fields=ci_sys_id,ci_name,ci_owned_by,ci_support_group,ci_cost_center,si_sys_id,si_name,si_owned_by,si_support_group,si_cost_center,ap_sys_id,ap_name,ap_support_group,srv_sys_id,srv_name,srv_owned_by,srv_support_group,srv_cost_center&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

The view does **not** join `sys_user`, `sys_user_group` or `cmn_cost_center`. `*_owned_by`, `*_support_group` and `*_cost_center` are raw sys_ids in the view, and `sysparm_display_value=true` turns them into names. That keeps the view at 10 tables instead of 22. Add a `cmn_cost_center` join per level if you need the cost center **code**.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/06-business-app-to-infrastructure.md](mssql/06-business-app-to-infrastructure.md), which has complete T-SQL statements.

```sql
WITH rel AS (
  SELECT r.parent, r.child, t.name AS type_name
  FROM cmdb_rel_ci r
  JOIN cmdb_rel_type t ON t.sys_id = r.type
),
hop1 AS (            -- business app -> service instance
  SELECT r.parent AS ba_sys_id, r.child AS si_sys_id, r.type_name
  FROM rel r
  JOIN cmdb_ci_service_auto si ON si.sys_id = r.child
  WHERE r.type_name IN ('Uses::Used by', 'Consumes::Consumed by')
),
hop2 AS (            -- service instance -> application
  SELECT r.parent AS si_sys_id, r.child AS app_sys_id
  FROM rel r
  JOIN cmdb_ci_appl ap ON ap.sys_id = r.child
  WHERE r.type_name = 'Depends on::Used by'
),
hop3 AS (            -- application -> server
  SELECT r.parent AS app_sys_id, r.child AS srv_sys_id
  FROM rel r
  JOIN cmdb_ci_server srv ON srv.sys_id = r.child
  WHERE r.type_name = 'Runs on::Runs'
)
SELECT
  ba.sys_id            AS ci_sys_id,
  ba.name              AS business_app_name,
  ba.number            AS business_app_number,        -- inferred column
  bu.name              AS business_unit_name,         -- inferred column
  ba_own.name          AS business_app_owner,
  ba_sg.name           AS business_app_support_group,
  ba_cc.code           AS business_app_cost_center_code,
  h1.type_name         AS ba_to_si_rel_type,
  si.sys_id            AS service_instance_sys_id,
  si.name              AS service_instance_name,
  si_cls.label         AS service_instance_class_label,
  si_own.name          AS service_instance_owner,
  si_sg.name           AS service_instance_support_group,
  si_cc.code           AS service_instance_cost_center_code,
  ap.sys_id            AS application_sys_id,
  ap.name              AS application_name,
  ap_cls.label         AS application_class_label,
  ap.version           AS application_version,        -- inferred column
  ap_own.name          AS application_owner,
  ap_sg.name           AS application_support_group,
  ap_cc.code           AS application_cost_center_code,
  srv.sys_id           AS server_sys_id,
  srv.name             AS server_name,
  srv_cls.label        AS server_class_label,
  srv_own.name         AS server_owner,
  srv_sg.name          AS server_support_group,
  srv_cc.code          AS server_cost_center_code
FROM cmdb_ci_business_app ba
LEFT JOIN business_unit   bu      ON bu.sys_id      = ba.business_unit
LEFT JOIN sys_user        ba_own  ON ba_own.sys_id  = ba.owned_by
LEFT JOIN sys_user_group  ba_sg   ON ba_sg.sys_id   = ba.support_group
LEFT JOIN cmn_cost_center ba_cc   ON ba_cc.sys_id   = ba.cost_center
LEFT JOIN hop1 h1                 ON h1.ba_sys_id   = ba.sys_id
LEFT JOIN cmdb_ci_service_auto si ON si.sys_id      = h1.si_sys_id
LEFT JOIN sys_db_object   si_cls  ON si_cls.name    = si.sys_class_name
LEFT JOIN sys_user        si_own  ON si_own.sys_id  = si.owned_by
LEFT JOIN sys_user_group  si_sg   ON si_sg.sys_id   = si.support_group
LEFT JOIN cmn_cost_center si_cc   ON si_cc.sys_id   = si.cost_center
LEFT JOIN hop2 h2                 ON h2.si_sys_id   = si.sys_id
LEFT JOIN cmdb_ci_appl    ap      ON ap.sys_id      = h2.app_sys_id
LEFT JOIN sys_db_object   ap_cls  ON ap_cls.name    = ap.sys_class_name
LEFT JOIN sys_user        ap_own  ON ap_own.sys_id  = ap.owned_by
LEFT JOIN sys_user_group  ap_sg   ON ap_sg.sys_id   = ap.support_group
LEFT JOIN cmn_cost_center ap_cc   ON ap_cc.sys_id   = ap.cost_center
LEFT JOIN hop3 h3                 ON h3.app_sys_id  = ap.sys_id
LEFT JOIN cmdb_ci_server  srv     ON srv.sys_id     = h3.srv_sys_id
LEFT JOIN sys_db_object   srv_cls ON srv_cls.name   = srv.sys_class_name
LEFT JOIN sys_user        srv_own ON srv_own.sys_id = srv.owned_by
LEFT JOIN sys_user_group  srv_sg  ON srv_sg.sys_id  = srv.support_group
LEFT JOIN cmn_cost_center srv_cc  ON srv_cc.sys_id  = srv.cost_center
WHERE ba.install_status = 1
ORDER BY ba.name, si.name, ap.name, srv.name;
```

Variants:

- **Apps on VMs or other hosts:** in `hop3`, replace `JOIN cmdb_ci_server` with `JOIN cmdb_ci c ON c.sys_id = r.child`, then report `c.sys_class_name`. Add a hop from VM to host (`Virtualized by::Virtualizes` or `Hosted on::Hosts`, VM = parent).
- **Membership table instead of relationships for hop 2:** `SELECT a.service_id AS si_sys_id, a.ci_id AS app_sys_id FROM svc_ci_assoc a JOIN cmdb_ci_appl ap ON ap.sys_id = a.ci_id` (column names inferred).
- **Case-insensitive type match:** `UPPER(t.name) IN ('USES::USED BY', 'CONSUMES::CONSUMED BY')`.

### Replicator notes

- The query joins the class tables `cmdb_ci_service_auto`, `cmdb_ci_appl` and `cmdb_ci_server` to restrict classes. That needs each class table to contain its subclass rows (Tomcat rows in `cmdb_ci_appl`, Linux rows in `cmdb_ci_server`). If your replicator writes **only** the leaf class per row, join `cmdb_ci` instead and filter `sys_class_name` against a list of classes.
- If only `cmdb_ci` is replicated (all columns plus `sys_class_name`), use it for all four levels, with `sys_class_name` filters.
- Use `dv_owned_by` / `dv_support_group` / `dv_cost_center` when present, instead of the people, group and cost center joins.
- References as `{link, value}` JSON: extract `value` before every join.

## Notes / pitfalls

- **Fan-out.** One business app → many service instances (environments) → many applications → many servers. The result is a cartesian path list. Aggregate (`COUNT(DISTINCT srv.sys_id)`) for summaries.
- **Environment.** Service instances usually differ by environment (prod, test). The environment column is not in schema/ (see Gaps), so the class label and name are the only differentiators here.
- **Business app vs application.** `cmdb_ci_business_app` is the portfolio record. `cmdb_ci_appl` is discovered running software. Do not mix them up.
- **Direction.** All three hops have the upper-level CI as **parent**. If a hop returns nothing, check for rows stored the other way round (`child = <upper CI>`), which come from imports or non-compliant data.
- **Ownership on each level** is independent: the server owner is usually infrastructure, the business app owner a business person. Cost centers can differ per level.

## Gaps

- **Business app ownership fields** such as "IT application owner", "business owner" and "managed by group" are not in schema/cmdb_ci_business_app.json (only the inherited `owned_by`, `managed_by`, `support_group`), so they are not used. tables/cmdb_ci_business_app.md mentions `managed_by_group`, but it is not in the schema.
- **Environment** (`environment` on service instances) is not in schema/, so it is not used.
- `cmdb_ci_service_auto` has no own columns in schema/. Everything comes from `cmdb_ci` / `cmdb_ci_service`.
- `cmdb_rel_ci`, `cmdb_rel_type`, `svc_ci_assoc` columns and business-app-specific columns are all `inferred`.
- `sys_db_object` is not covered in schema/.
