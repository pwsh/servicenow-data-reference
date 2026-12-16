---
table: sn_devops_test_summary
label: "Test Summary"
extends: null
ancestors: []
group: devops
display_field: name
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/retrieve-change-request-data-using-devopschangerelationshiphelper-script.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
---

# Test Summary [`sn_devops_test_summary`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** Totals of one test run: how many tests passed, failed or were skipped. Use it for quality reports.

- Table name: `sn_devops_test_summary`  |  Label: Test Summary  |  Release: Brazil
- Class chain: `sn_devops_test_summary`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_test_summary`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `blocked_tests` | Blocked tests | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of tests that could not be run. |
| `duration` | Duration | float |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Length of the test run in seconds. |
| `failed_tests` | Failed tests | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of tests that failed. |
| `finish_time` | Finish time | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the test run ended. |
| `name` | Name | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Name of the test run. |
| `passed_tests` | Passed tests | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of tests that passed. |
| `passing_percent` | Passing % | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Share of tests that passed, in percent. Weight it by total_tests before averaging. |
| `project` | Project | reference | `sn_devops_project` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Project in the tool that the tests belong to. |
| `skipped_tests` | Skipped tests | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of tests left out. |
| `start_time` | Start time | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the test run began. |
| `test_type` | Test type | reference | `sn_devops_test_type` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Kind of test, such as unit or functional. |
| `tool` | Tool | reference | `sn_devops_tool` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Tool that reported the tests. |
| `total_tests` | Total tests | integer |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of tests in the run. |
| `url` | Test URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Link to the test results in the outside tool. |

## Inherited columns available on `sn_devops_test_summary`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_test_summary`.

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

## Outgoing references from `sn_devops_test_summary` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `project` | `sn_devops_project` | `project.?` |
| `test_type` | `sn_devops_test_type` | `test_type.?` |
| `tool` | `sn_devops_tool` | `tool.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_devops_tool` — via sn_devops_test_summary.tool -> sn_devops_tool. Tool that reported it
- `sn_devops_task_execution` — via sn_devops_build_test_summary.task_execution -> sn_devops_task_execution. Job run, only for build tests

## Notes for models

- There is no column for the pipeline run. The link is in sn_devops_test_summary_relations (reference_table and related_record), which has no rows on the checked instance.
- sn_devops_build_test_summary is a separate table for build tests and does have a task_execution column. Each of the two has 117 rows on the checked instance, so check for overlap before you add them together.
- For an overall pass rate divide the sum of passed_tests by the sum of total_tests.
- Archive rules move old rows out of this table (9 months by default), so long-term trends can miss rows. The archive table has the prefix ar_.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/retrieve-change-request-data-using-devopschangerelationshiphelper-script.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/archive-devops-tables-data.html
