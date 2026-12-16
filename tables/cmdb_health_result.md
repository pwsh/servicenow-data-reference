---
table: cmdb_health_result
label: "CMDB Health Result"
extends: null
ancestors: []
group: cmdb-core
display_field: ci
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/overview-cmdb-health.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_CMDBHealthMetrics.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_TablesInstalledCMDBHealth.html
---

# CMDB Health Result [`cmdb_health_result`]

**TL;DR:** One failed health check of one CI, such as duplicate, stale, orphan or missing a required field. Use it to build cleanup lists per owner or group.

- Table name: `cmdb_health_result`  |  Label: CMDB Health Result  |  Release: Brazil
- Class chain: `cmdb_health_result`
- Display field: `ci` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_health_result`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance | True if the finding is current (inferred). Filter on it before counting. |
| `additional_tasks` | Additonal Tasks | glide_list | `task` | instance | Further tickets that deal with the finding. List of sys_ids. |
| `ci` | CI | reference | `cmdb_ci` | instance | CI that failed the check. Join here for owner, group and class. |
| `class_name` | Class Name | string |  | instance | Class of the CI, as a table name. |
| `description` | Description | string |  | instance | Text about the finding. |
| `discovery_source` | Discovery source | string (choice) |  | instance | Source that reported the CI, as text. |
| `failure_description` | Failure Description | journal |  | instance | Why the CI failed the check. |
| `last_evaluated_on` | Last Evaluated On | glide_date_time |  | instance | Time the CI was last checked. |
| `metric` | Metric | reference | `cmdb_health_metric` | instance | Check that failed, such as duplicate, orphan, stale or required field. |
| `metric_status` | Metric status | reference | `cmdb_health_metric_status` | instance | Processing status of the check in that run. |
| `ownership` | Ownership | string |  | instance | Responsible party, as text. Not a link to a person or group. |
| `source` | Source | string (choice) |  | instance | What made the finding: the health jobs or Cloud Discovery. |
| `task` | Task | reference | `task` | instance | Ticket opened to fix the finding. Empty if none. |
| `to_delete` | To Delete | boolean |  | instance | Technical flag: the row is marked for removal. |

## Inherited columns available on `cmdb_health_result`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_health_result`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `cmdb_health_result.source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `CLOUD_DISCOVERY` | Cloud Discovery |
| `CMDB_HEALTH_AUDIT` | Cmdb Health Audit |

## Outgoing references from `cmdb_health_result` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `additional_tasks` | `task` | comma-separated sys_ids; split then join |
| `ci` | `cmdb_ci` | `ci.name` |
| `metric` | `cmdb_health_metric` | `metric.?` |
| `metric_status` | `cmdb_health_metric_status` | `metric_status.?` |
| `task` | `task` | `task.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci` — via cmdb_health_result.ci -> cmdb_ci. CI that failed
- `cmdb_health_metric` — via cmdb_health_result.metric -> cmdb_health_metric. Check
- `task` — via cmdb_health_result.task -> task. Ticket to fix it

## Notes for models

- Holds findings of the last run, not history. Scores over time are in cmdb_health_scorecard.
- A CI without a row passed or was never checked (inferred). Make sure the check ran for its class before you call it healthy.
- One CI can fail several checks. Count distinct ci.
- A check stops when it reaches its failure limit, so counts may be too low.
- Stale findings can come from Cloud Discovery instead of the health jobs. See source.
- The checked instance has 1 row.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/overview-cmdb-health.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_CMDBHealthMetrics.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_TablesInstalledCMDBHealth.html
