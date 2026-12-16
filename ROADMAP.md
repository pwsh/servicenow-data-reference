# Roadmap

## Done (Brazil)

### Phase 1: CIs, people, groups, cost centers
- The core `cmdb_ci` tree, applications, services and load balancers.
- `sys_user`, groups and membership, cost centers, and org tables.
- Assets and models.
- Label and metadata tables.
- Example queries 01–09.

### Phase 2: tasks and worklogs
- `task`, `incident`, `change_request`, `change_task`.
- `sc_request` → `sc_req_item` → `sc_task`, and `sc_cat_item`.
- Task-to-CI link tables: `task_ci`, `task_cmdb_ci_service`, `task_service_offering`, `task_cmdb_ci_business_app`.
- `sys_journal_field`, `sys_audit`, `sys_attachment`, `sysapproval_approver`, `task_sla`, `contract_sla`.
- Concepts: task model, task-to-CI links, journals and history, text search, approvals and SLAs.
- Queries 10–14:
  - task with its related CIs
  - CI to tasks (reverse)
  - worklog timeline
  - keyword search across descriptions, worklogs and CI names
  - approvals and SLAs

### Phase 3: problem management
- Tables: `problem`, `problem_task`, `incident_task`, `kb_knowledge` (known-error articles).
- Concept: [concepts/problem-management.md](concepts/problem-management.md).
- Queries 16–18:
  - a problem with its incidents, changes, tasks, CIs and known error
  - CI to problems and known errors
  - the incident → problem → change chain

### Instance-validated pass
- Done against a Brazil Patch 2 developer instance. New tools: `export_instance.py`, `compare_instance.py`, `merge_instance.py`.
- 1,344 columns are now `instance` confidence. The pass fixed:
  - 19 parent classes, 11 labels, 3 display fields and 5 renamed columns;
  - ~180 types and reference targets;
  - choice values (for example `problem.state` is 101–107).
- About 600 uncurated columns were added, with 12 parent and subclass tables.
- 25 docs-only columns and 8 plugin classes are flagged rather than removed.

### Discovery plugin pass
- Re-exported after activating Discovery. Its dependencies came with it: CMDB CI Class Models, Software Asset Management and Discovery patterns.
- Merged against the base export. The 7 load-balancer classes that were missing are confirmed, with their providing package. The plugin-added columns are tagged with their package.
- The incident → problem/change link columns are still absent.

### Service Mapping plugin pass
- Re-exported after activating Service Mapping and merged against the base export.
- `cmdb_ci_service_by_tags` is confirmed, created by Service Mapping. Its parent is `cmdb_ci_service_calculated`.
- Service Mapping adds only 3 tables in total. The incident link columns are still absent.

### Incident ↔ problem links
- Every column on the instance that references `problem`, `change_request`, `incident` and `task` was listed (`export_instance.py --references-to`). The checked instance had no incident → problem/change column (`incident.problem_id`, `rfc`, `caused_by`) and no `task_rel_task`. The ITSM - Foundation app (2.4.4) showed "Installation blocked" on that instance, which is the likely (unconfirmed) reason. The three columns were tagged `plugin: ITSM - Foundation (unconfirmed)` at that point (since retagged; see the ITSM applications pass).
- Queries 16–18 and the concept pages were rebuilt on `problem.first_reported_by_task`, `task.parent`, `problem.rfc` and `change_request.parent`. On the demo data, 7 of 24 problems have an origin task set, and no incident has a problem as parent.
- Queries 16–18 were then extended with `incident.problem_id`, `incident.rfc` and `incident.caused_by` as the standard ITSM links, caveated as needing ITSM - Foundation.
- Follow-up: install ITSM - Foundation, re-export, confirm the three columns (and check whether `task_rel_task` appears). **Resolved** via SOW ITSM Advanced Applications (see the next pass).

### ITSM applications pass
- Installed SOW ITSM Advanced Applications (`sn_sow_itsm_adv_ct`, 9.4.2) on the same instance. Its required apps: Major Incident Management, Problem Management, Change Management, Walk-up Experience, On-call Scheduling, and Collaboration Services for Service Operations Workspace.
- Re-exported to `sources/instance-itsm` and merged against the base export (`--plugin-label "SOW ITSM Advanced Applications"`).
- `incident.problem_id` → `problem` ("Problem"), `incident.rfc` → `change_request` ("Change Request") and `incident.caused_by` → `change_request` ("Caused by Change") now exist, confirmed in `sys_dictionary`. They are tagged `plugin: SOW ITSM Advanced Applications` with confidence `instance`. Their `sys_package` is "Global", so the providing app among those installed is not known.
- The install also added the legacy `problem.problem_state` choices: 1 Open, 2 Known Error, 3 Pending Change, 4 Closed/Resolved.
- `task_rel_task` is still absent.
- Docs and queries 16–18 now treat `incident.problem_id` as the primary incident → problem link, `incident.rfc` as the fix change and `incident.caused_by` as the causing change. The earlier links stay as secondary or fallback paths.
- Demo data: the shipped data sets no `problem_id`, `rfc` or `caused_by` on any incident.
- Related-list test: the user added 73 incidents to PRB0040001 through the problem's Incidents related list. All 73 have `problem_id` = PRB0040001 and none has `parent` = PRB0040001, so that list writes `incident.problem_id`.

#### Data tests (2026-12-14, Brazil Patch 2 PDI with the ITSM apps)
1. Problem → change. Create Normal Change on PRB0040001 created CHG0030001. It set `problem.rfc` (`rfc.numberISNOTEMPTY` returned 4 problems, including PRB0040001). It did not set `change_request.parent` (`parent.number=PRB0040001` returned 0). CHG0030001 also does not appear in the problem's "Change Requests" related list, so that list is not built on `problem.rfc`. `problem.rfc` is verified in data. The column behind the problem's "Change Requests" related list was found in test 5.
2. Incident → change. Create Normal Change on INC0008111 created CHG0030002 and set `incident.rfc`. `incident.rfc` is verified in data. `incident.caused_by` was verified separately: the user set Caused by Change = CHG0040018 on INC0000014.
3. Known error article. Create Known Error Article on PRB0040001 created KB0010001. It set `problem.primary_known_error_article`, and the article's `kb_knowledge.source` = PRB0040001. Both links are verified in data.
4. Duplicate move: not tested. Two incidents were created off another problem, but the instance would not let problems be progressed or resolved. The duplicate-move behaviour in query 16 stays "most likely".
5. Problem → change through the related list. The user added the existing CHG0030002 to PRB0040001 through the problem's "Change Requests" related list. `change_request_list` filtered on `parent.number=PRB0040001` then returned it. So that list writes `change_request.parent` = the problem, and `change_request.parent` is verified in data. Problem → change now has two verified, independent mechanisms: `problem.rfc` (single field; set by Create Normal Change) and `change_request.parent` (related list; many changes; not set by Create Normal Change). Neither covers the other, so docs and queries read both, `problem.rfc` first.
- Open follow-ups: test the duplicate move on an instance where problems can be resolved.

## Candidates for later
- `sys_history_set` / `sys_history_line` structure, once a source documents it.
- Catalog variables: `sc_item_option`, `sc_item_option_mtom`, `item_option_new`. These let search cover the answers on request forms.
- Descriptions for the ~600 columns added from the instance (they have names, types and labels only).
- Next release: a new branch from `brazil`. Set `RELEASE` in `tools/fetch_docs.py` and `tools/build.py`, re-fetch, and diff.

### Plugin pages and security/GRC dependency pass
- Installed Vulnerability Response Dependencies (`com.snc.vul_dep`), GRC: GRC Profile Dependencies (`com.snc.grc_profile_dep`) and Security Incident Response Dependencies (`com.snc.si_dep`); exported to `sources/instance-vr`, `-grc`, `-sir` and merged the GRC and SIR exports.
- The dependency plugins install prerequisites, not the VR, GRC or SIR applications. VR added nothing in scope. GRC added `planned_task` (the catalog shows `grc_profile_dep` requires `com.snc.planned_task_v2`). SIR added `sm_order`, `sm_task`, two product-model tables and plugin columns on `sys_user`, `sys_user_group`, `cmn_department`, `sys_attachment` and `sys_user_role`.
- `export_instance.py` gained `--catalog` (instance-wide tables, packages, plugins, store apps; raw files git-ignored) and `--prefix` (whole table families). `tools/plugin_inventory.py` records what each install added (`sources/plugins/inventory.json`).
- New `plugins/` pages, one per install, generated from `sources/plugins/<slug>.json` ([format](tools/PLUGIN_FORMAT.md)): purpose, dependencies, tables and columns added, what the data means and who writes it. Plugin-tagged curated columns now have descriptions. `plugins/README.md` lists recommended plugins to add next.
- Follow-ups: install the GRC Risk and Compliance applications (`sn_risk`, `sn_compliance`) and export them with `--prefix` (VR and SIR: done, see the next pass); finish the catalog's store-app part to explain how Service Management Core and Geolocation arrived with the SIR install; many Discovery class and column notes are inferred from labels.

### Vulnerability Response, Security Incident Response and BIA applications (2026-12-15)
- Installed GRC: Business Impact Analysis (`sn_bia`), Vulnerability Response (`sn_vul` 30.10.4) and Security Incident Response (`sn_si` 14.4.4). Snapshots: `sources/instance-bia`, `-vr-app`, `-sir-app`. One `--prefix` export (`sources/instance-apps`) lists 681 tables in 27 packages.
- Core tables were curated with full pages, in two new groups, `security` and `grc`. `sm_order` and `sm_task` became curated as their parents. All other tables are listed in the `plugins/<slug>-catalog.md` pages.
- Between the BIA and VR exports, 901 dictionary entries that had been inactive became active, 890 of them from CMDB CI Class Models (cause inferred from timing). 52 of them are columns in this reference; they are tagged with their package and described.
- Queries 19-21 cover vulnerable items, security incidents and impact analyses. They are checked against the schema only: the PDI has no rows in these tables.
- Follow-ups: run queries 19-21 against real or demo data; confirm which `sn_vul_entry` column is displayed; check which actions fill the single ITSM link columns on `sn_si_incident` and which fill the `sn_si_m2m_related_*` tables.

### SQL Server versions of the queries (2026-12-15)
- `tools/build_mssql.py` generates `queries/mssql/` (21 files, 46 complete T-SQL statements) from the ANSI blocks in `queries/*.md`. It checks syntax leftovers, aliases and columns. All statements also parse in Microsoft's ScriptDom parser (161.9142.1) for SQL Server 2016, 2017 and 2022. Nothing has been run on a SQL Server yet.
- Hardware Asset Management (`sn_hamp`) is not available on developer instances, so it cannot be exported with the current method.

### Installing apps with demo data (2026-12-15)
- `tools/install_apps.py` lists, installs and upgrades plugins and store apps through the CI/CD API. Reading `sys_remote_app` works on the developer instance; `sys_store_app` answers HTTP 403.
- Loading demo data into the installed `sn_risk` 23.0.3 failed: the batch ended as `Invalid` because the app was already at that version. Demo data has to be chosen at the first install. The product docs say the same and point to Now Support article KB0722909 for adding it later.
- **Demo data needed** (installed without it at first; loaded from the web interface afterwards, ticked where the row counts of `sources/instance-modules-apps` show data):
  - [x] `sn_compliance` (1,994 controls)
  - [x] `sn_risk` (626 risks, 0 before)
  - [x] `sn_vdr_risk_asmt` (135 assessments)
  - [x] `sn_vulc` (5,058 test results)
  - [x] `sn_cs_sm` (13 customer service cases; not proof for this app itself)
  - [ ] `sn_tanium_integ` (its 5 tables are still empty; not known whether it ships demo data for them)
  - [x] `sn_vul` (10,015 vulnerable items)
  - [x] `sn_bia` (20 analyses)
  - [ ] `sn_si` (reloaded, but `sn_si_incident` still counts 0)
- Follow-ups: find out why `sn_si_incident` is empty or hidden; run queries 19 and 21 on the demo data.

### GRC, Configuration Compliance, customer and field service (2026-12-15)
- Exports: `sources/instance-modules` (curated tables plus catalog) and `sources/instance-modules-apps` (2,943 tables for 88 name prefixes). A later export with more roles gave the same tables and columns. 82 tables still refuse a row count.
- 32 new curated tables: GRC entities, policies, control objectives, controls, citations, risks, issues and audits; third-party risk assessments; configuration tests, results and remediation tasks; application vulnerable items; customer cases, accounts and contacts; field service work orders and tasks; and their parent tables.
- 12 new plugin pages. AI Control Tower, project and financial management, Smart Assessments and the Service Graph connectors have a page and a table list, but no full table pages. Search index, staging and workspace layout tables are left out.
- Queries 22-24: controls and open issues of a CI, risks with controls and CI, failed configuration tests by server. Checked against the schema only, like their T-SQL versions.
- **Before merging again**, note these hand corrections, which `merge_instance.py` would overwrite: `sys_user.on_schedule` stays tagged Service Management Core, `task.skills` stays tagged Skills Management, and the 16 `cmdb_ci.discovery_source` choices from "unnamed package" are tagged Service Graph Connectors.
- Follow-ups: run queries 19 and 21-24 on the demo data; decide whether `sn_risk_criteria` (risk score labels) should be curated; find the value list of `sn_vulc_result.state`.

### Ownership and accountability reports (2026-12-16)
- Query 04 now shows whether each CI and asset is retired or inactive, with a switch to leave those out.
- New queries: 25 (a group's CIs and assets), 26 (everything under a manager and their reporting structure), 27 (a cost center and its children), 28 (responsible and accountable person, billed cost center, business unit).
- One status rule for all of them is in [concepts/cmdb-identification-and-lifecycle.md](concepts/cmdb-identification-and-lifecycle.md#one-status-rule-for-reports). `install_status` 3 means Retired only on `cmdb_ci_business_app`.
- The SQL of 04 and 25-28 was run in SQLite on a small made-up dataset. It has not been run on SQL Server or a real replica, and the REST calls have not been run.
- `tools/grant_roles.py` gives the export user the admin roles of installed apps. Used successfully on the developer instance.

### Report rules decided (2026-12-16)
- Accountable person in query 28: cost center manager, then owner, department head, business unit head.
- On order and in stock count as Active, because those statuses can lag. In transit, build, pending install and pipeline are treated the same way, so the former "Not in use" group is gone.

### Research keyword search (2026-12-16)
- Query 29 searches every ticket text field, work notes, request form answers, approvals, attachment names, CI and asset fields and notes, articles and edit history, and finds tickets linked to a matching CI. Query 13 stays as the quick version.
- New curated tables `sc_item_option` and `sc_item_option_mtom` (request form answers).
- The SQL was run in SQLite on a small made-up dataset only.

### HR, Performance Analytics and CSDM installs (2026-12-16)
- Installed with `tools/install_apps.py --demo-data`: `com.sn_hr_core` 19.0.0, `com.sn_hr_employee_relations` 1.0.0, `com.sn_hr_lifecycle_events` 19.0.0, `com.snc.pa.premium` 1.0.0, `com.snc.cmdb.csdm.activation` 1.0.0. This is the first verified install through the script.
- Added the same day: AIOps Experience (`sn_sow_aiops` 27.2.68) and Cloud Discovery Workspace (`sn_cloud_ops_ws` 1.7.1), the first verified store app installs through the script.
- Exports: `sources/instance-hr` (curated tables plus catalog), `sources/instance-hr-apps` (`sn_hr_`, `pa_`) and `sources/instance-aiops-apps` (15 prefixes).
- 25 new curated tables: 13 for HR, 11 for Performance Analytics, and `sc_cat_item_producer`. Six new plugin pages. The AIOps, cloud and Employee Center apps have table lists only.
- CSDM Activation changed no column, choice list or default on any covered table. It works through system properties and the rules in `life_cycle_mapping`.
- Cloud Discovery Workspace is deprecated according to the docs, so do not extend its page.
- Tables with `"preinstalled": true` in `sources/tables/` (the `pa_*` tables) were there before the first plugin, although the base export did not cover them. The merge, inventory and build tools read this flag.
- Follow-ups: check `pa_aggregates.func` codes, whether formula indicators store scores, and that an empty `breakdown` marks the total in `pa_scores_l1`. No example queries for HR or Performance Analytics exist yet.

### On-call, portfolio, purchasing, DevOps and certificates (2026-12-16)
- Installed with `tools/install_apps.py --demo-data`: On-Call Scheduling, Major Incident Management, Change Risk Assessment, Enterprise Architecture, Procurement, Technology Portfolio Management, DevOps Change Velocity with its data model, Certificate Inventory and Management, Firewall Audits and Reporting, Contracts Core.
- Exports: `sources/instance-planning` (curated tables, catalog and prefixes) and `sources/instance-planning-extra`.
- 95 new curated tables. They also cover tables that were there before: contracts, expense lines, software licenses, outages, projects and demand, surveys, interactions, skills, delegates, CMDB health, tags and discovery sources. Four new table groups: `oncall`, `portfolio`, `devops`, `survey`.
- Nine new plugin pages, plus one page for features that were already active (`plugins/features-active-by-default.md`).
- **Projects and demands are incomplete on the checked instance.** `pm_project` and `dmn_demand` have no parent table there and lack number, short description and state. Their pages say so. Check the structure on another instance before writing queries for them.
- `cmdb_ci_lb_listener` was checked for query 30 and left out: no device or pool column, no rows, and the docs patterns write to `cmdb_ci_lb_service`.
- `"preinstalled": "first-list"` in `sources/tables/` marks tables that were already in the first full table list, taken after the first plugins. They are probably there by default, but only a few are proven to be.
- **Roles that cannot be granted:** five admin roles for external users (`customer_account_admin`, `sn_customerservice.customer_admin`, `sn_customerservice.partner_admin`, `sn_esm_partner_admin`, `sn_esm_user_admin`). They contain `snc_external`, which the platform refuses next to the administrator's `snc_internal`. This is expected. Do not remove `snc_internal`.
- More hand corrections that a new merge could overwrite: package names where the export only says "Global" (major incident columns on `incident`, risk columns on `change_risk_details`, two columns on `interaction`, one on `asmt_metric_type`).
- Follow-ups: curate `apm_application_profile_indicator` and `sn_apm_tpm_discovered_technology`, which are needed for score and lifecycle joins; no example queries for the new areas yet.

### Planned: setup kit for a new developer instance
To build when the research and the list of apps are complete. Goal: go from an empty developer instance to the state of the one used here.
- **Guide:** step by step, including what has to be done by hand (request the instance, set the `SN_*` variables, elevate roles, load demo data in the web interface).
- **One script** that runs the existing tools in order: check the connection and the release, install plugins and apps with demo data, grant roles, check row counts, export.
- **One list file** with every plugin and app: id, version used here, order, demo data yes or no, the tables that should have rows afterwards.
- **Report:** per item installed, already there, failed (with the reason), not available, or installed without demo data. Saved to a file without the instance name.
- **Safe to run again:** compares the instance with the list and only does what is missing. It should offer a check-only mode, and retry failed items.
- Known limits to handle: demo data can only be chosen at the first install, `sn_hamp`, `sn_eam`, `sn_itam_common` and `sn_occ` cannot be installed on developer instances (`tools/install_apps.py` skips such apps, because one of them makes the whole batch fail), some roles can only be granted by hand, and a newer app version may be the only one offered.
