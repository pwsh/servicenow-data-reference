---
title: Problem management (problem, problem_task, known errors, incident/change/CI links)
kind: concept
release: brazil
tags: [problem, problem_task, incident, incident_task, change_request, kb_knowledge, kb_template_known_error_article, task_ci, task_cmdb_ci_service, task_service_offering, rfc, first_reported_by_task, parent, cmdb_ci, business_service, service_offering, state, problem_state, resolution_code, cause_notes, fix_notes, workaround, known_error, major_problem, duplicate_of, dl_problem_priority, root-cause-analysis, csdm]
sources:
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/exploring-problem-management.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/c_ProblemManagementProcess.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/installed-with-pm.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/understanding-state-mgmt-transitions.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/understanding-state-trans-prob-task.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/map-problem-state.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/map-problem-task-state.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-mgmt-models.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-form.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/legacy-problem-form.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-task-form.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/known-error-article-form.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/create-a-problem-v2.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/assess-a-problem.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/investigate-root-cause.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/resolve-and-complete-problem.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/fix-a-change.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multi-change-req-to-prob.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multiple-incidents-to-problem.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multiple-cis-to-problem.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/create-problem-task.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/communicate-workaround.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/communicate-a-fix.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/c_CreateKnowledge.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/create-known-error-from-problem.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/sync-btwn-inci-prob.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/t_CloseRelatedIncFromAPRB.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/prioritise-problems.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-mgmt-properties.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/categorize-major-problem.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/c_GatherProblemData.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/pm-use-case-product-view.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/pm-use-case.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/pm-use-case-example.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/pm-use-case-trouble.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/create-incident-task.html
updated: December 10, 2026
---

# Problem management

> **Incident and change links on Brazil:** `incident.problem_id` → `problem` (label "Problem") is the primary incident → problem link, `incident.rfc` → `change_request` (label "Change Request") is the change raised to fix the incident, and `incident.caused_by` → `change_request` (label "Caused by Change") is the change that caused it. All three are verified on Brazil. All three are also verified in data. They are added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them. Secondary or fallback links, also verified: `problem.first_reported_by_task` → `task` (label "Origin task"; the problem's originating task, usually an incident; one per problem; set on 7 of 24 demo problems) and `incident.parent` → `task` (= the problem; many incidents; 0 rows in demo data). Problem → fix change has two independent mechanisms, both verified in data; neither covers the other, so read both: `problem.rfc` → `change_request` (single field, label "Change Request"; set by Create Normal Change) and `change_request.parent` = the problem (the problem's "Change Requests" related list; many changes; Create Normal Change does not set it). `task_rel_task` was not on the checked instance, even after installing the ITSM apps.

**TL;DR for models:** A **problem** (`problem`, extends `task`, prefix `PRB` by default) is the underlying cause of one or more **incidents**. An incident restores service; a problem finds and removes the cause. A **known error** is a problem whose cause (and usually a workaround) is known but which is not permanently fixed; in the current model it is documented as a **known error article** in the knowledge base (`kb_knowledge`, template table `kb_template_known_error_article`). An incident points at its problem through `incident.problem_id` (verified on Brazil; added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them). Secondary links: the problem's origin (`problem.first_reported_by_task`) or a child (`incident.parent` = the problem). Fixing changes come from two independent mechanisms, both verified in data; read both: `problem.rfc` (single field; set by Create Normal Change) and `change_request.parent` = the problem (the "Change Requests" related list; many changes). Known error article: `problem.primary_known_error_article`, and the article's `kb_knowledge.source` = the problem; both verified in data. CIs: `problem.cmdb_ci` (primary/causal) plus `task_ci` (affected CIs). Problem work items are `problem_task` (`problem_task.problem` → `problem`, documented in a property default). New-model `problem.state` values are 101–107 (New … Closed); legacy values are 1–4 (`problem_state`, choices arrive with the ITSM apps). Map by value, never by label.

## Problem vs incident vs known error

| Concept | Where it lives | Meaning |
|---|---|---|
| Incident | `incident` | an unplanned interruption; goal is fast restoration |
| Problem | `problem` | cause of one or more incidents; goal is root cause and permanent fix, time is secondary |
| Known error | `problem` row + `kb_knowledge` article | cause identified, no permanent fix (yet); workaround documented |
| Risk accepted | `problem` closed with `resolution_code` = Risk Accepted | no fix planned (budget or feasibility); review periodically |

- Problems are created manually, from an incident (Create Problem), from a record producer, from inbound email, or automatically when an incident is promoted to a major incident (needs MIM plugin and the inactive-by-default "Create Problem from Major incident" flow).
- Legacy (London and earlier) "Known Errors" module = problems filtered to the legacy Known Error state. In the current model the known error is mainly the article plus the `known_error` flag on `problem` (flag name: general platform knowledge — verify on instance).

## Tables

| Table | Extends | Role |
|---|---|---|
| `problem` | `task` | the problem record (documented: inherits all task fields, rules, policies) |
| `problem_task` | `task` | unit of work under a problem; type Root Cause Analysis or General |
| `incident` | `task` | symptom records; linked via `incident.problem_id` (primary; ITSM apps), `problem.first_reported_by_task` (origin) or `incident.parent` (child) |
| `incident_task` | `task` | work under an **incident** (not a problem); `incident_task.incident` → `incident`. Fields documented: Number, Incident, Configuration item, State, Priority, Assignment group, Assigned to (cleared when the group changes) |
| `change_request` | `task` | fix vehicle; linked via `problem.rfc` (single field) and `change_request.parent` = problem ("Change Requests" related list); both verified in data, read both |
| `kb_knowledge` | — | knowledge articles; known error articles are stored in `kb_template_known_error_article` (documented), a template child of `kb_knowledge` (general platform knowledge — verify on instance) |
| `task_ci` | — | Affected CIs related list (many-to-many task ↔ CI) |
| `task_cmdb_ci_service` | — | Impacted Services/CIs related list |
| `task_service_offering` | — | Service Offerings related list (documented for problem) |
| `dl_problem_priority` | — | Problem Priority Data Lookup rules |

## problem columns by phase (labels documented, names inferred unless noted)

| Phase | Label → column | Set when |
|---|---|---|
| Identify | Number → `number`; Origin task → `first_reported_by_task` (→ `task`); Category/Subcategory → `category`, `subcategory` | on create; from-incident copy uses property `com.snc.problem.create_from_incident.attributes` (default: number, description, short_description, cmdb_ci, impact, urgency, priority, company, sys_domain, business_service, category, subcategory) |
| Identify | Problem statement → `short_description` (general platform knowledge — verify on instance); Description → `description` | on create |
| Scope | Service → `business_service` (→ `cmdb_ci_service_business`); Service Offering → `service_offering`; Configuration item → `cmdb_ci` | on create / assess |
| Assess | Confirmed by → `confirmed_by`; Confirmed → `confirmed_at` | when Confirm moves the problem to Root Cause Analysis |
| RCA | Cause notes → `cause_notes`; Workaround → `workaround`; Primary Known Error article → `primary_known_error_article` (reference to `kb_template_known_error_article`; verified on instance and in data) | during RCA (Analysis Information tab) |
| Fix | Fix by → `fix_by`; Fix → `fix_at`; Fix notes → `fix_notes` | Fix moves to Fix in Progress |
| Communicate | Workaround/Fix communicated by/at → `workaround_communicated_by/_at`, `fix_communicated_by/_at` (general platform knowledge — verify on instance) | Communicate Workaround / Communicate Fix related links |
| Resolve | Resolution code → `resolution_code`; Resolved by → `resolved_by`; Resolved → `resolved_at`; Duplicate of → `duplicate_of` (→ `problem`) | Resolve, Accept Risk, Mark Duplicate, Cancel |
| Review | Major problem → `major_problem` (boolean); Major problem review / Review outcome → `review_outcome` | Work notes mandatory when Major problem is set |
| Legacy | Change request → `rfc` (→ `change_request`); Knowledge → `knowledge` (boolean, auto-submit article on close) | legacy form only |

`opened_by`, `opened_at`, `assignment_group`, `assigned_to` (the problem coordinator), `impact`, `urgency`, `priority`, `parent` come from `task`. The business rule "Populate Assignment Group based on CI/SO" fills `assignment_group` from the CI's support group, else the service offering's (overridable with `com.snc.problem.ci_assignment_group.field_name` and `com.snc.problem.service_offering_assignment_group.field_name`).

## problem.state values (new model and legacy)

New model (Madrid State Model plugin `com.snc.best_practice.problem.madrid.state_model`; default for new instances). Values 101, 104, 107 are documented in the migration mapping; the rest are general platform knowledge — verify on instance.

| Label | `state` | Reached by |
|---|---|---|
| New | 101 | submit |
| Assess | 102 | submit with assess-mandatory fields filled, or Assess |
| Root Cause Analysis | 103 | Confirm; also Re-analyze from Resolved/Closed |
| Fix in Progress | 104 | Fix |
| Resolved | 106 | Resolve (`resolution_code` Fix Applied); Accept Risk if `problem.acceptrisk.move_to_closed` = false |
| Closed | 107 | Complete (Fix Applied), Accept Risk (default), Mark Duplicate, Cancel |

Legacy `problem_state` values and how the migration utility maps them. `problem.problem_state` is on the checked instance. Its legacy choices 1–4 (Open, Known Error, Pending Change, Closed/Resolved) arrived with the ITSM apps (SOW ITSM Advanced Applications install); before that, only the 101–107 choices were there.

| Legacy value - label | New value - label (+ resolution) |
|---|---|
| 1 - Open | 101 - New |
| 2 - Known Error | 107 - Closed, Risk Accepted |
| 3 - Pending Change | 104 - Fix in Progress |
| 4 - Closed/Resolved | 107 - Closed, Fix Applied |

- `resolution_code` choices (labels documented): Fix Applied, Risk Accepted, Duplicate, Canceled. Values are lowercase strings such as `fix_applied`, `risk_accepted`, `duplicate`, `canceled` (general platform knowledge — verify on instance).
- Closed = 107 covers four outcomes. Always read `resolution_code` with it.
- Problem Management **models** (property `com.snc.problem_management.models.enabled`, default on for new instances from Yokohama) can add custom states. Records created before enabling models keep the non-model life cycle.

## problem_task states and fields

| Legacy value - label | New value - label |
|---|---|
| -5 - Pending, 1 - Open | 151 - New |
| (none) | 152 - Assess (value general platform knowledge — verify on instance) |
| 2 - Work in Progress | 154 - Work in Progress |
| 3 - Closed Complete | 157 - Closed, Complete |
| 4 - Closed Incomplete, 7 - Closed Skipped | 157 - Closed, Canceled |

- Columns (labels documented, names inferred): Source problem → `problem`(documented as `problem_task.problem` in `problem.duplicate.records_to_move`); Type → `problem_task_type` (`rca` / `general`); Cause code → `cause_code`; Workaround → `workaround` (RCA only); Proposed fix notes → `fix_notes` (RCA only); Close notes → `close_notes` (General only); Close code → `close_code` (Completed / Canceled); Completed by (column name not documented; verify on instance).
- RCA task findings are **copied manually** to the problem's cause/fix notes. Don't assume the problem row reflects task notes.
- `problem.closed.cancel_open_tasks` (default true): closing or canceling a problem cancels open tasks. `problem.closed.can_create_tasks` (default false).

## Flow as data: which fields change when

1. **Create** → `state` 101, `opened_by/opened_at`, optional `first_reported_by_task` = source incident (verified on the instance as the problem → origin incident link). The source incident's `problem_id` is also set to the new problem (the column is added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them).
2. **Assess** (102) → coordinator relates more incidents, refines `short_description`. Choices: Confirm → 103 + `confirmed_by/at`; Mark Duplicate → 107, `resolution_code` Duplicate, `duplicate_of` set, and rows listed in `problem.duplicate.records_to_move` (default `incident.problem_id, sn_customerservice_case.problem, problem_task.problem`) are re-pointed to the surviving problem (`incident.problem_id` is the default entry for incidents; if the column is missing, as on the checked instance, that entry moves nothing); Cancel → 107, Canceled.
3. **RCA** (103) → `cause_notes`, `workaround`, primary known error article. Accept Risk → 107 (or 106), Risk Accepted, with a risk accepted reason.
4. **Fix** (104) → `fix_by/fix_at`, `fix_notes`, change requests created (Create Normal / Emergency Change) or linked. Create Normal Change sets `problem.rfc`; it does not set `change_request.parent` (verified in data). When all records in `problem.fix.records` (default `change_request.parent, rm_defect.parent, rm_release.parent, rm_enhancement.parent, sn_cim_register.source_id`) are complete or canceled, the coordinator is notified. That default lists `change_request.parent`, but no row has shown a problem there. It does **not** auto-resolve.
5. **Resolve** (106, Fix Applied, `resolved_by/at`) → **Complete** (107). Re-analyze returns to 103 (role from `problem.closed.role.reanalyze_*`, default problem_manager).

## Incident sync on problem resolution

- Communicate Workaround (Madrid plugin): copies `workaround` to the incident's work notes (notifies assignee and work notes list when incident is New, On Hold or In Progress) and to additional comments (notifies caller when the incident's resolution code is Known error). Only incidents not Resolved/Closed/Canceled.
- Communicate Fix: copies `fix_notes` to the incident (the sync page says Work notes, the "Communicate a fix" page says Additional comments — verify on instance).
- State Model plugin: incidents with `state` On Hold and `hold_reason` Awaiting Problem, when the problem becomes Resolved/Closed with Fix Applied → incident `state` Resolved, `close_code` "Resolved by problem", `close_notes` "Related problem … closed …". With Risk Accepted → the risk accepted reason is copied to incident work notes only; the incident state is not changed (inferred from the sync table — verify on instance).
- Legacy (Jakarta–London): business rules `SNC-ITIL-Close-related` and `SNC - ITIL - Resolve Related Incidents`, or the Resolve Incidents UI action; same On Hold / Awaiting Problem filter.
- `problem.role.relate_closed_incidents`: who may relate closed incidents (new instances: problem coordinators).

## CSDM guidance for problems

| Field / list | Target | Fill with |
|---|---|---|
| `cmdb_ci` (Configuration item) | `cmdb_ci` | the CI or service affected; for application issues the service instance (`cmdb_ci_service_discovered`) of that deployment |
| `business_service` (Service) | `cmdb_ci_service_business` | business service (earlier label: Business Service) |
| `service_offering` + `task_service_offering` | `service_offering` | affected offerings; business offerings give approver (`approval_group`) and `business_criticality`, technology offerings give `assignment_group` |
| `task_ci` (Affected/Causal CIs) | `cmdb_ci` | several affected or possibly causal CIs; picker filters out service offerings and defaults to Principal Class CIs |
| `task_cmdb_ci_service` (Impacted Services/CIs) | services | e.g. a service instance impacted by an infrastructure CI problem |

- Who is impacted: subscriptions on the offering (`service_subscribe_company`, `_department`, `_sys_user_grp`, `_location`, `_sys_user`).
- Filter non-production with the CI `environment` attribute, not legacy `used_for`.

## Prioritization (dl_problem_priority)

`priority` is read-only and set from `impact` × `urgency` by rules in `dl_problem_priority`. Differs from the incident matrix at Low/Low:

| impact \ urgency | 1 High | 2 Medium | 3 Low |
|---|---|---|---|
| **1 High** | 1 Critical | 2 High | 3 Moderate |
| **2 Medium** | 2 High | 3 Moderate | 4 Low |
| **3 Low** | 3 Moderate | 4 Low | **5 Planning** |

Changing impact/urgency on a saved problem makes work notes mandatory (Jakarta best-practice plugin).

## Query recipes (join paths)

| Goal | Join path |
|---|---|
| Problem → its incidents | `incident.problem_id = problem.sys_id` (primary; ITSM apps) UNION `incident.sys_id = problem.first_reported_by_task` (origin) UNION `incident.parent = problem.sys_id` (children) |
| Problem → fixing changes | `change_request.sys_id = problem.rfc` (single field) UNION `change_request.parent = problem.sys_id` (related list); both verified in data |
| Problem → CIs | `problem.cmdb_ci`, plus `task_ci.task = problem.sys_id` → `task_ci.ci_item`, plus `task_cmdb_ci_service.task = problem.sys_id` → `cmdb_ci_service`, plus `task_service_offering` (see task-ci-links.md) |
| Problem → known error article | `problem.primary_known_error_article` or `kb_knowledge.source = problem.sys_id`; both verified in data (Create Known Error Article sets both) |
| Problem → tasks | `problem_task.problem = problem.sys_id` |
| Problem → origin | `problem.first_reported_by_task` → `task` (read `sys_class_name`) |
| CI → problems | `problem.cmdb_ci = <ci>` UNION `task_ci.ci_item = <ci>` joined to `problem` on `task_ci.task` |
| Incident → problem → fixing change | (`incident.problem_id` or `problem.first_reported_by_task = incident.sys_id` or `incident.parent` → `problem`) → `problem.rfc` and `change_request.parent` (both verified in data). Direct: `incident.rfc` (fix change; verified in data) and `incident.caused_by` (causing change; verified in data); both added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them |

- Open problems: `active=true`, not state numbers. Known errors (current): `known_error=true` or a linked article; (legacy): `problem_state=2`.
- REST example (child incidents): `GET /api/now/table/incident?sysparm_query=parent=<problem sys_id>&sysparm_display_value=true`. Origin incident: read `first_reported_by_task` on the problem and check `first_reported_by_task.sys_class_name=incident`.

## Sources

- Exploring Problem Management — https://www.servicenow.com/docs/r/it-service-management/problem-management/exploring-problem-management.html
- Problem Management process — https://www.servicenow.com/docs/r/it-service-management/problem-management/c_ProblemManagementProcess.html
- Components installed with Problem Management — https://www.servicenow.com/docs/r/it-service-management/problem-management/installed-with-pm.html
- Life cycle of a problem / problem task — https://www.servicenow.com/docs/r/it-service-management/problem-management/understanding-state-mgmt-transitions.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/understanding-state-trans-prob-task.html
- Map problem / problem task states — https://www.servicenow.com/docs/r/it-service-management/problem-management/map-problem-state.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/map-problem-task-state.html
- Problem Management models — https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-mgmt-models.html
- Problem form / Legacy Problem form / Problem Task form / Known error article form — https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-form.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/legacy-problem-form.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-task-form.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/known-error-article-form.html
- Create / assess / investigate / resolve a problem — https://www.servicenow.com/docs/r/it-service-management/problem-management/create-a-problem-v2.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/assess-a-problem.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/investigate-root-cause.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/resolve-and-complete-problem.html
- Change requests from a problem — https://www.servicenow.com/docs/r/it-service-management/problem-management/fix-a-change.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multi-change-req-to-prob.html
- Add incidents / associate CIs / create problem task — https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multiple-incidents-to-problem.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/add-multiple-cis-to-problem.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/create-problem-task.html
- Communicate workaround / fix; knowledge — https://www.servicenow.com/docs/r/it-service-management/problem-management/communicate-workaround.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/communicate-a-fix.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/c_CreateKnowledge.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/create-known-error-from-problem.html
- Incident/problem sync; resolve related incidents (legacy) — https://www.servicenow.com/docs/r/it-service-management/problem-management/sync-btwn-inci-prob.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/t_CloseRelatedIncFromAPRB.html
- Prioritization, properties, major problem, data for resolution — https://www.servicenow.com/docs/r/it-service-management/problem-management/prioritise-problems.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/problem-mgmt-properties.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/categorize-major-problem.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/c_GatherProblemData.html
- CSDM for Problem Management — https://www.servicenow.com/docs/r/it-service-management/problem-management/pm-use-case-product-view.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/pm-use-case.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/pm-use-case-example.html , https://www.servicenow.com/docs/r/it-service-management/problem-management/pm-use-case-trouble.html
- Create an incident task — https://www.servicenow.com/docs/r/it-service-management/incident-management/create-incident-task.html
