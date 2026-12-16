---
title: "Problem with its incidents, fixing changes, problem tasks, CIs and known error article (one problem or all open problems)"
kind: query
release: brazil
base_table: problem
tags: [problem, incident, change_request, problem_task, kb_knowledge, known-error, major-problem, task_ci, task_cmdb_ci_service, first_reported_by_task, parent, problem_id, itsm-apps, origin-task, root-cause, display-values, choice-labels, counts]
uses:
  - problem.sys_id
  - problem.number
  - problem.short_description
  - problem.state
  - problem.problem_state
  - problem.resolution_code
  - problem.known_error
  - problem.major_problem
  - problem.priority
  - problem.active
  - problem.opened_at
  - problem.resolved_at
  - problem.closed_at
  - problem.assignment_group
  - problem.assigned_to
  - problem.opened_by
  - problem.confirmed_by
  - problem.resolved_by
  - problem.fix_by
  - problem.first_reported_by_task
  - problem.duplicate_of
  - problem.cmdb_ci
  - problem.rfc
  - problem.primary_known_error_article
  - problem.cause_notes
  - problem.workaround
  - problem.fix_notes
  - problem.related_incidents
  - problem.reopen_count
  - incident.sys_id
  - incident.number
  - incident.state
  - incident.active
  - incident.priority
  - incident.opened_at
  - incident.closed_at
  - incident.cmdb_ci
  - incident.parent
  - incident.problem_id
  - incident_task.incident
  - change_request.sys_id
  - change_request.number
  - change_request.type
  - change_request.state
  - change_request.active
  - change_request.opened_at
  - change_request.start_date
  - change_request.end_date
  - change_request.closed_at
  - change_request.close_code
  - change_request.cmdb_ci
  - change_request.parent
  - problem_task.sys_id
  - problem_task.number
  - problem_task.problem
  - problem_task.problem_task_type
  - problem_task.state
  - problem_task.active
  - problem_task.opened_at
  - problem_task.closed_at
  - problem_task.close_code
  - problem_task.cmdb_ci
  - problem_task.assignment_group
  - problem_task.assigned_to
  - task.sys_id
  - task.number
  - task.sys_class_name
  - task_ci.sys_id
  - task_ci.task
  - task_ci.ci_item
  - task_cmdb_ci_service.sys_id
  - task_cmdb_ci_service.task
  - task_cmdb_ci_service.cmdb_ci_service
  - kb_knowledge.sys_id
  - kb_knowledge.number
  - kb_knowledge.short_description
  - kb_knowledge.workflow_state
  - kb_knowledge.source
  - kb_knowledge.kb_knowledge_base
  - kb_knowledge.valid_to
  - kb_knowledge.sys_class_name
  - kb_knowledge.sys_created_on
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - sys_user.sys_id
  - sys_user.name
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_user_group.cost_center
  - cmn_cost_center.sys_id
  - cmn_cost_center.name
  - sys_journal_field.name
  - sys_journal_field.element_id
  - sys_journal_field.element
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - problem:assignment_group.cost_center
  - problem:first_reported_by_task.sys_class_name
  - problem:first_reported_by_task.number
  - problem:first_reported_by_task.active
  - problem:cmdb_ci.sys_class_name
  - problem:rfc.state
  - problem:rfc.active
  - problem:rfc.closed_at
  - problem:primary_known_error_article.workflow_state
  - incident:parent.sys_class_name
  - incident:parent.number
  - incident:parent.active
  - incident:problem_id.number
  - incident:problem_id.active
  - change_request:parent.sys_class_name
  - change_request:parent.active
  - change_request:parent.number
  - problem_task:problem.active
  - problem_task:problem.number
  - task_ci:task.sys_class_name
  - task_ci:task.active
  - task_ci:task.number
  - task_ci:ci_item.sys_class_name
  - task_cmdb_ci_service:task.sys_class_name
  - task_cmdb_ci_service:task.number
  - task_cmdb_ci_service:cmdb_ci_service.sys_class_name
---

# Problem → incidents, fixing changes, problem tasks, CIs and known error article

> **How incidents and changes link to a problem on Brazil:** `incident.problem_id` → `problem` is the primary incident → problem link. It is verified on Brazil and added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them. Secondary links, also verified: incidents link through `problem.first_reported_by_task` (the problem's origin task, usually an incident; one per problem; set on 7 of 24 demo problems) and `incident.parent` = the problem (0 rows in demo data). Fixing changes link through two independent mechanisms, both verified in data: `problem.rfc` (single field; Create Normal Change on a problem sets it) and `change_request.parent` = the problem (the "Change Requests" related list writes it; Create Normal Change does not). Neither covers the other, so read both. These queries read all three incident links; if `incident.problem_id` is missing, drop its branches. Verified in data: adding incidents through a problem's Incidents related list sets `incident.problem_id` (73 incidents added to PRB0040001 all matched `problem_id.number=PRB0040001`; `parent.number=PRB0040001` matched none). The shipped demo data sets no `problem_id`, so on an untouched instance only `problem.first_reported_by_task` (7 of 24 problems) has rows.

**TL;DR for models:** Start from one problem (`number = PRB…`) or all open problems (`active = true`). A problem's links live in **different places and directions**:

| Related object | Where the link is | Direction | Confidence |
|---|---|---|---|
| Origin incident | `problem.first_reported_by_task` → `task` (label "Origin task"), with `sys_class_name = incident` | problem points at its originating task (at most one) | instance |
| Linked incidents | `incident.problem_id` → `problem` | incident points at problem (many) | instance; added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them |
| Child incidents | `incident.parent` → `task` (= the problem) | incident points at problem (many) | instance (column exists; may be empty) |
| Fixing change (single field) | `problem.rfc` → `change_request` | problem points at change | instance; verified in data (Create Normal Change on a problem sets it) |
| Fixing changes (related list) | `change_request.parent` → `task` (= the problem) | change points at problem (many) | instance; verified in data (the "Change Requests" related list writes it: CHG0030002 → PRB0040001); not set by Create Normal Change. `problem.fix.records` defaults to `change_request.parent` |
| Problem tasks | `problem_task.problem` → `problem` | task points at problem | documented (via property) |
| Primary CI | `problem.cmdb_ci` (inherited from `task`) | problem points at CI | documented |
| Affected CIs | `task_ci.task` = problem, `task_ci.ci_item` → `cmdb_ci` | link table | `task_ci.task` inferred |
| Impacted services | `task_cmdb_ci_service.task` = problem | link table | inferred |
| Primary known error article | `problem.primary_known_error_article` → `kb_template_known_error_article` (extends `kb_knowledge`) | problem points at article | instance; verified in data (Create Known Error Article sets it) |
| Other articles from the problem | `kb_knowledge.source` → `task` (= the problem) | article points at problem | documented; verified in data (the article from Create Known Error Article has `source` = the problem) |

`link_source` names the column each incident or change came from (`incident.problem_id`, `problem.first_reported_by_task`, `incident.parent`, `problem.rfc`, `change_request.parent`). Every output keeps `task_sys_id` (the problem's sys_id) and `number`; rows that carry a CI also keep `ci_sys_id`. Labels: state (new model 101–107, legacy `problem_state`), resolution code, assignment group and its cost center, coordinator (`assigned_to`) and the other people stamps. Background: [concepts/problem-management.md](../concepts/problem-management.md), [tables/problem.md](../tables/problem.md), [concepts/task-ci-links.md](../concepts/task-ci-links.md).

**Owner fields that exist.** There is no "problem owner" column in schema/. Use `assigned_to` (the problem coordinator), `assignment_group`, `opened_by`, `confirmed_by`, `fix_by`, `resolved_by` and `closed_by`. **Inferred columns used here:** `problem.known_error`, `problem.problem_state`, `problem.related_incidents`, `task_ci.task`, all `task_cmdb_ci_service` columns, `kb_knowledge.workflow_state` values. Most other problem columns are "documented (name inferred)": the label is in the docs, the column name is not. Verify in `sys_dictionary`.

## State values to map

| Column | Values (`sys_choice` name = `problem`) |
|---|---|
| `problem.state` (new model) | 101 New, 102 Assess, 103 Root Cause Analysis, 104 Fix in Progress, 106 Resolved, 107 Closed (102, 103, 106 inferred; no 105 is documented) |
| `problem.state` / `problem.problem_state` (legacy) | 1 Open, 2 Known Error, 3 Pending Change, 4 Closed/Resolved |
| `problem.resolution_code` | `fix_applied`, `risk_accepted`, `duplicate` (and `canceled`, per the concept page) |
| `problem_task.state` (`name = problem_task`) | 151 New, 152 Assess, 154 Work in Progress, 157 Closed; legacy -5, 1, 2, 3, 4, 7 |

Closed (107) covers Fix Applied, Risk Accepted, Duplicate and Canceled: always show `resolution_code` with it. Use `active` for open vs closed, not state numbers.

## REST Table API

REST cannot union or count across tables. Read the problem(s), then each related table, and assemble client-side on the problem sys_id. `<prb>` is the problem sys_id from step 1.

### Step 1, the problem(s)

One problem:

```text
number=PRB0040001
```

All open problems: `active=true^ORDERBYnumber`.

```http
GET https://<instance>.service-now.com/api/now/table/problem?sysparm_query=number%3DPRB0040001&sysparm_fields=sys_id,number,short_description,state,problem_state,resolution_code,known_error,major_problem,priority,active,opened_at,resolved_at,closed_at,assignment_group,assignment_group.cost_center,assigned_to,opened_by,confirmed_by,fix_by,resolved_by,first_reported_by_task,first_reported_by_task.sys_class_name,duplicate_of,cmdb_ci,cmdb_ci.sys_class_name,rfc,rfc.state,rfc.active,rfc.closed_at,primary_known_error_article,primary_known_error_article.workflow_state,cause_notes,workaround,fix_notes,related_incidents&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `state.display_value` is the label (new or legacy list, whichever the instance has). If both `state` and `problem_state` have values, show both and say which model the instance uses.
- `rfc.display_value` is the change number; `rfc.value` the change sys_id.
- `primary_known_error_article.display_value` is the article number (display field of `kb_knowledge` is `display_number`, verified on the instance; it usually shows the number plus version, e.g. `KB0010001 v2.0`).
- `first_reported_by_task.value` is the origin task's sys_id. It is an incident only if `first_reported_by_task.sys_class_name.value` = `incident`; it can also be another task type (for example a case).
- Notes presence: `cause_notes`, `workaround`, `fix_notes` come back as full text. Compute `has_cause_notes` etc. client-side (non-empty). To filter instead: `cause_notesISNOTEMPTY`.
- `related_incidents` is a stored count (inferred), most likely fed by `incident.problem_id`, and may be stale. Count from step 2.

### Step 2, related incidents (three mechanisms)

Incidents with `problem_id` = the problem (primary link; ITSM apps). The origin incident is step 1 `first_reported_by_task` (when its class is `incident`). Child incidents have `parent` = the problem. Read all three in one call with `^NQ`:

```text
problem_id=<prb>^NQparent=<prb>^NQsys_id=<first_reported_by_task sys_id from step 1>
```

If `incident.problem_id` is missing, drop `problem_id=<prb>^NQ` and `problem_id` from the fields. For all open problems: `problem_id.active=true^NQparent.sys_class_name=problem^parent.active=true`, then add the origin incidents with `^NQsys_idIN<ids>` (the `first_reported_by_task.value`s whose class is `incident`).

```http
GET https://<instance>.service-now.com/api/now/table/incident?sysparm_query=problem_id%3D<prb>%5ENQparent%3D<prb>%5ENQsys_id%3D<origin>&sysparm_fields=sys_id,number,state,active,priority,opened_at,closed_at,cmdb_ci,problem_id,problem_id.number,problem_id.active,parent,parent.number,parent.sys_class_name,parent.active&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Set `link_source` client-side: `incident.problem_id` if `problem_id.value` = `<prb>`, `problem.first_reported_by_task` if `sys_id.value` = the problem's `first_reported_by_task.value`, `incident.parent` if `parent.value` = `<prb>`; list all that match.

Incident counts per problem without reading rows (Aggregate API). With `incident.problem_id`:

```http
GET https://<instance>.service-now.com/api/now/stats/incident?sysparm_query=problem_id.active%3Dtrue&sysparm_count=true&sysparm_group_by=problem_id,active&sysparm_display_value=true
```

Child incidents (`parent`):

```http
GET https://<instance>.service-now.com/api/now/stats/incident?sysparm_query=parent.sys_class_name%3Dproblem%5Eparent.active%3Dtrue&sysparm_count=true&sysparm_group_by=parent,active&sysparm_display_value=true
```

`active=true` groups are the open child incidents; sum both groups for the total. Group by `parent` returns its display value (the problem number) with `display_value=true`; use `false` to get sys_ids. Add 1 for the origin incident if it is not also counted. An incident with both `problem_id` and `parent` set to the problem is counted in both calls; for exact totals read the rows and count distinct sys_ids.

### Step 3, fixing changes (both mechanisms)

`problem.rfc` gave at most one change in step 1 (the single field). The "Change Requests" related list holds the changes whose `parent` is the problem (verified in data; see TL;DR). Neither covers the other. Read both in one call with `^NQ`, `rfc` first:

```text
sys_id=<rfc sys_id from step 1>^NQparent=<prb>
```

For all open problems: `sys_idIN<rfc ids>`, then add `^NQparent.sys_class_name=problem^parent.active=true`.

```http
GET https://<instance>.service-now.com/api/now/table/change_request?sysparm_query=sys_id%3D<rfc>%5ENQparent%3D<prb>&sysparm_fields=sys_id,number,type,state,active,start_date,end_date,closed_at,close_code,cmdb_ci,parent,parent.number,parent.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Set `link_source` client-side: `problem.rfc` if `sys_id.value` = the problem's `rfc.value`, `change_request.parent` if `parent.value` = `<prb>`, both if both. Change `state` values are negative while open (-5 New … 0 Review, 3 Closed, 4 Canceled).

### Step 4, problem tasks

```http
GET https://<instance>.service-now.com/api/now/table/problem_task?sysparm_query=problem%3D<prb>%5EORDERBYnumber&sysparm_fields=sys_id,number,problem,problem.number,problem_task_type,state,active,close_code,assignment_group,assigned_to,cmdb_ci,opened_at,closed_at&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

All open problems: `problem.active=true^ORDERBYproblem.number`.

### Step 5, CIs (affected and impacted)

```text
task=<prb>
```

```http
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=task%3D<prb>&sysparm_fields=sys_id,task,task.number,ci_item,ci_item.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

```http
GET https://<instance>.service-now.com/api/now/table/task_cmdb_ci_service?sysparm_query=task%3D<prb>&sysparm_fields=sys_id,task,task.number,cmdb_ci_service,cmdb_ci_service.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

All open problems: `task.sys_class_name=problem^task.active=true`. Output rows: `ci_sys_id` = `ci_item.value` / `cmdb_ci_service.value` (and step 1 `cmdb_ci.value` as `link_type = primary`).

### Step 6, known error and other articles

The primary article is step 1 `primary_known_error_article`. Every article created from the problem (including older versions and non-known-error articles):

```http
GET https://<instance>.service-now.com/api/now/table/kb_knowledge?sysparm_query=source%3D<prb>%5EORDERBYDESCsys_created_on&sysparm_fields=sys_id,number,short_description,workflow_state,kb_knowledge_base,valid_to,sys_class_name,source&sysparm_display_value=all&sysparm_exclude_reference_link=true
```

`sys_class_name.value` = `kb_template_known_error_article` marks a known error article (concept page; verify on instance).

### Optional step 7, work note count

Journal entries are not reference-linked (see [12](12-worklog-timeline.md)):

```http
GET https://<instance>.service-now.com/api/now/stats/sys_journal_field?sysparm_query=name%3Dproblem%5Eelement_id%3D<prb>%5Eelement%3Dwork_notes&sysparm_count=true
```

## Database view (sys_db_view)

View `u_problem_incident_v`: one row per problem with its origin incident (`first_reported_by_task`); problems with no origin incident still appear (left join). The fixing change from `rfc`, the primary CI and the primary article are 1:1 and can ride along.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `problem` | `prb` | *(blank)* | — |
| 200 | `incident` | `inc` | `inc_sys_id=prb_first_reported_by_task` | true |
| 300 | `cmdb_ci` | `ci` | `ci_sys_id=prb_cmdb_ci` | true |
| 400 | `change_request` | `chg` | `chg_sys_id=prb_rfc` | true |
| 500 | `kb_knowledge` | `kb` | `kb_sys_id=prb_primary_known_error_article` | true |
| 600 | `sys_user_group` | `ag` | `ag_sys_id=prb_assignment_group` | true |
| 700 | `sys_user` | `asg` | `asg_sys_id=prb_assigned_to` | true |

```text
prb_active=true^ORDERBYprb_number^ORDERBYinc_number
```

```http
GET https://<instance>.service-now.com/api/now/table/u_problem_incident_v?sysparm_query=prb_active%3Dtrue%5EORDERBYprb_number%5EORDERBYinc_number&sysparm_fields=prb_sys_id,prb_number,prb_short_description,prb_state,prb_problem_state,prb_resolution_code,prb_known_error,prb_major_problem,ag_name,asg_name,ci_sys_id,ci_name,ci_sys_class_name,chg_sys_id,chg_number,chg_state,chg_active,kb_number,kb_workflow_state,inc_sys_id,inc_number,inc_state,inc_active,inc_opened_at&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `prb_sys_id` is `task_sys_id`; `ci_sys_id` is the problem's primary CI (the view exposes it because the CI table has prefix `ci`).
- `prb_state`, `inc_state`, `chg_state`, `ci_sys_class_name` are raw values in the view; `sysparm_display_value=true` labels them.
- Joining `incident` on `prb_first_reported_by_task` keeps only origin tasks that are incidents; other origin classes give empty `inc_*` columns.
- Linked incidents (`incident.problem_id` = problem; ITSM apps): a sibling view with order 200 replaced by `incident` (`inc`, `inc_problem_id=prb_sys_id`, left join). One row per problem × linked incident.
- Child incidents (`incident.parent` = problem): build a sibling view with order 200 replaced by `incident` (`inc`, `inc_parent=prb_sys_id`, left join). That gives one row per problem × child incident; count them with the Aggregate API on the view: `/api/now/stats/u_problem_child_inc_v?sysparm_query=prb_active=true^inc_sys_idISNOTEMPTY&sysparm_count=true&sysparm_group_by=prb_number,inc_active`.
- Problem tasks, `change_request.parent` changes, `task_ci` rows and `kb_knowledge.source` articles each multiply rows. Build sibling views with the same first table (for example `problem_task` prefix `ptk`, `ptk_problem=prb_sys_id`, left join) or use REST steps 3–6.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/16-problem-with-incidents-changes-cis.md](mssql/16-problem-with-incidents-changes-cis.md), which has complete T-SQL statements.

### Detail: one row per problem × related record

`related_type` is `incident`, `change`, `problem_task`, `ci` or `kb_article`; `link_source` names the column or table. `ci_sys_id` is the CI of that row: the incident's / change's / task's primary CI, or the linked CI itself for `ci` rows.

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
prb AS (                                   -- pick ONE filter
  SELECT p.* FROM problem p
  WHERE p.active = true                    -- all open problems
  -- WHERE p.number = 'PRB0040001'         -- one problem
),
related AS (
  -- origin incident (problem.first_reported_by_task; joining incident keeps only incident origins)
  SELECT p.sys_id AS problem_sys_id, 'incident' AS related_type, 'problem.first_reported_by_task' AS link_source,
         'incident' AS related_table, 'state' AS state_element,
         i.sys_id AS related_sys_id, i.number AS related_number,
         CAST(i.state AS VARCHAR(40)) AS related_state_value, i.active AS related_active,
         i.opened_at AS related_opened_at, i.closed_at AS related_closed_at, i.cmdb_ci AS ci_sys_id
  FROM prb p JOIN incident i ON i.sys_id = p.first_reported_by_task
  UNION ALL
  -- linked incidents (incident.problem_id = problem; added by the ITSM apps, drop if the column is missing)
  SELECT i.problem_id, 'incident', 'incident.problem_id', 'incident', 'state',
         i.sys_id, i.number, CAST(i.state AS VARCHAR(40)), i.active, i.opened_at, i.closed_at, i.cmdb_ci
  FROM incident i JOIN prb p ON p.sys_id = i.problem_id
  UNION ALL
  -- child incidents (incident.parent = problem)
  SELECT i.parent, 'incident', 'incident.parent', 'incident', 'state',
         i.sys_id, i.number, CAST(i.state AS VARCHAR(40)), i.active, i.opened_at, i.closed_at, i.cmdb_ci
  FROM incident i JOIN prb p ON p.sys_id = i.parent
  UNION ALL
  -- fixing change, single field (problem.rfc; verified in data)
  SELECT p.sys_id, 'change', 'problem.rfc', 'change_request', 'state',
         c.sys_id, c.number, CAST(c.state AS VARCHAR(40)), c.active, c.opened_at, c.closed_at, c.cmdb_ci
  FROM prb p JOIN change_request c ON c.sys_id = p.rfc
  UNION ALL
  -- fixing changes, related list (change_request.parent = problem; verified in data)
  SELECT c.parent, 'change', 'change_request.parent', 'change_request', 'state',
         c.sys_id, c.number, CAST(c.state AS VARCHAR(40)), c.active, c.opened_at, c.closed_at, c.cmdb_ci
  FROM change_request c JOIN prb p ON p.sys_id = c.parent
  UNION ALL
  -- problem tasks
  SELECT pt.problem, 'problem_task', 'problem_task.problem', 'problem_task', 'state',
         pt.sys_id, pt.number, CAST(pt.state AS VARCHAR(40)), pt.active, pt.opened_at, pt.closed_at, pt.cmdb_ci
  FROM problem_task pt JOIN prb p ON p.sys_id = pt.problem
  UNION ALL
  -- CIs: primary
  SELECT p.sys_id, 'ci', 'problem.cmdb_ci', NULL, NULL,
         NULL, NULL, NULL, NULL, NULL, NULL, p.cmdb_ci
  FROM prb p WHERE p.cmdb_ci IS NOT NULL
  UNION ALL
  -- CIs: affected (task_ci)
  SELECT tc.task, 'ci', 'task_ci', NULL, NULL,
         tc.sys_id, NULL, NULL, NULL, NULL, NULL, tc.ci_item
  FROM task_ci tc JOIN prb p ON p.sys_id = tc.task
  UNION ALL
  -- CIs: impacted services (task_cmdb_ci_service)
  SELECT ts.task, 'ci', 'task_cmdb_ci_service', NULL, NULL,
         ts.sys_id, NULL, NULL, NULL, NULL, NULL, ts.cmdb_ci_service
  FROM task_cmdb_ci_service ts JOIN prb p ON p.sys_id = ts.task
  UNION ALL
  -- primary known error article (problem.primary_known_error_article)
  SELECT p.sys_id, 'kb_article', 'problem.primary_known_error_article', 'kb_knowledge', 'workflow_state',
         kb.sys_id, kb.number, kb.workflow_state, NULL, kb.sys_created_on, NULL, NULL
  FROM prb p JOIN kb_knowledge kb ON kb.sys_id = p.primary_known_error_article
  UNION ALL
  -- any article created from the problem (kb_knowledge.source)
  SELECT kb.source, 'kb_article', 'kb_knowledge.source', 'kb_knowledge', 'workflow_state',
         kb.sys_id, kb.number, kb.workflow_state, NULL, kb.sys_created_on, NULL, NULL
  FROM kb_knowledge kb JOIN prb p ON p.sys_id = kb.source
)
SELECT
  p.sys_id                                  AS task_sys_id,
  p.number,
  p.short_description,
  COALESCE(pst.label, pst_task.label)       AS state_label,
  plg.label                                 AS legacy_problem_state_label,
  rc.label                                  AS resolution_code_label,
  p.known_error,
  p.major_problem,
  ag.name                                   AS assignment_group_name,
  asg.name                                  AS coordinator_name,       -- assigned_to
  r.related_type,
  r.link_source,
  r.related_sys_id,
  r.related_number,
  COALESCE(rst.label, rst_task.label, r.related_state_value) AS related_state_label,
  CASE WHEN r.related_active = true THEN 'open'
       WHEN r.related_active = false THEN 'closed' END AS related_open_closed,
  r.related_opened_at,
  r.related_closed_at,
  r.ci_sys_id,
  ci.name                                   AS ci_name,
  ccls.label                                AS ci_class_label
FROM prb p
LEFT JOIN related r           ON r.problem_sys_id = p.sys_id
LEFT JOIN cmdb_ci ci          ON ci.sys_id  = r.ci_sys_id
LEFT JOIN sys_db_object ccls  ON ccls.name  = ci.sys_class_name
LEFT JOIN sys_user_group ag   ON ag.sys_id  = p.assignment_group
LEFT JOIN sys_user asg        ON asg.sys_id = p.assigned_to
LEFT JOIN choice_en pst       ON pst.name = 'problem' AND pst.element = 'state'
                             AND pst.value = CAST(p.state AS VARCHAR(40))
LEFT JOIN choice_en pst_task  ON pst_task.name = 'task' AND pst_task.element = 'state'
                             AND pst_task.value = CAST(p.state AS VARCHAR(40))
LEFT JOIN choice_en plg       ON plg.name = 'problem' AND plg.element = 'problem_state'
                             AND plg.value = CAST(p.problem_state AS VARCHAR(40))
LEFT JOIN choice_en rc        ON rc.name = 'problem' AND rc.element = 'resolution_code'
                             AND rc.value = p.resolution_code
LEFT JOIN choice_en rst       ON rst.name = r.related_table AND rst.element = r.state_element
                             AND rst.value = r.related_state_value
LEFT JOIN choice_en rst_task  ON rst_task.name = 'task' AND rst_task.element = 'state'
                             AND r.state_element = 'state'
                             AND rst_task.value = r.related_state_value
ORDER BY p.number, r.related_type, r.related_number, ci.name;
```

- An incident or change linked several ways appears once per link (`incident.problem_id`, `problem.first_reported_by_task`, `incident.parent`; `problem.rfc`, `change_request.parent`). Collapse on (`task_sys_id`, `related_sys_id`) with `MIN(link_source)` / a list if you want one row.
- `kb_knowledge.workflow_state` labels come from `sys_choice` (`name = kb_knowledge`) if the instance defines them; otherwise the raw value is shown.

### Summary: one row per problem

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
)
SELECT
  p.sys_id                                    AS task_sys_id,
  p.number,
  p.short_description,
  COALESCE(pst.label, pst_task.label)         AS state_label,
  plg.label                                   AS legacy_problem_state_label,
  rc.label                                    AS resolution_code_label,
  p.known_error,
  p.major_problem,
  p.opened_at,
  p.resolved_at,
  ag.name                                     AS assignment_group_name,
  cc.name                                     AS assignment_group_cost_center,
  asg.name                                    AS coordinator_name,
  opn.name                                    AS opened_by_name,
  cnf.name                                    AS confirmed_by_name,
  fxb.name                                    AS fix_by_name,
  rsv.name                                    AS resolved_by_name,
  p.cmdb_ci                                   AS ci_sys_id,             -- primary CI
  ci.name                                     AS ci_name,
  CASE WHEN COALESCE(p.cause_notes, '') <> '' THEN 'Y' ELSE 'N' END AS has_cause_notes,
  CASE WHEN COALESCE(p.workaround,  '') <> '' THEN 'Y' ELSE 'N' END AS has_workaround,
  CASE WHEN COALESCE(p.fix_notes,   '') <> '' THEN 'Y' ELSE 'N' END AS has_fix_notes,
  (SELECT COUNT(*) FROM incident i                -- drop i.problem_id if the column is missing
     WHERE i.problem_id = p.sys_id OR i.sys_id = p.first_reported_by_task
        OR i.parent = p.sys_id)                                                         AS incidents_total,
  (SELECT COUNT(*) FROM incident i
     WHERE (i.problem_id = p.sys_id OR i.sys_id = p.first_reported_by_task
            OR i.parent = p.sys_id)
       AND i.active = true)                                                             AS incidents_open,
  ot.number                                   AS origin_task_number,
  ot.sys_class_name                           AS origin_task_class,
  (SELECT COUNT(DISTINCT c.sys_id) FROM change_request c
     WHERE c.sys_id = p.rfc OR c.parent = p.sys_id)                                     AS changes_total,
  (SELECT COUNT(DISTINCT c.sys_id) FROM change_request c
     WHERE (c.sys_id = p.rfc OR c.parent = p.sys_id) AND c.active = true)               AS changes_open,
  rfc.number                                  AS rfc_number,
  (SELECT COUNT(*) FROM problem_task pt WHERE pt.problem = p.sys_id)                     AS problem_tasks_total,
  (SELECT COUNT(*) FROM problem_task pt WHERE pt.problem = p.sys_id AND pt.active = true) AS problem_tasks_open,
  (SELECT COUNT(DISTINCT tc.ci_item) FROM task_ci tc WHERE tc.task = p.sys_id)           AS affected_ci_count,
  kb.number                                   AS known_error_article_number,
  kb.workflow_state                           AS known_error_article_state,
  (SELECT COUNT(*) FROM sys_journal_field j
     WHERE j.name = 'problem' AND j.element_id = p.sys_id AND j.element = 'work_notes')  AS work_note_count
FROM problem p
LEFT JOIN sys_user_group ag    ON ag.sys_id  = p.assignment_group
LEFT JOIN cmn_cost_center cc   ON cc.sys_id  = ag.cost_center
LEFT JOIN sys_user asg         ON asg.sys_id = p.assigned_to
LEFT JOIN sys_user opn         ON opn.sys_id = p.opened_by
LEFT JOIN sys_user cnf         ON cnf.sys_id = p.confirmed_by
LEFT JOIN sys_user fxb         ON fxb.sys_id = p.fix_by
LEFT JOIN sys_user rsv         ON rsv.sys_id = p.resolved_by
LEFT JOIN cmdb_ci ci           ON ci.sys_id  = p.cmdb_ci
LEFT JOIN change_request rfc   ON rfc.sys_id = p.rfc
LEFT JOIN task ot               ON ot.sys_id  = p.first_reported_by_task
LEFT JOIN kb_knowledge kb      ON kb.sys_id  = p.primary_known_error_article
LEFT JOIN choice_en pst        ON pst.name = 'problem' AND pst.element = 'state'
                              AND pst.value = CAST(p.state AS VARCHAR(40))
LEFT JOIN choice_en pst_task   ON pst_task.name = 'task' AND pst_task.element = 'state'
                              AND pst_task.value = CAST(p.state AS VARCHAR(40))
LEFT JOIN choice_en plg        ON plg.name = 'problem' AND plg.element = 'problem_state'
                              AND plg.value = CAST(p.problem_state AS VARCHAR(40))
LEFT JOIN choice_en rc         ON rc.name = 'problem' AND rc.element = 'resolution_code'
                              AND rc.value = p.resolution_code
WHERE p.active = true               -- or: p.number = 'PRB0040001'
ORDER BY incidents_open DESC, p.number;
```

Incident tasks are work under **incidents**, not problems. To count them for a problem's incidents add `(SELECT COUNT(*) FROM incident_task it JOIN incident i ON i.sys_id = it.incident WHERE i.problem_id = p.sys_id OR i.sys_id = p.first_reported_by_task OR i.parent = p.sys_id)`.

### Replicator notes

- **Per-class tables.** The SQL reads `problem`, `incident`, `change_request`, `problem_task` with their inherited columns (`active`, `state`, `cmdb_ci`, `parent`). If your replicator writes only `task`, replace each with `task WHERE sys_class_name = '<table>'` and join the class table for class-only columns (`problem_id`, `first_reported_by_task`, `rfc`, `known_error`, `problem_task_type`, `type`). `origin_task_number` reads `task` directly; with per-class tables only, look the origin up in `incident` (and any other origin class you use).
- **Long text.** `cause_notes`, `workaround`, `fix_notes` may be truncated or stored as CLOB; the `COALESCE(..., '') <> ''` test may need `LENGTH(...) > 0` or a CLOB-safe function in your dialect.
- **`dv_` columns** (`dv_state`, `dv_assignment_group`) replace the `choice_en` and lookup joins; keep raw columns for filters.
- **JSON references** `{"link","value"}`: extract `value` first.

## Notes / pitfalls

- **Incident → problem lives in three places.** `incident.problem_id` is the primary link (added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them; check with `sys_dictionary?sysparm_query=name=incident^element=problem_id` if unsure). `problem.first_reported_by_task` holds one origin task (check its class; it is not always an incident). `incident.parent` holds any number of child incidents. `task_rel_task` was not on the checked instance, even after installing the ITSM apps. `related_incidents` is a stored counter (inferred), not a link.
- **`parent` is generic.** `incident.parent` points at `task`; it may hold another task type. Filter `parent.sys_class_name = problem` (REST) or join to `problem` (SQL).
- **Two change mechanisms.** `problem.rfc` holds one change (single field); Create Normal Change on a problem sets it. `change_request.parent` = the problem holds many; the problem's "Change Requests" related list writes it, and Create Normal Change does not. Both are verified in data and neither covers the other. Read both, `rfc` first. A change's `parent` can point at any task, so filter `parent.sys_class_name = problem` when starting from changes.
- **Known error.** New model: `known_error = true` (inferred) or a linked article. Legacy model: `state` or `problem_state` = 2. A problem closed with Risk Accepted is the new-model equivalent of legacy Known Error (migration maps 2 → 107 Risk Accepted).
- **Duplicates.** A problem closed as Duplicate has its tasks moved to `duplicate_of` (`incident.problem_id` is the default entry in `problem.duplicate.records_to_move`, so incidents linked by `problem_id` move; incidents linked only by `parent` or `first_reported_by_task` are not in the default list and most likely stay, so without `problem_id` probably no incidents move). A test of this on a Brazil PDI was attempted, but the instance would not let the problems be progressed or resolved, so the behaviour is still untested. Follow `duplicate_of` to the surviving problem if counts look empty.
- **State labels.** Map `problem.state` with `name = problem` first, then `task`. The `task` base list has different meanings for the same numbers.
- **Open counts** use `active`. Resolved incidents can still be `active = true` until Closed.

## Gaps

- No "problem owner" or "problem manager" column in schema/. `assigned_to` is the coordinator.
- No column on `problem` lists all its incidents. If an instance links incidents by another column or a custom M2M table, these queries miss them; check `sys_dictionary?sysparm_query=reference=problem`.
- The "Change Requests" related list writes `change_request.parent` = the problem (verified in data: CHG0030002 added to PRB0040001 through the list matched `parent.number=PRB0040001`). This matches the `problem.fix.records` default. Create Normal Change set `problem.rfc`, not `change_request.parent`. No dedicated problem ↔ change link table is known. CHG0030001 (in PRB0040001's `rfc`) does not appear in the problem's "Change Requests" related list, so that list is not built on `problem.rfc`; read `problem.rfc` separately, it is not covered by the list.
- `problem.known_error`, `problem.problem_state`, `problem.related_incidents`, `problem.reopen_count`, `workaround_communicated_*`, `fix_communicated_*` are inferred.
- `kb_template_known_error_article` (extends `kb_knowledge`) adds `kb_description`, `kb_cause` and `kb_workaround` (see tables/kb_template_known_error_article.md). This query reads only the `kb_knowledge` columns; join the child table on `sys_id` for the article's cause and workaround text. `workflow_state` values are not documented.
- `task_service_offering` rows for problems are documented in the concept page but not used here (see [10](10-task-with-related-cis.md) for the pattern).
- `sys_choice` and `sys_db_object` are platform metadata tables, not covered by schema/.
