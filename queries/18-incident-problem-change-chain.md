---
title: "Root-cause chain: incident → problem → fixing change → change CIs, plus changes that caused incidents"
kind: query
release: brazil
base_table: incident
tags: [root-cause, chain, incident, problem, change_request, problem_id, rfc, caused_by, fix-change, change-caused-incident, task_ci, cmdb_ci, display-values, choice-labels]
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
  - incident:problem_id.number
  - incident:problem_id.state
  - incident:problem_id.active
  - incident:problem_id.resolution_code
  - incident:problem_id.rfc
  - incident:problem_id.rfc.state
  - incident:problem_id.rfc.active
  - incident:problem_id.rfc.closed_at
  - incident:problem_id.rfc.close_code
  - incident:rfc.state
  - incident:rfc.active
  - incident:rfc.closed_at
  - incident:caused_by.number
  - incident:caused_by.state
  - incident:caused_by.type
  - incident:caused_by.end_date
  - incident:caused_by.closed_at
  - change_request:parent.number
  - change_request:parent.sys_class_name
  - task_ci:task.number
  - task_ci:task.sys_class_name
  - task_ci:ci_item.sys_class_name
---

# Root-cause chain: incident → problem → change → CIs

> **Instance check (Brazil Patch 2 developer instance):** a base instance's `incident` table has **no** `problem_id`, `rfc` or `caused_by` column, and the incident form has no Problem field. Third-party listings and older releases show them, and plugins or customisations may add them. Before using any incident → problem or incident → change step below, check your instance: `sys_dictionary` with `name=incident^elementINproblem_id,rfc,caused_by`. If they are missing, find the link that holds it with `sys_dictionary?sysparm_query=reference=problem^ORreference=change_request` and swap it into the joins. Confirmed on the instance: `problem.rfc` → `change_request`, `task.parent`, `problem_task.problem`, `change_task.change_request`, `task_ci`.

**TL;DR for models:** Follow the root cause forwards and the cause backwards. All links are reference columns; none is a link table except the CI step.

| Hop | Column | Meaning | Confidence |
|---|---|---|---|
| incident → problem | `incident.problem_id` → `problem` | the problem this incident is a symptom of | `crosscheck` |
| problem → fix change (single) | `problem.rfc` → `change_request` | legacy "Change request" field | documented (name inferred) |
| problem → fix changes (list) | `change_request.parent` = problem | "Change Requests" related list | **probable** (from `problem.fix.records`) |
| incident → change | `incident.rfc` → `change_request` | change raised from / for the incident (form label "Change Request") | `crosscheck` |
| incident → causing change | `incident.caused_by` → `change_request` | the change that **caused** the incident | `crosscheck` |
| change → CIs | `change_request.cmdb_ci`, `task_ci` (`task` = change) | primary and affected CIs of the change | documented / `task_ci.task` inferred |

`fix_link_source` says which column gave the fix change: `problem.rfc`, `change_request.parent` or `incident.rfc`. `fix_change_outcome` is `closed` (change `state` 3 and inactive), `canceled` (`state` 4), `open` (`active = true`), else `other`. Keep task numbers, state labels and dates at every level; keys are `task_sys_id` (the incident), `problem_sys_id`, `fix_change_sys_id`, `cause_change_sys_id`, and `ci_sys_id` wherever a CI appears. Background: [concepts/problem-management.md](../concepts/problem-management.md), [16](16-problem-with-incidents-changes-cis.md), [17](17-ci-to-problems-and-known-errors.md).

**Inferred / probable:** `change_request.parent` as the problem's change list, `problem.problem_state`, `problem.known_error`, `task_ci.task`. Change `close_code` values (`successful`, `successful_issues`, `unsuccessful`) are general platform knowledge, not in schema/ choices.

## State values used

| Table | `sys_choice` name | Values |
|---|---|---|
| `incident.state` | `incident` | 1 New, 2 In Progress, 3 On Hold, 6 Resolved, 7 Closed, 8 Canceled (1, 3, 8 inferred) |
| `problem.state` | `problem` | 101 New … 104 Fix in Progress, 106 Resolved, 107 Closed; legacy 1–4 (also `problem_state`) |
| `change_request.state` | `change_request` | -5 New, -4 Assess, -3 Authorize, -2 Scheduled, -1 Implement, 0 Review, 3 Closed, 4 Canceled |

## REST Table API

### Step 1, the incident(s) with both hops dot-walked

One incident: `number=INC0010001`. All recent incidents with a problem or a causing change:

```text
problem_idISNOTEMPTY^NQcaused_byISNOTEMPTY^opened_at>=javascript:gs.daysAgoStart(90)
```

(`^NQ` ORs whole blocks, so put the date in both blocks if you need it on both: `problem_idISNOTEMPTY^opened_at>=…^NQcaused_byISNOTEMPTY^opened_at>=…`.)

```http
GET https://<instance>.service-now.com/api/now/table/incident?sysparm_query=number%3DINC0010001&sysparm_fields=sys_id,number,short_description,state,active,priority,opened_at,resolved_at,closed_at,close_code,cmdb_ci,cmdb_ci.sys_class_name,problem_id,problem_id.number,problem_id.state,problem_id.active,problem_id.resolution_code,problem_id.rfc,problem_id.rfc.state,problem_id.rfc.active,problem_id.rfc.closed_at,problem_id.rfc.close_code,rfc,rfc.state,rfc.active,rfc.closed_at,caused_by,caused_by.number,caused_by.type,caused_by.state,caused_by.end_date,caused_by.closed_at&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `problem_id.rfc` is a two-hop walk (incident → problem → change): `.display_value` is the change number, `.value` the change sys_id.
- Dot-walked `state` values should be labelled from the target table's own choice list (`problem`, `change_request`), because the reference targets are the class tables, not `task` (general platform knowledge, verify on instance).

### Step 2, the problem's change list (`change_request.parent`)

`<prb ids>` = distinct `problem_id.value` from step 1.

```http
GET https://<instance>.service-now.com/api/now/table/change_request?sysparm_query=parentIN<prb ids>%5EORDERBYnumber&sysparm_fields=sys_id,number,type,state,active,start_date,end_date,closed_at,close_code,assignment_group,cmdb_ci,parent,parent.number,parent.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Merge with `problem_id.rfc` from step 1 (de-duplicate on change sys_id) and with `incident.rfc`.

### Step 3, CIs of all changes in the chain

`<chg ids>` = fix changes (steps 1–2) plus causing changes (`caused_by.value`). The primary CI is `cmdb_ci` from step 2 (or read `change_request?sys_idIN<chg ids>&sysparm_fields=sys_id,number,cmdb_ci`). Affected CIs:

```http
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=taskIN<chg ids>&sysparm_fields=task,task.number,task.sys_class_name,ci_item,ci_item.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

### Step 4, changes that caused incidents (aggregate)

```http
GET https://<instance>.service-now.com/api/now/stats/incident?sysparm_query=caused_byISNOTEMPTY%5Eopened_at%3E%3Djavascript%3Ags.daysAgoStart(90)&sysparm_count=true&sysparm_group_by=caused_by,active&sysparm_display_value=true
```

Each group is one change (display value = change number) split by open/closed incidents. Read change details with step 3's `change_request?sys_idIN` call (`sysparm_display_value=false` in the stats call gives sys_ids).

## Database view (sys_db_view)

View `u_inc_prb_chg_chain_v`: one row per incident, with its problem, the problem's `rfc` change, the incident's causing change and the CIs. All lookups are left joins, so incidents without a problem still appear.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `incident` | `inc` | *(blank)* | — |
| 200 | `cmdb_ci` | `ci` | `ci_sys_id=inc_cmdb_ci` | true |
| 300 | `problem` | `prb` | `prb_sys_id=inc_problem_id` | true |
| 400 | `change_request` | `fix` | `fix_sys_id=prb_rfc` | true |
| 500 | `cmdb_ci` | `fixci` | `fixci_sys_id=fix_cmdb_ci` | true |
| 600 | `change_request` | `cau` | `cau_sys_id=inc_caused_by` | true |
| 700 | `cmdb_ci` | `cauci` | `cauci_sys_id=cau_cmdb_ci` | true |

```http
GET https://<instance>.service-now.com/api/now/table/u_inc_prb_chg_chain_v?sysparm_query=inc_problem_idISNOTEMPTY%5EORinc_caused_byISNOTEMPTY%5EORDERBYDESCinc_opened_at&sysparm_fields=inc_sys_id,inc_number,inc_state,inc_opened_at,inc_resolved_at,ci_sys_id,ci_name,prb_sys_id,prb_number,prb_state,prb_resolution_code,fix_sys_id,fix_number,fix_state,fix_active,fix_closed_at,fix_close_code,fixci_sys_id,fixci_name,cau_sys_id,cau_number,cau_state,cau_end_date,cauci_sys_id,cauci_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `ci_sys_id` is the incident's primary CI; `fixci_sys_id` / `cauci_sys_id` are the changes' primary CIs.
- Problems whose changes are only in the `change_request.parent` list need a sibling view: replace order 400 with `change_request` (`fix`, `fix_parent=prb_sys_id`, left join). That multiplies rows per change.
- `incident.rfc`: add `change_request` prefix `irfc` with `irfc_sys_id=inc_rfc` (left join).

## Warehouse SQL (ANSI)

### Chain: one row per incident × fix change

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
inc AS (                                     -- pick ONE filter
  SELECT i.* FROM incident i
  WHERE (i.problem_id IS NOT NULL OR i.caused_by IS NOT NULL OR i.rfc IS NOT NULL)
    AND i.opened_at >= TIMESTAMP '2026-09-01 00:00:00'
  -- WHERE i.number = 'INC0010001'
),
fix_changes AS (                             -- problem → change, both mechanisms
  SELECT p.sys_id AS problem_sys_id, p.rfc AS change_sys_id, 'problem.rfc' AS fix_link_source
  FROM problem p WHERE p.rfc IS NOT NULL
  UNION ALL
  SELECT c.parent, c.sys_id, 'change_request.parent'           -- PROBABLE, verify
  FROM change_request c JOIN problem p ON p.sys_id = c.parent
),
chain AS (
  SELECT i.sys_id AS incident_sys_id, i.problem_id AS problem_sys_id,
         fc.change_sys_id AS fix_change_sys_id, fc.fix_link_source
  FROM inc i
  LEFT JOIN fix_changes fc ON fc.problem_sys_id = i.problem_id
  UNION ALL
  SELECT i.sys_id, i.problem_id, i.rfc, 'incident.rfc'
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
  fci.name                                   AS fix_change_ci_name,
  cau.sys_id                                 AS cause_change_sys_id,
  cau.number                                 AS cause_change_number,
  cst.label                                  AS cause_change_state_label,
  cau.end_date                               AS cause_change_planned_end,
  cau.closed_at                              AS cause_change_closed_at,
  cau.cmdb_ci                                AS cause_change_ci_sys_id,
  CASE WHEN cau.sys_id IS NOT NULL AND fx.sys_id = cau.sys_id
       THEN 'Y' ELSE 'N' END                 AS fix_is_cause_change
FROM chain ch
JOIN inc i                    ON i.sys_id    = ch.incident_sys_id
LEFT JOIN cmdb_ci ici         ON ici.sys_id  = i.cmdb_ci
LEFT JOIN problem p           ON p.sys_id    = ch.problem_sys_id
LEFT JOIN change_request fx   ON fx.sys_id   = ch.fix_change_sys_id
LEFT JOIN cmdb_ci fci         ON fci.sys_id  = fx.cmdb_ci
LEFT JOIN change_request cau  ON cau.sys_id  = i.caused_by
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
LEFT JOIN choice_en cst       ON cst.name = 'change_request' AND cst.element = 'state'
                             AND cst.value = CAST(cau.state AS VARCHAR(40))
ORDER BY i.number, ch.fix_link_source, fx.number;
```

- An incident with a problem but no fix change gives one row with empty `fix_*` columns (the `LEFT JOIN fix_changes`). An incident with `incident.rfc` gets an extra row with `fix_link_source = 'incident.rfc'`.
- `incident.rfc` is not necessarily a fix: on many instances it is the change raised from the incident for any reason. Keep `fix_link_source` visible.

### Change CIs for every change in the chain

Reuse `inc`, `fix_changes`, `chain` from above:

```sql
chain_changes AS (
  SELECT DISTINCT fix_change_sys_id AS change_sys_id, 'fix' AS change_role
  FROM chain WHERE fix_change_sys_id IS NOT NULL
  UNION
  SELECT DISTINCT caused_by, 'cause' FROM inc WHERE caused_by IS NOT NULL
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

### Changes that caused incidents (`incident.caused_by`)

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
)
SELECT
  c.sys_id                                                     AS change_sys_id,
  c.number                                                     AS change_number,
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
  COUNT(DISTINCT i.problem_id)                                 AS problems_linked,
  MIN(i.opened_at)                                             AS first_incident_opened_at,
  MIN(i.number)                                                AS sample_incident_number
FROM incident i
JOIN change_request c        ON c.sys_id  = i.caused_by
LEFT JOIN cmdb_ci ci         ON ci.sys_id = c.cmdb_ci
LEFT JOIN sys_user_group ag  ON ag.sys_id = c.assignment_group
LEFT JOIN choice_en cs       ON cs.name = 'change_request' AND cs.element = 'state'
                            AND cs.value = CAST(c.state AS VARCHAR(40))
LEFT JOIN choice_en ct       ON ct.name = 'change_request' AND ct.element = 'type'
                            AND ct.value = c.type
WHERE i.opened_at >= TIMESTAMP '2026-09-01 00:00:00'
GROUP BY c.sys_id, c.number, ct.label, cs.label, c.start_date, c.end_date, c.closed_at,
         c.close_code, ag.name, c.cmdb_ci, ci.name
ORDER BY incidents_caused DESC, c.number;
```

`MIN(i.opened_at) - c.end_date` (dialect-specific interval) shows how soon after the planned end the first incident came.

### Replicator notes

- Needs `incident`, `problem`, `change_request` with inherited columns (`state`, `active`, `cmdb_ci`, `parent`, `closed_at`). With only `task`, filter `sys_class_name` and join class tables for `problem_id`, `rfc`, `caused_by`, `type`, `start_date`, `end_date`, `close_code`.
- `change_request.state` is a signed integer; some replicators store choice values as strings (`'-5'`). Keep the `CAST(... AS VARCHAR)` for the choice join and compare numbers carefully.
- `dv_state` / `dv_problem_id` / `dv_caused_by` columns replace the label joins.

## Notes / pitfalls

- **Direction differs per hop.** incident → problem and incident → change are on the incident; problem → change is on the problem (`rfc`) **and** on the change (`parent`). Read both for changes.
- **Fix ≠ cause.** `caused_by` is the change that broke things; `problem.rfc` / `parent` changes are the fixes. The same change can be both (a rollback), shown by `fix_is_cause_change`.
- **Closed fix ≠ fixed problem.** A closed change does not resolve the problem automatically (`problem.fix.records` only notifies the coordinator). Show the problem's own state and `resolution_code` next to the change outcome.
- **Change state labels.** Never reuse incident state labels for changes; values are negative while open. Use `active` for open/closed.
- **`parent` is generic.** `change_request.parent` points at `task`; it may hold another change or an incident. Joining it to `problem` (SQL) or filtering `parent.sys_class_name=problem` (REST) keeps only problem parents.

## Gaps

- The problem's change list column is not documented; `change_request.parent` is probable.
- No column on `change_request` points back at incidents it caused; the only link is `incident.caused_by`.
- Change `close_code` values and `incident.state` values 1, 3, 8 are inferred.
- `problem_task` and `incident_task` are not in the chain; see [16](16-problem-with-incidents-changes-cis.md) and [tables/incident_task.md](../tables/incident_task.md).
- `sys_choice` and `sys_db_object` are platform metadata tables, not covered by schema/.
