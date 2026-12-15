---
table: task_ci
label: "CIs Affected"
extends: null
ancestors: []
group: task-link
display_field: ci_item
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/track-ci.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/t_ExtendMultipleCIAssociation.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
  - https://www.servicenow.com/docs/r/api-reference/server-api-reference/c_GlideRecordAPI.html
---

# CIs Affected [`task_ci`]

**TL;DR:** Many-to-many link between a task (incident, change request, problem, etc.) and an affected configuration item. Backs the Affected CIs related list.

- Table name: `task_ci`  |  Label: CIs Affected  |  Release: Brazil
- Class chain: `task_ci`
- Display field: `ci_item` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `task_ci`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `task` | Task | reference | `task` | instance | The task (incident, change, problem, ...) that the CI is attached to. |
| `ci_item` | Configuration Item | reference | `cmdb_ci` | instance | The affected CI. |
| `asset_action` | Asset Action | string (choice) |  | inferred, NOT on base instance (name inferred) | What was done to the CI/asset: no action, update/repair, swap, retire (labels per docs). Needs Hardware Asset Management Professional. |
| `swapped_ci` | Swapped CI | reference | `cmdb_ci` | inferred, NOT on base instance (name inferred) | Replacement CI when the asset action is Swap. |
| `applied` | Applied | boolean |  | instance | Possible flag that the association was applied; unverified, may not exist. |
| `added_from_dynamic_ci` | Added From Dynamic CI | reference | `cmdb_ci_query_based_service` | instance |  |
| `applied_date` | Applied date | glide_date_time |  | instance |  |
| `manual_proposed_change` | Manual proposed change | boolean |  | instance |  |
| `xml` | XML | string |  | instance |  |
| `discovery` | Discovery | reference | `discovery_status` | instance, plugin: [Discovery](../plugins/discovery.md) | Discovery run (status record) that was launched for this task's CI, for example a verify-CI discovery started from a change or incident. Set by the platform. |
| `discovery_last_updated` | Discovery Last Updated | glide_date_time |  | instance, plugin: [Discovery](../plugins/discovery.md) | When the linked discovery last reported progress. Updated by Discovery. |
| `discovery_manually_triggered` | Discovery Manually Triggered | boolean |  | instance, plugin: [Discovery](../plugins/discovery.md) | True when a person started the discovery from the task rather than an automated rule. |
| `discovery_state` | Discovery State | string |  | instance, plugin: [Discovery](../plugins/discovery.md) | State of the discovery for this CI on the task (for example running or complete). Updated by Discovery. |

## Inherited columns available on `task_ci`

These come from parent classes (or are platform system fields) and can be queried directly on `task_ci`.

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

### Choice values for `task_ci.asset_action`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `` | No action |
| `` | Update/Repair |
| `` | Swap |
| `` | Retire |

## Outgoing references from `task_ci` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `task` | `task` | `task.number` |
| `ci_item` | `cmdb_ci` | `ci_item.name` |
| `swapped_ci` | `cmdb_ci` | `swapped_ci.name` |
| `added_from_dynamic_ci` | `cmdb_ci_query_based_service` | `added_from_dynamic_ci.name` |
| `discovery` | `discovery_status` | `discovery.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `task` — via task_ci.task -> task. The task
- `cmdb_ci` — via task_ci.ci_item -> cmdb_ci. The CI
- `task_cmdb_ci_service` — via same task. Impacted services/CIs

## Notes for models

- task.cmdb_ci = single primary CI; task_ci = many affected CIs; task_cmdb_ci_service = impacted services. All three link tables must be checked to find every task touching a CI: task.cmdb_ci (single primary CI), task_ci (many affected CIs), task_cmdb_ci_service (impacted services/CIs); for requested items (sc_req_item) also check cmdb_ci. Related-list tables copied by 'copy incident' and change copy properties: task_ci, task_cmdb_ci_service, task_service_offering, task_cmdb_ci_business_app.
- Docs: CI information entered in the Affected CIs related list or form is stored in [task_ci]. Docs name ci_item as an attribute copied for change requests (default value of the copy property).
- Multiple-CI association is enabled per task type via the system property com.snc.task.associate_ci (list of table names; default change_request,incident). Add e.g. problem to enable it for other task types. Related list control entries are task_ci.task and task_cmdb_ci_service.task.
- Asset Action and Swapped CI fields appear when Hardware Asset Management Professional (com.sn_hamp) is active; their column names are not given in docs (likely asset_action / swapped_ci, unverified).
- Docs example (GlideRecord API page) shows custom columns on task_ci (u_allocation), so instances may carry extra u_ columns.
- Column names were not cross-checked: CData pages redirected to a generic page. Only task_ci and ci_item are named in docs.
- Instance check: label: The docs call this table "Task CI"; the instance label is "CIs Affected".

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/incident-management/track-ci.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/t_ExtendMultipleCIAssociation.html
- https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/r_ChangeManagementProperties.html
- https://www.servicenow.com/docs/r/api-reference/server-api-reference/c_GlideRecordAPI.html
