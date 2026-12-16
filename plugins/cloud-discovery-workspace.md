---
plugin: cloud-discovery-workspace
title: "Cloud Discovery Workspace"
plugin_id: "sn_cloud_ops_ws"
kind: store_app
labels: ["Cloud Discovery Workspace", "Performance Analytics Content Pack for Cloud Resources"]
export: instance-hr
release: brazil
doc_type: plugin
---

# Cloud Discovery Workspace

Shows cloud discovery schedules, errors and resource counts for AWS, Azure, Google Cloud and Kubernetes. ServiceNow has deprecated it: the docs name Discovery Admin Workspace as the replacement.

## What it adds

- Counts of cloud and Kubernetes resources for dashboards, with one child table per provider and resource type.
- Status of the jobs that calculate the counts.

## Install and dependencies

- Name: Cloud Discovery Workspace (`sn_cloud_ops_ws`)
- Kind: store_app, version 1.7.1
- Checked in export `instance-hr`. The installer recorded: HR Service Delivery (core, Employee Relations, Lifecycle Events), Performance Analytics Premium, CSDM Activation, AIOps Experience and Cloud Discovery Workspace.
- Packages (`sys_package` names used in `plugin` tags): Cloud Discovery Workspace, Performance Analytics Content Pack for Cloud Resources
- Requires:
  - Discovery (com.snc.discovery)

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- The count tables are empty, because no cloud account is connected.

> **Inventory caveat for `instance-hr`:** Several plugins and store apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Tables added

_The inventory shows no new tables for these packages._

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [cloud-discovery-workspace-catalog.md](cloud-discovery-workspace-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Cloud Discovery Workspace | 44 | 56 |  |
| Performance Analytics Content Pack for Cloud Resources | 55 | 70 |  |

## Columns added to existing tables

_None found._

## Choices added

_None found._

## Notes for models

- Do not build new reports on this application. According to the docs, support has ended and new customers cannot activate it. It could still be installed on the checked instance.
- The tables only hold dashboard counts. The cloud resources themselves are CIs, for example cmdb_ci_vm_instance and cmdb_ci_cloud_service_account.
- The tables start with sn_cow_ and sn_disco_cd_, not with the scope of the app.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/cloud-discovery-workspace/cow-landing-page.html
- https://www.servicenow.com/docs/r/it-operations-management/cloud-discovery-workspace/install-cloud-ops-wrksp.html
- https://www.servicenow.com/docs/r/it-operations-management/cloud-discovery-workspace/cloud-ops-wrksp-dashboard.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
