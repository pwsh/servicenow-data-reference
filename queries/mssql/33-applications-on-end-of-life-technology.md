---
title: "SQL Server (T-SQL): Business applications that run on technology losing vendor support"
kind: query
dialect: tsql
release: brazil
base_table: cmdb_ci_business_app
source_query: queries/33-applications-on-end-of-life-technology.md
generated_by: tools/build_mssql.py
---

# SQL Server (T-SQL): Business applications that run on technology losing vendor support

Microsoft SQL Server version of the warehouse SQL in [33-applications-on-end-of-life-technology.md](../33-applications-on-end-of-life-technology.md). That page explains the joins, the values to map and the pitfalls. Read [README.md](README.md) for the assumptions (`bit` booleans, UTC dates, schema names).

## 1. Every technology of every application

```sql
WITH params AS (
  SELECT CAST(SYSUTCDATETIME() AS date) AS today, CAST('2027-12-31' AS DATE) AS look_ahead
),
tech AS (
  SELECT dt.sys_id AS tech_id, dt.type AS tech_type, dt.business_application, dt.business_service, dt.installed_on,
         tl.sys_id AS lifecycle_id, tl.type_model_product, tl.product_version, tl.product_edition,
         tl.eos_date, tl.eoes_date, tl.eol_date,
         CASE
           WHEN tl.eol_date <= p.today                                       THEN 1
           WHEN COALESCE(tl.eoes_date, tl.eos_date) <= p.today               THEN 2
           WHEN tl.eos_date <= p.today                                       THEN 3
           WHEN tl.eos_date <= p.look_ahead OR tl.eoes_date <= p.look_ahead
             OR tl.eol_date <= p.look_ahead                                  THEN 4
           WHEN tl.eos_date IS NULL AND tl.eoes_date IS NULL AND tl.eol_date IS NULL THEN 5
           ELSE 6
         END AS status_rank
  FROM sn_apm_tpm_discovered_technology dt
  CROSS JOIN params p
  LEFT JOIN sn_apm_tpm_technology_lifecycle tl ON tl.sys_id = dt.technology_lifecycle
),
status_name AS (
  SELECT 1 AS status_rank, 'End of life reached' AS lifecycle_status
  UNION ALL SELECT 2, 'Out of support'
  UNION ALL SELECT 3, 'Extended support only'
  UNION ALL SELECT 4, 'Support ends soon'
  UNION ALL SELECT 5, 'Dates unknown'
  UNION ALL SELECT 6, 'Supported'
  UNION ALL SELECT 7, 'Not analyzed'
)
SELECT
  app.sys_id              AS ci_sys_id,
  app.name                AS application_name,
  app.business_criticality,
  ow.name                 AS owned_by_name,
  sn.lifecycle_status,
  t.tech_type,
  t.type_model_product    AS technology,
  t.product_version,
  t.product_edition,
  t.eos_date              AS support_ends,
  t.eoes_date             AS extended_support_ends,
  t.eol_date              AS end_of_life,
  svc.name                AS application_service_name,
  dev.sys_id              AS device_ci_sys_id,
  dev.name                AS device_name,
  sg.name                 AS device_support_group
FROM tech t
JOIN cmdb_ci_business_app app ON app.sys_id = t.business_application
JOIN status_name sn           ON sn.status_rank = t.status_rank
LEFT JOIN sys_user ow         ON ow.sys_id = app.owned_by
LEFT JOIN cmdb_ci_service svc ON svc.sys_id = t.business_service
LEFT JOIN cmdb_ci dev         ON dev.sys_id = t.installed_on
LEFT JOIN sys_user_group sg   ON sg.sys_id = dev.support_group
ORDER BY t.status_rank, app.name, t.type_model_product, t.product_version;
```

## 2. One row per application

```sql
WITH params AS (
  SELECT CAST(SYSUTCDATETIME() AS date) AS today, CAST('2027-12-31' AS DATE) AS look_ahead
),
tech AS (
  SELECT dt.sys_id AS tech_id, dt.type AS tech_type, dt.business_application, dt.business_service, dt.installed_on,
         tl.sys_id AS lifecycle_id, tl.type_model_product, tl.product_version, tl.product_edition,
         tl.eos_date, tl.eoes_date, tl.eol_date,
         CASE
           WHEN tl.eol_date <= p.today                                       THEN 1
           WHEN COALESCE(tl.eoes_date, tl.eos_date) <= p.today               THEN 2
           WHEN tl.eos_date <= p.today                                       THEN 3
           WHEN tl.eos_date <= p.look_ahead OR tl.eoes_date <= p.look_ahead
             OR tl.eol_date <= p.look_ahead                                  THEN 4
           WHEN tl.eos_date IS NULL AND tl.eoes_date IS NULL AND tl.eol_date IS NULL THEN 5
           ELSE 6
         END AS status_rank
  FROM sn_apm_tpm_discovered_technology dt
  CROSS JOIN params p
  LEFT JOIN sn_apm_tpm_technology_lifecycle tl ON tl.sys_id = dt.technology_lifecycle
),
status_name AS (
  SELECT 1 AS status_rank, 'End of life reached' AS lifecycle_status
  UNION ALL SELECT 2, 'Out of support'
  UNION ALL SELECT 3, 'Extended support only'
  UNION ALL SELECT 4, 'Support ends soon'
  UNION ALL SELECT 5, 'Dates unknown'
  UNION ALL SELECT 6, 'Supported'
  UNION ALL SELECT 7, 'Not analyzed'
),
app_tech AS (
  SELECT t.business_application,
         MIN(t.status_rank) AS worst_rank,
         COUNT(DISTINCT t.lifecycle_id) AS technologies,
         COUNT(DISTINCT CASE WHEN t.status_rank <= 3 THEN t.lifecycle_id END) AS unsupported_technologies,
         COUNT(DISTINCT t.installed_on) AS devices
  FROM tech t
  GROUP BY t.business_application
),
month_score AS (
  SELECT r.technology AS app_id, r.risk_score, fp.fiscal_start_date_time,
         ROW_NUMBER() OVER (PARTITION BY r.technology ORDER BY fp.fiscal_start_date_time DESC) AS rn
  FROM sn_apm_tpm_technology_risk r
  JOIN fiscal_period fp ON fp.sys_id = r.fiscal_period
  WHERE r.table_name = 'cmdb_ci_business_app'
)
SELECT
  app.sys_id              AS ci_sys_id,
  app.name                AS application_name,
  app.business_criticality,
  ow.name                 AS owned_by_name,
  ito.name                AS it_application_owner_name,
  cc.code                 AS cost_center_code,
  cc.name                 AS cost_center_name,
  bu.name                 AS business_unit_name,
  sn.lifecycle_status     AS worst_lifecycle_status,
  COALESCE(a.technologies, 0)             AS technologies,
  COALESCE(a.unsupported_technologies, 0) AS unsupported_technologies,
  COALESCE(a.devices, 0)                  AS devices,
  rsk.risk                AS risk_level,
  ms.risk_score           AS latest_risk_score,
  ms.fiscal_start_date_time AS risk_score_month
FROM cmdb_ci_business_app app
LEFT JOIN app_tech a          ON a.business_application = app.sys_id
JOIN status_name sn           ON sn.status_rank = COALESCE(a.worst_rank, 7)
LEFT JOIN sn_apm_tpm_business_application_risk rsk ON rsk.cmdb_ci_business_app = app.sys_id
LEFT JOIN month_score ms      ON ms.app_id = app.sys_id AND ms.rn = 1
LEFT JOIN sys_user ow         ON ow.sys_id = app.owned_by
LEFT JOIN sys_user ito        ON ito.sys_id = app.it_application_owner
LEFT JOIN cmn_cost_center cc  ON cc.sys_id = app.cost_center
LEFT JOIN business_unit bu    ON bu.sys_id = app.business_unit
WHERE app.install_status IS NULL OR app.install_status <> 3
ORDER BY sn.status_rank, app.name;
```
