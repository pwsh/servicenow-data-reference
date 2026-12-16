---
plugin: field-service-management
title: "Field Service Management"
plugin_id: "sn_wm_core"
kind: store_app
labels: ["Field Service Management", "Agent Schedule", "Resource Matching Engine", "State Flows", "Asset Audit Response", "Business Calendars"]
export: instance-modules
release: brazil
doc_type: plugin
---

# Field Service Management

Plans and tracks work that technicians do on site: work orders, their tasks, schedules, travel and parts.

## What it adds

- Work orders and work order tasks on top of the shared service management tables (sm_order, sm_task).
- Scheduling data: travel, arrival, acceptance, overtime.

## Install and dependencies

- Name: Field Service Management (`sn_wm_core`)
- Kind: store_app, version 2.1.6
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): Field Service Management, Agent Schedule, Resource Matching Engine, State Flows, Asset Audit Response, Business Calendars
- Requires:
  - Service Management Core

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- Only 2 work orders and 1 task are present.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`wm_order`](../tables/wm_order.md) | One piece of field work at a location. | Agents, customers, or created from an incident, case or maintenance plan. |
| [`wm_task`](../tables/wm_task.md) | One visit or job for a technician. | Dispatchers and automatic scheduling; technicians update it in the mobile app. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| `amg_asset_evidence_task` | Asset Evidence Task | [`task`](../tables/task.md) | no |  |
| `amg_evidence_remediation_task` | Evidence Remediation Task | [`task`](../tables/task.md) | no |  |
| [`business_calendar`](../tables/business_calendar.md) | Business Calendar | [`sys_metadata`](../tables/sys_metadata.md) | yes | Parent table of all calendars, business and fiscal. |
| [`business_calendar_span`](../tables/business_calendar_span.md) | Business Calendar Entry |  | yes | One period in a calendar, such as a week or a month. |
| [`wm_order`](../tables/wm_order.md) | Work Order | [`sm_order`](../tables/sm_order.md) | yes | A work order: field work requested at a location, such as a repair or installation. |
| [`wm_task`](../tables/wm_task.md) | Work Order Task | [`sm_task`](../tables/sm_task.md) | yes | A work order task: one visit or job that a technician does for a work order. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [field-service-management-catalog.md](field-service-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Agent Schedule | 7 | 76 |  |
| Asset Audit Response | 5 | 65 |  |
| Business Calendars | 5 | 41 | [`business_calendar`](../tables/business_calendar.md), [`business_calendar_span`](../tables/business_calendar_span.md) |
| Field Service Management | 27 | 249 | [`wm_order`](../tables/wm_order.md), [`wm_task`](../tables/wm_task.md) |
| Resource Matching Engine | 3 | 44 |  |
| State Flows | 1 | 35 |  |

## Columns added to existing tables

_None found._

## Choices added

### `amg_asset_evidence_task.source`

| Value | Label |
|---|---|
| `external` | External |
| `internal` | Internal |

### `amg_asset_evidence_task.stage`

| Value | Label |
|---|---|
| `audit` | Audit |
| `readiness` | Readiness |
| `remediation` | Remediation |
| `review` | Review |

### `amg_asset_evidence_task.state`

| Value | Label |
|---|---|
| `1` | New |
| `2` | Work in Progress |
| `3` | Pending Review |
| `4` | Closed Complete |
| `5` | Closed Canceled |

### `amg_asset_evidence_task.substate`

| Value | Label |
|---|---|
| `1` | Additional information requested |
| `2` | Additional revision requested |

### `amg_asset_evidence_task.type`

| Value | Label |
|---|---|
| `internal` | Internal |
| `regulatory_audit` | Regulatory audit |

### `amg_evidence_remediation_task.state`

| Value | Label |
|---|---|
| `1` | New |
| `2` | Complete |

## Columns of the new tables

### `amg_asset_evidence_task` Asset Evidence Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `audit_engagement` | Audit engagement | string |  | Audit engagement |
| `calls_count` | Number of calls | integer |  | Number of calls |
| `citation` | Citation | reference | [`sn_compliance_citation`](../tables/sn_compliance_citation.md) | Citation |
| `control_objective` | Control objective | reference | [`sn_compliance_policy_statement`](../tables/sn_compliance_policy_statement.md) | Control objective |
| `display_name` | Display name | string |  | Display name |
| `evidence_task` | Evidence task | reference | `sn_grc_advanced_evidence_response` | Evidence task |
| `source` | Source | string |  | Source |
| `stage` | Stage | string |  | Stage |
| `substate` | Substate | string |  | Substate |
| `type` | Type | string |  | Type |

### `amg_evidence_remediation_task` Evidence Remediation Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `asset_count` | Number of assets | integer |  | Number of assets |
| `asset_evidence_task` | Asset evidence task | reference | `amg_asset_evidence_task` | Asset evidence task |
| `display_name` | Display name | string |  | Display name |
| `evidence_remediation_rule` | Evidence remediation rule | reference | `amg_evidence_remediation_rule` | Evidence remediation rule |

### [`business_calendar`](../tables/business_calendar.md) Business Calendar

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cal_type` | Calendar Type | string |  | Whether it is a business or a fiscal calendar. |
| `calendar_name` | Name | string |  | Name of the calendar. For schedules, read cmn_schedule.name. |
| `description` | Description | string |  | Free text about the calendar. |
| `is_legacy_schedule` | Is legacy schedule | boolean |  | True when the row is a classic schedule (inferred from the name). |
| `label` | Label | translated_field |  | Translated singular label shown to users. |
| `parent` | Parent | reference | [`business_calendar`](../tables/business_calendar.md) | Calendar whose hours limit this one. Empty if it stands alone. |
| `plural_label` | Plural label | translated_field |  | Translated plural label. |
| `time_zone` | Time zone | string |  | Time zone of the calendar. Empty means floating, so no fixed zone. |

### [`business_calendar_span`](../tables/business_calendar_span.md) Business Calendar Entry

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `calendar` | Calendar | reference | [`business_calendar`](../tables/business_calendar.md) | Calendar the period belongs to. |
| `counter` | Counter | integer |  | Running number of the period (inferred). |
| `end` | End | calendar_date_time |  | End of the period. |
| `index0` | Index0 | integer |  | Technical position number in the calendar. |
| `index1` | Index1 | integer |  | Technical position number in the calendar. |
| `index2` | Index2 | integer |  | Technical position number in the calendar. |
| `index3` | Index3 | integer |  | Technical position number in the calendar. |
| `index4` | Index4 | integer |  | Technical position number in the calendar. |
| `index5` | Index5 | integer |  | Technical position number in the calendar. |
| `index6` | Index6 | integer |  | Technical position number in the calendar. |
| `index7` | Index7 | integer |  | Technical position number in the calendar. |
| `index8` | Index8 | integer |  | Technical position number in the calendar. |
| `index9` | Index9 | integer |  | Technical position number in the calendar. |
| `span_name` | Name | reference | `business_calendar_span_name` | Name record of the period. |
| `start` | Start | calendar_date_time |  | Start of the period. |

### [`wm_order`](../tables/wm_order.md) Work Order

Extends [`sm_order`](../tables/sm_order.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `latest_completion_date` | Latest completion date | glide_date_time |  | Latest time, including grace time, for completing the order in time. |
| `offline_device_timestamp` | Offline Device Timestamp | glide_date_time |  | Time on the mobile device when working offline. |

### [`wm_task`](../tables/wm_task.md) Work Order Task

Extends [`sm_task`](../tables/sm_task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `acceptance_due_date` | Acceptance due date | glide_date_time |  | Time by which the technician must accept or reject the task. |
| `acceptance_duration` | Acceptance duration | glide_duration |  | Time the technician has to accept or reject the task. |
| `actual_onsite_arrival` | Actual onsite arrival | glide_date_time |  | When the technician arrived on site. |
| `actual_onsite_arrival_buffer_duration` | Actual onsite arrival buffer duration | glide_duration |  | Time on site before the work started. |
| `actual_work_duration` | Actual work duration | glide_duration |  | Time actually worked. |
| `allow_assignment_override` | Allow assignment override | boolean |  | If true, the assignment may be overridden. |
| `allow_work_overtime` | Allow overtime | boolean |  | If true, the task may be scheduled as overtime. |
| `check_in_status` | Check-In status | integer |  | Result of the location check at check-in. |
| `display_travel_start` | Display travel start (internal) | glide_date_time |  | Internal value for showing the start of travel. |
| `display_work_end` | Display work end (internal) | glide_date_time |  | Internal value for showing the end of work. |
| `estimated_onsite_arrival_buffer_duration` | Estimated onsite arrival buffer duration | glide_duration |  | Planned time on site before the work starts. |
| `home_travel_duration` | Estimated travel home time | glide_duration |  | Estimated time to travel home. |
| `ignore_travel` | Ignore travel | boolean |  | If true, travel is ignored. |
| `offline_device_timestamp` | Offline Device Timestamp | glide_date_time |  | Time on the mobile device when working offline. |
| `onsite_arrival_geofence_radius` | Onsite arrival geofence radius | decimal |  | Radius around the site that counts as arrived. |
| `onsite_arrivl_geofence_distance_unit` | Onsite arrival geofence distance unit | string |  | Unit of the radius. The column name really is spelled this way. |
| `schedule_lock` | Schedule lock | boolean |  | If true, the schedule of the task is locked. |
| `scheduling_method` | Scheduling method | string |  | How the task was scheduled. |
| `scheduling_preference` | Scheduling preference | string |  | What scheduling should favour. |
| `work_order` | Work order | reference | [`wm_order`](../tables/wm_order.md) | The work order this task belongs to. |
| `work_type` | Work type | reference | `wm_work_type` | Type of work. |

## Notes for models

- Link to the source record: task.parent on wm_order often holds the incident or case it came from (general platform behaviour, not checked in data).

## Sources

- https://www.servicenow.com/docs/r/field-service-management/work-order-management/work-order-states.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
