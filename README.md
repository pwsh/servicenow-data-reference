---
title: ServiceNow data reference (Brazil) — start here
kind: index
release: brazil
---

# ServiceNow data reference — Brazil release

An LLM-oriented reference to the ServiceNow tables behind **configuration items (CIs), people, groups, cost centers and org data**. ServiceNow tables are deep inheritance trees full of reference fields that store opaque `sys_id`s. This repo tells a model which table holds what, how references resolve to human-readable **display values**, and how to write queries that return labels but keep the CI `sys_id` as the key.

- **Release:** Brazil. Each future release lives on its own git branch (`brazil`, then the next release's name).
- **Language:** English. See [concepts/localization-notes.md](concepts/localization-notes.md) for other locales.
- **Scope:** CMDB CIs (core hardware/server tree, network gear, load balancers, VMs, applications, business applications, services, relationships), `sys_user`, groups and membership, `cmn_cost_center`, departments, locations, companies, business units, and the asset records linked to CIs. **Tasks:** `task`, incidents, changes (and change tasks), requests (`sc_request` → `sc_req_item` → `sc_task`), problems (`problem`, `problem_task`, `incident_task`, known-error articles in `kb_knowledge`), their links to CIs (`task_ci`, `task_cmdb_ci_service`, …), worklogs (`sys_journal_field`), audit and attachments, approvals and SLAs. **Store apps** (only where installed): vulnerability response, configuration compliance, security incidents, business impact analysis, GRC (policies, controls, risks, issues, audits, third-party risk), customer service cases, field service work orders, HR cases and profiles, and Performance Analytics indicators and scores. Not covered: forms, UI, workflows. See [ROADMAP.md](ROADMAP.md).

## How a model should use this repo

1. **Find the table.** Use [llms.txt](llms.txt) (index by group) or [graph/class-hierarchy.md](graph/class-hierarchy.md). Each `tables/<table>.md` is self-contained, with YAML front matter for filtering (`table`, `extends`, `group`, `release`).
2. **Find the columns.** `tables/<table>.md` lists the table's own columns, then inherited ones. [schema/](schema/) has the same information as JSON, with `defined_on` for each column.
3. **Resolve references.** A reference column holds a `sys_id`. Its target table's **display field** gives the label (for example `owned_by` → `sys_user.name`). Each table page lists its outgoing references and what to display them with. To find every column that points at a given table (for example everything that references `cmn_cost_center`), use [graph/references-by-target.md](graph/references-by-target.md).
4. **Write the query.** Start from the examples in [queries/](queries/). Each is given three ways: REST Table API (`sysparm_display_value`), database view (`sys_db_view`), and warehouse SQL (ANSI, sys_id joins). For Microsoft SQL Server, use the T-SQL versions in [queries/mssql/](queries/mssql/README.md).
5. **Check plugins** when a table or column is tagged `plugin: X`: [plugins/](plugins/README.md) has one page per plugin install. Each page says what the plugin is for, which tables and columns it added, what the data means and who writes it. Plugin structure exists only where that plugin is installed.
6. **Check concepts** when unsure about field types, display values, inheritance, relationships or query syntax: [concepts/](concepts/).

## Question → where to look

| If the question is about… | Read first | Then |
|---|---|---|
| Owner, manager, support group, cost center, location of CIs | [queries/01](queries/01-ci-ownership-and-cost-center.md) | [tables/cmdb_ci.md](tables/cmdb_ci.md) |
| A specific class (Linux server, switch, VM, database…) | [graph/class-hierarchy.md](graph/class-hierarchy.md) → `tables/<class>.md` | [queries/01](queries/01-ci-ownership-and-cost-center.md): swap the table, or filter `sys_class_name` |
| Everything charged to a cost center; asset vs CI cost center | [queries/02](queries/02-cost-center-rollup.md) | [tables/alm_asset.md](tables/alm_asset.md), [tables/cmn_cost_center.md](tables/cmn_cost_center.md) |
| Group members, group managers, what a group supports | [queries/03](queries/03-group-membership.md) | [tables/sys_user_grmember.md](tables/sys_user_grmember.md) |
| What a person owns or is assigned (CIs and assets) | [queries/04](queries/04-user-assets-and-cis.md) | [tables/sys_user.md](tables/sys_user.md) |
| What a group supports, manages or holds through its members | [queries/25](queries/25-group-cis-and-assets.md) | [tables/sys_user_group.md](tables/sys_user_group.md) |
| Everything under a manager and their reporting line | [queries/26](queries/26-manager-org-cis-and-assets.md) | [tables/sys_user.md](tables/sys_user.md) |
| Every CI and asset of a cost center and its children | [queries/27](queries/27-cost-center-cis-and-assets.md) | [tables/cmn_cost_center.md](tables/cmn_cost_center.md) |
| Who is responsible and who is accountable (user, payer, business unit) | [queries/28](queries/28-accountability-and-ownership.md) | [tables/business_unit.md](tables/business_unit.md) |
| Is a CI or asset retired or inactive | [concepts/cmdb-identification-and-lifecycle.md](concepts/cmdb-identification-and-lifecycle.md#one-status-rule-for-reports) | [queries/04](queries/04-user-assets-and-cis.md) |
| What is related to a server (both directions) | [queries/05](queries/05-server-relationships.md) | [concepts/cmdb-relationships.md](concepts/cmdb-relationships.md) |
| Business app → down to infrastructure | [queries/06](queries/06-business-app-to-infrastructure.md) | [concepts/csdm-overview.md](concepts/csdm-overview.md) |
| What depends on this server / CI (upward impact) | [queries/09](queries/09-impact-upward-from-ci.md) | [concepts/cmdb-relationships.md](concepts/cmdb-relationships.md) |
| Load balancers, VIPs, pools, members | [queries/07](queries/07-load-balancer-topology.md) | [tables/cmdb_ci_lb_service.md](tables/cmdb_ci_lb_service.md) |
| Which business unit owns a load balancer endpoint, and its backend servers | [queries/30](queries/30-load-balancer-endpoint-business-units.md) | [tables/cmdb_ci_lb_service.md](tables/cmdb_ci_lb_service.md) |
| Service offerings and business or technical services | [queries/08](queries/08-service-offerings.md) | [concepts/csdm-overview.md](concepts/csdm-overview.md) |
| Choice labels, class labels, column labels, other languages | [concepts/localization-notes.md](concepts/localization-notes.md) | [tables/sys_choice.md](tables/sys_choice.md), [tables/sys_documentation.md](tables/sys_documentation.md), [tables/sys_db_object.md](tables/sys_db_object.md) |
| Status fields (install, operational, lifecycle) | [concepts/cmdb-identification-and-lifecycle.md](concepts/cmdb-identification-and-lifecycle.md) | |
| Query syntax, operators, dot-walking, REST parameters | [concepts/query-syntax.md](concepts/query-syntax.md), [concepts/rest-table-api.md](concepts/rest-table-api.md) | [concepts/database-views.md](concepts/database-views.md) |
| Incidents, changes, requests and their CIs (primary, affected, impacted services) | [queries/10](queries/10-task-with-related-cis.md) | [concepts/task-model.md](concepts/task-model.md), [concepts/task-ci-links.md](concepts/task-ci-links.md) |
| All incidents, changes and requests that touched a CI (reverse view) | [queries/11](queries/11-ci-to-tasks-reverse.md) | [concepts/task-ci-links.md](concepts/task-ci-links.md) |
| Work notes, comments, history, attachments of a task | [queries/12](queries/12-worklog-timeline.md) | [concepts/journals-and-history.md](concepts/journals-and-history.md) |
| Keyword search across descriptions, worklogs and CI names | [queries/13](queries/13-keyword-search-across-tasks.md) | [concepts/text-search.md](concepts/text-search.md) |
| Research: every ticket that mentions a device, service or error, in any text field | [queries/29](queries/29-keyword-research-all-text.md) | [tables/sc_item_option.md](tables/sc_item_option.md) |
| A request's items, catalog tasks and approvals (REQ → RITM → SCTASK) | [queries/15](queries/15-request-hierarchy.md) | [tables/sc_req_item.md](tables/sc_req_item.md) |
| Approvals and SLA breaches for tasks and CIs | [queries/14](queries/14-approvals-and-sla-for-tasks.md) | [concepts/approvals-and-slas.md](concepts/approvals-and-slas.md) |
| A problem with its incidents, fixing changes, tasks, CIs, known error | [queries/16](queries/16-problem-with-incidents-changes-cis.md) | [concepts/problem-management.md](concepts/problem-management.md) |
| Problems and known errors affecting a CI (direct or via incidents) | [queries/17](queries/17-ci-to-problems-and-known-errors.md) | [tables/problem.md](tables/problem.md) |
| Root cause chain: incident → problem → change; changes that caused incidents | [queries/18](queries/18-incident-problem-change-chain.md) | [concepts/problem-management.md](concepts/problem-management.md) |
| Open vulnerabilities on CIs, with owner, support group and remediation task | [queries/19](queries/19-vulnerable-items-with-ci-ownership.md) | [plugins/vulnerability-response.md](plugins/vulnerability-response.md) |
| Security incidents with affected CIs, users and observables | [queries/20](queries/20-security-incidents-with-cis-and-observables.md) | [plugins/security-incident-response.md](plugins/security-incident-response.md) |
| RTO, RPO and recovery tier of business applications and processes | [queries/21](queries/21-business-impact-analysis-rto-rpo.md) | [plugins/business-impact-analysis.md](plugins/business-impact-analysis.md) |
| Compliance controls and open GRC issues of a CI, with owners | [queries/22](queries/22-grc-controls-and-issues-for-ci.md) | [plugins/grc-policy-and-compliance.md](plugins/grc-policy-and-compliance.md) |
| Risks with their controls and the affected CI | [queries/23](queries/23-grc-risks-with-controls-and-ci.md) | [plugins/grc-risk-management.md](plugins/grc-risk-management.md) |
| Failed configuration (hardening) tests per server | [queries/24](queries/24-failed-configuration-tests-by-server.md) | [plugins/configuration-compliance.md](plugins/configuration-compliance.md) |
| Customer cases, accounts and contacts | [tables/sn_customerservice_case.md](tables/sn_customerservice_case.md) | [plugins/customer-service-management.md](plugins/customer-service-management.md) |
| Field service work orders and their tasks | [tables/wm_order.md](tables/wm_order.md) | [plugins/field-service-management.md](plugins/field-service-management.md) |
| HR cases, HR services, HR profiles and employee relations | [tables/sn_hr_core_case.md](tables/sn_hr_core_case.md) | [plugins/hr-service-delivery.md](plugins/hr-service-delivery.md) |
| KPI trends: indicators, scores, breakdowns, targets | [tables/pa_indicators.md](tables/pa_indicators.md), [tables/pa_scores_l1.md](tables/pa_scores_l1.md) | [plugins/performance-analytics.md](plugins/performance-analytics.md) |
| Who is on call: shifts, rosters, members, escalation | [tables/cmn_rota.md](tables/cmn_rota.md) | [plugins/on-call-scheduling.md](plugins/on-call-scheduling.md) |
| Major incidents and their communication plans | [tables/incident_alert.md](tables/incident_alert.md) | [plugins/major-incident-management.md](plugins/major-incident-management.md) |
| Outages of a CI or service, minutes lost, availability | [queries/34](queries/34-outages-by-service.md) | [tables/cmdb_ci_outage.md](tables/cmdb_ci_outage.md) |
| Applications on technology that loses support | [queries/33](queries/33-applications-on-end-of-life-technology.md) | [tables/sn_apm_tpm_discovered_technology.md](tables/sn_apm_tpm_discovered_technology.md) |
| Application scores, capabilities and end-of-life technology | [tables/cmdb_ci_business_app.md](tables/cmdb_ci_business_app.md) | [plugins/enterprise-architecture.md](plugins/enterprise-architecture.md) |
| Projects, demands, resource plans and time cards | [tables/pm_project.md](tables/pm_project.md) | [plugins/project-and-financial-management.md](plugins/project-and-financial-management.md) |
| Purchase orders and deliveries, up to the asset and its cost center | [queries/32](queries/32-purchase-order-to-asset-and-cost-center.md) | [tables/proc_po_item.md](tables/proc_po_item.md) |
| Contracts that end soon, their cost, covered assets and CIs | [queries/31](queries/31-contracts-ending-soon.md) | [tables/ast_contract.md](tables/ast_contract.md) |
| Booked costs per cost center | [tables/fm_expense_line.md](tables/fm_expense_line.md) | [tables/cmn_cost_center.md](tables/cmn_cost_center.md) |
| Licenses owned against software installed | [tables/cmdb_sam_sw_install.md](tables/cmdb_sam_sw_install.md) | [tables/alm_entitlement.md](tables/alm_entitlement.md) |
| Pipelines, commits, artifacts and their change requests | [tables/sn_devops_pipeline_execution.md](tables/sn_devops_pipeline_execution.md) | [plugins/devops-change-velocity.md](plugins/devops-change-velocity.md) |
| Certificates that expire | [tables/cmdb_ci_certificate.md](tables/cmdb_ci_certificate.md) | [plugins/certificate-inventory-and-management.md](plugins/certificate-inventory-and-management.md) |
| Firewalls, policies and rule requests | [tables/cmdb_ci_firewall_device.md](tables/cmdb_ci_firewall_device.md) | [plugins/firewall-audits-and-reporting.md](plugins/firewall-audits-and-reporting.md) |
| Survey and assessment scores | [tables/asmt_metric_result.md](tables/asmt_metric_result.md) | [tables/asmt_metric_type.md](tables/asmt_metric_type.md) |
| Which discovery source reported a CI; tags; health findings | [tables/sys_object_source.md](tables/sys_object_source.md) | [tables/cmdb_key_value.md](tables/cmdb_key_value.md), [tables/cmdb_health_result.md](tables/cmdb_health_result.md) |
| What the CSDM life-cycle switch changes | [plugins/csdm-activation.md](plugins/csdm-activation.md) | [concepts/cmdb-identification-and-lifecycle.md](concepts/cmdb-identification-and-lifecycle.md) |
| State, priority, number prefixes of task tables | [concepts/task-model.md](concepts/task-model.md) | `tables/incident.md`, `tables/change_request.md` |
| Which columns exist and whether to trust them | `schema/<table>.json` (`confidence`) | [concepts/dictionary-and-metadata-tables.md](concepts/dictionary-and-metadata-tables.md) |

## Rules of thumb

- A task's worklog is **not** on the task row. Work notes and comments are rows in `sys_journal_field`, joined on `element_id = task.sys_id` and `name = <table>`.
- A task touches CIs in up to four ways: `cmdb_ci` (primary), `task_ci` (affected), `task_cmdb_ci_service` (impacted services) and `service_offering`. Check all of them.

- Filter and join on **values and sys_ids**, and only display **labels**. Labels change with language and customization.
- Querying a parent table (`cmdb_ci`, `cmdb_ci_computer`) returns rows of every subclass. Restrict with `sys_class_name`.
- Two kinds of link connect CIs. **Reference fields** are columns on the CI (owner, support group, cost center, location). **Relationships** are rows in `cmdb_rel_ci` (runs on, depends on, member of). Check both.
- An asset (`alm_asset` / `alm_hardware`) and a CI are **separate records**, linked by `alm_asset.ci` ↔ `cmdb_ci.asset`.

## Confidence and provenance

Column lists were built from **Brazil product documentation**, then checked against the dictionary of a Brazil Patch 2 developer instance (`tools/export_instance.py` → `tools/merge_instance.py`). Every column carries a confidence level:

| Confidence | Meaning |
|---|---|
| `instance` | Verified in `sys_dictionary` of a Brazil instance: name, type, reference target and label come from it. `doc_confidence` keeps the pre-check level |
| `documented` | Named on a Brazil docs page (URL cited) |
| `crosscheck` | Confirmed only by a third-party schema listing |
| `inferred` | General platform knowledge. Verify before relying on it |

Columns with any other level carry `NOT on base instance` in the table pages (`instance_status: "absent"` in `schema/`): docs or third-party names that a base instance lacks. They may come from a plugin. Structure that only appears after activating plugins is tagged with the providing package: `plugin: CMDB CI Class Models` for the Avi, NSX and A10 classes, `Discovery and Service Mapping Patterns` for `cmdb_ci_lb_health_service`, and the Software Asset Management packages for license and software-model columns. `cmdb_ci_service_by_tags` is tagged `Service Mapping`. All of these were checked on the same instance after activating Discovery and then Service Mapping. Renamed columns keep the docs name in `former_name`. Choice lists come from the instance's `sys_choice` (English label, plus `label_de` where German differs).

**Incident ↔ problem on Brazil:** `incident.problem_id` → `problem` (label "Problem") is the primary incident → problem link, `incident.rfc` → `change_request` (label "Change Request") is the change raised to fix the incident, and `incident.caused_by` → `change_request` (label "Caused by Change") is the change that caused it. All three are verified on Brazil. They are added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them. On the checked Brazil Patch 2 instance they appeared after installing SOW ITSM Advanced Applications and its required apps; they are tagged `plugin: SOW ITSM Advanced Applications`. Their `sys_package` is "Global", so the exact providing app is not known. Incident → problem fallbacks: `problem.first_reported_by_task` (the problem's origin task) and `incident.parent` = the problem. Problem → fix change has two independent mechanisms, and neither covers the other, so read both: `problem.rfc` (single field, label "Change Request"; set by Create Normal Change on the problem), then `change_request.parent` = the problem (the problem's "Change Requests" related list; many changes). Data tests confirmed `incident.problem_id`, `incident.rfc`, `problem.rfc`, `change_request.parent` = problem, `problem.primary_known_error_article`, `kb_knowledge.source` and `incident.caused_by` (Caused by Change = CHG0040018 on INC0000014). `task_rel_task` was not on the checked instance, even after installing the ITSM apps. Queries 16–18 use all of these and name the column behind each row in `link_source`.

Docs class pages often give column **labels** rather than names. Where a name was derived from a label, it is marked `name inferred`. The authoritative check is `sys_dictionary` on your instance; [concepts/dictionary-and-metadata-tables.md](concepts/dictionary-and-metadata-tables.md) shows how to query it.

Every table, concept and query file cites the Brazil docs URLs it was built from. Fetch metadata (title, URL, release, updated date) is in `sources/manifest.json`. To keep this repo free of ServiceNow's copyrighted text, it does not include the harvested page text. Regenerate it locally into `sources/raw/` (git-ignored) with `tools/fetch_docs.py` (see below).

## Rebuilding

```bash
python -I tools/fetch_docs.py maps                      # list release maps
python -I tools/fetch_docs.py toc platcap platadm ...   # tables of contents
python -I tools/fetch_docs.py fetch sources/topic_list.txt
# curate sources/tables/*.json  (format: tools/COLUMN_FORMAT.md)
python -I tools/build.py                                # regenerate schema/, tables/, graph/, llms.txt
python -I tools/check_queries.py                        # static check of queries/ against schema/
```

Validate against an instance (read-only REST, credentials from env vars `SN_INSTANCE`, `SN_USER`, `SN_PASSWORD`):

```bash
python -I tools/export_instance.py      # -> sources/instance/ (dictionary, labels, choices, row counts)
python -I tools/compare_instance.py     # -> sources/instance/compare_report.md
python -I tools/merge_instance.py       # updates sources/tables/*.json; review the git diff, then build
```

After activating plugins, export to a separate folder. Then merge against the base export, so plugin structure is tagged (`plugin: Discovery`) instead of passing for base platform:

```bash
python -I tools/export_instance.py --languages en,de --subclasses --counts --out sources/instance-discovery
python -I tools/merge_instance.py --instance-dir sources/instance-discovery --base-dir sources/instance-base --plugin-label Discovery
```

The ITSM applications pass used the same pattern:

```bash
python -I tools/merge_instance.py --instance-dir sources/instance-itsm --base-dir sources/instance-base --plugin-label "SOW ITSM Advanced Applications"
```

The export only reads curated tables, their ancestors and subclasses. A plugin's own tables (for example `sn_si_*`) need `--prefix`. `--catalog` writes an instance-wide inventory of tables, packages, plugins and store apps (metadata only), so two catalogs can be diffed to see everything an install added:

```bash
python -I tools/export_instance.py --catalog --out sources/instance-sir
python -I tools/export_instance.py --languages en,de --subclasses --counts --prefix sn_vul_,sn_sec_,sn_si_,sn_ti_,sn_bia_,sn_bcm_,sn_grc_,sn_doc_ --out sources/instance-apps
```

To rebuild the whole setup on a new developer instance, follow [SETUP.md](SETUP.md).

`tools/install_apps.py` lists and installs plugins and store apps on a developer instance through the CI/CD API, with demo data if wanted. It uses the same environment variables. Unlike the export, it changes the instance, so it only prints the plan unless `--yes` is given. The user needs the `admin` or `sn_cicd.sys_ci_automation` role. Choose demo data at the first install: the API refuses an app that is already at the requested version, so demo data cannot be added later this way. Listing and that refusal are confirmed on a developer instance; a successful install has only been tested against a simulated server:

```
python -I tools/install_apps.py --list grc                                                # what can be installed
python -I tools/install_apps.py --install com.snc.grc_policy_dep,sn_risk --demo-data        # plan only
python -I tools/install_apps.py --install com.snc.grc_policy_dep,sn_risk --demo-data --yes  # install and wait
python -I tools/install_apps.py --rows sn_risk                                             # row counts, to see what demo data added
```

`tools/grant_roles.py` gives the export user the admin roles of installed apps, so that exports can read more tables. It also changes the instance and only prints the plan unless `--yes` is given: `python -I tools/grant_roles.py --match sn_hr,sn_si`.

`tools/plugin_inventory.py` compares the per-install exports in order and writes `sources/plugins/inventory.json` (what each install added). A `--prefix` export is not compared with the previous snapshot; its tables are listed by owning package under `app_tables` and rendered to `plugins/<slug>-catalog.md`. Plugin descriptions live in `sources/plugins/<slug>.json` ([format](tools/PLUGIN_FORMAT.md)); `tools/build.py` renders them to `plugins/`.

After changing SQL in `queries/*.md`, run `python -I tools/build_mssql.py` to regenerate the T-SQL versions, then `tools/build.py`. `--check` only reports whether they are out of date.

For a new release, branch off, set `RELEASE` in `tools/fetch_docs.py` and `tools/build.py`, re-run the fetch, and diff `sources/raw/`.

## Licensing note

ServiceNow documentation is copyrighted by ServiceNow. This repository holds only original summaries, structured metadata (table and column names, types, references) and links to the official docs. Harvested page text stays local in `sources/raw/`, which is git-ignored. ServiceNow is a trademark of ServiceNow, Inc. This project is not affiliated with or endorsed by ServiceNow.
