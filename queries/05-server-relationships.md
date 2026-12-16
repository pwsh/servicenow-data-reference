---
title: "Server relationships in both directions (cmdb_rel_ci) with type, names and classes"
kind: query
release: brazil
base_table: cmdb_rel_ci
tags: [cmdb_rel_ci, cmdb_rel_type, relationships, direction, server, runs-on, owned-by, network_adapter, ip_address]
uses:
  - cmdb_rel_ci.sys_id
  - cmdb_rel_ci.parent
  - cmdb_rel_ci.child
  - cmdb_rel_ci.type
  - cmdb_rel_ci.connection_strength
  - cmdb_rel_ci.percent_outage
  - cmdb_rel_ci.port
  - cmdb_rel_type.sys_id
  - cmdb_rel_type.name
  - cmdb_rel_type.parent_descriptor
  - cmdb_rel_type.child_descriptor
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.install_status
  - cmdb_ci.support_group
  - cmdb_ci.owned_by
  - cmdb_ci_server.sys_id
  - cmdb_ci_server.name
  - cmdb_ci_server.sys_class_name
  - cmdb_ci_server.ip_address
  - cmdb_ci_server.install_status
  - cmdb_ci_network_adapter.sys_id
  - cmdb_ci_network_adapter.name
  - cmdb_ci_network_adapter.cmdb_ci
  - cmdb_ci_network_adapter.mac_address
  - cmdb_ci_network_adapter.ip_address
  - cmdb_ci_ip_address.sys_id
  - cmdb_ci_ip_address.ip_address
  - cmdb_ci_ip_address.ip_version
  - cmdb_ci_ip_address.nic
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - cmdb_rel_ci:type.name
  - cmdb_rel_ci:type.parent_descriptor
  - cmdb_rel_ci:type.child_descriptor
  - cmdb_rel_ci:parent.sys_id
  - cmdb_rel_ci:parent.name
  - cmdb_rel_ci:parent.sys_class_name
  - cmdb_rel_ci:parent.support_group
  - cmdb_rel_ci:child.sys_id
  - cmdb_rel_ci:child.name
  - cmdb_rel_ci:child.sys_class_name
  - cmdb_rel_ci:child.support_group
  - cmdb_ci_network_adapter:cmdb_ci.name
  - cmdb_ci_ip_address:nic.cmdb_ci
  - cmdb_ci_ip_address:nic.name
  - cmdb_ci_ip_address:nic.mac_address
---

# Server relationships (both directions)

**TL;DR for models:** A relationship is one `cmdb_rel_ci` row: `parent` → `cmdb_ci`, `child` → `cmdb_ci`, `type` → `cmdb_rel_type` (`name` = `"<parent descriptor>::<child descriptor>"`). A server can be on **either side**. Applications that run on it are rows with `child = server` and type `Runs on::Runs` (application = parent). Things the server owns, such as network adapters and IPs, are typically rows with `parent = server` and type `Owns::Owned by`, but the docs also show the reverse wording. Query both sides, then normalise to (server = `ci_sys_id`, related CI, phrase from the server's point of view).

**Confidence:** `cmdb_rel_ci.parent` / `.child` / `.type` and `cmdb_rel_type.name` / `.parent_descriptor` / `.child_descriptor` are all **`inferred`** in schema/. They are well-known platform names, but the docs describe the concepts, not the column names. `cmdb_ci_network_adapter.cmdb_ci` is `documented` with the name inferred from docs wording. `cmdb_ci_ip_address.nic` is `documented`.

## Direction semantics

Read a row two ways:

- Parent view: **`<parent> <parent_descriptor> <child>`**, for example "Tomcat **Runs on** lnx-web-01".
- Child view: **`<child> <child_descriptor> <parent>`**, for example "lnx-web-01 **Runs** Tomcat".

| Type (`cmdb_rel_type.name`) | Parent | Child | Server is usually… |
|---|---|---|---|
| `Runs on::Runs` | application / software | host (server, VM) | **child** |
| `Owns::Owned by` | owner (hardware) | owned CI (NIC, IP address) | **parent**. Some class pages write `Owned by::Owns`, which reverses this. |
| `Depends on::Used by` | dependent CI | dependency | either |
| `Hosted on::Hosts` | hosted element | host | child (for example a VM instance hosted on a computer) |
| `Virtualized by::Virtualizes` | guest | hypervisor host | child when the server is the ESX/Hyper-V host |
| `Members::Member of` | cluster | member node | child |

When unsure, query `parent=<id>^ORchild=<id>` and decide per row which side the server is on.

## REST Table API

Step 1: get the server's sys_id (the `ci_sys_id`).

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_server?sysparm_query=name%3Dlnx-web-01&sysparm_fields=sys_id,name,sys_class_name,ip_address,install_status&sysparm_display_value=true&sysparm_exclude_reference_link=true
```

Step 2: all relationships of the server, both sides, with names and classes dot-walked.

```text
parent=0c43ab8a1b2c3d4e5f60718293a4b5c6^ORchild=0c43ab8a1b2c3d4e5f60718293a4b5c6
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_rel_ci?sysparm_query=parent%3D0c43ab8a1b2c3d4e5f60718293a4b5c6%5EORchild%3D0c43ab8a1b2c3d4e5f60718293a4b5c6&sysparm_fields=sys_id,type,type.name,type.parent_descriptor,type.child_descriptor,parent,parent.sys_id,parent.name,parent.sys_class_name,parent.support_group,child,child.sys_id,child.name,child.sys_class_name,child.support_group&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000&sysparm_offset=0
```

- `sysparm_display_value=true` turns `parent` / `child` into CI names, `type` into the type name, and `parent.sys_class_name` into the class label.
- `parent.sys_id` / `child.sys_id` dot-walk to the referenced CI's sys_id. That keeps the GUID available even with display values on, so the client can tell which side is the server and keep `related_ci_sys_id`.
- `sys_id` in the result is the **relationship** sys_id, not a CI sys_id.

```json
{ "result": [
  { "sys_id": "9d1e...", "type": "Runs on::Runs", "type.name": "Runs on::Runs",
    "type.parent_descriptor": "Runs on", "type.child_descriptor": "Runs",
    "parent": "Tomcat@lnx-web-01:8080", "parent.sys_id": "3b7f...", "parent.name": "Tomcat@lnx-web-01:8080",
    "parent.sys_class_name": "Tomcat", "parent.support_group": "Middleware Support",
    "child": "lnx-web-01", "child.sys_id": "0c43ab8a...", "child.name": "lnx-web-01",
    "child.sys_class_name": "Linux Server", "child.support_group": "Linux Support" },
  { "sys_id": "a2c4...", "type": "Owns::Owned by", "type.name": "Owns::Owned by",
    "parent": "lnx-web-01", "parent.sys_id": "0c43ab8a...", "parent.sys_class_name": "Linux Server",
    "child": "eth0", "child.sys_id": "77e1...", "child.sys_class_name": "Network Adapter" } ] }
```

Client-side normalisation per row:

- If `child.sys_id` = server: the related CI is the parent. Phrase = "server `type.child_descriptor` parent" (lnx-web-01 **Runs** Tomcat).
- If `parent.sys_id` = server: the related CI is the child. Phrase = "server `type.parent_descriptor` child" (lnx-web-01 **Owns** eth0).

Targeted queries:

| Question | Un-encoded `sysparm_query` |
|---|---|
| Applications running on the server | `child=<server>^type.name=Runs on::Runs` |
| What the server owns (NICs, IPs) | `parent=<server>^type.nameSTARTSWITHOwns` |
| Same, reverse wording | `child=<server>^type.nameSTARTSWITHOwned by` |
| What depends on the server | `child=<server>^type.name=Depends on::Used by` |

Encoded example (apps on the server):

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_rel_ci?sysparm_query=child%3D0c43ab8a1b2c3d4e5f60718293a4b5c6%5Etype.name%3DRuns%20on%3A%3ARuns&sysparm_fields=parent,parent.sys_id,parent.name,parent.sys_class_name,parent.support_group,type&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

The type name is instance data, and its casing varies between doc pages (`Used by` / `Used By`). Prefer filtering on the `type` sys_id after one lookup in `cmdb_rel_type`.

Step 3 (reference fields, no relationship row needed): network adapters point at their CI with a reference column, and IPs point at their NIC.

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_network_adapter?sysparm_query=cmdb_ci%3D0c43ab8a1b2c3d4e5f60718293a4b5c6&sysparm_fields=sys_id,name,mac_address,ip_address,cmdb_ci,cmdb_ci.name&sysparm_display_value=true&sysparm_exclude_reference_link=true
```

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci_ip_address?sysparm_query=nic.cmdb_ci%3D0c43ab8a1b2c3d4e5f60718293a4b5c6&sysparm_fields=sys_id,ip_address,ip_version,nic,nic.name,nic.mac_address&sysparm_display_value=true&sysparm_exclude_reference_link=true
```

## Database view (sys_db_view)

A view join cannot say "parent **or** child", so use two views. Both start from the server, so the server key is `ci_sys_id`.

**`u_server_rel_as_child_v`**: rows where the server is the child (for example apps that run on it).

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci_server` | `ci` | *(blank)* | — |
| 200 | `cmdb_rel_ci` | `rel` | `rel_child=ci_sys_id` | false |
| 300 | `cmdb_rel_type` | `typ` | `rel_type=typ_sys_id` | true |
| 400 | `cmdb_ci` | `oth` | `rel_parent=oth_sys_id` | false |
| 500 | `sys_user_group` | `osg` | `oth_support_group=osg_sys_id` | true |

**`u_server_rel_as_parent_v`**: same, but `rel_parent=ci_sys_id` at order 200 and `rel_child=oth_sys_id` at order 400.

Fields: `ci_sys_id`, `ci_name`, `ci_sys_class_name`, `rel_sys_id`, `typ_name`, `typ_parent_descriptor`, `typ_child_descriptor`, `oth_sys_id` (related CI), `oth_name`, `oth_sys_class_name`, `osg_name`.

```http
GET https://<instance>.service-now.com/api/now/table/u_server_rel_as_child_v?sysparm_query=ci_name%3Dlnx-web-01%5Etyp_name%3DRuns%20on%3A%3ARuns&sysparm_fields=ci_sys_id,ci_name,typ_name,typ_child_descriptor,oth_sys_id,oth_name,oth_sys_class_name,osg_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

`oth_sys_class_name` and `ci_sys_class_name` show class labels only with `sysparm_display_value=true`. The view itself stores the table names.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/05-server-relationships.md](mssql/05-server-relationships.md), which has complete T-SQL statements.

```sql
-- Normalise every relationship to "from the CI's point of view".
WITH rel_sides AS (
  SELECT r.sys_id AS rel_sys_id, r.parent AS ci_sys_id, r.child  AS related_ci_sys_id,
         'parent' AS ci_side, t.name AS rel_type_name, t.parent_descriptor AS phrase
  FROM cmdb_rel_ci r
  LEFT JOIN cmdb_rel_type t ON t.sys_id = r.type
  UNION ALL
  SELECT r.sys_id, r.child, r.parent,
         'child', t.name, t.child_descriptor
  FROM cmdb_rel_ci r
  LEFT JOIN cmdb_rel_type t ON t.sys_id = r.type
)
SELECT
  s.sys_id              AS ci_sys_id,
  s.name                AS ci_name,
  s.sys_class_name      AS ci_class,
  scls.label            AS ci_class_label,
  rs.ci_side,                                  -- side the server is on
  rs.rel_type_name,                            -- e.g. 'Runs on::Runs'
  rs.phrase,                                   -- read: <server> <phrase> <related CI>
  o.sys_id              AS related_ci_sys_id,
  o.name                AS related_ci_name,
  o.sys_class_name      AS related_ci_class,
  ocls.label            AS related_ci_class_label,
  osg.name              AS related_support_group,
  rs.rel_sys_id
FROM cmdb_ci_server s
JOIN rel_sides rs            ON rs.ci_sys_id = s.sys_id
JOIN cmdb_ci o               ON o.sys_id     = rs.related_ci_sys_id
LEFT JOIN sys_db_object scls ON scls.name    = s.sys_class_name
LEFT JOIN sys_db_object ocls ON ocls.name    = o.sys_class_name
LEFT JOIN sys_user_group osg ON osg.sys_id   = o.support_group
WHERE s.install_status = 1
ORDER BY s.name, rs.rel_type_name, o.name;
```

Filters for the examples:

- Apps that run on the server: `rs.ci_side = 'child' AND rs.rel_type_name = 'Runs on::Runs'`.
- NICs and IPs the server owns: `o.sys_class_name IN ('cmdb_ci_network_adapter', 'cmdb_ci_ip_address') AND (rs.rel_type_name LIKE 'Owns::%' OR rs.rel_type_name LIKE 'Owned by::%')`. Read `phrase` to see the direction actually stored.

If `parent_descriptor` / `child_descriptor` are not in your extract, derive them from the name: `SUBSTRING(name FROM 1 FOR POSITION('::' IN name) - 1)` for the parent descriptor and the rest after `::` for the child descriptor.

NICs and IPs through reference columns (no relationship row needed):

```sql
SELECT
  s.sys_id          AS ci_sys_id,
  s.name            AS ci_name,
  n.sys_id          AS nic_sys_id,
  n.name            AS nic_name,
  n.mac_address,
  n.ip_address      AS nic_ip_address,
  ip.sys_id         AS ip_sys_id,
  ip.ip_address     AS ip_address,
  ip.ip_version
FROM cmdb_ci_server s
JOIN cmdb_ci_network_adapter n ON n.cmdb_ci = s.sys_id
LEFT JOIN cmdb_ci_ip_address ip ON ip.nic   = n.sys_id
ORDER BY s.name, n.name;
```

### Replicator notes

- `cmdb_rel_ci` is usually large. Replicate it fully, with `parent`, `child`, `type` as raw sys_ids, and join to `cmdb_ci`, which must contain every class for the `o` join to resolve.
- `dv_parent`, `dv_child`, `dv_type` columns (if present) give names directly but not classes. Join `cmdb_ci` for `sys_class_name`.
- Reference columns stored as `{link, value}` JSON: extract `value` first.
- Some replicators flatten per-class tables. `cmdb_ci_network_adapter.cmdb_ci` may then appear only in the adapter's own table.

## Notes / pitfalls

- **Relation qualifiers.** A qualified relationship is stored as two rows: parent → `cmdb_ci_qualifier` CI, and qualifier → child. Skip hops whose class starts with `cmdb_ci_qualifier` and continue to the next row.
- **Duplicates.** The same pair can be linked by more than one type (for example `Depends on::Used by` and `Runs on::Runs`). Group by `related_ci_sys_id` if you need distinct neighbours.
- **Deleted CIs** remove their relationship rows. In stale warehouse copies, `o` may not resolve. Keep the inner join or switch to LEFT JOIN to see orphans.
- **Load balancer appliances** are `cmdb_ci_server` subclasses (`cmdb_ci_lb`). Exclude them with `s.sys_class_name NOT LIKE 'cmdb_ci_lb%'` if you only want hosts.
- **Type labels.** Filter on `cmdb_rel_type` sys_id or exact `name`. Descriptor casing differs across pages.

## Gaps

- All `cmdb_rel_ci` and `cmdb_rel_type` columns are `inferred` (no Brazil doc page names them). Verify them with `sys_dictionary`.
- `connection_strength`, `percent_outage` and `port` on `cmdb_rel_ci` exist in schema/ (inferred) but are not used here.
- The "Owned By Configuration Item" column on `cmdb_ci_ip_address`, mentioned in concepts/cmdb-relationships.md, has no column name in schema/, so it is not used. The IP → CI path goes through `nic`.
- `sys_db_object` is not covered in schema/.
