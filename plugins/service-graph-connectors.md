---
plugin: service-graph-connectors
title: "Service Graph Connectors"
plugin_id: "sn_cmdb_int_util (Integration Commons for CMDB; each connector has its own scope)"
kind: store_app
labels: ["Service Graph Connectors", "Integration Commons for CMDB", "Content Pack for CMDB", "CMDB Workspace", "Service Graph Connector for AWS", "Service Graph Connector for Active Directory", "Service Graph Connector for BlueCat", "Service Graph Connector for Jamf", "Service Graph Connector for Microsoft Azure", "Service Graph Connector for Microsoft Intune", "Service Graph Connector for Microsoft SCCM", "Service Graph Connector for Rapid7", "Service Graph Connector for Splunk", "Service Graph Connector for Tanium", "Service Graph Connector for Tanium Atlas", "Service Graph Connector for Tanium Atlas Endpoints"]
export: instance-modules
release: brazil
doc_type: plugin
---

# Service Graph Connectors

Import CIs from other tools into the CMDB: AWS, Azure, Microsoft SCCM and Intune, Jamf, Tanium, Splunk, Rapid7, BlueCat and Active Directory. The results are normal CIs; the connector tables hold settings and import staging.

## What it adds

- New values of cmdb_ci.discovery_source, one per connector (SG-AWS, SG-Azure, SG-SCCM, SG-Intune and others). Use them to find out which tool supplied a CI.
- Staging and configuration tables per connector, not useful for reporting.

## Install and dependencies

- Name: Service Graph Connectors (`sn_cmdb_int_util (Integration Commons for CMDB; each connector has its own scope)`)
- Kind: store_app, version 2.26.1
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): Service Graph Connectors, Integration Commons for CMDB, Content Pack for CMDB, CMDB Workspace, Service Graph Connector for AWS, Service Graph Connector for Active Directory, Service Graph Connector for BlueCat, Service Graph Connector for Jamf, Service Graph Connector for Microsoft Azure, Service Graph Connector for Microsoft Intune, Service Graph Connector for Microsoft SCCM, Service Graph Connector for Rapid7, Service Graph Connector for Splunk, Service Graph Connector for Tanium, Service Graph Connector for Tanium Atlas, Service Graph Connector for Tanium Atlas Endpoints

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

## On the developer instance (PDI)

- No connector was connected to a real source, so the staging tables are empty. The five Tanium tables are empty too.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`cmdb_ci`](../tables/cmdb_ci.md) | CIs found by the connected tool. | The connector, through the Identification and Reconciliation Engine. |

## Tables added

_The inventory shows no new tables for these packages._

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [service-graph-connectors-catalog.md](service-graph-connectors-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| CMDB Workspace | 71 | 590 |  |
| Content Pack for CMDB | 4 | 43 |  |
| Integration Commons for CMDB | 67 | 326 |  |
| Service Graph Connector for AWS | 57 | 243 |  |
| Service Graph Connector for Active Directory | 2 | 101 |  |
| Service Graph Connector for BlueCat | 6 | 22 |  |
| Service Graph Connector for Jamf | 8 | 51 |  |
| Service Graph Connector for Microsoft Azure | 32 | 88 |  |
| Service Graph Connector for Microsoft Intune | 9 | 132 |  |
| Service Graph Connector for Microsoft SCCM | 17 | 302 |  |
| Service Graph Connector for Rapid7 | 2 | 66 |  |
| Service Graph Connector for Splunk | 8 | 44 |  |
| Service Graph Connector for Tanium | 5 | 22 |  |
| Service Graph Connector for Tanium Atlas | 4 | 22 |  |
| Service Graph Connector for Tanium Atlas Endpoints | 4 | 21 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md) | `sccm_group_id` | Sccm group ID | string |  | Technical group ID from Microsoft SCCM. |
| [`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md) | `sccm_timestamp` | SCCM TimeStamp | glide_date_time |  | Time stamp delivered by Microsoft SCCM. |
| [`cmdb_software_instance`](../tables/cmdb_software_instance.md) | `sccm_group_id` | Sccm group ID | string |  | Group identifier from Microsoft SCCM. |
| [`cmdb_software_instance`](../tables/cmdb_software_instance.md) | `sccm_timestamp` | SCCM TimeStamp | glide_date_time |  | Timestamp from Microsoft SCCM. |

## Choices added

### `cmdb_ci.discovery_source`

| Value | Label |
|---|---|
| `SG-AWS` | SG-AWS |
| `SG-AmazonBedrock` | SG-AmazonBedrock |
| `SG-AmazonBedrockAgentCore` | SG-AmazonBedrockAgentCore |
| `SG-AmazonQuick` | SG-AmazonQuick |
| `SG-AmazonSageMaker` | SG-AmazonSageMaker |
| `SG-Azure` | SG-Azure |
| `SG-BlueCat` | SG-BlueCat |
| `SG-Intune` | SG-Intune |
| `SG-Jamf` | SG-Jamf |
| `SG-Rapid7` | SG-Rapid7 |
| `SG-SCCM` | SG-SCCM |
| `SG-Splunk` | SG-Splunk |
| `SG-TaniumAtlas` | SG-TaniumAtlas |
| `SG-TaniumAtlasEndpoint` | SG-TaniumAtlasEndpoint |
| `SG-TaniumSN` | SG-TaniumSN |
| `SGC-AD` | SGC-AD |

## Notes for models

- Do not report from the staging tables. Query cmdb_ci and filter on discovery_source.
- discovery_source names the source recorded on the CI. A CI known to several tools has more rows in sys_object_source.

## Sources

- none listed
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
