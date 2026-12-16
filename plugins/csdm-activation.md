---
plugin: csdm-activation
title: "CSDM Activation"
plugin_id: "com.snc.cmdb.csdm.activation"
kind: plugin
labels: []
export: instance-hr
release: brazil
doc_type: plugin
---

# CSDM Activation

Switches on the standard CSDM life-cycle columns. Older status values of assets, CIs, contracts and product models are then translated into a life cycle stage and a stage status.

## What it adds

- No new tables or columns in this reference. The columns life_cycle_stage and life_cycle_stage_status, and the mapping tables, belong to the base CMDB.
- Automatic filling of the two columns from older values such as install_status, operational_status and the asset state, with the rules in life_cycle_mapping.

## Install and dependencies

- Name: CSDM Activation (`com.snc.cmdb.csdm.activation`)
- Kind: plugin, version 1.0.0
- Checked in export `instance-hr`. The installer recorded: HR Service Delivery (core, Employee Relations, Lifecycle Events), Performance Analytics Premium, CSDM Activation, AIOps Experience and Cloud Discovery Workspace.
- Packages (`sys_package` names used in `plugin` tags): 
- Requires:
  - Configuration Management (com.snc.cmdb)

## License

No separate subscription was needed on this developer instance. Production licensing was not checked.

## On the developer instance (PDI)

- Comparing the exports before and after found no changed column, choice list or default value on any covered table. The data in the life-cycle columns was not compared.
- It was installed together with other apps, not on its own.

> **Inventory caveat for `instance-hr`:** Several plugins and store apps were installed before this export, so it shows which package owns each table and column but not which install brought it.

## Tables added

_The inventory shows no new tables for these packages._

## Columns added to existing tables

_None found._

## Choices added

_None found._

## Notes for models

- Two system properties control this: csdm.lifecycle.migration.activated switches the translation on, and csdm.lifecycle.sync.between.ci.and.asset.activated makes CI and asset synchronise through the new columns instead of the older ones.
- The older status columns stay and keep their values. The reports in queries 04 and 25 to 28 use them, so they work with or without this plugin.
- Before you report on life_cycle_stage, check how many records have a value. Records without a matching rule can be empty or show TBD.
- Business applications can show stages meant for hardware, because they inherit them from parent classes.
- Background: [cmdb-identification-and-lifecycle](../concepts/cmdb-identification-and-lifecycle.md).

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecycle-status-auto-updated.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-life-cycle-standard-values.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/cmdb-asset-CI-IBI-sync-options.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-life-cycle-mapping-form.html
- https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-life-cyle-terms.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
