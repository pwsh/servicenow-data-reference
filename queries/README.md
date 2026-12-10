---
title: "Example queries: labels instead of sys_ids, CI sys_id kept as key"
kind: index
release: brazil
---

# Example queries (Brazil)

Each file answers one question three ways: **REST Table API** (with `sysparm_display_value`), **database view** (`sys_db_view`), and **warehouse SQL** (ANSI, joins on `sys_id`). Every output keeps the CI's `sys_id` as the key column `ci_sys_id` and turns every other reference into a human-readable label.

## Index

| File | Question | Base table | Link type |
|---|---|---|---|
| [01-ci-ownership-and-cost-center.md](01-ci-ownership-and-cost-center.md) | Who owns, manages and supports a CI, and which cost center, department, company, location and model it has, with class and status labels. Server-only variant included. | `cmdb_ci` / `cmdb_ci_server` | reference columns |
| [02-cost-center-rollup.md](02-cost-center-rollup.md) | Cost center → manager, parent, CI and asset counts, CIs with owners, asset-vs-CI cost center authority | `cmn_cost_center` | reference columns, Aggregate API |
| [03-group-membership.md](03-group-membership.md) | Group → manager, parent, type, members with user details, and the CIs each group supports | `sys_user_group` | reference columns, `sys_user_grmember`, glide_list |
| [04-user-assets-and-cis.md](04-user-assets-and-cis.md) | One person's CIs (owned, managed, assigned, supported) and assets with linked CI | `cmdb_ci`, `alm_asset` | reference columns, asset ↔ CI link |
| [05-server-relationships.md](05-server-relationships.md) | Everything related to a server in `cmdb_rel_ci`, both directions, with phrase from the server's point of view, plus NICs and IPs | `cmdb_rel_ci` | relationships |
| [06-business-app-to-infrastructure.md](06-business-app-to-infrastructure.md) | Business app → service instance → application → server, with owner, support group and cost center per level | `cmdb_ci_business_app` | relationships (3 hops) |
| [07-load-balancer-topology.md](07-load-balancer-topology.md) | LB device → VIP → pool → pool member → backend server, with support groups | `cmdb_ci_lb_service` | reference columns first, relationship fallback, IP match |
| [08-service-offerings.md](08-service-offerings.md) | Service offering → parent business or technology service, with owners, groups, cost centers and the classification label | `service_offering` | reference column `parent` |
| [09-impact-upward-from-ci.md](09-impact-upward-from-ci.md) | Reverse of 06: from a server (or any CI) up to the applications, service instances and business apps that depend on it | `cmdb_ci_server` → `cmdb_rel_ci` | relationships (recursive / iterative) |

## Conventions

- **`ci_sys_id` is the key.** Every CI-level output has the CI's `sys_id` as `ci_sys_id`. In multi-level chains (06, 07) `ci_sys_id` is the root CI, and each lower level has its own `<level>_sys_id`. In REST, the CI's key is the `sys_id` field of the response. Rename it client-side. In views, give the CI table the variable prefix `ci` and the view exposes `ci_sys_id` itself.
- **Value vs label.** Filter, join and group on **values**: sys_ids, choice values, `user_name`, cost center `code`. Only **display** labels. Labels change with language and customization, and names are not unique.
- **REST display values.**
  - `sysparm_display_value=true` returns labels for references, choices and `sys_class_name` (class label).
  - `all` returns `{display_value, value}` per field. Use it when you need the referenced sys_id as well.
  - Dot-walking a reference to `.sys_id` (for example `parent.sys_id`) keeps a GUID even with `true`.
  - Always add `sysparm_exclude_reference_link=true`.
  - Display values come back in the API user's language, time zone and date format.
- **Database views** join only on fields (normally `sys_id`). Joined tables give you their `name` fields as plain strings. The view's **own** reference and choice columns (for example `ci_owned_by`, `ci_install_status`) still hold sys_ids and values, and need `sysparm_display_value=true`. Make every lookup join a **left join**, or rows with empty references disappear.
- **Choice labels in SQL.** Join `sys_choice` on `name = <table that defines the column>`, `element = <column>`, `value = CAST(<col> AS VARCHAR)`, `language = 'en'`, `inactive = false`. Dedupe with `MIN(label)` per (name, element, value). A class may override the list (`name = <subclass>`), so join both and use `COALESCE(class_label, base_label)` (see 01). For another language, change `language` and fall back to `'en'` (see concepts/localization-notes.md).
- **Class labels in SQL.** `LEFT JOIN sys_db_object cls ON cls.name = ci.sys_class_name`, then use `cls.label`.
- **Glide lists** (for example `sys_user_group.type`) are comma-separated sys_ids. Join with `(',' || list || ',') LIKE ('%,' || x.sys_id || ',%')`.
- **Placeholders.** `<instance>` is your instance host. sys_ids such as `62826bf0...` are examples. URLs are shown encoded (`^` = `%5E`, `=` = `%3D`, `:` = `%3A`, space = `%20`), with the un-encoded `sysparm_query` above them.
- **Paging.** Use `sysparm_limit` + `sysparm_offset` (or the `Link` header) with an `ORDERBY` in the query.

## Front matter (machine-checkable)

- `uses`: every `table.column` the file references. It is written against the table where the column is queried, so inherited columns appear under the subclass (for example `cmdb_ci_server.owned_by`). All entries exist in [schema/](../schema/), except `sys_choice.*` and `sys_db_object.*`, which are platform metadata tables not covered by schema/ (column names from general platform knowledge, see concepts/dictionary-and-metadata-tables.md).
- `rest_paths`: every dot-walked path used in `sysparm_fields` / `sysparm_query`, as `<base_table>:<path>`. Each hop is a reference column in schema/ with a target table.

## Confidence

Most columns used are `documented` or `crosscheck`. The `inferred` ones are called out in each file:

- `cmdb_rel_ci.parent` / `.child` / `.type`, and `cmdb_rel_type.name` / `.parent_descriptor` / `.child_descriptor` (05, 06, 07, 08)
- `cmdb_ci_business_app.number`, `.business_unit`, and `cmdb_ci_appl.version` (06)
- `svc_ci_assoc.service_id` / `.ci_id` (06)
- `service_offering.parent` and `service_classification` (08)

Verify them in `sys_dictionary` before production use.

## How to adapt

1. **Another class.** Replace `cmdb_ci` with the class table (for example `cmdb_ci_linux_server`). Inherited columns work unchanged. Check `tables/<class>.md` for its own columns.
2. **Another reference.** Find the column and its target in `tables/<table>.md` ("Outgoing references"). The label is the target's display field (`sys_user.name`, `cmn_cost_center.name`, `cmdb_model.display_name` ...). Add `<col>` to `sysparm_fields` (REST), one view table with `ci_<col>=<prefix>_sys_id` (view), or one `LEFT JOIN <target> x ON x.sys_id = ci.<col>` (SQL).
3. **Everything that points at a table** (for example all cost center references): see [graph/references-by-target.md](../graph/references-by-target.md).
4. **Another relationship.** Reuse the normalised `rel_sides` CTE from 05 and change the type filter. Read the direction rules in concepts/cmdb-relationships.md.
5. **Another language.** Change `language` in the `sys_choice` join. For REST, call the API as a user whose language is the target language.
6. **Your replicator.** Each file's "Replicator notes" covers per-class vs single-table layouts, `dv_<col>` display-value columns, and `{link, value}` JSON references.
