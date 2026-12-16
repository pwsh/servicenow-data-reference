---
plugin: ai-control-tower
title: "AI Control Tower"
plugin_id: "sn_ai_governance"
kind: store_app
labels: ["AI Control Tower Core", "AI Discovery", "AI Service Graph Connector for Amazon"]
export: instance-modules
release: brazil
doc_type: plugin
---

# AI Control Tower

Keeps an inventory of AI systems and models with their assessments and approvals, and finds AI resources in cloud accounts. Listed here by table only.

## What it adds

- Assessment requests and tasks for AI systems.
- Discovery settings for AI resources, including an Amazon connector.

## Install and dependencies

- Name: AI Control Tower (`sn_ai_governance`)
- Kind: store_app, version 8.5.10
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): AI Control Tower Core, AI Discovery, AI Service Graph Connector for Amazon

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| `sn_ai_governance_assessment_request` | AI Asset Approval Request | [`task`](../tables/task.md) | no |  |
| `sn_ai_governance_assessment_task` | AI Asset Approval Task | [`task`](../tables/task.md) | no |  |
| `sn_ai_governance_enrichment_task` | AI Enrichment Task | [`task`](../tables/task.md) | no |  |
| `sn_ai_governance_reconcile_duplicate_task` | AI Reconcile Duplicate Task | [`task`](../tables/task.md) | no |  |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [ai-control-tower-catalog.md](ai-control-tower-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| AI Control Tower Core | 23 | 200 |  |
| AI Discovery | 17 | 156 |  |
| AI Service Graph Connector for Amazon | 29 | 103 |  |

## Columns added to existing tables

_None found._

## Choices added

### `sn_ai_governance_assessment_request.state`

| Value | Label |
|---|---|
| `1` | Open |
| `2` | In progress |
| `3` | Completed |
| `4` | Canceled |

### `sn_ai_governance_assessment_request.type`

| Value | Label |
|---|---|
| `1` | Approval |

### `sn_ai_governance_assessment_task.state`

| Value | Label |
|---|---|
| `1` | Open |
| `2` | In progress |
| `3` | Completed |
| `4` | Canceled |
| `5` | In review |
| `6` | Closed complete |
| `7` | Closed incomplete |
| `8` | Closed skipped |

### `sn_ai_governance_assessment_task.type`

| Value | Label |
|---|---|
| `1` | Approval task |
| `100` | MCP onboarding task |

### `sn_ai_governance_enrichment_task.confidence`

| Value | Label |
|---|---|
| `high` | High |
| `low` | Low |
| `medium` | Medium |

### `sn_ai_governance_enrichment_task.decision`

| Value | Label |
|---|---|
| `accepted` | Accepted |
| `rejected` | Rejected |

### `sn_ai_governance_enrichment_task.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `2` | Completed |

### `sn_ai_governance_reconcile_duplicate_task.state`

| Value | Label |
|---|---|
| `1` | Open |
| `2` | In progress |
| `3` | Closed complete |
| `4` | Closed canceled |

## Columns of the new tables

### `sn_ai_governance_assessment_request` AI Asset Approval Request

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `asset` | Asset in review | reference | `sn_ai_governance_asset_governance_details` | Asset in review |
| `type` | Type | integer |  | Type |

### `sn_ai_governance_assessment_task` AI Asset Approval Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `assessment_req` | Parent approval record | reference | `sn_ai_governance_assessment_request` | Parent approval record |
| `related_record` | Related record | document_id |  | Related record |
| `related_record_table` | Related record table | table_name |  | Related record table |
| `reviewer` | Reviewer | reference | [`sys_user`](../tables/sys_user.md) | Reviewer |
| `reviewer_group` | Reviewer group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Reviewer group |
| `type` | Type | integer |  | Type |

### `sn_ai_governance_enrichment_task` AI Enrichment Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `asset` | Asset | reference | `sn_ai_governance_asset_governance_details` | Asset |
| `confidence` | Confidence | choice |  | Confidence |
| `decision` | Decision | choice |  | Decision |

### `sn_ai_governance_reconcile_duplicate_task` AI Reconcile Duplicate Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `duplicate_count` | Duplicate count | integer |  | Duplicate count |
| `main_asset` | Main asset | reference | `sn_ai_governance_asset_governance_details` | Main asset |
| `original_main_asset` | Original main asset | reference | `sn_ai_governance_asset_governance_details` | Original main asset |

## Sources

- none listed
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
