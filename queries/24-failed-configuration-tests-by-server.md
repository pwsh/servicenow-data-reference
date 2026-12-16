---
title: "Failed configuration tests by server, with support group and remediation task (Configuration Compliance)"
kind: query
release: brazil
base_table: sn_vulc_result
tags: [configuration-compliance, sn_vulc_result, sn_vulc_test, sn_vulc_result_group, cmdb_ci_server, cmdb_ci, misconfiguration, hardening, support_group, remediation-task, store-app]
uses:
  - sn_vulc_result.sys_id
  - sn_vulc_result.number
  - sn_vulc_result.result
  - sn_vulc_result.active
  - sn_vulc_result.control
  - sn_vulc_result.cmdb_ci
  - sn_vulc_result.src_ci
  - sn_vulc_result.source
  - sn_vulc_result.risk_rating
  - sn_vulc_result.risk_score
  - sn_vulc_result.actual_values
  - sn_vulc_result.expected_values
  - sn_vulc_result.first_found_dt_tm
  - sn_vulc_result.last_found_dt_tm
  - sn_vulc_result.ttr_target_date
  - sn_vulc_result.ttr_status
  - sn_vulc_result.assignment_group
  - sn_vulc_result.assigned_to
  - sn_vulc_test.sys_id
  - sn_vulc_test.number
  - sn_vulc_test.short_description
  - sn_vulc_test.source_id
  - sn_vulc_test.criticality
  - sn_vulc_m2m_result_result_group.result
  - sn_vulc_m2m_result_result_group.group
  - sn_vulc_result_group.sys_id
  - sn_vulc_result_group.number
  - sn_vulc_result_group.state
  - sn_vulc_result_group.active
  - sn_vulc_result_group.assignment_group
  - cmdb_ci_server.sys_id
  - cmdb_ci_server.name
  - cmdb_ci_server.sys_class_name
  - cmdb_ci_server.support_group
  - cmdb_ci_server.owned_by
  - cmdb_ci_server.os
  - sys_user.sys_id
  - sys_user.name
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
rest_paths:
  - sn_vulc_result:cmdb_ci.name
  - sn_vulc_result:cmdb_ci.sys_class_name
  - sn_vulc_result:cmdb_ci.support_group
  - sn_vulc_result:cmdb_ci.support_group.name
  - sn_vulc_result:cmdb_ci.owned_by.name
  - sn_vulc_result:control.number
  - sn_vulc_result:control.short_description
  - sn_vulc_result:control.source_id
  - sn_vulc_result:control.criticality
  - sn_vulc_result:assignment_group.name
  - sn_vulc_result:assigned_to.name
  - sn_vulc_m2m_result_result_group:group.number
  - sn_vulc_m2m_result_result_group:group.state
  - sn_vulc_m2m_result_result_group:group.active
  - sn_vulc_m2m_result_result_group:group.assignment_group.name
---

# Failed configuration tests by server

> **Store app.** All `sn_vulc_*` tables come from Configuration Compliance, part of the Vulnerability Response family. They are not on a base instance; see [plugins/configuration-compliance.md](../plugins/configuration-compliance.md). The columns and choice values were checked on a Brazil instance with demo data loaded. The queries themselves have not been run.

**TL;DR for models:** One `sn_vulc_result` row is one configuration test on one CI. Open failures are `result = 'failed' AND active = true`. Use **both**: `result` is the outcome of the test, `active` says whether the finding is still open. The test is `control` → `sn_vulc_test`, which is **not** a GRC control. The server's `support_group` runs the server, while the result's own `assignment_group` fixes the finding. Remediation tasks (`sn_vulc_result_group`) are linked through `sn_vulc_m2m_result_result_group`. Keys: `result_sys_id`, `ci_sys_id`.

## Join map

| From | Column | To | Note |
|---|---|---|---|
| `sn_vulc_result` | `cmdb_ci` | `cmdb_ci` / `cmdb_ci_server` | Empty until the scanner host is matched |
| `sn_vulc_result` | `control` | `sn_vulc_test` | The test. `source_id` is the number the scanner uses |
| `sn_vulc_result` | `assignment_group`, `assigned_to` | `sys_user_group`, `sys_user` | Remediation owner |
| `cmdb_ci_server` | `support_group`, `owned_by` | `sys_user_group`, `sys_user` | Who runs and owns the server |
| `sn_vulc_m2m_result_result_group` | `result`, `group` | result, `sn_vulc_result_group` | Zero, one or several remediation tasks per result |

## Values to map

| Column | Values (`sys_choice`) |
|---|---|
| `sn_vulc_result.result` | `passed`, `failed`, `error`, `unknown` |
| `sn_vulc_result.risk_rating` | 1 Critical, 2 High, 3 Medium, 4 Low, 5 None. **1 is the worst** |
| `sn_vulc_test.criticality` | 1 Minor, 2 Low, 3 Moderate, 4 High, 5 Critical, 6 None. **5 is the worst**, the opposite direction |
| `sn_vulc_result.ttr_status` | `in_flight`, `approaching`, `past_due`, `target_met`, `no_target` |
| `sn_vulc_result_group.state` | 1 Open, 2 Under Investigation, 10 Awaiting Implementation, 11 In Review, 12 Deferred, 101 Resolved, 3 Closed |

`sn_vulc_result.state` had no choice list in the export, so do not label it from `sys_choice`.

## REST Table API

### Step 1: open failures on servers

```text
active=true^result=failed^cmdb_ci.sys_class_nameINSTANCEOFcmdb_ci_server^ORDERBYrisk_rating
```

```http
GET https://<instance>.service-now.com/api/now/table/sn_vulc_result?sysparm_query=active%3Dtrue%5Eresult%3Dfailed%5Ecmdb_ci.sys_class_nameINSTANCEOFcmdb_ci_server%5EORDERBYrisk_rating&sysparm_fields=sys_id,number,result,risk_rating,risk_score,source,actual_values,expected_values,first_found_dt_tm,last_found_dt_tm,ttr_target_date,ttr_status,control,control.number,control.short_description,control.source_id,control.criticality,cmdb_ci,cmdb_ci.name,cmdb_ci.sys_class_name,cmdb_ci.support_group.name,cmdb_ci.owned_by.name,assignment_group.name,assigned_to.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

- `sys_id.value` is `result_sys_id` and `cmdb_ci.value` is `ci_sys_id`.
- `INSTANCEOF` includes every server subclass. One support group: add `^cmdb_ci.support_group=<group sys_id>`.
- Page with `sysparm_offset`. Scanners produce one row per test and host, so this table grows fast.

### Step 2: remediation tasks of those results

```http
GET https://<instance>.service-now.com/api/now/table/sn_vulc_m2m_result_result_group?sysparm_query=resultIN<result_ids>%5Egroup.active%3Dtrue&sysparm_fields=result,group,group.number,group.state,group.assignment_group.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=10000
```

### Counts per support group (Aggregate API)

```http
GET https://<instance>.service-now.com/api/now/stats/sn_vulc_result?sysparm_query=active%3Dtrue%5Eresult%3Dfailed&sysparm_count=true&sysparm_group_by=cmdb_ci.support_group,risk_rating&sysparm_display_value=true
```

## Database view (sys_db_view)

View `u_vulc_failed_server_v`: one row per result. The inner join to `cmdb_ci_server` keeps servers only.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sn_vulc_result` | `res` | *(blank)* | — |
| 200 | `cmdb_ci_server` | `srv` | `srv_sys_id=res_cmdb_ci` | false |
| 300 | `sn_vulc_test` | `tst` | `tst_sys_id=res_control` | true |
| 400 | `sys_user_group` | `sg` | `sg_sys_id=srv_support_group` | true |
| 500 | `sys_user_group` | `ag` | `ag_sys_id=res_assignment_group` | true |

```http
GET https://<instance>.service-now.com/api/now/table/u_vulc_failed_server_v?sysparm_query=res_active%3Dtrue%5Eres_result%3Dfailed%5EORDERBYres_risk_rating&sysparm_fields=res_sys_id,res_number,res_risk_rating,res_ttr_target_date,srv_sys_id,srv_name,srv_sys_class_name,sg_name,ag_name,tst_number,tst_short_description,tst_criticality&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

In this view `srv_sys_id` is `ci_sys_id`.

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/24-failed-configuration-tests-by-server.md](mssql/24-failed-configuration-tests-by-server.md), which has complete T-SQL statements.

### Open failed tests on servers

One row per result and open remediation task.

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
result_task AS (                           -- open remediation tasks per result
  SELECT m.result AS result_sys_id, rg.sys_id, rg.number, rg.state
  FROM sn_vulc_m2m_result_result_group m
  JOIN sn_vulc_result_group rg ON rg.sys_id = m."group"
  WHERE rg.active = true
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
                                AND rr.value = CAST(t.risk_rating AS VARCHAR(40))
LEFT JOIN choice_en tt           ON tt.name = 'sn_vulc_result' AND tt.element = 'ttr_status' AND tt.value = t.ttr_status
LEFT JOIN choice_en gs           ON gs.name = 'sn_vulc_result_group' AND gs.element = 'state'
                                AND gs.value = CAST(g.state AS VARCHAR(40))
WHERE t.active = true
  AND t.result = 'failed'
ORDER BY t.risk_rating, srv.name, k.number;
```

### Summary per server

```sql
SELECT
  srv.sys_id             AS ci_sys_id,
  srv.name               AS server_name,
  sg.name                AS ci_support_group,
  COUNT(*)               AS tests_total,
  SUM(CASE WHEN t.result = 'failed' AND t.active = true THEN 1 ELSE 0 END) AS open_failures,
  SUM(CASE WHEN t.result = 'failed' AND t.active = true AND t.risk_rating IN (1, 2) THEN 1 ELSE 0 END) AS open_failures_critical_high,
  MIN(CASE WHEN t.result = 'failed' AND t.active = true THEN t.ttr_target_date END) AS next_target_date
FROM sn_vulc_result t
JOIN cmdb_ci_server srv          ON srv.sys_id = t.cmdb_ci
LEFT JOIN sys_user_group sg      ON sg.sys_id  = srv.support_group
GROUP BY srv.sys_id, srv.name, sg.name
ORDER BY open_failures DESC, srv.name;
```

### Replicator notes

- **`group` is a reserved word.** The many-to-many table really has a column called `group`. Quote it (`"group"` in ANSI SQL, `[group]` in T-SQL).
- **Per-class tables.** If your replica writes each server only to its leaf class table, `cmdb_ci_server` is empty or partial. Join `cmdb_ci` and filter `sys_class_name` with the subclass list in [graph/class-hierarchy.md](../graph/class-hierarchy.md).
- **Task columns.** `sn_vulc_result_group` extends `task`, so `number`, `state` and `active` can be in `task`. `sn_vulc_result` does not extend `task`.

## Notes / pitfalls

- **Count with `COUNT(DISTINCT result_sys_id)`** on the detail rows, because a result in two remediation tasks appears twice.
- **Deferred findings.** `active = true` most likely still includes deferred results, as it does for vulnerable items (inferred). `ignore_expiration_dt_tm` shows until when.
- **Unmatched hosts.** Results without a server CI drop out of the inner join. Find them with `cmdb_ci IS NULL` and read `src_ci`.
- **Missing software patches are not here.** Those are vulnerable items; see [queries/19](19-vulnerable-items-with-ci-ownership.md).

## Gaps

- The queries have not been run on rows.
- The values of `sn_vulc_result.state` are not known from the export.
- `sys_choice` is a platform table, not covered by schema/.
