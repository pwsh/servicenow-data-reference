---
plugin: event-management
title: "Event Management"
plugin_id: "com.glideapp.itom.snac"
kind: plugin
labels: ["Event Management", "Tag Based Alert Clustering Engine", "Alert Rules Management", "Event Management Connectors", "Service Analytics"]
export: instance-itsm
release: brazil
doc_type: plugin
---

# Event Management

ITOM AIOps application that turns monitoring events into alerts, groups them and maps their impact onto CIs and application services. Only five of its tables fall inside this reference's export scope: three that extend task or CI service classes, plus alert-based and manual service types. Use it to link alerts to the CMDB and to measure service health as SLAs.

## What it adds

- SLAs on service or CI health: em_ci_severity_task (Event Management SLA) extends task, so a normal SLA definition can start and stop on a severity value.
- em_sla_configuration chooses which CIs become available for those SLAs through a table and a filter.
- em_remediation_task links an alert (em_alert) to a workflow to run as a remediation.
- Two service classes under cmdb_ci_service_auto: Alert Query (cmdb_ci_alert_group) and Manual Service (cmdb_ci_service_manual).
- The rest of the Event Management data model (em_event, em_alert and so on) was outside the export scope; export with a prefix such as em_ to see it.

## Install and dependencies

- Name: Event Management (`com.glideapp.itom.snac`)
- Kind: plugin
- Checked in export `instance-itsm`. The installer recorded: SOW ITSM Advanced Applications (sn_sow_itsm_adv_ct 9.4.2) and its required apps.
- Installed with it: Alert Management Content (com.em-alert-mgmt-content); ITOM Licensing (com.snc.itom.license); Mid Web Server (com.snc.sa.mid.webserver); Service Analytics (com.snc.sa.analytics); Event Management and Service Mapping Core (com.snc.service-watch); Tag Based Alert Clustering Engine (sn_em_tbac); Alert Rules Management (sn_em_arm)
- Packages (`sys_package` names used in `plugin` tags): Event Management, Tag Based Alert Clustering Engine, Alert Rules Management, Event Management Connectors, Service Analytics
- Requires:
  - Plugins and apps the docs list as installed with Event Management (com.glideapp.itom.snac): Alert Management Content, ITOM Licensing, Mid Web Server, Service Analytics, Event Management and Service Mapping Core, Tag Based Alert Clustering Engine, Alert Rules Management.

## License

Event Management is an ITOM AIOps product and needs a subscription in production. Available on a PDI for development.

## On the developer instance (PDI)

- The user installed Event Management on the PDI before the ITSM applications install. Its five tables appear as new only in the instance-itsm export because the earlier exports did not include them. They are not from SOW ITSM Advanced Applications.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| `em_ci_severity_task` | One row per CI or application service whose max alert severity is tracked for an SLA. | The system: created when an application service is created or its max severity changes; for CIs, after an SLA configuration makes them available. Scheduled jobs keep it current. |
| `em_sla_configuration` | A rule that makes the CIs of one table matching a filter available for SLAs. | Event Management administrators in the application. |
| `em_remediation_task` | A request to run a remediation workflow for one alert. | Operators through the alert's Quick Response action, or automation. |
| `cmdb_ci_alert_group` | An alert query service: a service defined by a table and a filter condition (inferred). | Administrators or the alert grouping feature (inferred). |
| `cmdb_ci_service_manual` | A manually built service (inferred). | Administrators. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| `cmdb_ci_alert_group` | Alert Query | [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md) | no | Alert Query, extends cmdb_ci_service_auto. A service whose members are CIs picked by a table and a filter condition (inferred from its columns; the docs page for it was not found). |
| `cmdb_ci_service_manual` | Manual Service | [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md) | no | Manual Service, extends cmdb_ci_service_auto. A service whose CIs are chosen by hand rather than discovered or queried (inferred from the label). |
| `em_ci_severity_task` | Event Management SLA | [`task`](../tables/task.md) | no | Event Management SLA, extends task. Tracks the max alert severity of a CI or application service so a normal SLA definition can start and stop on it. Filled by the system. |
| `em_remediation_task` | Remediation task | [`task`](../tables/task.md) | no | Remediation task, extends task. Records a remediation workflow to run for one alert. |
| `em_sla_configuration` | SLA Configuration | [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | no | SLA Configuration, extends cmdb_ci_service. Says which CIs of a table, by filter, become available for Event Management SLAs. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [event-management-catalog.md](event-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Alert Rules Management | 2 | 19 |  |
| Event Management | 116 | 1507 |  |
| Event Management Connectors | 13 | 141 |  |
| Service Analytics | 1 | 8 |  |
| Tag Based Alert Clustering Engine | 9 | 176 |  |

## Columns added to existing tables

_None found._

## Choices added

### `em_ci_severity_task.new_severity`

| Value | Label |
|---|---|
| `0` | Clear |
| `1` | Critical |
| `2` | Major |
| `3` | Minor |
| `4` | Warning |
| `5` | OK |

### `em_ci_severity_task.severity`

| Value | Label |
|---|---|
| `0` | Clear |
| `1` | Critical |
| `2` | Major |
| `3` | Minor |
| `4` | Warning |
| `5` | OK |

### `em_ci_severity_task.type`

| Value | Label |
|---|---|
| `business_service` | Business Service |
| `ci` | CI |

## Columns of the new tables

### `cmdb_ci_alert_group` Alert Query

Extends [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `filter` | Filter | conditions |  | Condition (encoded query) that selects the CIs this alert query service covers, evaluated against the table named in the Table column. |
| `hash` | Hash | hash |  | Fingerprint of the filter, kept so the system can tell whether the saved condition changed since the last evaluation. Written by the application, not edited by hand (inferred). |
| `table` | Table | table_name |  | Name of the table the filter runs against, for example a CI class such as cmdb_ci_server. |

### `cmdb_ci_service_manual` Manual Service

Extends [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `view_map` | View map | glide_action_list |  | List of map actions offered on the form to open the service map of a manually built service. Display-only (inferred from the type glide_action_list). |

### `em_ci_severity_task` Event Management SLA

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ci` | CI | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | The CI or business service whose severity this SLA task follows. Filled by the system when the row is created, never by a user. |
| `new_severity` | New Severity | choice |  | The newest severity the CI or service has just moved to (0 Clear, 1 Critical, 2 Major, 3 Minor, 4 Warning, 5 OK). SLA start and stop conditions can read it (inferred: the docs only say the table tracks severity). |
| `severity` | Severity | choice |  | The severity currently recorded for the CI or service (0 Clear, 1 Critical, 2 Major, 3 Minor, 4 Warning, 5 OK). Alert impact calculation updates it, and SLA definitions use it to start and stop the clock. |
| `type` | Type | choice |  | Kind of record being tracked: ci for a configuration item, business_service for an application or business service. |

### `em_remediation_task` Remediation task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `alert` | Alert | reference | `em_alert` | The Event Management alert (em_alert) this remediation task was raised for. |
| `remediation_workflow` | Workflow | reference | `wf_workflow` | The workflow (wf_workflow) to run against the alert. Chosen from the remediations an administrator has set up. |
| `run_remediation` | Run Remediation | boolean |  | When true the chosen remediation workflow is started for the alert. Set from the alert's Quick Response action (inferred from how the Run Remediation action works). |

### `em_sla_configuration` SLA Configuration

Extends [`cmdb_ci_service`](../tables/cmdb_ci_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `filter` | Filter | conditions |  | Condition that picks which CIs of the chosen Table become available for SLAs. Matching CIs get Event Management SLA rows. |
| `hash` | Hash | hash |  | Fingerprint of the filter, used to notice changes (inferred). Written by the application. |
| `table` | Table | table_name |  | CI table the filter is evaluated on. |
| `update_in_process` | Update in process | boolean |  | True while a job is still refreshing the matching CIs for this configuration (inferred). Do not edit. |
| `view_result` | View result | glide_action_list |  | Action list on the form that opens the CIs the filter currently matches (inferred from the type glide_action_list). |

## Notes for models

- Severity values on em_ci_severity_task: 0 Clear, 1 Critical, 2 Major, 3 Minor, 4 Warning, 5 OK. The type column holds ci or business_service.
- Not installed here or outside scope: em_event, em_alert, em_alert_correlation_rule and the other core tables; check them with an export using --prefix em_.
- Duplicate CIs are not added twice to em_ci_severity_task, even when more than one SLA configuration filter matches them.
- The cmdb_ci_alert_group and cmdb_ci_service_manual descriptions are inferred from class names and columns.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/event-management/c_EM.html
- https://www.servicenow.com/docs/r/it-operations-management/event-management/c_EMSLAsForBSAndCIs.html
- https://www.servicenow.com/docs/r/it-operations-management/plugin-app-itom-health.html
- https://www.servicenow.com/docs/r/it-operations-management/event-management/operator-run-remdiation.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
