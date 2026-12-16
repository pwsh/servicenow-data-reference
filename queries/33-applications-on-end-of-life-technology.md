---
title: "Business applications that run on technology losing vendor support"
kind: query
release: brazil
base_table: cmdb_ci_business_app
tags: [business_application, lifecycle, end_of_life, end_of_support, technology, risk, portfolio]
uses:
  - sn_apm_tpm_discovered_technology.sys_id
  - sn_apm_tpm_discovered_technology.type
  - sn_apm_tpm_discovered_technology.business_application
  - sn_apm_tpm_discovered_technology.business_service
  - sn_apm_tpm_discovered_technology.installed_on
  - sn_apm_tpm_technology_lifecycle.sys_id
  - sn_apm_tpm_technology_lifecycle.type_model_product
  - sn_apm_tpm_technology_lifecycle.product_version
  - sn_apm_tpm_technology_lifecycle.product_edition
  - sn_apm_tpm_technology_lifecycle.eos_date
  - sn_apm_tpm_technology_lifecycle.eoes_date
  - sn_apm_tpm_technology_lifecycle.eol_date
  - sn_apm_tpm_discovered_technology.technology_lifecycle
  - cmdb_ci_business_app.sys_id
  - cmdb_ci_business_app.name
  - cmdb_ci_business_app.business_criticality
  - sys_user.name
  - cmdb_ci_service.name
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - sys_user_group.name
  - sys_user.sys_id
  - cmdb_ci_business_app.owned_by
  - cmdb_ci_service.sys_id
  - sys_user_group.sys_id
  - cmdb_ci.support_group
  - sn_apm_tpm_technology_risk.technology
  - sn_apm_tpm_technology_risk.risk_score
  - fiscal_period.fiscal_start_date_time
  - fiscal_period.sys_id
  - sn_apm_tpm_technology_risk.fiscal_period
  - sn_apm_tpm_technology_risk.table_name
  - cmn_cost_center.code
  - cmn_cost_center.name
  - business_unit.name
  - sn_apm_tpm_business_application_risk.risk
  - sn_apm_tpm_business_application_risk.cmdb_ci_business_app
  - cmdb_ci_business_app.it_application_owner
  - cmn_cost_center.sys_id
  - cmdb_ci_business_app.cost_center
  - business_unit.sys_id
  - cmdb_ci_business_app.business_unit
  - cmdb_ci_business_app.install_status
rest_paths:
  - sn_apm_tpm_discovered_technology:business_application.name
  - sn_apm_tpm_discovered_technology:business_application.business_criticality
  - sn_apm_tpm_discovered_technology:business_application.owned_by.name
  - sn_apm_tpm_discovered_technology:business_application.cost_center.code
  - sn_apm_tpm_discovered_technology:business_service.name
  - sn_apm_tpm_discovered_technology:installed_on.name
  - sn_apm_tpm_discovered_technology:technology_lifecycle.type_model_product
  - sn_apm_tpm_discovered_technology:technology_lifecycle.product_version
  - sn_apm_tpm_discovered_technology:technology_lifecycle.eos_date
  - sn_apm_tpm_discovered_technology:technology_lifecycle.eoes_date
  - sn_apm_tpm_discovered_technology:technology_lifecycle.eol_date
  - sn_apm_tpm_discovered_technology:technology_lifecycle.earliest_lifecycle_date
  - sn_apm_tpm_business_application_risk:cmdb_ci_business_app.name
---

# Business applications on technology that loses support

**TL;DR for models:** `sn_apm_tpm_discovered_technology` links a business application (and its application service and device) to one technology. Its `technology_lifecycle` holds the vendor dates: `eos_date` (regular support ends), `eoes_date` (extended support ends) and `eol_date` (end of life). `sn_apm_tpm_business_application_risk` has a risk word per application, and `sn_apm_tpm_technology_risk` a score per month. Key: `ci_sys_id` = the business application.

The columns were checked on a Brazil instance. The SQL was tested on a small made-up dataset, not yet on a real replica. The REST calls have not been run. The tables come with [Technology Portfolio Management](../plugins/enterprise-architecture.md), which the docs now call Technology Lifecycle Management.

## REST Table API

```http
GET https://<instance>.service-now.com/api/now/table/sn_apm_tpm_discovered_technology?sysparm_query=business_applicationISNOTEMPTY^technology_lifecycle.earliest_lifecycle_date<=2027-12-31&sysparm_fields=sys_id,type,business_application,business_application.name,business_application.business_criticality,business_application.owned_by.name,business_application.cost_center.code,business_service.name,installed_on.name,technology_lifecycle.type_model_product,technology_lifecycle.product_version,technology_lifecycle.eos_date,technology_lifecycle.eoes_date,technology_lifecycle.eol_date&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
GET https://<instance>.service-now.com/api/now/table/sn_apm_tpm_business_application_risk?sysparm_fields=cmdb_ci_business_app,cmdb_ci_business_app.name,risk&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

## Database view (sys_db_view)

View `u_app_lifecycle_v`: one row per application × discovered technology.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sn_apm_tpm_discovered_technology` | `dt` | *(blank)* | — |
| 200 | `cmdb_ci_business_app` | `app` | `app_sys_id=dt_business_application` | — |
| 300 | `sn_apm_tpm_technology_lifecycle` | `tl` | `tl_sys_id=dt_technology_lifecycle` | true |
| 400 | `sn_apm_tpm_business_application_risk` | `rsk` | `rsk_cmdb_ci_business_app=app_sys_id` | true |

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/33-applications-on-end-of-life-technology.md](mssql/33-applications-on-end-of-life-technology.md), which has complete T-SQL statements.

`params.look_ahead` is how far you want to plan. `lifecycle_status` is worked out here, it is not a ServiceNow column. From worst to best: *End of life reached*, *Out of support*, *Extended support only*, *Support ends soon*, *Dates unknown*, *Supported*.

### Every technology of every application

```sql
WITH params AS (
  SELECT CURRENT_DATE AS today, CAST('2027-12-31' AS DATE) AS look_ahead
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

### One row per application

Includes applications without any known technology, shown as *Not analyzed*. Retired applications are left out (`install_status` 3 means Retired on this class).

```sql
-- add after the CTEs of the first statement:
, app_tech AS (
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

## Notes / pitfalls

- **No data is not the same as safe.** *Dates unknown* and *Not analyzed* are gaps. The analysis is a scheduled job, and only applications with mapped services and discovered software can have rows.
- **Three results can disagree.** The status here is based on dates and today. The risk word and the monthly score come from ServiceNow's own calculations. Do not mix them in one ranking.
- **Rows without a business application** are left out. They are technologies of services that are not linked to an application.
- **One technology on many devices** gives many rows in the first statement. Count `technologies` in the second one instead.
- If `sn_apm_tpm_business_application_risk` has more than one row for an application, that application repeats in the second statement.

## Gaps

- Which job fills the table, and how often, depends on your setup.
