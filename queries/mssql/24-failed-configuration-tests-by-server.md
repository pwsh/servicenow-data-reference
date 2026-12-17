---
title: "SQL Server (T-SQL): Failed configuration tests by server, with support group and remediation task (Configuration Compliance)"
kind: query
dialect: tsql
release: brazil
base_table: sn_vulc_result
source_query: queries/24-failed-configuration-tests-by-server.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Failed configuration tests by server, with support group and remediation task (Configuration Compliance)

Microsoft SQL Server version of the warehouse SQL in [24-failed-configuration-tests-by-server.md](../24-failed-configuration-tests-by-server.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (booleans, UTC dates, schema names).

## 1. Open failed tests on servers

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 'false'
  GROUP BY name, element, value
),
result_task AS (                           -- open remediation tasks per result
  SELECT m.result AS result_sys_id, rg.sys_id, rg.number, rg.state
  FROM sn_vulc_m2m_result_result_group m
  JOIN sn_vulc_result_group rg ON rg.sys_id = m.[group]
  WHERE rg.active = 'true'
)
SELECT
  t.sys_id               AS result_sys_id,
  t.number               AS result_number,
  srv.sys_id             AS ci_sys_id,
  srv.name               AS server_name,
  srv.sys_class_name     AS server_class,
  srv.os                 AS server_os,
  sg.name                AS ci_support_group,
  own.name               AS ci_owner,
  k.number               AS test_number,
  k.short_description    AS test_name,
  k.source_id            AS scanner_test_id,
  kc.label               AS test_criticality,
  rr.label               AS risk_rating_label,
  t.risk_score,
  t.expected_values,
  t.actual_values,
  t.first_found_dt_tm,
  t.last_found_dt_tm,
  t.ttr_target_date,
  tt.label               AS ttr_status_label,
  ag.name                AS remediation_group,
  usr.name               AS remediation_assigned_to,
  g.sys_id               AS remediation_task_sys_id,
  g.number               AS remediation_task_number,
  gs.label               AS remediation_task_state
FROM sn_vulc_result t
JOIN cmdb_ci_server srv          ON srv.sys_id = t.cmdb_ci
LEFT JOIN sn_vulc_test k         ON k.sys_id   = t.control
LEFT JOIN sys_user_group sg      ON sg.sys_id  = srv.support_group
LEFT JOIN sys_user own           ON own.sys_id = srv.owned_by
LEFT JOIN sys_user_group ag      ON ag.sys_id  = t.assignment_group
LEFT JOIN sys_user usr           ON usr.sys_id = t.assigned_to
LEFT JOIN result_task g          ON g.result_sys_id = t.sys_id
LEFT JOIN choice_en kc           ON kc.name = 'sn_vulc_test' AND kc.element = 'criticality' AND kc.value = k.criticality
LEFT JOIN choice_en rr           ON rr.name = 'sn_vulc_result' AND rr.element = 'risk_rating'
                                AND rr.value = CAST(t.risk_rating AS nvarchar(40))
LEFT JOIN choice_en tt           ON tt.name = 'sn_vulc_result' AND tt.element = 'ttr_status' AND tt.value = t.ttr_status
LEFT JOIN choice_en gs           ON gs.name = 'sn_vulc_result_group' AND gs.element = 'state'
                                AND gs.value = CAST(g.state AS nvarchar(40))
WHERE t.active = 'true'
  AND t.result = 'failed'
ORDER BY t.risk_rating, srv.name, k.number;
```

## 2. Summary per server

```sql
SELECT
  srv.sys_id             AS ci_sys_id,
  srv.name               AS server_name,
  sg.name                AS ci_support_group,
  COUNT(*)               AS tests_total,
  SUM(CASE WHEN t.result = 'failed' AND t.active = 'true' THEN 1 ELSE 0 END) AS open_failures,
  SUM(CASE WHEN t.result = 'failed' AND t.active = 'true' AND t.risk_rating IN (1, 2) THEN 1 ELSE 0 END) AS open_failures_critical_high,
  MIN(CASE WHEN t.result = 'failed' AND t.active = 'true' THEN t.ttr_target_date END) AS next_target_date
FROM sn_vulc_result t
JOIN cmdb_ci_server srv          ON srv.sys_id = t.cmdb_ci
LEFT JOIN sys_user_group sg      ON sg.sys_id  = srv.support_group
GROUP BY srv.sys_id, srv.name, sg.name
ORDER BY open_failures DESC, srv.name;
```
