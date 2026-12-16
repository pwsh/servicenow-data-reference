---
plugin: smart-assessments
title: "Smart Assessment Engine"
plugin_id: "sn_smart_asmt"
kind: store_app
labels: ["Smart Assessment Core", "Smart Assessment Collaboration", "Smart Assessment Migration tools", "Basic Scoring for Smart Assessments", "Post Assessment Actions for Smart Assessments", "Advanced Response Automation for Smart assessments", "Recommendation template"]
export: instance-modules
release: brazil
doc_type: plugin
---

# Smart Assessment Engine

The questionnaire engine the GRC applications use for attestations, risk assessments and third-party questionnaires. Listed here by table only.

## What it adds

- Templates with sections, questions and response options, and the answers given.

## Install and dependencies

- Name: Smart Assessment Engine (`sn_smart_asmt`)
- Kind: store_app, version 23.0.2
- Checked in export `instance-modules`. The installer recorded: Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors.
- Packages (`sys_package` names used in `plugin` tags): Smart Assessment Core, Smart Assessment Collaboration, Smart Assessment Migration tools, Basic Scoring for Smart Assessments, Post Assessment Actions for Smart Assessments, Advanced Response Automation for Smart assessments, Recommendation template

## License

A paid subscription is normally needed in production. On this developer instance it installed without one.

> **Inventory caveat for `instance-modules`:** Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Tables added

_The inventory shows no new tables for these packages._

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [smart-assessments-catalog.md](smart-assessments-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Advanced Response Automation for Smart assessments | 1 | 2 |  |
| Basic Scoring for Smart Assessments | 9 | 52 |  |
| Post Assessment Actions for Smart Assessments | 7 | 24 |  |
| Recommendation template | 16 | 139 |  |
| Smart Assessment Collaboration | 1 | 9 |  |
| Smart Assessment Core | 33 | 394 |  |
| Smart Assessment Migration tools | 5 | 67 |  |

## Columns added to existing tables

_None found._

## Choices added

_None found._

## Notes for models

- GRC records point to the template (smart_assessment), not to the answers.

## Sources

- none listed
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
