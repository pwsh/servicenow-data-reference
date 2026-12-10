---
title: Table inheritance, class hierarchy and physical storage
kind: concept
release: brazil
tags: [table-extension, class-hierarchy, sys_class_name, sys_class_path, super_class, table-per-class, table-per-hierarchy, table-per-partition, flattening, storage-alias, sys_storage_alias, glomming, cmdb, task, sql, replication, INSTANCEOF]
sources:
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/table-extension-and-classes.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/t_TableHierarchyAndTheExtModel.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTableFlattening.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/storage-aliases.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/exploring-table-administration.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TableAdministration.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_SchemaMapForTables.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_GlobalDefaultFields.html
updated: September 10, 2026
---

# Table inheritance and storage

**TL;DR for models:** Tables extend other tables (`sys_db_object.super_class`). A child class has all parent columns plus its own; each record has one class stored in `sys_class_name`. Querying a parent table (e.g. `cmdb_ci`, `task`) returns rows of **all** descendant classes with the same `sys_id`. Physically, `task` uses table-per-hierarchy (one flat table) and `cmdb` uses table-per-partition; most other hierarchies (e.g. `alm_asset`) use table-per-class. On replicated SQL data the physical layout depends on the replicator — check which tables/columns actually exist.

## Logical model: classes and extension

- Child class = table that extends another; parent class = extended table; base class = parent with no parent. A table can be both.
- Tables can only be extended at creation time.
- Extending creates system fields and links the child to the parent; a record of a child class **is** a record of every ancestor class (same `sys_id`).
- Examples:

| Base / parent | Children |
|---|---|
| `task` | `incident`, `problem`, `change_request` (→ `change_request_imac`), `sc_req_item`, `sc_task` |
| `cmdb` → `cmdb_ci` | `cmdb_ci_appl`, `cmdb_ci_hardware` → `cmdb_ci_computer` → `cmdb_ci_server` → `cmdb_ci_linux_server` / `cmdb_ci_win_server`; `cmdb_ci_database` |
| `alm_asset` | `alm_hardware`, `alm_consumable`, `alm_facility`, `alm_license` |
| `ast_contract` | `ast_lease`, `ast_warranty` |

(CMDB chain beyond what the docs list: general platform knowledge — verify on instance; see cmdb-identification-and-lifecycle.md.)

## sys_class_name and sys_class_path

- `sys_class_name` (type System Class Name): on every extensible table; value = table name of the record's actual class, e.g. `incident`, `cmdb_ci_computer`.
- `sys_class_path`: used in table-per-partition hierarchies; a path of 2-char codes per level, e.g. Hardware `/!!/!D`, Computer `/!!/!D/!!`. A class's descendants share its path prefix.
- Filtering:
  - Exact class: `sys_class_name=cmdb_ci_server` (excludes subclasses such as Linux server).
  - Class and descendants: `sys_class_nameINSTANCEOFcmdb_ci_server` in encoded queries, or simply query the child table `/table/cmdb_ci_server` (general platform knowledge — verify on instance).
  - Several classes: `sys_class_nameINcmdb_ci_linux_server,cmdb_ci_win_server`.
- Reclassifying a CI changes `sys_class_name`; the `sys_id` stays the same (general platform knowledge — verify on instance).

## Querying parent vs child tables

| Query | Rows returned | Columns available |
|---|---|---|
| `GET /api/now/table/cmdb_ci` | all CIs of every class | only columns defined on `cmdb_ci` (and `cmdb`) |
| `GET /api/now/table/cmdb_ci_server` | servers + all server subclasses | `cmdb_ci` + hardware + computer + server columns |
| `GET /api/now/table/cmdb_ci_linux_server` | Linux servers only (and their subclasses) | all inherited + Linux columns |

- To read child-only columns for a mixed list, group by `sys_class_name` and re-query each class table by `sys_idIN...`.
- `extensions_only` attribute (e.g. on `task`) means no row has `sys_class_name` equal to the base table.

## Extension models (physical storage)

| Model | Physical tables | Child fields | Record replication | Used by (MySQL) |
|---|---|---|---|---|
| Table per class (default; Extension model empty/None) | one table per class | inherited from parent | each child row is **copied** to every ancestor table with the same sys_id | most tables, e.g. `alm_asset`, `ast_contract` |
| Table per hierarchy (flattened) | one table named after the root, e.g. `task` | all child columns are columns of the root table | none | `task` hierarchy |
| Table per partition (flattened) | one logical table + partitions `cmdb$par1`, `cmdb$par2`… | each class has its own field definitions in dictionary | none | `cmdb` hierarchy |

- The Extension model field on `sys_db_object` may be empty for a child even when it is flattened: a child inherits its ancestors' model (e.g. `incident` shows blank but lives physically in `task`).
- Oracle-backed instances use table-per-hierarchy/partition only if enabled by Support.
- Flattening improves query speed because no joins are needed; table-per-class queries from the top of a hierarchy require joins of all descendants.
- New tables extending `task` when `task` has more than 1 million rows use table per class, not the flat task table.

## Storage aliases and glomming (task hierarchy)

- `sys_storage_alias` maps each logical element to its physical column: `element_name` (logical), `storage_alias` (physical column), `storage_table_name` (`task` for TPH; real table for TPC), `table_name` (logical class = discriminator).
- **Glomming**: sibling elements on different child classes may share one physical column, e.g. `change_request.cab_delegate` and other classes' reference fields all stored in `task.a_ref_2`.
- Rules: two elements of the same class never share; parent and child never share; only siblings share; fields defined directly on `task` are never glommed.
- Physical query example from the docs:

```sql
SELECT a_ref_2 FROM task WHERE sys_class_name = 'change_request' AND a_ref_2 IS NOT NULL;
```

- Admins can read `sys_storage_alias` but cannot change it from the UI.

## What this means for SQL on replicated data

- **Physical instance DB is not what you query** in most integrations; replication tools (e.g. ODBC driver, data replication/streaming, third-party replicators) usually expose **one logical table per class** with logical column names (general platform knowledge — verify on instance/replicator).
- Check which layout you have:
  - Logical per-class tables: `incident` exists with its own columns; `task` also contains incidents (possibly with only task columns). Join child → parent on `sys_id` only if the child table lacks parent columns.
  - Physical TPH layout: only `task` exists; filter `sys_class_name`; child columns may appear as aliases (`a_ref_2`) — map with `sys_storage_alias`.
  - Partitioned CMDB: rows may be split across `cmdb$parN`; prefer the logical `cmdb_ci_*` views/tables the replicator exposes.
- Never double count: rows in a parent table already include child-class rows (same `sys_id`). Do not `UNION` parent and child tables.
- For counting by class: `SELECT sys_class_name, COUNT(*) FROM cmdb_ci GROUP BY sys_class_name`.
- For class-and-descendant filters in SQL without INSTANCEOF: derive the descendant class list from `sys_db_object` (recursive on `super_class`) and use `sys_class_name IN (...)`.

## Tools to see relationships

- Schema map (System Definition > Tables > Show Schema Map): colors — referenced by (red), referencing (orange), extended by (green), extending (blue).
- System dictionary filtered on `name` of each ancestor table.
- CI Class Manager for CMDB classes.

## Sources

- Table extension and classes — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/table-extension-and-classes.html
- View table extension model — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/t_TableHierarchyAndTheExtModel.html
- Table flattening — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TaskTableFlattening.html
- Storage aliases — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/storage-aliases.html
- Exploring tables — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/exploring-table-administration.html
- Table admin — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_TableAdministration.html
- View table refs and extensions — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_SchemaMapForTables.html
- Global default fields — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_GlobalDefaultFields.html
