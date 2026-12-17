---
title: "Example queries: labels instead of sys_ids, CI sys_id kept as key"
kind: index
release: brazil
---

# Example queries (Brazil)

Each file answers one question three ways: **REST Table API** (with `sysparm_display_value`), **database view** (`sys_db_view`), and **warehouse SQL** (ANSI, joins on `sys_id`). [mssql/](mssql/README.md) has the same SQL for **Microsoft SQL Server** (T-SQL). Every output keeps the CI's `sys_id` as the key column `ci_sys_id` and turns every other reference into a human-readable label.

## Index

| File | Question | Base table | Link type |
|---|---|---|---|
| [01-ci-ownership-and-cost-center.md](01-ci-ownership-and-cost-center.md) | Who owns, manages and supports a CI, and which cost center, department, company, location and model it has, with class and status labels. Server-only variant included. | `cmdb_ci` / `cmdb_ci_server` | reference columns |
| [02-cost-center-rollup.md](02-cost-center-rollup.md) | Cost center → manager, parent, CI and asset counts, CIs with owners, asset-vs-CI cost center authority | `cmn_cost_center` | reference columns, Aggregate API |
| [03-group-membership.md](03-group-membership.md) | Group → manager, parent, type, members with user details and their primary group (from the assignment rules), and the CIs each group supports | `sys_user_group` | reference columns, `sys_user_grmember`, `sysrule_assignment`, glide_list |
| [04-user-assets-and-cis.md](04-user-assets-and-cis.md) | One person's CIs (owned, managed, assigned, supported) and assets with linked CI | `cmdb_ci`, `alm_asset` | reference columns, asset ↔ CI link |
| [05-server-relationships.md](05-server-relationships.md) | Everything related to a server in `cmdb_rel_ci`, both directions, with phrase from the server's point of view, plus NICs and IPs | `cmdb_rel_ci` | relationships |
| [06-business-app-to-infrastructure.md](06-business-app-to-infrastructure.md) | Business app → service instance → application → server, with owner, support group and cost center per level | `cmdb_ci_business_app` | relationships (3 hops) |
| [07-load-balancer-topology.md](07-load-balancer-topology.md) | LB device → VIP → pool → pool member → backend server, with support groups | `cmdb_ci_lb_service` | reference columns first, relationship fallback, IP match |
| [08-service-offerings.md](08-service-offerings.md) | Service offering → parent business or technology service, with owners, groups, cost centers and the classification label | `service_offering` | reference column `parent` |
| [09-impact-upward-from-ci.md](09-impact-upward-from-ci.md) | Reverse of 06: from a server (or any CI) up to the applications, service instances and business apps that depend on it | `cmdb_ci_server` → `cmdb_rel_ci` | relationships (recursive / iterative) |
| [10-task-with-related-cis.md](10-task-with-related-cis.md) | Incidents, changes and requested items with primary CI, affected CIs, impacted services and offerings, one row per task–CI pair with `link_type`. Per-table and generic `task` variants | `task` / `incident` / `change_request` / `sc_req_item` | reference columns, `task_ci`, `task_cmdb_ci_service`, `task_service_offering` |
| [11-ci-to-tasks-reverse.md](11-ci-to-tasks-reverse.md) | Reverse of 10: every incident, change and RITM touching a CI (or list, or all servers), with counts per CI by task type and open vs closed; optional one-hop `cmdb_rel_ci` extension | `cmdb_ci` | all task–CI link paths, relationships (1 hop) |
| [12-worklog-timeline.md](12-worklog-timeline.md) | Work notes and comments of a task (or all tasks of a CI) with author and time; field-change history and attachments | `sys_journal_field` | `element_id` + `name` (no reference), `sys_audit`, `sys_attachment` |
| [13-keyword-search-across-tasks.md](13-keyword-search-across-tasks.md) | Keyword search over short description, description, close notes, journal text and CI names, with per-hit snippets and a per-task score. REST `LIKE`, text index (`123TEXTQUERY321`), SQL with dialect notes | `task` | text fields, `sys_journal_field`, `task_ci` |
| [14-approvals-and-sla-for-tasks.md](14-approvals-and-sla-for-tasks.md) | Approvals (approver, state, time) and SLAs (definition, stage, breach) per change / RITM with the CI; reverse: CIs with the most breached SLAs | `task` | `sysapproval_approver.sysapproval`, `task_sla.task` |
| [15-request-hierarchy.md](15-request-hierarchy.md) | REQ → RITM → SCTASK with catalog item, requested_for, assignment groups, approvals and CI | `sc_req_item` | reference columns, approvals |
| [16-problem-with-incidents-changes-cis.md](16-problem-with-incidents-changes-cis.md) | One problem or all open problems: state (new 101–107 and legacy), known error, major problem, group and coordinator, notes presence; related incidents with open counts (`incident.problem_id`, `first_reported_by_task`, `incident.parent`, named in `link_source`), fixing changes (`rfc` + `change_request.parent`), problem tasks, CIs, known error article. Detail and per-problem summary | `problem` | `incident.problem_id` (ITSM apps), `problem.first_reported_by_task`, `incident.parent`, `problem.rfc`, `change_request.parent`, `problem_task.problem`, `task_ci`, `kb_knowledge` |
| [17-ci-to-problems-and-known-errors.md](17-ci-to-problems-and-known-errors.md) | Reverse of 16: problems on a CI (or all servers) directly or via incidents, with `link_path`, known error flag and article; counts per CI of open problems and known errors | `cmdb_ci` | `problem.cmdb_ci`, `task_ci`, `incident.problem_id` (ITSM apps), `problem.first_reported_by_task`, `incident.parent` |
| [18-incident-problem-change-chain.md](18-incident-problem-change-chain.md) | Root-cause chain incident → problem → fixing change → change CIs, with fix-change outcome; changes that caused incidents (`caused_by`) with counts; `task.parent` fallback | `incident` | `incident.problem_id`, `incident.rfc`, `incident.caused_by` (all from the ITSM apps), `problem.first_reported_by_task`, `incident.parent`, `problem.rfc`, `change_request.parent`, `task_ci` |
| [19-vulnerable-items-with-ci-ownership.md](19-vulnerable-items-with-ci-ownership.md) | Open vulnerable items with vulnerability ID, severity, CVSS and risk, the CI with its owner and support group, and the remediation task | `sn_vul_vulnerable_item` | reference columns, `sn_vul_m2m_vul_group_item` (Vulnerability Response app) |
| [20-security-incidents-with-cis-and-observables.md](20-security-incidents-with-cis-and-observables.md) | Security incidents with state, priority, risk, group, affected CIs and users, observables, and the linked incident or change | `sn_si_incident` | `task_ci`, `sn_si_m2m_task_affected_user`, `sn_ti_m2m_task_observable` (Security Incident Response app) |
| [21-business-impact-analysis-rto-rpo.md](21-business-impact-analysis-rto-rpo.md) | Impact analyses per business application or process: finalized RTO/RPO, recovery tier, owners, and the CIs they depend on | `sn_bia_analysis` | `applies_to` (document_id), `sn_bia_dependency` (Business Impact Analysis app) |
| [22-grc-controls-and-issues-for-ci.md](22-grc-controls-and-issues-for-ci.md) | Controls of a CI with compliance status and owners, and the open GRC issues | `sn_compliance_control` | `profile` → `sn_grc_profile.cmdb_ci` → `cmdb_ci`, `sn_grc_issue.item`, `sn_grc_m2m_issue_item` (store app) |
| [23-grc-risks-with-controls-and-ci.md](23-grc-risks-with-controls-and-ci.md) | Risks with owner, response, yearly loss, the controls that reduce them and the affected CI | `sn_risk_risk` | `sn_risk_m2m_risk_control`, `profile` → `sn_grc_profile.cmdb_ci` → `cmdb_ci` (store app) |
| [24-failed-configuration-tests-by-server.md](24-failed-configuration-tests-by-server.md) | Open failed configuration tests per server, with support group and remediation task | `sn_vulc_result` | `cmdb_ci` → `cmdb_ci_server`, `control` → `sn_vulc_test`, `sn_vulc_m2m_result_result_group` (store app) |
| [25-group-cis-and-assets.md](25-group-cis-and-assets.md) | CIs and assets a group supports or manages, or that its members hold, with status and child groups | `cmdb_ci`, `alm_asset` | `support_group`, `managed_by_group`, `sys_user_group.parent`, `sys_user_grmember` |
| [26-manager-org-cis-and-assets.md](26-manager-org-cis-and-assets.md) | Everything under a manager and their reporting structure, by person and by managed group | `cmdb_ci`, `alm_asset` | `sys_user.manager` (recursive), `sys_user_group.manager` |
| [27-cost-center-cis-and-assets.md](27-cost-center-cis-and-assets.md) | CIs and assets of a cost center and its child cost centers | `cmn_cost_center` | `cost_center`, `cmn_cost_center.parent` (recursive) |
| [28-accountability-and-ownership.md](28-accountability-and-ownership.md) | Responsible and accountable person, billed cost center and business unit of each item | `cmdb_ci`, `alm_asset` | `assigned_to`, `cost_center` → `manager`, `department` → `business_unit` |
| [29-keyword-research-all-text.md](29-keyword-research-all-text.md) | Slow, thorough keyword search for research: every ticket field, notes, request answers, approvals, CIs, assets, articles, edit history | `task` | `sys_journal_field`, `sc_item_option`, `task_ci`, `sys_audit` |
| [30-load-balancer-endpoint-business-units.md](30-load-balancer-endpoint-business-units.md) | Load balancer endpoints, their backend servers and the business unit that owns each endpoint | `cmdb_ci_lb_service` | `pool`, IP match, `svc_ci_assoc`, `business_unit`, `department` → `business_unit` |
| [31-contracts-ending-soon.md](31-contracts-ending-soon.md) | Contracts that end before a date, the last day to act, and what they cover | `ast_contract` | `clm_m2m_contract_asset`, `contract_rel_ci`, reference columns |
| [32-purchase-order-to-asset-and-cost-center.md](32-purchase-order-to-asset-and-cost-center.md) | Which assets an order produced and which cost center has them now | `proc_po_item` | `alm_asset.purchase_line`, `receiving_line` |
| [33-applications-on-end-of-life-technology.md](33-applications-on-end-of-life-technology.md) | Applications on technology that is out of support or soon will be | `cmdb_ci_business_app` | `sn_apm_tpm_discovered_technology` |
| [34-outages-by-service.md](34-outages-by-service.md) | Outages in a period, minutes lost per service without double counting, availability | `cmdb_ci_outage` | `cmdb_ci_outage.cmdb_ci`, `cmdb_outage_ci_mtom`, `task_outage` |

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

## Task & worklog conventions

- **Task keys.** Every task-level output has `task_sys_id` (the task's `sys_id`) and `number` (its display value, for example `INC0010001`). Filter and join on `task_sys_id`; show `number`. Numbers are unique per table, not across `task`, so pair a number lookup with `sys_class_name`. When CIs appear, `ci_sys_id` stays the CI key as above.
- **Task type.** `task.sys_class_name` is the concrete table (`incident`, `change_request`, `sc_req_item`). Its label (Incident, Change Request, Requested Item) comes from `sys_db_object.label`. `state` values differ per class (change uses negative values), so map labels with `sys_choice` on `name = sys_class_name` first, then `name = 'task'`. Use `active` for open vs closed.
- **`link_type` values** (10, 11, 13): `primary` (`task.cmdb_ci`, and `sc_req_item.configuration_item`), `affected` (`task_ci.ci_item`), `impacted_service` (`task_cmdb_ci_service.cmdb_ci_service`, and `task.business_service`), `offering` (`task.service_offering`, and `task_service_offering.service_offering`). An optional `link_source` column names the exact column or table. One task can link to the same CI by several types: count with `COUNT(DISTINCT task_sys_id)`.
- **Journal join rule** (12, 13). Work notes and comments are rows in `sys_journal_field`, not columns on the task: `sys_journal_field.element_id = task.sys_id AND sys_journal_field.name = task.sys_class_name` (the concrete table, never `'task'`), with `element IN ('work_notes', 'comments')`. Author = `sys_created_by` (a `user_name`) → `sys_user.user_name` → `sys_user.name`; time = `sys_created_on`. The same (table, sys_id) pattern links `sys_audit` (`tablename`, `documentkey`) and `sys_attachment` (`table_name`, `table_sys_id`). None of these are reference columns, so REST cannot dot-walk them.
- **Approvals and SLAs** (14). `sysapproval_approver.sysapproval = task.sys_id`; `task_sla.task = task.sys_id`.
- **Size.** `sys_journal_field`, `sys_audit` and `task` are large. Filter by table, date and sys_id before any text match.

## Front matter (machine-checkable)

- `uses`: every `table.column` the file references. It is written against the table where the column is queried, so inherited columns appear under the subclass (for example `cmdb_ci_server.owned_by`). All entries exist in [schema/](../schema/), except `sys_choice.*` and `sys_db_object.*`, which are platform metadata tables not covered by schema/ (column names from general platform knowledge, see concepts/dictionary-and-metadata-tables.md).
- `rest_paths`: every dot-walked path used in `sysparm_fields` / `sysparm_query`, as `<base_table>:<path>`. Each hop is a reference column in schema/ with a target table.

## Confidence

Most columns used are `documented` or `crosscheck`. The `inferred` ones are called out in each file:

- `cmdb_rel_ci.parent` / `.child` / `.type`, and `cmdb_rel_type.name` / `.parent_descriptor` / `.child_descriptor` (05, 06, 07, 08)
- `cmdb_ci_business_app.number`, `.business_unit`, and `cmdb_ci_appl.version` (06)
- `svc_ci_assoc.service_id` / `.ci_id` (06)
- `service_offering.parent` and `service_classification` (08)
- `task_ci.task`, all `task_cmdb_ci_service` / `task_service_offering` / `task_cmdb_ci_business_app` columns, and the `sc_req_item` own columns (`requested_for`, `cat_item`, `configuration_item`) (10, 11, 13, 14)
- `sys_journal_field.name` / `.value`, most `sys_audit` columns, all `sys_attachment` columns (12, 13)
- `problem.known_error`, `.problem_state` and `.related_incidents` (16, 17, 18)
- `sysapproval_approver.group`, `task_sla.sla`, all `contract_sla` columns, and the stored values of approval states and SLA stages (14)

Verify them in `sys_dictionary` before production use.

## How to adapt

1. **Another class.** Replace `cmdb_ci` with the class table (for example `cmdb_ci_linux_server`). Inherited columns work unchanged. Check `tables/<class>.md` for its own columns.
2. **Another reference.** Find the column and its target in `tables/<table>.md` ("Outgoing references"). The label is the target's display field (`sys_user.name`, `cmn_cost_center.name`, `cmdb_model.display_name` ...). Add `<col>` to `sysparm_fields` (REST), one view table with `ci_<col>=<prefix>_sys_id` (view), or one `LEFT JOIN <target> x ON x.sys_id = ci.<col>` (SQL).
3. **Everything that points at a table** (for example all cost center references): see [graph/references-by-target.md](../graph/references-by-target.md).
4. **Another relationship.** Reuse the normalised `rel_sides` CTE from 05 and change the type filter. Read the direction rules in concepts/cmdb-relationships.md.
5. **Another language.** Change `language` in the `sys_choice` join. For REST, call the API as a user whose language is the target language.
6. **Your replicator.** Each file's "Replicator notes" covers per-class vs single-table layouts, `dv_<col>` display-value columns, and `{link, value}` JSON references.
