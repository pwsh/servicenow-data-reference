---
title: "SQL Server (T-SQL): Security incidents with state, priority, risk, assignment group, affected CIs, affected users, observables and linked ITSM incident/change"
kind: query
dialect: tsql
release: brazil
base_table: sn_si_incident
source_query: queries/20-security-incidents-with-cis-and-observables.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Security incidents with state, priority, risk, assignment group, affected CIs, affected users, observables and linked ITSM incident/change

Microsoft SQL Server version of the warehouse SQL in [20-security-incidents-with-cis-and-observables.md](../20-security-incidents-with-cis-and-observables.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Security incidents with every related record

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
si AS (                                    -- pick ONE filter
  SELECT s.*
  FROM sn_si_incident s
  WHERE s.active = 'true'                    -- or: s.number = 'SIR0010001'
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
  SELECT au.task, 'user', 'sn_si_m2m_task_affected_user', NULL, au.[user]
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
  COALESCE(st.label, CAST(si.state AS nvarchar(40)))   AS state,
  si.priority                       AS priority_value,
  COALESCE(sev.label, CAST(si.severity AS nvarchar(40))) AS severity,
  COALESCE(rk.label, CAST(si.risk AS nvarchar(40)))      AS risk,
  si.risk_score,
  COALESCE(bi.label, CAST(si.business_criticality AS nvarchar(40))) AS business_impact,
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
  COALESCE(CAST(inc.state AS nvarchar(40)), CAST(chg.state AS nvarchar(40)), CAST(prb.state AS nvarchar(40))) AS itsm_state_value,
  COALESCE(inc.active, chg.active)  AS itsm_active
FROM si
LEFT JOIN rel                 ON rel.task_sys_id = si.sys_id
LEFT JOIN choice_en st        ON st.name = 'sn_si_incident' AND st.element = 'state'    AND st.value = CAST(si.state AS nvarchar(40))
LEFT JOIN choice_en sev       ON sev.name = 'sn_si_incident' AND sev.element = 'severity' AND sev.value = CAST(si.severity AS nvarchar(40))
LEFT JOIN choice_en rk        ON rk.name = 'sn_si_incident' AND rk.element = 'risk'     AND rk.value = CAST(si.risk AS nvarchar(40))
LEFT JOIN choice_en bi        ON bi.name = 'sn_si_incident' AND bi.element = 'business_criticality' AND bi.value = CAST(si.business_criticality AS nvarchar(40))
LEFT JOIN sys_user_group grp  ON grp.sys_id = si.assignment_group
LEFT JOIN sys_user asg        ON asg.sys_id = si.assigned_to
LEFT JOIN cmdb_ci ci          ON rel.related_type = 'ci' AND ci.sys_id = rel.ci_sys_id
LEFT JOIN sys_user usr        ON rel.related_type = 'user' AND usr.sys_id = rel.related_sys_id
LEFT JOIN sn_si_m2m_task_affected_user au
                              ON rel.link_source = 'sn_si_m2m_task_affected_user' AND au.task = si.sys_id AND au.[user] = rel.related_sys_id
LEFT JOIN sn_ti_m2m_task_observable tob
                              ON rel.related_type = 'observable' AND tob.task = si.sys_id AND tob.observable = rel.related_sys_id
LEFT JOIN sn_ti_observable obs ON rel.related_type = 'observable' AND obs.sys_id = rel.related_sys_id
LEFT JOIN incident inc        ON rel.related_type = 'itsm_incident' AND inc.sys_id = rel.related_sys_id
LEFT JOIN change_request chg  ON rel.related_type = 'itsm_change'   AND chg.sys_id = rel.related_sys_id
LEFT JOIN problem prb         ON rel.related_type = 'itsm_problem'  AND prb.sys_id = rel.related_sys_id
ORDER BY si.risk_score DESC, si.number, rel.related_type;
```

## 2. One row per security incident, with counts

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
WHERE si.active = 'true'
ORDER BY si.risk_score DESC;
```
