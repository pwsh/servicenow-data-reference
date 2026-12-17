---
title: "SQL Server (T-SQL) versions of the example queries"
kind: index
dialect: tsql
release: brazil
---

# SQL Server (T-SQL) versions of the example queries

One file per query in [queries/](../README.md), for a ServiceNow replica or warehouse on Microsoft SQL Server or Azure SQL. Every statement is complete: where the ANSI page says "add after the CTEs above", the parts are already joined here. The explanations stay on the ANSI pages.

**Syntax checked, not run yet.** All statements parse without errors in Microsoft's T-SQL parser (ScriptDom 161.9142.1) for SQL Server 2016, 2017 and 2022, and their tables and columns exist in this reference. They have not been executed, so data type or collation problems in a particular replica can still appear.

## Assumptions to check against your replica

- **Version.** SQL Server 2016 or later. `STRING_AGG` (query 13) needs 2017.
- **Booleans are `bit` or text.** Filters read `active = 'true'`, which works for both: SQL Server converts the literal to `bit` for a `bit` column, and compares it as text when the replica stores `'true'` / `'false'`. If your replica stores `1` / `0` as text or in a number column, change the comparison to `'1'` / `'0'`.
- **Dates are `datetime2` in UTC**, as ServiceNow stores them. "Now" is `SYSUTCDATETIME()`. For local time, convert in the output: `opened_at AT TIME ZONE 'UTC' AT TIME ZONE 'Central European Standard Time'`.
- **sys_ids are 32-character text**, not `uniqueidentifier`.
- **Schema names.** Tables are written without a schema. Add yours (for example `servicenow.cmdb_ci`) if it is not the login's default.
- **Empty references** may arrive as an empty string instead of NULL. Then `IS NOT NULL` is not enough; use `NULLIF(col, '') IS NOT NULL`.

## What differs from the ANSI versions

| ANSI | T-SQL |
|---|---|
| `active = true`, `active = false` | `active = 'true'`, `active = 'false'` |
| `a \|\| b` | `a + b` (NULL if either side is NULL, as in ANSI) |
| `TIMESTAMP '2026-09-01 00:00:00'` | `CAST('2026-09-01T00:00:00' AS datetime2(0))` (the T-SQL type `timestamp` is a row version, not a date) |
| `CURRENT_TIMESTAMP`, `CURRENT_DATE` | `SYSUTCDATETIME()`, `CAST(SYSUTCDATETIME() AS date)` |
| `WITH RECURSIVE` | `WITH`, with identical types in both halves; 100 levels at most by default |
| `"group"`, `user` as column names | `[group]`, `[user]` |
| `LISTAGG` | `STRING_AGG` |
| `POSITION(x IN y)`, `SUBSTRING(s FROM n FOR m)` | `CHARINDEX(x, y)`, `SUBSTRING(s, n, m)` |
| `FETCH FIRST n ROWS ONLY` | `OFFSET 0 ROWS FETCH NEXT n ROWS ONLY` (needs `ORDER BY`) |
| `CAST(x AS VARCHAR(n))` | `CAST(x AS nvarchar(n))` |

- **Sorting.** SQL Server puts NULL first in ascending order and last in descending order.
- **Case.** Most SQL Server collations ignore case, so `LIKE` and `=` match regardless of case.
- **Before `WITH`.** If another statement comes first in the batch, it must end with `;`.

## Files

| File | Statements |
|---|---|
| [01-ci-ownership-and-cost-center.md](01-ci-ownership-and-cost-center.md) | 2 |
| [02-cost-center-rollup.md](02-cost-center-rollup.md) | 3 |
| [03-group-membership.md](03-group-membership.md) | 3 |
| [04-user-assets-and-cis.md](04-user-assets-and-cis.md) | 2 |
| [05-server-relationships.md](05-server-relationships.md) | 2 |
| [06-business-app-to-infrastructure.md](06-business-app-to-infrastructure.md) | 1 |
| [07-load-balancer-topology.md](07-load-balancer-topology.md) | 1 |
| [08-service-offerings.md](08-service-offerings.md) | 2 |
| [09-impact-upward-from-ci.md](09-impact-upward-from-ci.md) | 1 |
| [10-task-with-related-cis.md](10-task-with-related-cis.md) | 2 |
| [11-ci-to-tasks-reverse.md](11-ci-to-tasks-reverse.md) | 3 |
| [12-worklog-timeline.md](12-worklog-timeline.md) | 3 |
| [13-keyword-search-across-tasks.md](13-keyword-search-across-tasks.md) | 2 |
| [14-approvals-and-sla-for-tasks.md](14-approvals-and-sla-for-tasks.md) | 4 |
| [15-request-hierarchy.md](15-request-hierarchy.md) | 2 |
| [16-problem-with-incidents-changes-cis.md](16-problem-with-incidents-changes-cis.md) | 2 |
| [17-ci-to-problems-and-known-errors.md](17-ci-to-problems-and-known-errors.md) | 2 |
| [18-incident-problem-change-chain.md](18-incident-problem-change-chain.md) | 4 |
| [19-vulnerable-items-with-ci-ownership.md](19-vulnerable-items-with-ci-ownership.md) | 2 |
| [20-security-incidents-with-cis-and-observables.md](20-security-incidents-with-cis-and-observables.md) | 2 |
| [21-business-impact-analysis-rto-rpo.md](21-business-impact-analysis-rto-rpo.md) | 1 |
| [22-grc-controls-and-issues-for-ci.md](22-grc-controls-and-issues-for-ci.md) | 2 |
| [23-grc-risks-with-controls-and-ci.md](23-grc-risks-with-controls-and-ci.md) | 2 |
| [24-failed-configuration-tests-by-server.md](24-failed-configuration-tests-by-server.md) | 2 |
| [25-group-cis-and-assets.md](25-group-cis-and-assets.md) | 3 |
| [26-manager-org-cis-and-assets.md](26-manager-org-cis-and-assets.md) | 3 |
| [27-cost-center-cis-and-assets.md](27-cost-center-cis-and-assets.md) | 2 |
| [28-accountability-and-ownership.md](28-accountability-and-ownership.md) | 2 |
| [29-keyword-research-all-text.md](29-keyword-research-all-text.md) | 4 |
| [30-load-balancer-endpoint-business-units.md](30-load-balancer-endpoint-business-units.md) | 2 |
| [31-contracts-ending-soon.md](31-contracts-ending-soon.md) | 2 |
| [32-purchase-order-to-asset-and-cost-center.md](32-purchase-order-to-asset-and-cost-center.md) | 3 |
| [33-applications-on-end-of-life-technology.md](33-applications-on-end-of-life-technology.md) | 2 |
| [34-outages-by-service.md](34-outages-by-service.md) | 2 |

These files are generated by `python -I tools/build_mssql.py` from the ANSI blocks. Edit the ANSI page, then run the script.
