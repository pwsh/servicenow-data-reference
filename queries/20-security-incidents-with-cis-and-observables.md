---
title: "Security incidents with state, priority, risk, assignment group, affected CIs, affected users, observables and linked ITSM incident/change"
kind: query
release: brazil
base_table: sn_si_incident
tags: [security-incident-response, sn_si_incident, sn_si_task, task_ci, sn_si_m2m_task_affected_user, sn_ti_m2m_task_observable, sn_ti_observable, observables, ioc, affected-users, affected-cis, risk-score, incident, change_request, problem, store-app, display-values, choice-labels]
uses:
  - sn_si_incident.sys_id
  - sn_si_incident.number
  - sn_si_incident.short_description
  - sn_si_incident.state
  - sn_si_incident.substate
  - sn_si_incident.active
  - sn_si_incident.priority
  - sn_si_incident.severity
  - sn_si_incident.risk
  - sn_si_incident.risk_score
  - sn_si_incident.business_criticality
  - sn_si_incident.category
  - sn_si_incident.contact_type
  - sn_si_incident.opened_at
  - sn_si_incident.closed_at
  - sn_si_incident.assignment_group
  - sn_si_incident.assigned_to
  - sn_si_incident.affected_user
  - sn_si_incident.cmdb_ci
  - sn_si_incident.incident
  - sn_si_incident.change_request
  - sn_si_incident.problem
  - sn_si_incident.parent_security_incident
  - sn_si_incident.enforce_restriction
  - task_ci.task
  - task_ci.ci_item
  - sn_si_m2m_task_affected_user.task
  - sn_si_m2m_task_affected_user.user
  - sn_si_m2m_task_affected_user.phished
  - sn_si_m2m_task_affected_user.user_interaction
  - sn_ti_m2m_task_observable.task
  - sn_ti_m2m_task_observable.observable
  - sn_ti_m2m_task_observable.context
  - sn_ti_observable.sys_id
  - sn_ti_observable.value
  - sn_ti_observable.type
  - sn_ti_observable.finding
  - incident.sys_id
  - incident.number
  - incident.state
  - incident.active
  - change_request.sys_id
  - change_request.number
  - change_request.state
  - change_request.active
  - problem.sys_id
  - problem.number
  - problem.state
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - sys_user.sys_id
  - sys_user.name
  - sys_user.email
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
rest_paths:
  - sn_si_incident:assignment_group.name
  - sn_si_incident:assigned_to.name
  - sn_si_incident:affected_user.name
  - sn_si_incident:cmdb_ci.name
  - sn_si_incident:cmdb_ci.sys_class_name
  - sn_si_incident:incident.number
  - sn_si_incident:incident.state
  - sn_si_incident:incident.active
  - sn_si_incident:change_request.number
  - sn_si_incident:change_request.state
  - sn_si_incident:change_request.active
  - sn_si_incident:problem.number
  - sn_si_incident:problem.state
  - sn_si_incident:parent_security_incident.number
  - task_ci:task.number
  - task_ci:task.sys_class_name
  - task_ci:task.active
  - task_ci:ci_item.name
  - task_ci:ci_item.sys_class_name
  - sn_si_m2m_task_affected_user:task.number
  - sn_si_m2m_task_affected_user:task.sys_class_name
  - sn_si_m2m_task_affected_user:task.active
  - sn_si_m2m_task_affected_user:user.name
  - sn_si_m2m_task_affected_user:user.email
  - sn_ti_m2m_task_observable:task.number
  - sn_ti_m2m_task_observable:task.sys_class_name
  - sn_ti_m2m_task_observable:task.active
  - sn_ti_m2m_task_observable:observable.value
  - sn_ti_m2m_task_observable:observable.type
  - sn_ti_m2m_task_observable:observable.finding
---

# Security incidents → affected CIs, affected users, observables and linked ITSM records

> **Store app, not on a base instance.** Every `sn_si_*` and `sn_ti_*` table here comes from the Security Incident Response store app (scope `sn_si`, 14.4.4 on the checked Brazil PDI) and its Threat Intelligence Support Common package. See [plugins/security-incident-response.md](../plugins/security-incident-response.md). Reading them needs an `sn_si` role (at least `sn_si.read`, inferred), and incidents with `enforce_restriction = true` stay hidden from users who are not in their allowed members or groups, even over REST. A warehouse copy has no such filter: apply your own access rules to it.

**TL;DR for models:** A security incident (`sn_si_incident`, number prefix SIR, inferred) extends `sm_order` → `task`, **not** `incident`. Its links live in different places:

| Related object | Where the link is | Direction | Confidence |
|---|---|---|---|
| Primary CI | `sn_si_incident.cmdb_ci` (inherited from `task`) | incident points at CI | instance |
| Affected CIs | `task_ci.task` = the security incident, `task_ci.ci_item` → `cmdb_ci` | link table | instance; the docs' Business Impact > Configuration Items list (inferred to be `task_ci`) |
| Main affected user | `sn_si_incident.affected_user` → `sys_user` | incident points at user (one) | instance |
| Affected users | `sn_si_m2m_task_affected_user.task` = the security incident, `.user` → `sys_user` | link table (many) | instance |
| Observables (IoCs) | `sn_ti_m2m_task_observable.task` = the security incident, `.observable` → `sn_ti_observable` | link table (many; observables are shared across incidents) | instance |
| Linked ITSM incident | `sn_si_incident.incident` → `incident` | single reference | instance |
| Linked change | `sn_si_incident.change_request` → `change_request` | single reference | instance |
| Linked problem | `sn_si_incident.problem` → `problem` | single reference | instance |
| Further incidents / problems / changes | `sn_si_m2m_related_incident`, `sn_si_m2m_related_problem`, `sn_si_m2m_related_change_request` (column `security_incident` + the target) | link tables | instance (tables exist; **not curated** in `schema/`, see Gaps) |
| Response tasks | `sn_si_task.parent` = the security incident | task points at incident | documented |
| Parent security incident | `sn_si_incident.parent_security_incident` → `sn_si_incident` | child points at parent | instance |

The three link tables (`task_ci`, `sn_si_m2m_task_affected_user`, `sn_ti_m2m_task_observable`) all reference `task`, so they also hold rows for response tasks (`sn_si_task`), security cases (`sn_ti_case`) and, for `task_ci`, every other task type. Filter on `task.sys_class_name = sn_si_incident`. Output keeps `task_sys_id` (the security incident's sys_id) and `number`; CI rows keep `ci_sys_id`. Background: [tables/sn_si_incident.md](../tables/sn_si_incident.md), [tables/sn_ti_observable.md](../tables/sn_ti_observable.md), [concepts/task-ci-links.md](../concepts/task-ci-links.md).

## Join map

| From | Column | To | Note |
|---|---|---|---|
| `sn_si_incident` | `assignment_group` | `sys_user_group` | display `name` |
| `sn_si_incident` | `assigned_to`, `affected_user` | `sys_user` | display `name` |
| `sn_si_incident` | `cmdb_ci` | `cmdb_ci` | primary CI; `ci_sys_id` |
| `task_ci` | `task` / `ci_item` | `task` / `cmdb_ci` | affected CIs |
| `sn_si_m2m_task_affected_user` | `task` / `user` | `task` / `sys_user` | affected users; `phished`, `user_interaction` for phishing |
| `sn_ti_m2m_task_observable` | `task` / `observable` | `task` / `sn_ti_observable` | `context` → `sn_ti_observable_context_type` (not curated; use its display value) |
| `sn_ti_observable` | `type` | `sn_ti_observable_type` | not curated; use the display value of `type` |
| `sn_si_incident` | `incident` / `change_request` / `problem` | `incident` / `change_request` / `problem` | single linked ITSM records |

## State and score values to map

| Column | Values (`sys_choice` name = `sn_si_incident`) |
|---|---|
| `state` | 10 Draft, 16 Analysis, 18 Contain, 19 Eradicate, 20 Recover, 100 Review, 3 Closed, 7 Cancelled |
| `substate` | 1 Pending Problem, 2 Pending Change, 3 Pending Incident |
| `severity` | 1 High, 2 Medium, 3 Low |
| `risk` | 1 Very High, 2 High, 3 Moderate, 4 Low, 5 None |
| `business_criticality` (label Business impact) | 1 Critical, 2 High, 3 Non-critical |
| `priority` | task priority, 1 Critical … 5 Planning (choices on `task`) |
| `risk_score` | integer 0–100, not a choice; lists colour it 0–49 green, 50–79 orange, 80–100 red |
| `sn_ti_observable.finding` | Clean, Malicious, Suspicious, Unknown (value = label) |

The security incident states are defined on `sn_si_incident` itself; `sm_order` and `task` carry other lists. Use `active` for open vs closed. `incident.state` and `change_request.state` use their own tables' choices (see [queries/18](18-incident-problem-change-chain.md)).

## REST Table API

REST cannot join link tables. Read the incidents, then each link table, and assemble client-side on the security incident sys_id. `<si>` is one security incident sys_id; for all open incidents use the `task.sys_class_name=sn_si_incident^task.active=true` filters shown.

### Step 1, the security incident(s)

One incident: `number=SIR0010001`. All open: `active=true^ORDERBYDESCrisk_score`.

```http
GET https://<instance>.service-now.com/api/now/table/sn_si_incident?sysparm_query=active%3Dtrue%5EORDERBYDESCrisk_score&sysparm_fields=sys_id,number,short_description,state,substate,active,priority,severity,risk,risk_score,business_criticality,category,contact_type,opened_at,closed_at,assignment_group,assignment_group.name,assigned_to.name,affected_user,affected_user.name,cmdb_ci,cmdb_ci.name,cmdb_ci.sys_class_name,incident,incident.number,incident.state,incident.active,change_request,change_request.number,change_request.state,change_request.active,problem,problem.number,problem.state,parent_security_incident.number,enforce_restriction&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `state.display_value` gives Analysis, Contain and so on; `state.value` the number.
- `incident.display_value` / `change_request.display_value` are the INC / CHG numbers; the dot-walked `.state` fields come back with labels from their own tables.
- `cmdb_ci.value` is the primary CI's sys_id (`ci_sys_id` for `link_type = primary`).

### Step 2, affected CIs

```http
GET https://<instance>.service-now.com/api/now/table/task_ci?sysparm_query=task%3D<si>&sysparm_fields=sys_id,task,task.number,ci_item,ci_item.name,ci_item.sys_class_name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

All open security incidents: `task.sys_class_name=sn_si_incident^task.active=true`. `ci_item.value` is `ci_sys_id`.

### Step 3, affected users

```http
GET https://<instance>.service-now.com/api/now/table/sn_si_m2m_task_affected_user?sysparm_query=task%3D<si>&sysparm_fields=sys_id,task,task.number,user,user.name,user.email,phished,user_interaction&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

All open security incidents: `task.sys_class_name=sn_si_incident^task.active=true`. Add step 1's `affected_user` if it is not already in the list (it is a separate column and is not guaranteed to have a link row; inferred).

### Step 4, observables

```http
GET https://<instance>.service-now.com/api/now/table/sn_ti_m2m_task_observable?sysparm_query=task%3D<si>&sysparm_fields=sys_id,task,task.number,observable,observable.value,observable.type,observable.finding,context&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

- `observable.type.display_value` is the type name (for example IPv4 address, URL, file hash); `context.display_value` is the role in this incident (for example Destination).
- Malicious observables only: add `^observable.finding=Malicious`.
- The same observable can be linked to many incidents. To find other incidents sharing an IoC: `sn_ti_m2m_task_observable?sysparm_query=observable=<observable sys_id>^task.sys_class_name=sn_si_incident`.

### Optional step 5, further linked ITSM records (link tables, not curated)

Step 1's `incident`, `problem` and `change_request` hold at most one record each. Records linked from the workspace's Other Records > IT records list are in the link tables (inferred from the table names and docs; verify on your instance):

```http
GET https://<instance>.service-now.com/api/now/table/sn_si_m2m_related_incident?sysparm_query=security_incident%3D<si>&sysparm_fields=security_incident,incident&sysparm_display_value=all&sysparm_exclude_reference_link=true
```

Use `sn_si_m2m_related_change_request` (column `change_request`) and `sn_si_m2m_related_problem` (column `problem`) the same way. These tables are not in `schema/`, so `check_queries.py` does not validate this step.

### Optional step 6, counts per incident (Aggregate API)

```http
GET https://<instance>.service-now.com/api/now/stats/sn_ti_m2m_task_observable?sysparm_query=task.sys_class_name%3Dsn_si_incident%5Etask.active%3Dtrue&sysparm_count=true&sysparm_group_by=task&sysparm_display_value=true
```

The same call on `task_ci` and `sn_si_m2m_task_affected_user` gives CI and user counts. `sysparm_group_by=task` returns the SIR number with `display_value=true`.

## Database view (sys_db_view)

View `u_sir_overview_v`: one row per security incident with its 1:1 references. Link tables multiply rows, so put each one in a sibling view.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sn_si_incident` | `si` | *(blank)* | — |
| 200 | `sys_user_group` | `grp` | `grp_sys_id=si_assignment_group` | true |
| 300 | `cmdb_ci` | `ci` | `ci_sys_id=si_cmdb_ci` | true |
| 400 | `incident` | `inc` | `inc_sys_id=si_incident` | true |
| 500 | `change_request` | `chg` | `chg_sys_id=si_change_request` | true |
| 600 | `problem` | `prb` | `prb_sys_id=si_problem` | true |

```http
GET https://<instance>.service-now.com/api/now/table/u_sir_overview_v?sysparm_query=si_active%3Dtrue%5EORDERBYDESCsi_risk_score&sysparm_fields=si_sys_id,si_number,si_short_description,si_state,si_priority,si_severity,si_risk_score,si_business_criticality,grp_name,ci_sys_id,ci_name,ci_sys_class_name,inc_number,inc_state,chg_number,chg_state,prb_number&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=500
```

Sibling views (same order 100 row, then one link table, left join):

- Affected CIs: `task_ci` prefix `tci`, `tci_task=si_sys_id`; then `cmdb_ci` prefix `aci`, `aci_sys_id=tci_ci_item`.
- Affected users: `sn_si_m2m_task_affected_user` prefix `au`, `au_task=si_sys_id`; then `sys_user` prefix `usr`, `usr_sys_id=au_user`.
- Observables: `sn_ti_m2m_task_observable` prefix `tob`, `tob_task=si_sys_id`; then `sn_ti_observable` prefix `obs`, `obs_sys_id=tob_observable`.

A view over scoped-app tables needs the reading user to pass each table's ACLs; restricted incidents drop out of the view for users who cannot see them (inferred).

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/20-security-incidents-with-cis-and-observables.md](mssql/20-security-incidents-with-cis-and-observables.md), which has complete T-SQL statements.

### Detail: one row per security incident × related record

`related_type` is `ci`, `user`, `observable`, `itsm_incident`, `itsm_change` or `itsm_problem`. `ci_sys_id` is set on CI rows (the primary CI is repeated as `link_source = 'sn_si_incident.cmdb_ci'`).

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
si AS (                                    -- pick ONE filter
  SELECT s.*
  FROM sn_si_incident s
  WHERE s.active = true                    -- or: s.number = 'SIR0010001'
),
rel AS (
  -- primary CI
  SELECT si.sys_id AS task_sys_id, 'ci' AS related_type, 'sn_si_incident.cmdb_ci' AS link_source,
         si.cmdb_ci AS ci_sys_id, si.cmdb_ci AS related_sys_id
  FROM si WHERE si.cmdb_ci IS NOT NULL
  UNION ALL
  -- affected CIs
  SELECT tci.task, 'ci', 'task_ci', tci.ci_item, tci.ci_item
  FROM task_ci tci JOIN si ON si.sys_id = tci.task
  UNION ALL
  -- main affected user
  SELECT si.sys_id, 'user', 'sn_si_incident.affected_user', NULL, si.affected_user
  FROM si WHERE si.affected_user IS NOT NULL
  UNION ALL
  -- affected users (link table)
  SELECT au.task, 'user', 'sn_si_m2m_task_affected_user', NULL, au.user
  FROM sn_si_m2m_task_affected_user au JOIN si ON si.sys_id = au.task
  UNION ALL
  -- observables
  SELECT tob.task, 'observable', 'sn_ti_m2m_task_observable', NULL, tob.observable
  FROM sn_ti_m2m_task_observable tob JOIN si ON si.sys_id = tob.task
  UNION ALL
  SELECT si.sys_id, 'itsm_incident', 'sn_si_incident.incident', NULL, si.incident
  FROM si WHERE si.incident IS NOT NULL
  UNION ALL
  SELECT si.sys_id, 'itsm_change', 'sn_si_incident.change_request', NULL, si.change_request
  FROM si WHERE si.change_request IS NOT NULL
  UNION ALL
  SELECT si.sys_id, 'itsm_problem', 'sn_si_incident.problem', NULL, si.problem
  FROM si WHERE si.problem IS NOT NULL
)
SELECT
  si.sys_id                         AS task_sys_id,
  si.number,
  si.short_description,
  COALESCE(st.label, CAST(si.state AS VARCHAR(40)))   AS state,
  si.priority                       AS priority_value,
  COALESCE(sev.label, CAST(si.severity AS VARCHAR(40))) AS severity,
  COALESCE(rk.label, CAST(si.risk AS VARCHAR(40)))      AS risk,
  si.risk_score,
  COALESCE(bi.label, CAST(si.business_criticality AS VARCHAR(40))) AS business_impact,
  si.category,
  si.opened_at,
  grp.name                          AS assignment_group,
  asg.name                          AS assigned_to,
  rel.related_type,
  rel.link_source,
  rel.ci_sys_id,
  ci.name                           AS ci_name,
  ci.sys_class_name                 AS ci_class,
  usr.name                          AS user_name,
  usr.email                         AS user_email,
  au.phished,
  au.user_interaction,
  obs.value                         AS observable_value,
  obs.type                          AS observable_type_sys_id,   -- sn_ti_observable_type is not curated
  obs.finding                       AS observable_finding,
  tob.context                       AS observable_context_sys_id,
  COALESCE(inc.number, chg.number, prb.number) AS itsm_number,
  COALESCE(CAST(inc.state AS VARCHAR(40)), CAST(chg.state AS VARCHAR(40)), CAST(prb.state AS VARCHAR(40))) AS itsm_state_value,
  COALESCE(inc.active, chg.active)  AS itsm_active
FROM si
LEFT JOIN rel                 ON rel.task_sys_id = si.sys_id
LEFT JOIN choice_en st        ON st.name = 'sn_si_incident' AND st.element = 'state'    AND st.value = CAST(si.state AS VARCHAR(40))
LEFT JOIN choice_en sev       ON sev.name = 'sn_si_incident' AND sev.element = 'severity' AND sev.value = CAST(si.severity AS VARCHAR(40))
LEFT JOIN choice_en rk        ON rk.name = 'sn_si_incident' AND rk.element = 'risk'     AND rk.value = CAST(si.risk AS VARCHAR(40))
LEFT JOIN choice_en bi        ON bi.name = 'sn_si_incident' AND bi.element = 'business_criticality' AND bi.value = CAST(si.business_criticality AS VARCHAR(40))
LEFT JOIN sys_user_group grp  ON grp.sys_id = si.assignment_group
LEFT JOIN sys_user asg        ON asg.sys_id = si.assigned_to
LEFT JOIN cmdb_ci ci          ON rel.related_type = 'ci' AND ci.sys_id = rel.ci_sys_id
LEFT JOIN sys_user usr        ON rel.related_type = 'user' AND usr.sys_id = rel.related_sys_id
LEFT JOIN sn_si_m2m_task_affected_user au
                              ON rel.link_source = 'sn_si_m2m_task_affected_user' AND au.task = si.sys_id AND au.user = rel.related_sys_id
LEFT JOIN sn_ti_m2m_task_observable tob
                              ON rel.related_type = 'observable' AND tob.task = si.sys_id AND tob.observable = rel.related_sys_id
LEFT JOIN sn_ti_observable obs ON rel.related_type = 'observable' AND obs.sys_id = rel.related_sys_id
LEFT JOIN incident inc        ON rel.related_type = 'itsm_incident' AND inc.sys_id = rel.related_sys_id
LEFT JOIN change_request chg  ON rel.related_type = 'itsm_change'   AND chg.sys_id = rel.related_sys_id
LEFT JOIN problem prb         ON rel.related_type = 'itsm_problem'  AND prb.sys_id = rel.related_sys_id
ORDER BY si.risk_score DESC, si.number, rel.related_type;
```

- Priority labels: join `choice_en` with `name = 'task'`, `element = 'priority'` (the security incident table does not redefine them on the checked instance).
- The `au` and `tob` joins re-find the link row to read `phished`, `user_interaction` and `context`; if a user or observable was linked twice to the same incident (inferred to be rare), rows duplicate.
- `incident.state` / `change_request.state` labels: `choice_en` with `name = 'incident'` / `'change_request'`.

### Summary: one row per security incident

```sql
SELECT
  si.sys_id   AS task_sys_id,
  si.number,
  si.state    AS state_value,
  si.priority AS priority_value,
  si.risk_score,
  grp.name    AS assignment_group,
  si.cmdb_ci  AS ci_sys_id,
  (SELECT COUNT(*) FROM task_ci t WHERE t.task = si.sys_id)                       AS affected_ci_count,
  (SELECT COUNT(*) FROM sn_si_m2m_task_affected_user a WHERE a.task = si.sys_id)  AS affected_user_count,
  (SELECT COUNT(*) FROM sn_ti_m2m_task_observable o WHERE o.task = si.sys_id)     AS observable_count,
  (SELECT COUNT(*) FROM sn_ti_m2m_task_observable o
     JOIN sn_ti_observable ob ON ob.sys_id = o.observable
    WHERE o.task = si.sys_id AND ob.finding = 'Malicious')                         AS malicious_observable_count,
  inc.number  AS itsm_incident,
  chg.number  AS itsm_change,
  prb.number  AS itsm_problem
FROM sn_si_incident si
LEFT JOIN sys_user_group grp ON grp.sys_id = si.assignment_group
LEFT JOIN incident inc       ON inc.sys_id = si.incident
LEFT JOIN change_request chg ON chg.sys_id = si.change_request
LEFT JOIN problem prb        ON prb.sys_id = si.problem
WHERE si.active = true
ORDER BY si.risk_score DESC;
```

### Replicator notes

- Replicate `sn_si_incident` as its own table (or filter `task` on `sys_class_name = 'sn_si_incident'` if the replicator flattens the hierarchy). The `sm_order` columns (`caller`, `opened_for`, `substate`) sit on the same row.
- `attack_vector`, `allowed_groups`, `allowed_members`, `special_access_*`, `security_tags` are glide_list columns: comma-separated sys_id strings, not joinable without splitting.
- The `task_ci`, affected-user and observable link tables hold rows for other task classes too; join through the security incident as above, not on `task` alone.

## Notes / pitfalls

- Security incidents are not in `incident`. Searching `incident` for security work finds only the ITSM incidents that a security incident links to.
- The single `incident` / `change_request` / `problem` columns and the `sn_si_m2m_related_*` link tables are independent; neither covers the other (inferred from the design). Read both when completeness matters.
- `source_ip`, `dest_ip`, `malware_hash`, `malware_url` on the incident are free-text copies from the alert. The observable records are the reliable IoC list.
- `risk_score` can be typed by hand; `risk_score_override = true` means it is not recalculated. Sort by it for triage, but report `priority` and `severity` too.
- Response tasks (`sn_si_task`, `parent` = the incident) have their own CIs, users and observables in the same link tables. To include them, also match `task IN (SELECT sys_id FROM sn_si_task WHERE parent = si.sys_id)` (`sn_si_task.parent` is inherited from `task`).
- Child incidents: `parent_security_incident` = the parent's sys_id. Roll up children by joining `sn_si_incident child ON child.parent_security_incident = si.sys_id`.

## Gaps

- `sn_si_m2m_related_incident`, `sn_si_m2m_related_problem`, `sn_si_m2m_related_change_request`, `sn_ti_observable_type` and `sn_ti_observable_context_type` exist on the instance (verified in `sys_dictionary`) but are not curated in `schema/`, so they are left out of `uses` and only appear in the optional REST step and in prose. For labels of observable types and contexts in SQL, join `sn_ti_observable_type.name` and `sn_ti_observable_context_type.name` on `sys_id` (both display columns on the instance).
- Which action fills the single `incident` / `problem` / `change_request` columns and which fills the link tables is inferred, not verified with data: the checked PDI had no security incidents.
- That the Business Impact > Configuration Items list is `task_ci` is inferred from the standard platform design; the docs name the list, not the table.
