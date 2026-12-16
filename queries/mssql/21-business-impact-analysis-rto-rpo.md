---
title: "SQL Server (T-SQL): Business impact analyses per business application or process: finalized RTO/RPO, MTPD, recovery tier, owners and the CIs they depend on"
kind: query
dialect: tsql
release: brazil
base_table: sn_bia_analysis
source_query: queries/21-business-impact-analysis-rto-rpo.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Business impact analyses per business application or process: finalized RTO/RPO, MTPD, recovery tier, owners and the CIs they depend on

Microsoft SQL Server version of the warehouse SQL in [21-business-impact-analysis-rto-rpo.md](../21-business-impact-analysis-rto-rpo.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Impact analyses with dependencies

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = 0
  GROUP BY name, element, value
),
bia AS (                                   -- current approved BIAs of business apps / processes
  SELECT b.*,
         ROW_NUMBER() OVER (PARTITION BY b.applies_to ORDER BY b.expires DESC) AS rn
  FROM sn_bia_analysis b
  WHERE b.state = 50
    AND b.applies_to_table IN ('cmdb_ci_business_app', 'cmdb_ci_business_process')
    AND (b.expires IS NULL OR b.expires >= CAST(SYSUTCDATETIME() AS date))
)
SELECT
  b.sys_id                         AS task_sys_id,
  b.number,
  b.name                           AS bia_name,
  st.label                         AS bia_state,
  b.expires,
  tpl.name                         AS template_name,
  b.applies_to                     AS ci_sys_id,
  ci.name                          AS ci_name,
  cls.label                        AS ci_class,
  rto.name                         AS finalized_rto,
  rto.starts_at                    AS finalized_rto_starts_at,
  calc.name                        AS calculated_rto,
  adj.name                         AS adjusted_rto,
  rpo.name                         AS finalized_rpo,
  rpo.starts_at                    AS finalized_rpo_starts_at,
  mtpd.name                        AS mtpd,
  tier.name                        AS recovery_tier,
  CASE WHEN tier.sys_id IS NULL OR rto.sys_id IS NULL THEN NULL
       WHEN (',' + tier.recovery_time_objectives + ',') LIKE ('%,' + rto.sys_id + ',%') THEN 'yes'
       ELSE 'no' END               AS rto_in_tier,
  lead.name                        AS bcm_lead,
  own.name                         AS bia_owner,
  grp.name                         AS owner_group,
  ba.business_criticality          AS app_business_criticality,
  d.sys_id                         AS dep_sys_id,
  d.configuration_item             AS dep_ci_sys_id,
  dci.name                         AS dep_ci_name,
  dcls.label                       AS dep_ci_class,
  d.depends_on_table               AS dep_table,
  req.name                         AS dep_required_rto,
  rbk.name                         AS dep_required_rpo,
  drto.name                        AS dep_item_rto,
  drpo.name                        AS dep_item_rpo,
  dtier.name                       AS dep_item_tier,
  rel.number                       AS dep_item_bia_number,
  CASE WHEN drto.starts_at IS NULL OR req.starts_at IS NULL THEN NULL
       WHEN drto.starts_at > req.starts_at THEN 'gap' ELSE 'ok' END AS dep_rto_check,
  d.status_in_source               AS dep_status_in_source
FROM bia b
LEFT JOIN sn_bia_template tpl          ON tpl.sys_id  = b.template
LEFT JOIN cmdb_ci ci                   ON ci.sys_id   = b.applies_to
LEFT JOIN sys_db_object cls            ON cls.name    = ci.sys_class_name
LEFT JOIN cmdb_ci_business_app ba      ON ba.sys_id   = b.applies_to
LEFT JOIN sn_bcm_timeframe rto         ON rto.sys_id  = b.finalized_rto
LEFT JOIN sn_bcm_timeframe calc        ON calc.sys_id = b.recovery_time_objective
LEFT JOIN sn_bcm_timeframe adj         ON adj.sys_id  = b.adjusted_rto
LEFT JOIN sn_bcm_timeframe rpo         ON rpo.sys_id  = b.finalized_rpo
LEFT JOIN sn_bcm_timeframe mtpd        ON mtpd.sys_id = b.maximum_tolerable_period_of_disruption
LEFT JOIN sn_bcm_recovery_tier tier    ON tier.sys_id = b.recovery_tier
LEFT JOIN sys_user lead                ON lead.sys_id = b.bcm_lead
LEFT JOIN sys_user own                 ON own.sys_id  = b.assigned_to
LEFT JOIN sys_user_group grp           ON grp.sys_id  = b.owner_group
LEFT JOIN choice_en st                 ON st.name = 'sn_bia_analysis' AND st.element = 'state'
                                      AND st.value = CAST(b.state AS nvarchar(40))
LEFT JOIN sn_bia_dependency d          ON d.impact_analysis = b.sys_id
LEFT JOIN cmdb_ci dci                  ON dci.sys_id  = d.configuration_item
LEFT JOIN sys_db_object dcls           ON dcls.name   = dci.sys_class_name
LEFT JOIN sn_bcm_timeframe req         ON req.sys_id  = d.required_recovery_timeframe
LEFT JOIN sn_bcm_timeframe rbk         ON rbk.sys_id  = d.required_data_backup
LEFT JOIN sn_bcm_timeframe drto        ON drto.sys_id = d.recovery_time_objective
LEFT JOIN sn_bcm_timeframe drpo        ON drpo.sys_id = d.recovery_point_objective
LEFT JOIN sn_bcm_recovery_tier dtier   ON dtier.sys_id = d.recovery_tier
LEFT JOIN sn_bia_analysis rel          ON rel.sys_id  = d.related_item_bia
WHERE b.rn = 1
ORDER BY CASE WHEN rto.starts_at IS NULL THEN 1 ELSE 0 END, rto.starts_at, b.name, dci.name;
```

## Notes

- `starts_at` must arrive as a date/time or a sortable string. Rows without a finalized RTO are sorted last.
