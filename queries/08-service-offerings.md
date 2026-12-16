---
title: "Service offerings with parent business/technology service, owners, support groups and cost centers"
kind: query
release: brazil
base_table: service_offering
tags: [csdm, service_offering, cmdb_ci_service, cmdb_ci_service_business, cmdb_ci_service_technical, service_classification, ownership, support_group, cost_center]
uses:
  - service_offering.sys_id
  - service_offering.name
  - service_offering.sys_class_name
  - service_offering.parent
  - service_offering.service_classification
  - service_offering.owned_by
  - service_offering.managed_by
  - service_offering.support_group
  - service_offering.assignment_group
  - service_offering.change_control
  - service_offering.cost_center
  - service_offering.install_status
  - service_offering.operational_status
  - cmdb_ci_service.sys_id
  - cmdb_ci_service.name
  - cmdb_ci_service.sys_class_name
  - cmdb_ci_service.service_classification
  - cmdb_ci_service.owned_by
  - cmdb_ci_service.support_group
  - cmdb_ci_service.cost_center
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_rel_ci.parent
  - cmdb_rel_ci.child
  - cmdb_rel_ci.type
  - cmdb_rel_type.sys_id
  - cmdb_rel_type.name
  - sys_user.sys_id
  - sys_user.name
  - sys_user.email
  - sys_user_group.sys_id
  - sys_user_group.name
  - cmn_cost_center.sys_id
  - cmn_cost_center.name
  - cmn_cost_center.code
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - service_offering:owned_by.email
  - service_offering:cost_center.code
  - service_offering:parent.sys_id
  - service_offering:parent.sys_class_name
  - service_offering:parent.service_classification
  - service_offering:parent.owned_by
  - service_offering:parent.support_group
  - service_offering:parent.cost_center
  - service_offering:parent.cost_center.code
  - cmdb_rel_ci:type.name
  - cmdb_rel_ci:parent.sys_id
  - cmdb_rel_ci:parent.name
  - cmdb_rel_ci:parent.sys_class_name
  - cmdb_rel_ci:child.sys_id
  - cmdb_rel_ci:child.name
  - cmdb_rel_ci:child.sys_class_name
---

# Service offerings and their parent service

**TL;DR for models:** `service_offering` extends `cmdb_ci_service`. Its `parent` column (→ `cmdb_ci_service`) points at the service it belongs to: a business service (`cmdb_ci_service_business`) or a technology management service (`cmdb_ci_service_technical`), or a legacy row in `cmdb_ci_service`. Whether a row is "business" or "technical" is decided by `service_classification` (on the offering and on the service), not by the table. Owners, support group, change group (`change_control`) and cost center are inherited `cmdb_ci` reference columns, resolved on both the offering and its parent. The offering's sys_id is `ci_sys_id`.

**Confidence:**

- **`inferred`**: `service_offering.parent` (column name from general platform knowledge, see tables/service_offering.md) and `service_classification` (defined on `cmdb_ci_service`).
- **`documented`**: the people, group, cost center and status columns, all from `cmdb_ci`.
- **`inferred`**: the `cmdb_rel_ci` / `cmdb_rel_type` columns used in the optional hop to service instances.

## REST Table API

### 1. Offerings with their own and their parent's ownership

```text
install_status=1^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/service_offering?sysparm_query=install_status%3D1%5EORDERBYname&sysparm_fields=sys_id,name,service_classification,operational_status,owned_by,owned_by.email,managed_by,support_group,assignment_group,change_control,cost_center,cost_center.code,parent,parent.sys_id,parent.sys_class_name,parent.service_classification,parent.owned_by,parent.support_group,parent.cost_center,parent.cost_center.code&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0
```

```json
{ "result": [
  { "sys_id": "4e5f...", "name": "Email - Gold", "service_classification": "Business Service",
    "operational_status": "Operational",
    "owned_by": "Lena Fischer", "owned_by.email": "lena.fischer@example.com", "managed_by": "Tom Berg",
    "support_group": "Messaging Support", "assignment_group": "Messaging Support",
    "change_control": "Messaging CAB", "cost_center": "Workplace Services", "cost_center.code": "CC-5200",
    "parent": "Email", "parent.sys_id": "1a2b...", "parent.sys_class_name": "Business Service",
    "parent.service_classification": "Business Service", "parent.owned_by": "Lena Fischer",
    "parent.support_group": "Messaging Support", "parent.cost_center": "Workplace Services",
    "parent.cost_center.code": "CC-5200" } ] }
```

- `parent.sys_class_name` with display values shows the class label ("Business Service" / "Technology Management Service" / "Service"). Use `sysparm_display_value=all` to also get `cmdb_ci_service_business` / `cmdb_ci_service_technical`.
- `parent.sys_id` keeps the parent service's GUID while the rest are labels.

Only offerings of business services (filter on the parent's class value):

```text
parent.sys_class_name=cmdb_ci_service_business^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/service_offering?sysparm_query=parent.sys_class_name%3Dcmdb_ci_service_business%5EORDERBYname&sysparm_fields=sys_id,name,owned_by,support_group,cost_center,parent,parent.sys_id&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Do not filter on the `service_classification` label. Its stored values are not in the harvested sources. Read one record with `display_value=all` to learn the values on your instance.

### 2. Optional: offering → service instances (relationships)

Business service offerings `Depends on::Used by` service instances. Technology management offerings `Contains::Contained by` service instances or dynamic CI groups. The offering is the parent in both.

```text
parent.sys_class_name=service_offering^type.nameINDepends on::Used by,Contains::Contained by
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_rel_ci?sysparm_query=parent.sys_class_name%3Dservice_offering%5Etype.nameINDepends%20on%3A%3AUsed%20by%2CContains%3A%3AContained%20by&sysparm_fields=type.name,parent.sys_id,parent.name,child.sys_id,child.name,child.sys_class_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000&sysparm_offset=0
```

Continue down the chain with query 06 (service instance → application → server).

## Database view (sys_db_view)

View `u_service_offering_v`.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `service_offering` | `ci` | *(blank)* | — |
| 200 | `cmdb_ci_service` | `ps` | `ci_parent=ps_sys_id` | true |
| 300 | `sys_user` | `own` | `ci_owned_by=own_sys_id` | true |
| 310 | `sys_user_group` | `sg` | `ci_support_group=sg_sys_id` | true |
| 320 | `sys_user_group` | `chg` | `ci_change_control=chg_sys_id` | true |
| 330 | `cmn_cost_center` | `cc` | `ci_cost_center=cc_sys_id` | true |
| 400 | `sys_user` | `pown` | `ps_owned_by=pown_sys_id` | true |
| 410 | `sys_user_group` | `psg` | `ps_support_group=psg_sys_id` | true |
| 420 | `cmn_cost_center` | `pcc` | `ps_cost_center=pcc_sys_id` | true |

Fields:

- Offering: `ci_sys_id`, `ci_name`, `ci_service_classification`, `ci_install_status`, `own_name`, `own_email`, `sg_name`, `chg_name`, `cc_code`, `cc_name`.
- Parent service: `ps_sys_id`, `ps_name`, `ps_sys_class_name`, `ps_service_classification`, `pown_name`, `psg_name`, `pcc_code`, `pcc_name`.

```http
GET https://<instance>.service-now.com/api/now/table/u_service_offering_v?sysparm_query=ci_install_status%3D1%5EORDERBYps_name&sysparm_fields=ci_sys_id,ci_name,ci_service_classification,own_name,sg_name,chg_name,cc_code,cc_name,ps_sys_id,ps_name,ps_sys_class_name,ps_service_classification,pown_name,psg_name,pcc_code&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

`ci_service_classification`, `ps_service_classification` and `ps_sys_class_name` are raw values in the view. `sysparm_display_value=true` returns their labels.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/08-service-offerings.md](mssql/08-service-offerings.md), which has complete T-SQL statements.

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
)
SELECT
  so.sys_id                    AS ci_sys_id,
  so.name                      AS offering_name,
  so.service_classification    AS offering_classification_value,
  so_cl.label                  AS offering_classification_label,
  own.name                     AS offering_owner,
  own.email                    AS offering_owner_email,
  mgr.name                     AS offering_managed_by,
  sg.name                      AS offering_support_group,
  ag.name                      AS offering_assignment_group,
  chg.name                     AS offering_change_group,
  cc.code                      AS offering_cost_center_code,
  cc.name                      AS offering_cost_center_name,
  ps.sys_id                    AS parent_service_sys_id,
  ps.name                      AS parent_service_name,
  ps.sys_class_name            AS parent_service_class,
  ps_cls.label                 AS parent_service_class_label,
  ps_cl.label                  AS parent_service_classification_label,
  pown.name                    AS parent_service_owner,
  psg.name                     AS parent_service_support_group,
  pcc.code                     AS parent_service_cost_center_code
FROM service_offering so
LEFT JOIN sys_user        own    ON own.sys_id   = so.owned_by
LEFT JOIN sys_user        mgr    ON mgr.sys_id   = so.managed_by
LEFT JOIN sys_user_group  sg     ON sg.sys_id    = so.support_group
LEFT JOIN sys_user_group  ag     ON ag.sys_id    = so.assignment_group
LEFT JOIN sys_user_group  chg    ON chg.sys_id   = so.change_control
LEFT JOIN cmn_cost_center cc     ON cc.sys_id    = so.cost_center
LEFT JOIN cmdb_ci_service ps     ON ps.sys_id    = so.parent
LEFT JOIN sys_db_object   ps_cls ON ps_cls.name  = ps.sys_class_name
LEFT JOIN sys_user        pown   ON pown.sys_id  = ps.owned_by
LEFT JOIN sys_user_group  psg    ON psg.sys_id   = ps.support_group
LEFT JOIN cmn_cost_center pcc    ON pcc.sys_id   = ps.cost_center
-- service_classification is defined on cmdb_ci_service; its choice list is stored under that table
LEFT JOIN choice_en so_cl ON so_cl.name = 'cmdb_ci_service' AND so_cl.element = 'service_classification'
                         AND so_cl.value = so.service_classification
LEFT JOIN choice_en ps_cl ON ps_cl.name = 'cmdb_ci_service' AND ps_cl.element = 'service_classification'
                         AND ps_cl.value = ps.service_classification
WHERE so.install_status = 1
ORDER BY ps.name, so.name;
```

Choice lists can be overridden per class (`name = 'service_offering'` or `'cmdb_ci_service_business'`). Add a class-level join and `COALESCE` as in query 01 if your instance does that. For other languages change `language`.

Optional hop to service instances:

```sql
SELECT so.sys_id AS ci_sys_id, so.name AS offering_name, t.name AS rel_type,
       si.sys_id AS service_instance_sys_id, si.name AS service_instance_name, si.sys_class_name AS service_instance_class
FROM service_offering so
JOIN cmdb_rel_ci r    ON r.parent = so.sys_id
JOIN cmdb_rel_type t  ON t.sys_id = r.type AND t.name IN ('Depends on::Used by', 'Contains::Contained by')
JOIN cmdb_ci si       ON si.sys_id = r.child;
```

### Replicator notes

- `service_offering` rows also appear in `cmdb_ci` and `cmdb_ci_service` (base tables) in replicas that keep the class hierarchy. Do not count offerings twice when you union service tables.
- `cmdb_ci_service` must include subclass rows (business and technical services) for the `ps` join to resolve. Otherwise join `cmdb_ci` for the parent.
- `dv_parent`, `dv_support_group` and similar columns (if present) give names directly. `dv_service_classification` gives the label.
- `{link, value}` JSON references: extract `value` first.

## Notes / pitfalls

- **Business vs technical** is `service_classification`, not the table. Legacy business services may still sit in `cmdb_ci_service`.
- **Querying `cmdb_ci_service`** also returns offerings and service instances, because both are subclasses. Restrict by `sys_class_name` when you list "services".
- **Change group.** `change_control` (label "Change Group") is the change approval group. Docs call it "change approval group" for offerings.
- **Catalog items** link to one business service offering. Commitments and subscriptions are separate tables, not covered here.

## Gaps

- `service_offering.parent` is `inferred` (the docs describe a reference to the parent service without naming the column).
- Offering-specific columns (for example service commitments, subscription, "price" or "vendor" for offerings) are not in schema/service_offering.json. Only `parent` is listed as its own column.
- The stored values of `service_classification` are not in the harvested sources, so the examples filter on the parent class instead.
- `sys_choice` / `sys_db_object` are not covered in schema/.
