---
plugin: aiops-experience
title: "AIOps Experience"
plugin_id: "sn_sow_aiops"
kind: store_app
labels: ["AIOps Dashboards", "Event Management Core", "ITOM AIOPS Config Center", "Service Operations Workspace Alert Automation", "Service Operations Workspace Alert Automation API", "Service Operations Workspace Alert Mngmt", "Service Operations Workspace Express List App", "Service Operations Workspace Integrations launchpad", "Service Operations Workspace Service Reliability Management (SRM) Common"]
export: instance-hr
release: brazil
doc_type: plugin
---

# AIOps Experience

Gives operators a workspace for monitoring alerts: alert lists, grouping, automation, service dashboards and a launchpad for connecting monitoring tools. Listed here by table only.

## What it adds

- Alert automation rules and workspace settings.
- Lists of the CIs and services an alert affects.
- Definitions of monitoring integrations.

## Install and dependencies

- Name: AIOps Experience (`sn_sow_aiops`)
- Kind: store_app, version 27.2.68
- Checked in export `instance-hr`. The installer recorded: HR Service Delivery (core, Employee Relations, Lifecycle Events), Performance Analytics Premium, CSDM Activation, AIOps Experience and Cloud Discovery Workspace.
- Packages (`sys_package` names used in `plugin` tags): AIOps Dashboards, Event Management Core, ITOM AIOPS Config Center, Service Operations Workspace Alert Automation, Service Operations Workspace Alert Automation API, Service Operations Workspace Alert Mngmt, Service Operations Workspace Express List App, Service Operations Workspace Integrations launchpad, Service Operations Workspace Service Reliability Management (SRM) Common
- Requires:
  - Event Management (com.glideapp.itom.snac)
  - Performance Analytics Premium (com.snc.pa.premium)
  - Performance Analytics content pack for Event Management (com.snc.pa.em)

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- Installed with demo data. 30 alert-CI rows and 64 alert-service rows are present.
- This was the first store app installed with tools/install_apps.py.

> **Inventory caveat for `instance-hr`:** Several plugins and store apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| `sn_em_ai_alert_cis` | CIs an alert affects. | Event Management, when it processes alerts (inferred). |
| `sn_em_ai_alert_services` | Services an alert affects. | Event Management, when it processes alerts (inferred). |

## Tables added

_The inventory shows no new tables for these packages._

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [aiops-experience-catalog.md](aiops-experience-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| AIOps Dashboards | 2 | 12 |  |
| Event Management Core | 7 | 92 |  |
| ITOM AIOPS Config Center | 4 | 42 |  |
| Service Operations Workspace Alert Automation | 3 | 31 |  |
| Service Operations Workspace Alert Automation API | 1 | 13 |  |
| Service Operations Workspace Alert Mngmt | 2 | 26 |  |
| Service Operations Workspace Express List App | 10 | 97 |  |
| Service Operations Workspace Integrations launchpad | 5 | 65 |  |
| Service Operations Workspace Service Reliability Management (SRM) Common | 4 | 44 |  |

## Columns added to existing tables

_None found._

## Choices added

_None found._

## Notes for models

- The alerts themselves are in em_alert. See the Event Management page.
- Most tables here are settings or caches for the workspace and not useful for reporting.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/components-installed-with-sow-itom.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
