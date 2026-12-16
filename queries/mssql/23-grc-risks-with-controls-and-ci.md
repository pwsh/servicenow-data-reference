---
title: "SQL Server (T-SQL): Risks with their controls and the affected CI (GRC: Risk Management)"
kind: query
dialect: tsql
release: brazil
base_table: sn_risk_risk
source_query: queries/23-grc-risks-with-controls-and-ci.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Risks with their controls and the affected CI (GRC: Risk Management)

Microsoft SQL Server version of the warehouse SQL in [23-grc-risks-with-controls-and-ci.md](../23-grc-risks-with-controls-and-ci.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Risks with every control

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 0
  GROUP BY name, element, value
),
risk_control AS (                          -- current controls only
  SELECT m.sn_risk_risk AS risk_sys_id, c.sys_id, c.number, c.name, c.status, c.owner
  FROM sn_risk_m2m_risk_control m
  JOIN sn_compliance_control c ON c.sys_id = m.sn_compliance_control
  WHERE c.state <> 'retired'
)
SELECT
  r.sys_id               AS risk_sys_id,
  r.number               AS risk_number,
  r.name                 AS risk_name,
  st.name                AS risk_statement,
  rs.label               AS risk_state,
  rr.label               AS risk_response,
  r.score                AS inherent_score_sys_id,
  r.residual_score       AS residual_score_sys_id,
  r.inherent_ale,
  r.residual_ale,
  ro.name                AS risk_owner,
  rg.name                AS risk_owning_group,
  e.name                 AS entity_name,
  ci.sys_id              AS ci_sys_id,
  ci.name                AS ci_name,
  ci.sys_class_name      AS ci_class,
  cio.name               AS ci_owner,
  sg.name                AS ci_support_group,
  rc.sys_id              AS control_sys_id,
  rc.number              AS control_number,
  rc.name                AS control_name,
  cs.label               AS control_status,
  cow.name               AS control_owner
FROM sn_risk_risk r
LEFT JOIN sn_risk_definition st  ON st.sys_id  = r.statement
LEFT JOIN sn_grc_profile e       ON e.sys_id   = r.profile
LEFT JOIN cmdb_ci ci             ON ci.sys_id  = e.cmdb_ci
LEFT JOIN sys_user ro            ON ro.sys_id  = r.owner
LEFT JOIN sys_user_group rg      ON rg.sys_id  = r.owning_group
LEFT JOIN sys_user cio           ON cio.sys_id = ci.owned_by
LEFT JOIN sys_user_group sg      ON sg.sys_id  = ci.support_group
LEFT JOIN risk_control rc        ON rc.risk_sys_id = r.sys_id
LEFT JOIN sys_user cow           ON cow.sys_id = rc.owner
LEFT JOIN choice_en rs           ON rs.name = 'sn_risk_risk' AND rs.element = 'state' AND rs.value = r.state
LEFT JOIN choice_en rr           ON rr.name = 'sn_risk_risk' AND rr.element = 'response' AND rr.value = r.response
LEFT JOIN choice_en cs           ON cs.name = 'sn_compliance_control' AND cs.element = 'status' AND cs.value = rc.status
WHERE r.state <> 'retired'
ORDER BY ci.name, r.number, rc.number;
```

## 2. One row per risk, with control counts

```sql
SELECT
  r.sys_id               AS risk_sys_id,
  r.number               AS risk_number,
  r.name                 AS risk_name,
  ci.sys_id              AS ci_sys_id,
  ci.name                AS ci_name,
  r.residual_ale,
  COUNT(DISTINCT c.sys_id) AS controls,
  COUNT(DISTINCT CASE WHEN c.status = 'non_compliant' THEN c.sys_id END) AS controls_non_compliant
FROM sn_risk_risk r
LEFT JOIN sn_grc_profile e           ON e.sys_id  = r.profile
LEFT JOIN cmdb_ci ci                 ON ci.sys_id = e.cmdb_ci
LEFT JOIN sn_risk_m2m_risk_control m ON m.sn_risk_risk = r.sys_id
LEFT JOIN sn_compliance_control c    ON c.sys_id  = m.sn_compliance_control AND c.state <> 'retired'
WHERE r.state <> 'retired'
GROUP BY r.sys_id, r.number, r.name, ci.sys_id, ci.name, r.residual_ale
ORDER BY controls_non_compliant DESC, r.number;
```
