---
plugin: service-mapping
title: "Service Mapping"
plugin_id: "com.snc.service-mapping"
kind: plugin
labels: ["Service Mapping", "Event Management and Service Mapping Core"]
export: instance-servicemapping
release: brazil
doc_type: plugin
---

# Service Mapping

Service Mapping discovers the CIs that make up an application service by starting from an entry point and following connections top-down, then stores the result as a service map. It builds on Discovery's patterns and CMDB classes. Service owners and operations teams use the maps for impact analysis and event correlation.

## What it adds

- Tag-based services: cmdb_ci_service_by_tags and a service family reference for mapping by cloud tags.
- sa_network_paths for network paths between hosts found during mapping.
- service_process_task for data requests and review requests on application services.
- A set of sa_* tables for candidates, entry points, discovery messages, counters and error handling (many sit outside this export's scope).
- Roles such as service_mapping_admin, service_mapping_user and sm_app_owner, and scheduled jobs that keep service status current.

## Install and dependencies

- Name: Service Mapping (`com.snc.service-mapping`)
- Kind: plugin
- Checked in export `instance-servicemapping`. The installer recorded: Service Mapping (com.snc.service-mapping).
- Installed with it: Event Management and Service Mapping Core
- Packages (`sys_package` names used in `plugin` tags): Service Mapping, Event Management and Service Mapping Core
- Requires:
  - Discovery (com.snc.discovery) and the Discovery and Service Mapping Patterns app; Service Mapping triggers horizontal discovery on hosts behind the scenes.

## License

Separate ITOM subscription in production; available on a PDI at no charge.

## On the developer instance (PDI)

- Installed on a Brazil Patch 2 PDI after Discovery as com.snc.service-mapping; this install added only 3 tables and 9 columns in the exported scope, because most sa_* tables are outside the export's scope.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`cmdb_ci_service_by_tags`](../tables/cmdb_ci_service_by_tags.md) | An application service whose members are chosen by cloud tags. | Tag-based mapping from a service family; users define families. |
| [`cmdb_ci_service_discovered`](../tables/cmdb_ci_service_discovered.md) | An application service discovered top-down. | Service Mapping discovery. |
| `sa_network_paths` | A discovered network path between hosts. | Service Mapping top-down discovery. |
| `service_process_task` | A data or review request on an application service. | Users and the mapping workflow. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`cmdb_ci_service_by_tags`](../tables/cmdb_ci_service_by_tags.md) | Tag-Based Application Service | [`cmdb_ci_service_calculated`](../tables/cmdb_ci_service_calculated.md) | yes | Application service built from tags on cloud and container assets; membership has no connection mapping. |
| `sa_network_paths` | Network Paths | [`cmdb_ci`](../tables/cmdb_ci.md) | no | Network paths between hosts found by Service Mapping; filled during top-down discovery. |
| `service_process_task` | Service Process Task | [`task`](../tables/task.md) | no | Task for a data request or review request on an application service; created by users working service candidates. |

## Columns added to existing tables

_None found._

## Choices added

### `sa_network_paths.state`

| Value | Label |
|---|---|
| `0` | Waiting for Discovery |
| `1` | Running |
| `2` | Completed |

### `service_process_task.type`

| Value | Label |
|---|---|
| `0` | Data Request |
| `1` | Review Request |

## Columns of the new tables

### [`cmdb_ci_service_by_tags`](../tables/cmdb_ci_service_by_tags.md) Tag-Based Application Service

Extends [`cmdb_ci_service_calculated`](../tables/cmdb_ci_service_calculated.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `service_family` | Service family | reference | `svc_by_tags_service_families` | The service family (tag-based mapping definition) that produced this tag-based service. Mapping criteria on the family decide which CIs the service contains. |

### `sa_network_paths` Network Paths

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `first_hop_mac` | MAC of first Host on the Path | string |  | MAC of first Host on the Path |
| `host_id` | Source Host | reference | [`cmdb_ci_computer`](../tables/cmdb_ci_computer.md) | Source Host |
| `layer_3_path` | Layer 3 Path | string |  | Layer 3 Path |
| `state` | State | integer |  | State |
| `target_ip` | Target IP Address | string |  | Target IP Address |
| `task_id` | ECC queue record | reference | `ecc_queue` | ECC queue record |

### `service_process_task` Service Process Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `map_url` | Service Map URL | url |  | Service Map URL |
| `type` | Request type | integer |  | Request type |

## Notes for models

- The full set of tables installed with Service Mapping is listed in the product documentation; only these three show up here. Use a --prefix sa_ export to see the rest.
- Application patterns serve both Discovery and Service Mapping; infrastructure patterns are Discovery only.
- cmdb_ci_service_by_tags is curated in sources/tables, so it has no table note here.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/service-mapping/components-installed-with-service-mapping.html
- https://www.servicenow.com/docs/r/it-operations-management/service-mapping/examples-tag-based-criteria-service-families.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/c_GetStartedWithDiscovery.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
