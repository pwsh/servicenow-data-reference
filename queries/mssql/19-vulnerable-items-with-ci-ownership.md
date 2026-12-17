---
title: "SQL Server (T-SQL): Open vulnerable items with vulnerability, CI ownership and remediation task (Vulnerability Response)"
kind: query
dialect: tsql
release: brazil
base_table: sn_vul_vulnerable_item
source_query: queries/19-vulnerable-items-with-ci-ownership.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Open vulnerable items with vulnerability, CI ownership and remediation task (Vulnerability Response)

Microsoft SQL Server version of the warehouse SQL in [19-vulnerable-items-with-ci-ownership.md](../19-vulnerable-items-with-ci-ownership.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Open vulnerable items

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
vi_task AS (
  SELECT m.sn_vul_vulnerable_item AS vi_sys_id,
         rt.sys_id                AS rt_sys_id,
         rt.number                AS rt_number,
         rt.short_description     AS rt_short_description,
         rt.state                 AS rt_state,
         rt.active                AS rt_active,
         rt.assignment_group      AS rt_assignment_group,
         rt.assigned_to           AS rt_assigned_to,
         rt.ttr_target_date       AS rt_target
  FROM sn_vul_m2m_vul_group_item m
  JOIN sn_vul_vulnerability rt ON rt.sys_id = m.sn_vul_vulnerability
)
SELECT
  vi.sys_id                 AS task_sys_id,
  vi.number                 AS number,
  COALESCE(vst.label, CAST(vi.state AS nvarchar(40)))   AS vi_state,
  vss.label                 AS vi_substate,
  vi.risk_score,
  vrr.label                 AS vi_risk_rating,
  vi.source                 AS scanner_source,
  vi.first_found_dt_tm,
  vi.last_found_dt_tm,
  vi.ttr_target_date        AS vi_remediation_target,
  vi.ttr_status             AS vi_remediation_status,
  ve.id                     AS vulnerability_id,
  vcls.label                AS vulnerability_kind,
  ve.summary                AS vulnerability_summary,
  sev.label                 AS severity,
  ve.v3_base_score          AS cvss_v3,
  ve.v3_base_severity       AS cvss_v3_severity,
  ve.score                  AS cvss_v2,
  ve.cisa_exists            AS cisa_kev,
  vi.cmdb_ci                AS ci_sys_id,
  ci.name                   AS ci_name,
  cls.label                 AS ci_class,
  own.name                  AS ci_owned_by,
  mgr.name                  AS ci_managed_by,
  sg.name                   AS ci_support_group,
  cag.name                  AS ci_assignment_group,
  ag.name                   AS vi_assignment_group,
  asg.name                  AS vi_assigned_to,
  t.rt_number               AS remediation_task,
  t.rt_short_description    AS remediation_task_title,
  rst.label                 AS remediation_task_state,
  rtg.name                  AS remediation_task_group,
  rta.name                  AS remediation_task_assigned_to,
  t.rt_target               AS remediation_task_target
FROM sn_vul_vulnerable_item vi
LEFT JOIN sn_vul_entry   ve   ON ve.sys_id   = vi.vulnerability
LEFT JOIN cmdb_ci        ci   ON ci.sys_id   = vi.cmdb_ci
LEFT JOIN sys_user       own  ON own.sys_id  = ci.owned_by
LEFT JOIN sys_user       mgr  ON mgr.sys_id  = ci.managed_by
LEFT JOIN sys_user_group sg   ON sg.sys_id   = ci.support_group
LEFT JOIN sys_user_group cag  ON cag.sys_id  = ci.assignment_group
LEFT JOIN sys_user_group ag   ON ag.sys_id   = vi.assignment_group
LEFT JOIN sys_user       asg  ON asg.sys_id  = vi.assigned_to
LEFT JOIN vi_task        t    ON t.vi_sys_id = vi.sys_id
LEFT JOIN sys_user_group rtg  ON rtg.sys_id  = t.rt_assignment_group
LEFT JOIN sys_user       rta  ON rta.sys_id  = t.rt_assigned_to
LEFT JOIN sys_db_object  cls  ON cls.name    = ci.sys_class_name
LEFT JOIN sys_db_object  vcls ON vcls.name   = ve.sys_class_name
LEFT JOIN choice_en vst ON vst.name = 'sn_vul_vulnerable_item' AND vst.element = 'state'
                       AND vst.value = CAST(vi.state AS nvarchar(40))
LEFT JOIN choice_en vss ON vss.name = 'sn_vul_vulnerable_item' AND vss.element = 'substate'
                       AND vss.value = CAST(vi.substate AS nvarchar(40))
LEFT JOIN choice_en vrr ON vrr.name = 'sn_vul_vulnerable_item' AND vrr.element = 'risk_rating'
                       AND vrr.value = CAST(vi.risk_rating AS nvarchar(40))
LEFT JOIN choice_en sev ON sev.name = 'sn_vul_entry' AND sev.element = 'normalized_severity'
                       AND sev.value = CAST(ve.normalized_severity AS nvarchar(40))
LEFT JOIN choice_en rst ON rst.name = 'sn_vul_vulnerability' AND rst.element = 'state'
                       AND rst.value = CAST(t.rt_state AS nvarchar(40))
WHERE vi.active = 'true'
ORDER BY vi.risk_score DESC, vi.number, t.rt_number;
```

## 2. Summary per support group and severity

```sql
SELECT
  COALESCE(sg.name, '(no CI support group)') AS ci_support_group,
  sev.label                                  AS severity,
  COUNT(*)                                   AS open_vis,
  COUNT(DISTINCT vi.cmdb_ci)                 AS cis,
  SUM(CASE WHEN vi.ttr_status = 'past_due' THEN 1 ELSE 0 END) AS past_target,
  MAX(vi.risk_score)                         AS max_risk_score
FROM sn_vul_vulnerable_item vi
LEFT JOIN sn_vul_entry   ve ON ve.sys_id = vi.vulnerability
LEFT JOIN cmdb_ci        ci ON ci.sys_id = vi.cmdb_ci
LEFT JOIN sys_user_group sg ON sg.sys_id = ci.support_group
LEFT JOIN (SELECT value, MIN(label) AS label FROM sys_choice
           WHERE name = 'sn_vul_entry' AND element = 'normalized_severity'
             AND language = 'en' AND inactive = 'false'
           GROUP BY value) sev ON sev.value = CAST(ve.normalized_severity AS nvarchar(40))
WHERE vi.active = 'true'
GROUP BY COALESCE(sg.name, '(no CI support group)'), sev.label, ve.normalized_severity
ORDER BY ci_support_group, ve.normalized_severity;
```
