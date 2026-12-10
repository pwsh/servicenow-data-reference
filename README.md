---
title: ServiceNow data reference (Brazil) — start here
kind: index
release: brazil
---

# ServiceNow data reference — Brazil release

An LLM-oriented reference to the ServiceNow tables behind **configuration items (CIs), people, groups, cost centers and org data**. ServiceNow tables are deep inheritance trees full of reference fields that store opaque `sys_id`s. This repo tells a model which table holds what, how references resolve to human-readable **display values**, and how to write queries that return labels but keep the CI `sys_id` as the key.

- **Release:** Brazil. Each future release lives on its own git branch (`brazil`, then the next release's name).
- **Language:** English. See [concepts/localization-notes.md](concepts/localization-notes.md) for other locales.
- **Scope:** CMDB CIs (core hardware/server tree, network gear, load balancers, VMs, applications, business applications, services, relationships), `sys_user`, groups and membership, `cmn_cost_center`, departments, locations, companies, business units, and the asset records linked to CIs. Not covered: forms, UI, workflows, tasks. Tasks are planned in [ROADMAP.md](ROADMAP.md).

## How a model should use this repo

1. **Find the table.** Use [llms.txt](llms.txt) (index by group) or [graph/class-hierarchy.md](graph/class-hierarchy.md). Each `tables/<table>.md` is self-contained, with YAML front matter for filtering (`table`, `extends`, `group`, `release`).
2. **Find the columns.** `tables/<table>.md` lists the table's own columns, then inherited ones. [schema/](schema/) has the same information as JSON, with `defined_on` for each column.
3. **Resolve references.** A reference column holds a `sys_id`. Its target table's **display field** gives the label (for example `owned_by` → `sys_user.name`). Each table page lists its outgoing references and what to display them with. To find every column that points at a given table (for example everything that references `cmn_cost_center`), use [graph/references-by-target.md](graph/references-by-target.md).
4. **Write the query.** Start from the examples in [queries/](queries/). Each is given three ways: REST Table API (`sysparm_display_value`), database view (`sys_db_view`), and warehouse SQL (ANSI, sys_id joins).
5. **Check concepts** when unsure about field types, display values, inheritance, relationships or query syntax: [concepts/](concepts/).

## Question → where to look

| If the question is about… | Read first | Then |
|---|---|---|
| Owner, manager, support group, cost center, location of CIs | [queries/01](queries/01-ci-ownership-and-cost-center.md) | [tables/cmdb_ci.md](tables/cmdb_ci.md) |
| A specific class (Linux server, switch, VM, database…) | [graph/class-hierarchy.md](graph/class-hierarchy.md) → `tables/<class>.md` | [queries/01](queries/01-ci-ownership-and-cost-center.md): swap the table, or filter `sys_class_name` |
| Everything charged to a cost center; asset vs CI cost center | [queries/02](queries/02-cost-center-rollup.md) | [tables/alm_asset.md](tables/alm_asset.md), [tables/cmn_cost_center.md](tables/cmn_cost_center.md) |
| Group members, group managers, what a group supports | [queries/03](queries/03-group-membership.md) | [tables/sys_user_grmember.md](tables/sys_user_grmember.md) |
| What a person owns or is assigned (CIs and assets) | [queries/04](queries/04-user-assets-and-cis.md) | [tables/sys_user.md](tables/sys_user.md) |
| What is related to a server (both directions) | [queries/05](queries/05-server-relationships.md) | [concepts/cmdb-relationships.md](concepts/cmdb-relationships.md) |
| Business app → down to infrastructure | [queries/06](queries/06-business-app-to-infrastructure.md) | [concepts/csdm-overview.md](concepts/csdm-overview.md) |
| What depends on this server / CI (upward impact) | [queries/09](queries/09-impact-upward-from-ci.md) | [concepts/cmdb-relationships.md](concepts/cmdb-relationships.md) |
| Load balancers, VIPs, pools, members | [queries/07](queries/07-load-balancer-topology.md) | [tables/cmdb_ci_lb_service.md](tables/cmdb_ci_lb_service.md) |
| Service offerings and business or technical services | [queries/08](queries/08-service-offerings.md) | [concepts/csdm-overview.md](concepts/csdm-overview.md) |
| Choice labels, class labels, column labels, other languages | [concepts/localization-notes.md](concepts/localization-notes.md) | [tables/sys_choice.md](tables/sys_choice.md), [tables/sys_documentation.md](tables/sys_documentation.md), [tables/sys_db_object.md](tables/sys_db_object.md) |
| Status fields (install, operational, lifecycle) | [concepts/cmdb-identification-and-lifecycle.md](concepts/cmdb-identification-and-lifecycle.md) | |
| Query syntax, operators, dot-walking, REST parameters | [concepts/query-syntax.md](concepts/query-syntax.md), [concepts/rest-table-api.md](concepts/rest-table-api.md) | [concepts/database-views.md](concepts/database-views.md) |
| Which columns exist and whether to trust them | `schema/<table>.json` (`confidence`) | [concepts/dictionary-and-metadata-tables.md](concepts/dictionary-and-metadata-tables.md) |

## Rules of thumb

- Filter and join on **values and sys_ids**, and only display **labels**. Labels change with language and customization.
- Querying a parent table (`cmdb_ci`, `cmdb_ci_computer`) returns rows of every subclass. Restrict with `sys_class_name`.
- Two kinds of link connect CIs. **Reference fields** are columns on the CI (owner, support group, cost center, location). **Relationships** are rows in `cmdb_rel_ci` (runs on, depends on, member of). Check both.
- An asset (`alm_asset` / `alm_hardware`) and a CI are **separate records**, linked by `alm_asset.ci` ↔ `cmdb_ci.asset`.

## Confidence and provenance

Column lists are built from **Brazil product documentation**, not from a live instance's dictionary. Every column carries a confidence level:

| Confidence | Meaning |
|---|---|
| `documented` | Named on a Brazil docs page (URL cited) |
| `crosscheck` | Confirmed only by a third-party schema listing |
| `inferred` | General platform knowledge. Verify before relying on it |

Docs class pages often give column **labels** rather than names. Where a name was derived from a label, it is marked `name inferred`. The authoritative check is `sys_dictionary` on your instance; [concepts/dictionary-and-metadata-tables.md](concepts/dictionary-and-metadata-tables.md) shows how to query it.

Every table, concept and query file cites the Brazil docs URLs it was built from. Fetch metadata (title, URL, release, updated date) is in `sources/manifest.json`. To keep this repo free of ServiceNow's copyrighted text, it does not include the harvested page text. Regenerate it locally into `sources/raw/` (git-ignored) with `tools/fetch_docs.py` (see below).

## Rebuilding

```bash
python -I tools/fetch_docs.py maps                      # list release maps
python -I tools/fetch_docs.py toc platcap platadm ...   # tables of contents
python -I tools/fetch_docs.py fetch sources/topic_list.txt
# curate sources/tables/*.json  (format: tools/COLUMN_FORMAT.md)
python -I tools/build.py                                # regenerate schema/, tables/, graph/, llms.txt
```

For a new release, branch off, set `RELEASE` in `tools/fetch_docs.py` and `tools/build.py`, re-run the fetch, and diff `sources/raw/`.

## Licensing note

ServiceNow documentation is copyrighted by ServiceNow. This repository holds only original summaries, structured metadata (table and column names, types, references) and links to the official docs. Harvested page text stays local in `sources/raw/`, which is git-ignored. ServiceNow is a trademark of ServiceNow, Inc. This project is not affiliated with or endorsed by ServiceNow.
