---
title: "CI → problems and known errors (reverse): problems linked directly or through incidents, with counts per CI"
kind: query
release: brazil
base_table: cmdb_ci
tags: [reverse, ci-to-problem, problem, known-error, kb_knowledge, incident, task_ci, problem_id, link_path, via_incident, counts, open-vs-closed]
uses:
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.support_group
  - cmdb_ci.cost_center
  - cmdb_ci_server.sys_id
  - cmdb_ci_server.install_status
  - problem.sys_id
  - problem.number
  - problem.short_description
  - problem.state
  - problem.problem_state
  - problem.resolution_code
  - problem.known_error
  - problem.primary_known_error_article
  - problem.major_problem
  - problem.active
  - problem.opened_at
  - problem.resolved_at
  - problem.cmdb_ci
  - problem.assignment_group
  - incident.sys_id
  - incident.number
  - incident.active
  - incident.cmdb_ci
  - incident.problem_id
  - task_ci.task
  - task_ci.ci_item
  - kb_knowledge.sys_id
  - kb_knowledge.number
  - kb_knowledge.workflow_state
  - sys_user_group.sys_id
  - sys_user_group.name
  - cmn_cost_center.sys_id
  - cmn_cost_center.name
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - problem:cmdb_ci.sys_class_name
  - problem:primary_known_error_article.workflow_state
  - task_ci:task.sys_class_name
  - task_ci:task.number
  - task_ci:task.active
  - incident:problem_id.number
  - incident:problem_id.state
  - incident:problem_id.active
  - incident:problem_id.known_error
  - incident:problem_id.primary_known_error_article
  - incident:problem_id.major_problem
---

# CI → problems and known errors

> **Instance check (Brazil Patch 2 developer instance):** a base instance's `incident` table has **no** `problem_id`, `rfc` or `caused_by` column, and the incident form has no Problem field. Third-party listings and older releases show them, and plugins or customisations may add them. Before using any incident → problem or incident → change step below, check your instance: `sys_dictionary` with `name=incident^elementINproblem_id,rfc,caused_by`. If they are missing, find the link that holds it with `sys_dictionary?sysparm_query=reference=problem^ORreference=change_request` and swap it into the joins. Confirmed on the instance: `problem.rfc` → `change_request`, `task.parent`, `problem_task.problem`, `change_task.change_request`, `task_ci`.

**TL;DR for models:** Reverse of [16](16-problem-with-incidents-changes-cis.md), problem-flavoured version of [11](11-ci-to-tasks-reverse.md). From one CI, a list, or all servers, find problems through three paths and label each row with `link_path`:

| `link_path` | Path | Columns |
|---|---|---|
| `problem_primary` | the problem's Configuration item | `problem.cmdb_ci = <ci>` |
| `problem_affected` | the problem's Affected CIs list | `task_ci.ci_item = <ci>` and `task_ci.task` = a problem |
| `via_incident` | an incident on the CI points at a problem | (`incident.cmdb_ci = <ci>` or `task_ci.ci_item = <ci>` with `task_ci.task` = the incident) → `incident.problem_id` → `problem` |

Output one row per (CI, problem, `link_path`) with `ci_sys_id`, `task_sys_id` (problem sys_id), `number`, state label, open/closed, `known_error`, an `is_known_error` flag, the primary known error article number, and for `via_incident` the incident count and a sample incident number. Then count per CI: open problems, known errors, open known errors. Background: [concepts/problem-management.md](../concepts/problem-management.md), [concepts/task-ci-links.md](../concepts/task-ci-links.md).

**Known error, defined.** `is_known_error` = `problem.known_error = true` (inferred column) **or** `problem.primary_known_error_article` is set **or** legacy `state = 2` / `problem_state = 2`. Show the parts separately if your instance uses only one model. **Inferred columns:** `problem.known_error`, `problem.problem_state`, `task_ci.task`. `incident.problem_id` is `crosscheck`; `problem.primary_known_error_article` is documented (name inferred).

## Starting from a CI name

Resolve it first (names are not unique): `GET /api/now/table/cmdb_ci?sysparm_query=name=db01&sysparm_fields=sys_id,name,sys_class_name`. Use the sys_id (`<ci>`) from then on. For a list, use `IN<id1>,<id2>` (about 100 ids per call).

## REST Table API

### Step 1, `problem_primary`

```text
cmdb_ci=<ci>^ORDERBYDESCopened_at
```

```http
GET https://<instance>.service-now.com/api/now/table/problem?sysparm_query=cmdb_ci%3D<ci>%5EORDERBYDESCopened_at&sysparm_fields=sys_id,number,short_description,state,problem_state,resolution_code,active,known_error,primary_known_error_article,primary_known_error_article.workflow_state,major_problem,opened_at,resolved_at,assignment_group,cmdb_ci,cmdb_ci.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

### Step 2, `problem_affected`

```text
ci_item=<ci>^task.sys_class_name=problem
```

```http
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=ci_item%3D<ci>%5Etask.sys_class_name%3Dproblem&sysparm_fields=ci_item,task,task.number,task.active&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

`task` points at `task`, so problem-only columns (`known_error`, `primary_known_error_article`) cannot be dot-walked from here. Collect `task.value` and read them in step 5.

### Step 3, `via_incident` from the incident's primary CI

```text
cmdb_ci=<ci>^problem_idISNOTEMPTY
```

```http
GET https://<instance>.service-now.com/api/now/table/incident?sysparm_query=cmdb_ci%3D<ci>%5Eproblem_idISNOTEMPTY&sysparm_fields=sys_id,number,active,cmdb_ci,problem_id,problem_id.number,problem_id.state,problem_id.active,problem_id.known_error,problem_id.primary_known_error_article,problem_id.major_problem&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

`incident.problem_id` → `problem`, so the problem columns can be dot-walked here. `problem_id.primary_known_error_article.display_value` is the article number.

### Step 4, `via_incident` from the incident's Affected CIs

```text
ci_item=<ci>^task.sys_class_name=incident
```

```http
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=ci_item%3D<ci>%5Etask.sys_class_name%3Dincident&sysparm_fields=ci_item,task,task.number&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

Then read those incidents' problems: `incident?sysparm_query=sys_idIN<incident ids>^problem_idISNOTEMPTY` with the same fields as step 3.

### Step 5, one problem read for uniform labels

```http
GET https://<instance>.service-now.com/api/now/table/problem?sysparm_query=sys_idIN<all problem ids from steps 1-4>&sysparm_fields=sys_id,number,short_description,state,problem_state,resolution_code,active,known_error,primary_known_error_article,primary_known_error_article.workflow_state,major_problem,opened_at,resolved_at,assignment_group&sysparm_display_value=all&sysparm_exclude_reference_link=true
```

Combine: rows (`ci_sys_id`, `task_sys_id`, `link_path`), with `via_incident_count` = number of distinct incidents per (CI, problem) from steps 3–4. A problem can appear under several `link_path`s for one CI: keep one row per path, and count CIs' problems with distinct problem sys_ids.

**Counts** client-side: open problems = distinct `task_sys_id` with `active.value = true`; known errors = distinct with `is_known_error`. Aggregate API alternative for path 1 only: `/api/now/stats/problem?sysparm_query=cmdb_ci=<ci>&sysparm_count=true&sysparm_group_by=active,known_error`.

**All servers:** read `cmdb_ci_server?sysparm_query=install_status=1&sysparm_fields=sys_id,name`, then run steps 1–4 in chunks with `cmdb_ciIN<ids>` / `ci_itemIN<ids>`.

## Database view

One view per path (a view cannot UNION). Each starts at the CI with prefix `ci`, so `ci_sys_id` is exposed. Joining `problem` (not `task`) restricts rows to problems automatically.

`u_ci_problem_primary_v` (`problem_primary`):

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `cmdb_ci` | `ci` | *(blank)* | — |
| 200 | `problem` | `prb` | `prb_cmdb_ci=ci_sys_id` | false |
| 300 | `kb_knowledge` | `kb` | `kb_sys_id=prb_primary_known_error_article` | true |

`u_ci_problem_affected_v` (`problem_affected`): `cmdb_ci` (`ci`), `task_ci` (`tci`, `tci_ci_item=ci_sys_id`), `problem` (`prb`, `prb_sys_id=tci_task`), `kb_knowledge` as above.

`u_ci_problem_via_inc_v` (`via_incident`): `cmdb_ci` (`ci`), `incident` (`inc`, `inc_cmdb_ci=ci_sys_id`), `problem` (`prb`, `prb_sys_id=inc_problem_id`), `kb_knowledge` as above. For incidents linked through Affected CIs add a fourth view with `task_ci` (`tci_ci_item=ci_sys_id`) then `incident` (`inc_sys_id=tci_task`).

```http
GET https://<instance>.service-now.com/api/now/table/u_ci_problem_via_inc_v?sysparm_query=ci_sys_id%3D<ci>%5EORDERBYprb_number&sysparm_fields=ci_sys_id,ci_name,ci_sys_class_name,inc_number,inc_active,prb_sys_id,prb_number,prb_state,prb_problem_state,prb_active,prb_known_error,prb_major_problem,kb_number&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Add `link_path` client-side per view. For "all servers" use `cmdb_ci_server` with prefix `ci` as the first table.

## Warehouse SQL (ANSI)

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
target_ci AS (                              -- pick ONE
  SELECT s.sys_id AS ci_sys_id FROM cmdb_ci_server s WHERE s.install_status = 1
  -- SELECT sys_id FROM cmdb_ci WHERE sys_id = '<ci>'
  -- SELECT sys_id FROM cmdb_ci WHERE sys_id IN ('<ci1>', '<ci2>')
),
prob_links AS (
  SELECT p.cmdb_ci AS ci_sys_id, p.sys_id AS problem_sys_id, 'problem_primary' AS link_path,
         CAST(NULL AS VARCHAR(32)) AS via_incident_sys_id
  FROM problem p WHERE p.cmdb_ci IS NOT NULL
  UNION ALL
  SELECT tc.ci_item, p.sys_id, 'problem_affected', NULL
  FROM task_ci tc JOIN problem p ON p.sys_id = tc.task
  UNION ALL
  SELECT i.cmdb_ci, i.problem_id, 'via_incident', i.sys_id            -- incident primary CI
  FROM incident i WHERE i.cmdb_ci IS NOT NULL AND i.problem_id IS NOT NULL
  UNION ALL
  SELECT tc.ci_item, i.problem_id, 'via_incident', i.sys_id           -- incident affected CI
  FROM task_ci tc JOIN incident i ON i.sys_id = tc.task
  WHERE i.problem_id IS NOT NULL
),
hits AS (
  SELECT l.ci_sys_id, l.problem_sys_id, l.link_path,
         COUNT(DISTINCT l.via_incident_sys_id) AS via_incident_count,
         MIN(vi.number)                        AS sample_incident_number,
         COUNT(DISTINCT CASE WHEN vi.active = true THEN vi.sys_id END) AS via_incident_open_count
  FROM prob_links l
  JOIN target_ci c        ON c.ci_sys_id = l.ci_sys_id
  LEFT JOIN incident vi   ON vi.sys_id   = l.via_incident_sys_id
  GROUP BY l.ci_sys_id, l.problem_sys_id, l.link_path
)
SELECT
  h.ci_sys_id,
  ci.name                                   AS ci_name,
  ccls.label                                AS ci_class_label,
  h.link_path,
  p.sys_id                                  AS task_sys_id,
  p.number,
  p.short_description,
  COALESCE(pst.label, pst_task.label)       AS state_label,
  plg.label                                 AS legacy_problem_state_label,
  rc.label                                  AS resolution_code_label,
  CASE WHEN p.active = true THEN 'open' ELSE 'closed' END AS open_closed,
  p.known_error,
  CASE WHEN p.known_error = true
         OR p.primary_known_error_article IS NOT NULL
         OR p.state = 2 OR p.problem_state = 2 THEN 'Y' ELSE 'N' END AS is_known_error,
  kb.number                                 AS known_error_article_number,
  kb.workflow_state                         AS known_error_article_state,
  p.major_problem,
  ag.name                                   AS assignment_group_name,
  p.opened_at,
  p.resolved_at,
  h.via_incident_count,
  h.via_incident_open_count,
  h.sample_incident_number
FROM hits h
JOIN problem p               ON p.sys_id   = h.problem_sys_id
JOIN cmdb_ci ci              ON ci.sys_id  = h.ci_sys_id
LEFT JOIN sys_db_object ccls ON ccls.name  = ci.sys_class_name
LEFT JOIN kb_knowledge kb    ON kb.sys_id  = p.primary_known_error_article
LEFT JOIN sys_user_group ag  ON ag.sys_id  = p.assignment_group
LEFT JOIN choice_en pst      ON pst.name = 'problem' AND pst.element = 'state'
                            AND pst.value = CAST(p.state AS VARCHAR(40))
LEFT JOIN choice_en pst_task ON pst_task.name = 'task' AND pst_task.element = 'state'
                            AND pst_task.value = CAST(p.state AS VARCHAR(40))
LEFT JOIN choice_en plg      ON plg.name = 'problem' AND plg.element = 'problem_state'
                            AND plg.value = CAST(p.problem_state AS VARCHAR(40))
LEFT JOIN choice_en rc       ON rc.name = 'problem' AND rc.element = 'resolution_code'
                            AND rc.value = p.resolution_code
ORDER BY ci.name, p.active DESC, p.opened_at DESC;
```

Performance: for "all servers", `prob_links` scans all problems and all incidents with a problem. Add `opened_at >= <date>` to the incident branches if you only need recent history.

### Counts per CI

Reuse `choice_en`, `target_ci`, `prob_links`, `hits`:

```sql
SELECT
  h.ci_sys_id,
  ci.name                                                         AS ci_name,
  sg.name                                                         AS ci_support_group,
  cc.name                                                         AS ci_cost_center,
  COUNT(DISTINCT p.sys_id)                                        AS problems_total,
  COUNT(DISTINCT CASE WHEN p.active = true THEN p.sys_id END)     AS problems_open,
  COUNT(DISTINCT CASE WHEN p.known_error = true OR p.primary_known_error_article IS NOT NULL
                        OR p.state = 2 OR p.problem_state = 2
                      THEN p.sys_id END)                          AS known_errors,
  COUNT(DISTINCT CASE WHEN p.active = true
                       AND (p.known_error = true OR p.primary_known_error_article IS NOT NULL
                            OR p.state = 2 OR p.problem_state = 2)
                      THEN p.sys_id END)                          AS known_errors_open,
  COUNT(DISTINCT CASE WHEN h.link_path IN ('problem_primary', 'problem_affected')
                      THEN p.sys_id END)                          AS problems_direct,
  COUNT(DISTINCT CASE WHEN h.link_path = 'via_incident' THEN p.sys_id END) AS problems_via_incident,
  COUNT(DISTINCT CASE WHEN p.major_problem = true THEN p.sys_id END)       AS major_problems,
  MAX(p.opened_at)                                                AS last_problem_opened_at
FROM hits h
JOIN problem p                ON p.sys_id  = h.problem_sys_id
JOIN cmdb_ci ci               ON ci.sys_id = h.ci_sys_id
LEFT JOIN sys_user_group sg   ON sg.sys_id = ci.support_group
LEFT JOIN cmn_cost_center cc  ON cc.sys_id = ci.cost_center
GROUP BY h.ci_sys_id, ci.name, sg.name, cc.name
ORDER BY problems_open DESC, known_errors_open DESC, problems_total DESC;
```

`COUNT(DISTINCT ...)` is required: one problem can reach a CI by several paths and through many incidents.

### Replicator notes

- Needs `problem` and `incident` with inherited columns (`active`, `state`, `cmdb_ci`). With only a `task` table, use `task WHERE sys_class_name = 'problem'` and join the class tables for `problem_id`, `known_error`, `primary_known_error_article`, `problem_state`.
- Booleans may arrive as `0/1` or `'true'/'false'`; adjust `= true`.
- `p.state = 2` is safe only because new-model values start at 101. On an instance that customised problem states, drop that test and use `known_error` / the article.

## Notes / pitfalls

- **Three paths, three meanings.** `problem_primary` and `problem_affected` say the problem is *about* the CI. `via_incident` only says an incident on the CI was linked to the problem; the root cause may be elsewhere. Don't add them up as "problems of this CI" without showing `link_path`.
- **Incident affected CIs.** `task_ci` for incidents is filled only if `incident` is in `com.snc.task.associate_ci` (default `change_request,incident`).
- **Known error is model-dependent.** New-model instances have no Known Error state; the article is the main signal. A Risk Accepted closure (`resolution_code = risk_accepted`) is also often reported as a known error.
- **Closed problems** stay linked. Filter `p.active = true` for current issues.
- **Service CIs.** For a service, also check `task_cmdb_ci_service` (impacted services) on problems, as in [11](11-ci-to-tasks-reverse.md); not included here.

## Gaps

- `problem.known_error` and `problem.problem_state` are inferred. A Brazil column for "known error" on `problem` is not documented.
- `kb_template_known_error_article` is not in schema/; the article's own Cause/Workaround fields are not available.
- No relationship hop (`cmdb_rel_ci`); reuse the one-hop extension from [11](11-ci-to-tasks-reverse.md) if needed.
- `sys_choice` and `sys_db_object` are platform metadata tables, not covered by schema/.
