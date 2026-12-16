---
title: "Root-cause chain: incident → problem → fixing change → change CIs, plus changes that caused incidents (incident.caused_by)"
kind: query
release: brazil
base_table: incident
tags: [root-cause, chain, incident, problem, change_request, problem_id, caused_by, causing-change, itsm-apps, first_reported_by_task, parent, rfc, fix-change, task_ci, cmdb_ci, display-values, choice-labels]
uses:
  - incident.sys_id
  - incident.number
  - incident.short_description
  - incident.state
  - incident.active
  - incident.priority
  - incident.opened_at
  - incident.resolved_at
  - incident.closed_at
  - incident.cmdb_ci
  - incident.parent
  - incident.problem_id
  - incident.rfc
  - incident.caused_by
  - incident.close_code
  - problem.sys_id
  - problem.number
  - problem.state
  - problem.problem_state
  - problem.resolution_code
  - problem.active
  - problem.opened_at
  - problem.resolved_at
  - problem.first_reported_by_task
  - problem.rfc
  - problem.known_error
  - change_request.sys_id
  - change_request.number
  - change_request.type
  - change_request.state
  - change_request.active
  - change_request.start_date
  - change_request.end_date
  - change_request.closed_at
  - change_request.close_code
  - change_request.cmdb_ci
  - change_request.parent
  - change_request.assignment_group
  - task_ci.task
  - task_ci.ci_item
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - incident:cmdb_ci.sys_class_name
  - incident:parent.number
  - incident:parent.sys_class_name
  - incident:parent.active
  - incident:problem_id.number
  - incident:problem_id.state
  - incident:problem_id.active
  - incident:problem_id.rfc
  - incident:problem_id.rfc.number
  - incident:rfc.number
  - incident:rfc.state
  - incident:rfc.active
  - incident:rfc.closed_at
  - incident:rfc.close_code
  - incident:caused_by.number
  - incident:caused_by.state
  - incident:caused_by.end_date
  - incident:caused_by.closed_at
  - incident:caused_by.close_code
  - incident:caused_by.cmdb_ci
  - problem:first_reported_by_task.number
  - problem:first_reported_by_task.sys_class_name
  - problem:first_reported_by_task.opened_at
  - problem:rfc.state
  - problem:rfc.active
  - problem:rfc.closed_at
  - problem:rfc.close_code
  - change_request:parent.number
  - change_request:parent.sys_class_name
  - task_ci:task.number
  - task_ci:task.sys_class_name
  - task_ci:ci_item.sys_class_name
---

# Root-cause chain: incident → problem → change → CIs

> **How the chain links on Brazil:** `incident.problem_id` → `problem` (label "Problem") is the primary incident → problem link, `incident.rfc` → `change_request` (label "Change Request") is the change raised to fix the incident, and `incident.caused_by` → `change_request` (label "Caused by Change") is the change that caused it. All three columns are verified on Brazil. `incident.problem_id` and `incident.rfc` are also verified in data; so is `incident.caused_by` (CHG0040018 on INC0000014). They are added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them. Check with `sys_dictionary` (`name=incident^elementINproblem_id,rfc,caused_by`) if unsure. The other verified links stay as secondary or fallback paths: `problem.first_reported_by_task` (the incident is the problem's origin task; set on 7 of 24 demo problems) and `incident.parent` = the problem (0 rows in demo data). Problem → fix change has two independent mechanisms, both verified in data; neither covers the other, so read both: `problem.rfc` (single field) and `change_request.parent` = the problem (the problem's "Change Requests" related list). If the three columns are missing, drop their branches; the `task.parent` section at the end is the fallback for incident ↔ change.

**TL;DR for models:** Follow the root cause forwards: incident → problem → fixing change → the change's CIs. Then, separately, list the changes that caused incidents (`incident.caused_by`) with counts. All links are reference columns; none is a link table except the CI step.

| Hop | Column | Meaning | Confidence |
|---|---|---|---|
| incident → problem (primary) | `incident.problem_id` → `problem` | the incident's Problem field | instance; ITSM apps; verified in data |
| incident → problem (origin) | `problem.first_reported_by_task` → `task` = the incident | the problem was raised from this incident (one origin per problem) | instance |
| incident → problem (child) | `incident.parent` → `task` = the problem | incident attached under the problem | instance (column exists; may be empty) |
| incident → fix change (direct) | `incident.rfc` → `change_request` | the change raised to fix the incident | instance; ITSM apps; verified in data (Create Normal Change on an incident sets it) |
| problem → fix change (single field) | `problem.rfc` → `change_request` | "Change request" field on the problem | instance; verified in data (Create Normal Change on a problem sets it) |
| problem → fix changes (related list) | `change_request.parent` = problem | the problem's "Change Requests" related list (many) | instance; verified in data (the related list writes it); not set by Create Normal Change (`problem.fix.records` defaults to it) |
| change → CIs | `change_request.cmdb_ci`, `task_ci` (`task` = change) | primary and affected CIs of the change | documented / `task_ci.task` inferred |
| incident ← causing change | `incident.caused_by` → `change_request` | the change that caused the incident | instance; ITSM apps; verified in data: setting Caused by Change = CHG0040018 on INC0000014 |
| incident ↔ change (fallback) | `incident.parent` = change, or `change_request.parent` = incident | **unverified**: only says the records are parent/child; use only where `rfc` / `caused_by` are missing | instance (column); meaning unverified |

`problem_link_source` says which column tied the incident to the problem: `incident.problem_id`, `problem.first_reported_by_task` or `incident.parent`. `fix_link_source` says which column gave the fix change: `incident.rfc`, `problem.rfc` or `change_request.parent`. `change_link_source` on causing changes is `incident.caused_by` (or a `task.parent` fallback). `fix_change_outcome` is `closed` (change `state` 3 and inactive), `canceled` (`state` 4), `open` (`active = true`), else `other`. Keep task numbers, state labels and dates at every level; keys are `task_sys_id` (the incident), `problem_sys_id`, `fix_change_sys_id`, and `ci_sys_id` wherever a CI appears. Background: [concepts/problem-management.md](../concepts/problem-management.md), [16](16-problem-with-incidents-changes-cis.md), [17](17-ci-to-problems-and-known-errors.md).

**Inferred:** `problem.problem_state`, `problem.known_error`, `task_ci.task`. Change `close_code` values (`successful`, `successful_issues`, `unsuccessful`) are general platform knowledge, not in schema/ choices.

## State values used

| Table | `sys_choice` name | Values |
|---|---|---|
| `incident.state` | `incident` | 1 New, 2 In Progress, 3 On Hold, 6 Resolved, 7 Closed, 8 Canceled (1, 3, 8 inferred) |
| `problem.state` | `problem` | 101 New … 104 Fix in Progress, 106 Resolved, 107 Closed; legacy 1–4 (also `problem_state`) |
| `change_request.state` | `change_request` | -5 New, -4 Assess, -3 Authorize, -2 Scheduled, -1 Implement, 0 Review, 3 Closed, 4 Canceled |

## REST Table API

With `incident.problem_id` (→ `problem`), REST can dot-walk from the incident to its problem and on to `problem_id.rfc`. The other two links cannot: `first_reported_by_task` is on the problem, and `incident.parent` points at `task`, so problem-only columns (`rfc`, `resolution_code`) are not reachable through it. Read incidents, then problems, then changes, and join client-side on sys_ids.

### Step 1, the incident(s)

One incident: `number=INC0010001`. All recent incidents with a problem (`problem_id`) or a problem as parent:

```text
problem_idISNOTEMPTY^opened_at>=javascript:gs.daysAgoStart(90)^NQparent.sys_class_name=problem^opened_at>=javascript:gs.daysAgoStart(90)
```

Recent incidents that are a problem's origin are found from the problem side (step 2, second form).

```http
GET https://<instance>.service-now.com/api/now/table/incident?sysparm_query=number%3DINC0010001&sysparm_fields=sys_id,number,short_description,state,active,priority,opened_at,resolved_at,closed_at,close_code,cmdb_ci,cmdb_ci.sys_class_name,problem_id,problem_id.number,problem_id.state,problem_id.active,problem_id.rfc,problem_id.rfc.number,rfc,rfc.number,rfc.state,rfc.active,rfc.closed_at,rfc.close_code,caused_by,caused_by.number,parent,parent.number,parent.sys_class_name,parent.active&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `problem_id.value` is the problem (`problem_link_source = incident.problem_id`); `rfc.value` is the direct fix change (`fix_link_source = incident.rfc`); `caused_by.value` is the causing change (step 5).
- `parent.sys_class_name.value` = `problem` means the incident is a child of that problem; `change_request` means a parent change (step 6 fallback).
- If the instance lacks `problem_id`, `rfc` and `caused_by`, drop them from the query and fields.

### Step 2, the problems (all three links) with the `rfc` change dot-walked

`<inc ids>` = incident sys_ids from step 1; `<prb ids>` = the `problem_id.value`s from step 1, plus the `parent.value`s whose class is `problem`.

```text
first_reported_by_taskIN<inc ids>^NQsys_idIN<prb ids>
```

Starting from the problem side instead (recent incident origins): `first_reported_by_task.sys_class_name=incident^first_reported_by_task.opened_at>=javascript:gs.daysAgoStart(90)`.

```http
GET https://<instance>.service-now.com/api/now/table/problem?sysparm_query=first_reported_by_taskIN<inc ids>%5ENQsys_idIN<prb ids>&sysparm_fields=sys_id,number,state,problem_state,active,resolution_code,known_error,opened_at,resolved_at,first_reported_by_task,first_reported_by_task.number,first_reported_by_task.sys_class_name,rfc,rfc.state,rfc.active,rfc.closed_at,rfc.close_code&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- Set `problem_link_source` client-side: `incident.problem_id` if the incident's `problem_id.value` is this problem, `problem.first_reported_by_task` if `first_reported_by_task.value` is the incident, `incident.parent` if the incident's `parent.value` is this problem; list all that match.
- `rfc.display_value` is the change number, `rfc.value` the change sys_id.
- Label `state` from the `problem` and `change_request` choice lists, not `task`.

### Step 3, problem → change through the related list (`change_request.parent`)

`<prb ids>` = all problem sys_ids from step 2.

```http
GET https://<instance>.service-now.com/api/now/table/change_request?sysparm_query=parentIN<prb ids>%5EORDERBYnumber&sysparm_fields=sys_id,number,type,state,active,start_date,end_date,closed_at,close_code,assignment_group,cmdb_ci,parent,parent.number,parent.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

The problem's "Change Requests" related list writes this link (verified in data); Create Normal Change does not set it. Merge with `problem.rfc` from step 2 (the single field) and `incident.rfc` from step 1 (de-duplicate on change sys_id; `fix_link_source` lists every column that gave it).

### Step 4, CIs of all changes in the chain

`<chg ids>` = fix changes (steps 1–3). The primary CI is `cmdb_ci` from step 3 (or read `change_request?sys_idIN<chg ids>&sysparm_fields=sys_id,number,cmdb_ci`). Affected CIs:

```http
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=taskIN<chg ids>&sysparm_fields=task,task.number,task.sys_class_name,ci_item,ci_item.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

### Step 5, changes that caused incidents (`incident.caused_by`)

`incident.caused_by` is added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them.

```text
caused_byISNOTEMPTY^opened_at>=javascript:gs.daysAgoStart(90)
```

```http
GET https://<instance>.service-now.com/api/now/table/incident?sysparm_query=caused_byISNOTEMPTY%5Eopened_at%3E%3Djavascript:gs.daysAgoStart(90)&sysparm_fields=sys_id,number,state,active,opened_at,cmdb_ci,caused_by,caused_by.number,caused_by.state,caused_by.end_date,caused_by.closed_at,caused_by.close_code,caused_by.cmdb_ci&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Counts per causing change (Aggregate API):

```http
GET https://<instance>.service-now.com/api/now/stats/incident?sysparm_query=caused_byISNOTEMPTY%5Eopened_at%3E%3Djavascript:gs.daysAgoStart(90)&sysparm_count=true&sysparm_group_by=caused_by,active&sysparm_display_value=true
```

`active=true` groups are open incidents; sum both groups for the total. `change_link_source = incident.caused_by`.

### Optional step 6, `task.parent` fallback (unverified)

Only for instances without `rfc` / `caused_by`. `task.parent` between an incident and a change does not say whether the change caused or fixed the incident, and it has not been seen populated in data. Label rows `change_link_source` = `change_request.parent` or `incident.parent`; do not call them causing changes. Read `change_request?sysparm_query=parentIN<inc ids>` (fields as step 3) and the step 1 rows whose `parent.sys_class_name.value` = `change_request`.

## Database view (sys_db_view)

View `u_inc_prb_chg_chain_v`: one row per incident with its problem (`incident.problem_id`), the problem's `rfc` change, the incident's own fix change (`incident.rfc`), its causing change (`incident.caused_by`) and the CIs. Every join is 1:1 and left, so incidents without a problem still appear. Needs the three incident columns, added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `incident` | `inc` | *(blank)* | — |
| 200 | `cmdb_ci` | `ci` | `ci_sys_id=inc_cmdb_ci` | true |
| 300 | `problem` | `prb` | `prb_sys_id=inc_problem_id` | true |
| 400 | `change_request` | `fix` | `fix_sys_id=prb_rfc` | true |
| 500 | `cmdb_ci` | `fixci` | `fixci_sys_id=fix_cmdb_ci` | true |
| 600 | `change_request` | `irfc` | `irfc_sys_id=inc_rfc` | true |
| 700 | `change_request` | `cause` | `cause_sys_id=inc_caused_by` | true |

```http
GET https://<instance>.service-now.com/api/now/table/u_inc_prb_chg_chain_v?sysparm_query=prb_sys_idISNOTEMPTY%5ENQirfc_sys_idISNOTEMPTY%5ENQcause_sys_idISNOTEMPTY%5EORDERBYDESCinc_opened_at&sysparm_fields=inc_sys_id,inc_number,inc_state,inc_opened_at,inc_resolved_at,ci_sys_id,ci_name,prb_sys_id,prb_number,prb_state,prb_resolution_code,fix_sys_id,fix_number,fix_state,fix_active,fix_closed_at,fix_close_code,fixci_sys_id,fixci_name,irfc_sys_id,irfc_number,irfc_state,cause_sys_id,cause_number,cause_state,cause_closed_at&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `ci_sys_id` is the incident's primary CI; `fixci_sys_id` is the fix change's primary CI.
- Without the ITSM apps (no `problem_id`, `rfc`, `caused_by`): drop orders 600 and 700 and use the verified links for order 300: `prb_first_reported_by_task=inc_sys_id` (origin) or, in a sibling view, `prb_sys_id=inc_parent` (child; joining `problem` drops parents of other classes). Set `problem_link_source` client-side per view.
- Order 400 uses `problem.rfc`, the single field. Changes in the "Change Requests" related list (`change_request.parent`; verified in data) need another sibling: replace order 400 with `change_request` (`fix`, `fix_parent=prb_sys_id`, left join). That multiplies rows per change.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/18-incident-problem-change-chain.md](mssql/18-incident-problem-change-chain.md), which has complete T-SQL statements.

### Chain: one row per incident × problem × fix change

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
inc AS (                                     -- pick ONE filter
  SELECT i.* FROM incident i
  WHERE i.opened_at >= TIMESTAMP '2026-09-01 00:00:00'
  -- WHERE i.number = 'INC0010001'
),
inc_prb AS (                                 -- incident → problem, all three links
  -- incident.problem_id: added by the ITSM apps; drop this branch if the column is missing
  SELECT i.sys_id AS incident_sys_id, i.problem_id AS problem_sys_id,
         'incident.problem_id' AS problem_link_source
  FROM inc i JOIN problem p ON p.sys_id = i.problem_id
  UNION ALL
  SELECT p.first_reported_by_task, p.sys_id, 'problem.first_reported_by_task'
  FROM problem p JOIN inc i ON i.sys_id = p.first_reported_by_task
  UNION ALL
  SELECT i.sys_id, i.parent, 'incident.parent'
  FROM inc i JOIN problem p ON p.sys_id = i.parent
),
fix_changes AS (                             -- problem → change, both mechanisms
  SELECT p.sys_id AS problem_sys_id, p.rfc AS change_sys_id, 'problem.rfc' AS fix_link_source
  FROM problem p WHERE p.rfc IS NOT NULL
  UNION ALL
  SELECT c.parent, c.sys_id, 'change_request.parent'           -- related list; verified in data
  FROM change_request c JOIN problem p ON p.sys_id = c.parent
),
chain AS (
  SELECT ip.incident_sys_id, ip.problem_sys_id, ip.problem_link_source,
         fc.change_sys_id AS fix_change_sys_id, fc.fix_link_source
  FROM inc_prb ip
  LEFT JOIN fix_changes fc ON fc.problem_sys_id = ip.problem_sys_id
  UNION ALL
  -- incident.rfc: direct fix change, no problem hop (added by the ITSM apps; drop if missing)
  SELECT i.sys_id, CAST(NULL AS VARCHAR(32)), CAST(NULL AS VARCHAR(40)), i.rfc, 'incident.rfc'
  FROM inc i WHERE i.rfc IS NOT NULL
)
SELECT
  i.sys_id                                   AS task_sys_id,
  i.number                                   AS incident_number,
  COALESCE(ist.label, ist_task.label)        AS incident_state_label,
  i.opened_at                                AS incident_opened_at,
  i.resolved_at                              AS incident_resolved_at,
  i.closed_at                                AS incident_closed_at,
  i.cmdb_ci                                  AS ci_sys_id,
  ici.name                                   AS ci_name,
  ch.problem_link_source,
  p.sys_id                                   AS problem_sys_id,
  p.number                                   AS problem_number,
  COALESCE(pst.label, plg.label)             AS problem_state_label,
  prc.label                                  AS problem_resolution_code_label,
  p.known_error,
  p.opened_at                                AS problem_opened_at,
  p.resolved_at                              AS problem_resolved_at,
  ch.fix_link_source,
  fx.sys_id                                  AS fix_change_sys_id,
  fx.number                                  AS fix_change_number,
  fxt.label                                  AS fix_change_type_label,
  fst.label                                  AS fix_change_state_label,
  fx.start_date                              AS fix_planned_start,
  fx.end_date                                AS fix_planned_end,
  fx.closed_at                               AS fix_closed_at,
  fx.close_code                              AS fix_close_code,
  CASE WHEN fx.sys_id IS NULL THEN NULL
       WHEN fx.state = 3 AND fx.active = false THEN 'closed'
       WHEN fx.state = 4 THEN 'canceled'
       WHEN fx.active = true THEN 'open'
       ELSE 'other' END                      AS fix_change_outcome,
  fx.cmdb_ci                                 AS fix_change_ci_sys_id,
  fci.name                                   AS fix_change_ci_name
FROM chain ch
JOIN inc i                    ON i.sys_id    = ch.incident_sys_id
LEFT JOIN cmdb_ci ici         ON ici.sys_id  = i.cmdb_ci
LEFT JOIN problem p           ON p.sys_id    = ch.problem_sys_id
LEFT JOIN change_request fx   ON fx.sys_id   = ch.fix_change_sys_id
LEFT JOIN cmdb_ci fci         ON fci.sys_id  = fx.cmdb_ci
LEFT JOIN choice_en ist       ON ist.name = 'incident' AND ist.element = 'state'
                             AND ist.value = CAST(i.state AS VARCHAR(40))
LEFT JOIN choice_en ist_task  ON ist_task.name = 'task' AND ist_task.element = 'state'
                             AND ist_task.value = CAST(i.state AS VARCHAR(40))
LEFT JOIN choice_en pst       ON pst.name = 'problem' AND pst.element = 'state'
                             AND pst.value = CAST(p.state AS VARCHAR(40))
LEFT JOIN choice_en plg       ON plg.name = 'problem' AND plg.element = 'problem_state'
                             AND plg.value = CAST(p.problem_state AS VARCHAR(40))
LEFT JOIN choice_en prc       ON prc.name = 'problem' AND prc.element = 'resolution_code'
                             AND prc.value = p.resolution_code
LEFT JOIN choice_en fst       ON fst.name = 'change_request' AND fst.element = 'state'
                             AND fst.value = CAST(fx.state AS VARCHAR(40))
LEFT JOIN choice_en fxt       ON fxt.name = 'change_request' AND fxt.element = 'type'
                             AND fxt.value = fx.type
ORDER BY i.number, p.number, ch.fix_link_source, fx.number;
```

- Only incidents linked to a problem or with an `incident.rfc` appear. For all incidents, start from `inc` and `LEFT JOIN chain`.
- A problem with no fix change gives one row with empty `fix_*` columns (the `LEFT JOIN fix_changes`). `incident.rfc` rows have empty problem columns.
- An incident linked to the same problem several ways, or a change linked several ways, appears once per link. Collapse on (`task_sys_id`, `fix_change_sys_id`) if you want one row per fix change.

### Change CIs for every change in the chain

Reuse `inc`, `inc_prb`, `fix_changes`, `chain` from above:

```sql
chain_changes AS (
  SELECT DISTINCT fix_change_sys_id AS change_sys_id, 'fix' AS change_role
  FROM chain WHERE fix_change_sys_id IS NOT NULL
),
change_cis AS (
  SELECT c.sys_id AS change_sys_id, c.cmdb_ci AS ci_sys_id, 'primary' AS link_type
  FROM change_request c JOIN chain_changes cc ON cc.change_sys_id = c.sys_id
  WHERE c.cmdb_ci IS NOT NULL
  UNION
  SELECT tc.task, tc.ci_item, 'affected'
  FROM task_ci tc JOIN chain_changes cc ON cc.change_sys_id = tc.task
)
SELECT cc.change_role,
       c.sys_id     AS change_sys_id,
       c.number     AS change_number,
       c.active,
       c.closed_at,
       x.link_type,
       x.ci_sys_id,
       ci.name      AS ci_name,
       ccls.label   AS ci_class_label
FROM chain_changes cc
JOIN change_request c         ON c.sys_id   = cc.change_sys_id
JOIN change_cis x             ON x.change_sys_id = c.sys_id
LEFT JOIN cmdb_ci ci          ON ci.sys_id  = x.ci_sys_id
LEFT JOIN sys_db_object ccls  ON ccls.name  = ci.sys_class_name
ORDER BY cc.change_role, c.number, x.link_type, ci.name;
```

Compare these CIs with the incident's `ci_sys_id`: a fix change that does not touch the incident's CI (or its parents, see [09](09-impact-upward-from-ci.md)) is worth a second look.

### Changes that caused incidents (`incident.caused_by`), with counts

`incident.caused_by` is added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them. If `sys_dictionary` (`name=incident^element=caused_by`) returns nothing, skip this section.

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
inc_chg AS (
  SELECT i.sys_id AS incident_sys_id, i.caused_by AS change_sys_id,
         'incident.caused_by' AS change_link_source
  FROM incident i
  WHERE i.caused_by IS NOT NULL
)
SELECT
  c.sys_id                                                     AS change_sys_id,
  c.number                                                     AS change_number,
  x.change_link_source,
  ct.label                                                     AS change_type_label,
  cs.label                                                     AS change_state_label,
  c.start_date                                                 AS planned_start,
  c.end_date                                                   AS planned_end,
  c.closed_at,
  c.close_code,
  ag.name                                                      AS change_assignment_group,
  c.cmdb_ci                                                    AS ci_sys_id,
  ci.name                                                      AS ci_name,
  COUNT(DISTINCT i.sys_id)                                     AS incidents_caused,
  COUNT(DISTINCT CASE WHEN i.active = true THEN i.sys_id END)  AS incidents_caused_open,
  MIN(i.opened_at)                                             AS first_incident_opened_at,
  MIN(i.number)                                                AS sample_incident_number
FROM inc_chg x
JOIN change_request c        ON c.sys_id  = x.change_sys_id
JOIN incident i              ON i.sys_id  = x.incident_sys_id
LEFT JOIN cmdb_ci ci         ON ci.sys_id = c.cmdb_ci
LEFT JOIN sys_user_group ag  ON ag.sys_id = c.assignment_group
LEFT JOIN choice_en cs       ON cs.name = 'change_request' AND cs.element = 'state'
                            AND cs.value = CAST(c.state AS VARCHAR(40))
LEFT JOIN choice_en ct       ON ct.name = 'change_request' AND ct.element = 'type'
                            AND ct.value = c.type
WHERE i.opened_at >= TIMESTAMP '2026-09-01 00:00:00'
GROUP BY c.sys_id, c.number, x.change_link_source, ct.label, cs.label, c.start_date, c.end_date,
         c.closed_at, c.close_code, ag.name, c.cmdb_ci, ci.name
ORDER BY incidents_caused DESC, c.number;
```

`first_incident_opened_at` next to `planned_end` / `closed_at` shows how soon after the change the incidents started.

**Fallback without `caused_by` (`task.parent`, UNVERIFIED).** Replace `inc_chg` with the two `task.parent` directions below and rename the counts to `incidents_linked`. This link carries no cause/fix meaning and has not been seen populated in data; never label these "causing changes".

```sql
inc_chg AS (
  SELECT c.parent AS incident_sys_id, c.sys_id AS change_sys_id,
         'change_request.parent' AS change_link_source        -- change is a child of the incident
  FROM change_request c JOIN incident i ON i.sys_id = c.parent
  UNION ALL
  SELECT i.sys_id, i.parent, 'incident.parent'                  -- incident is a child of the change
  FROM incident i JOIN change_request c ON c.sys_id = i.parent
)
```

If both return nothing, look for another column with `sys_dictionary?sysparm_query=name=incident^reference=change_request` before reporting "no changes caused incidents".

### Replicator notes

- Needs `incident`, `problem`, `change_request` with inherited columns (`state`, `active`, `cmdb_ci`, `parent`, `closed_at`). With only `task`, filter `sys_class_name` and join class tables for `problem_id`, `caused_by`, `first_reported_by_task`, `rfc`, `type`, `start_date`, `end_date`, `close_code`.
- `change_request.state` is a signed integer; some replicators store choice values as strings (`'-5'`). Keep the `CAST(... AS VARCHAR)` for the choice join and compare numbers carefully.
- `dv_state` / `dv_parent` / `dv_problem_id` / `dv_caused_by` / `dv_first_reported_by_task` / `dv_rfc` columns replace the label joins.
- If the replica has no `incident.problem_id`, `rfc` or `caused_by`, remove the branches that use them.

## Notes / pitfalls

- **Direction differs per hop.** incident → problem is on the incident (`problem_id`, `parent`) **and** on the problem (`first_reported_by_task`); problem → change is on the problem (`rfc`) **and** on the change (`parent`); the incident can also point at its fix change directly (`incident.rfc`). Read all of them each time.
- **ITSM app columns.** `incident.problem_id`, `incident.rfc` and `incident.caused_by` are verified on Brazil. All three are also verified in data. They are added by the ITSM apps (SOW ITSM Advanced Applications / Problem and Change Management); absent on an instance without them. Without `caused_by`, do not report "the change that caused this incident"; the `task.parent` fallback is only an unverified parent/child tie.
- **`rfc` vs `caused_by`.** `incident.rfc` is the fix; `incident.caused_by` is the cause. Keep them in separate outputs.
- **Origin task class.** `problem.first_reported_by_task` points at `task`; joining `incident` (SQL) or filtering `first_reported_by_task.sys_class_name=incident` (REST) keeps only incident origins.
- **Closed fix ≠ fixed problem.** A closed change does not resolve the problem automatically (`problem.fix.records` only notifies the coordinator). Show the problem's own state and `resolution_code` next to the change outcome.
- **Change state labels.** Never reuse incident state labels for changes; values are negative while open. Use `active` for open/closed.
- **`parent` is generic.** `incident.parent` and `change_request.parent` point at `task`; they may hold any task class. Join to the intended class table (SQL) or filter `parent.sys_class_name` (REST).

## Gaps

- Verified in data: Create Normal Change on a problem sets `problem.rfc` (PRB0040001 → CHG0030001). It does not set `change_request.parent` (`parent.number=PRB0040001` matched 0 changes). Verified in data: the problem's "Change Requests" related list writes `change_request.parent` (CHG0030002 added to PRB0040001 through the list matched `parent.number=PRB0040001`). CHG0030001 (in PRB0040001's `rfc`) does not appear in the problem's "Change Requests" related list, so that list is not built on `problem.rfc`; read `problem.rfc` separately, it is not covered by the list.
- Verified in data: Create Normal Change on an incident sets `incident.rfc` (INC0008111 → CHG0030002). Setting the incident's Caused by Change field fills `incident.caused_by` (INC0000014 → CHG0040018).
- Verified in data: adding incidents through a problem's Incidents related list sets `incident.problem_id` (73 incidents added to PRB0040001 all matched `problem_id.number=PRB0040001`; `parent.number=PRB0040001` matched none). The shipped demo data sets no `problem_id`, so on an untouched instance only `problem.first_reported_by_task` (7 of 24 problems) has rows. `incident.rfc` and `incident.caused_by` are also empty on every shipped demo incident, so the direct fix-change and causing-change sections return no rows there. On an instance without the ITSM apps these columns are absent; then `task.parent` between incident and change is the only structural option and is unverified.
- Change `close_code` values and `incident.state` values 1, 3, 8 are inferred.
- `problem_task` and `incident_task` are not in the chain; see [16](16-problem-with-incidents-changes-cis.md) and [tables/incident_task.md](../tables/incident_task.md).
- `sys_choice` and `sys_db_object` are platform metadata tables, not covered by schema/.
