---
title: CMDB identification (IRE), duplicates, and CI lifecycle/status fields
kind: concept
release: brazil
tags: [cmdb, ire, identification, reconciliation, duplicate_of, dependent-ci, install_status, operational_status, hardware_status, life_cycle_stage, life_cycle_stage_status, csdm, lifecycle]
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/ire.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/exploring-ire.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_IdentificationRules.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/id-detect-dup-ci.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/manage-dependent-ci.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_CMDBClassifications.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-life-cycle-standard-values.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecy-tables-intang-logical.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecy-tables-tang-physical.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecycle-map-csdm-to-asset.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecycle-status-auto-updated.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/cmdb-asset-CI-IBI-sync-options.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-to-cmdb-mapping.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-ci-lifecycle-mgmt.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/life-cycle-rules.html
  - https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIHardwareStatusMapping.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-table-property-descriptions.html
updated: September 10, 2026
---

# CMDB identification and CI lifecycle

**TL;DR for models:** The IRE (Identification and Reconciliation Engine) decides whether incoming data matches an existing CI, using per-class identification rules. Dependent CIs (NICs, apps) are identified only within their host. Duplicates that IRE resolves keep a `duplicate_of` reference to the main CI, so exclude `duplicate_ofISNOTEMPTY` rows when you count. A CI's lifecycle is held in several **independent** fields: legacy `install_status` (Status), `operational_status`, `hardware_status`/`hardware_substatus` (hardware only), and the CSDM pair `life_cycle_stage` + `life_cycle_stage_status`. Filter on stored values, not labels.

## IRE in one screen

- IRE runs before data is written to the CMDB, for Discovery, Service Mapping, import sets, Event Management, Cloud Insights, manual entry, and third-party REST/script APIs. It has two jobs:
  - **Identification:** match the incoming item to one existing CI, or create a new one.
  - **Reconciliation:** only authoritative sources may update given attributes (reconciliation rules, IRE data source rules).
- Fast path: if the payload carries `sys_object_source_info.source_name` + `source_native_key`, IRE matches through the Source table `sys_object_source`. Otherwise it applies identification rules. Property `glide.identification_engine.skip_sys_object_source_matching` forces the rules to be used.
- Timestamps IRE maintains on `cmdb_ci`: `last_discovered` (Most recent discovery, only moved forward), `first_discovered`, `discovery_source`.
- Payloads that are partial but have source keys go to `cmdb_ire_partial_payloads`, indexed in `cmdb_ire_partial_payloads_index` and purged after 90 days. Irrecoverable ones go to `cmdb_ire_incomplete_payloads` (log only).
- Reclassification guards in the payload: `updateWithoutUpgrade`, `updateWithoutDowngrade`, `updateWithoutSwitch`. Class changes show up as a change to `sys_class_name`.
- Dynamic IRE, if enabled, applies only to `cmdb_ci_hardware` and its descendants. The manual-rule IRE is called "Static IRE".

## Identification rules

- Each class has at most one identification rule. If a class has no rule of its own, it inherits its parent's rule, including related entries. A class-level rule replaces the inherited rule completely.
- A rule has **identifier entries** in priority order (each one a set of criterion attributes) and optional **related entries**.

| Identifier entry type | Matches on | Example |
|---|---|---|
| Regular | The CI's own attributes | `serial_number`, `name` |
| Lookup | A related table that references `cmdb_ci` | `cmdb_serial_number` (serial_number, serial_number_type), `cmdb_ci_network_adapter` |
| Hybrid | Lookup + own attributes | serial number + `name` for cloud VMs with identical serials |

- Hardware/Computer/Server base rule, in priority order: lookup on `cmdb_serial_number`, then the CI `serial_number` attribute, then further entries (the page continues).
- "Enforce exact count match" makes lookup matching stricter, and the docs recommend it.
- Related entries create or update rows in related tables (e.g. software instances). They don't identify the CI.

## Independent vs dependent CIs

| | Independent CI | Dependent CI |
|---|---|---|
| Meaning | Exists on its own (e.g. Linux server) | Exists only with its relationship to a parent CI (e.g. network adapter → hardware, Tomcat → server it runs on) |
| Identification | Its own attributes | Host/parent first, then the CI within that context (a dependent CI has exactly one dependency parent) |
| Defined by | CI Class Manager → dependent relationship rules (hosting `cmdb_metadata_hosting`, containment `cmdb_metadata_containment`) | |

Query impact: a dependent CI's identity depends on a `cmdb_rel_ci` row (see cmdb-relationships.md). Two Tomcat CIs with the same `name` on different servers are separate CIs.

## Duplicate CIs (`duplicate_of`)

- When IRE finds several matches and `glide.identification_engine.skip_duplicates=true` (default) and the count is below `glide.identification_engine.skip_duplicates.threshold` (default 5), it does this:
  - It updates the **oldest** CI, which becomes the main CI.
  - It sets `duplicate_of` on the others to the main CI's sys_id.
  - Later matching ignores CIs whose `duplicate_of` is set.
- When `skip_duplicates=false`, matching fails and nothing is updated. In both cases a de-duplication task is created.
- If IRE later updates any attribute of a duplicate other than `duplicate_of`, the CI stops counting as a duplicate and `duplicate_of` is cleared.
- Duplicates in lookup tables (`cmdb_serial_number`) or related tables (`cmdb_software_instance`) produce tasks only for classes listed in `cmdb_duplicate_lookup_related_allowed_class`, which is empty in the base system.
- Reporting guidance: for "how many servers" queries, add `duplicate_ofISEMPTY` (see query-syntax.md). To list duplicate sets, group by `duplicate_of`.

## Dependent CI cascade (retire / archive / delete)

- These properties are absent from the base system until you add them:
  - `cmdb.dependent.ci.cascade.op.enabled` (default true): creates tasks and runs cascades.
  - `cmdb.dependent.ci.cascade.retire.enabled` (default false): enables cascade-retire.
- Retire: setting a CI's `life_cycle_stage` to End of Life adds it to `cmdb_ci_end_of_life_ledger`. Its dependent CIs, found through `cmdb_rel_ci`, are added to `cmdb_dependent_ci_ledger` with action Retire. CMDB Data Manager tasks then retire them after approval.
- Delete/Archive: the CI's `cmdb_rel_ci` rows are deleted or archived. Orphaned dependent CIs are queued in `cmdb_dependent_ci_ledger`. These CIs are **excluded**:
  - unresolved duplicates
  - CIs with more than one parent
  - classes listed in `cmdb_dependent_ci_class_exclusion` (pre-populated with VMware classes such as `cmdb_ci_vm`, `cmdb_ci_vmware_instance`)
- Retirement definitions (`cmdb_retirement_custom_definitions`) define per class what "retired" means. They are inherited down the hierarchy, and the `cmdb_ci` definition is always active. Example: for `cmdb_ci_service`, retired means operational status, Phase and Status are all Retired.

## Status fields on a CI — which one to use

| Field (column) | Label | Scope | Values |
|---|---|---|---|
| `install_status` | Status / Install Status | all CIs (`cmdb_ci`) | integer choice; documented: `1` = Installed, `100` = Absent. Full base list (general platform knowledge — verify on instance): 1 Installed, 2 On Order, 3 In Maintenance, 4 Pending Install, 5 Pending Repair, 6 In Stock, 7 Retired, 8 Stolen, 100 Absent |
| `operational_status` | Operational Status | all CIs | integer choice; documented: `1` = Operational, plus labels Non-Operational, Repair in Progress, Retired. Base values (general platform knowledge — verify on instance): 1 Operational, 2 Non-Operational, 3 Repair in Progress, 4 DR Standby, 5 Ready, 6 Retired |
| `hardware_status`, `hardware_substatus` | Hardware Status / Substatus | `cmdb_ci_hardware` and descendants | string choices (e.g. installed, retired…) (general platform knowledge — verify on instance) |
| `life_cycle_stage`, `life_cycle_stage_status` | Life Cycle Stage / Life Cycle Stage Status | CSDM pair on CIs, assets, IBIs, locations, contracts, models | see next section |

Documented behaviour:
- `install_status` and `hardware_status` are independent. Changing one doesn't change the other.
- Retired sync (legacy CI Lifecycle Management): when `operational_status` becomes Retired, Status/Hardware Status is set to Retired, and the reverse also happens. Leaving Retired on the operational side sets Status/Hardware Status to Installed. Leaving Retired on the status side sets `operational_status` to Non-Operational.
- Service Mapping ignores host CIs whose `operational_status` ≠ 1 or whose `install_status` = 100.
- Incidents and problems can't select CIs whose operational status is Retired (the CreateTask not-allowed action used as a reference qualifier).
- An empty ("-- None --") choice evaluates to "" on the client and "0" on the server.

Always confirm codes by reading `sys_choice` for `name=cmdb_ci^element=install_status` (see dictionary-and-metadata-tables.md). A child class can override choices.

## One status rule for reports

No single column says "retired" for every record. The values below come from `sys_choice` on a Brazil instance. Queries 04 and 25-28 use this rule for their `status_group` column, which is not a ServiceNow column.

| `status_group` | CI, except business applications | `cmdb_ci_business_app` | Asset (`alm_asset.install_status`) |
|---|---|---|---|
| Retired | `install_status` 7, or `operational_status` 6 | `install_status` **3**, or `operational_status` 6 | 7 |
| Inactive | `install_status` 8 (Stolen), 100 (Absent), or `operational_status` 2 | `operational_status` 2 | 8 (Missing), 10 (Consumed) |
| Active | everything else, including empty | everything else | everything else |

- **3 means Retired only on a business application.** On every other CI and on assets it means In Maintenance. Business applications are the only class with their own `install_status` list on the checked instance.
- **On order, in stock, in transit, build, pending install and pipeline count as Active.** These statuses often lag behind reality, so a record that still says "in stock" may already be in use. Read the status column itself to tell them apart.
- The grouping is our choice. Move a value to another row if your organisation sees it differently, for example Non-Operational (2).
- Services also have `service_status` (`retired`, `retiring`), and hardware CIs have `hardware_status` (`retired`). They are not used in the rule.
- If your instance runs on CSDM life-cycle fields, check `life_cycle_stage` = End of Life as well.

Leave out retired and inactive records in REST:

```text
cmdb_ci:   install_statusNOT IN7,8,100^operational_statusNOT IN2,6^sys_class_name!=cmdb_ci_business_app^ORinstall_status!=3
alm_asset: install_statusNOT IN7,8,10
```

## CSDM life-cycle value pair (`life_cycle_stage` + `life_cycle_stage_status`)

- This is the standard CSDM pair for products, assets, CIs, IBIs (install base items), contracts and locations. The values come from `life_cycle_control`. Legacy values are mapped through the `life_cycle_mapping` table (CSDM > Life Cycle Mapping).
- On `life_cycle_control`, inheritance is **aggregated**: a child class sees its own stages *plus* all ancestor stages. For example, Business Application shows Ideation, Design, Operational, End of Life and also inherited Deploy and Inventory. `sys_choice` works the other way: child choices override the parent's.
- Stage values named in the Brazil sources: Ideation, Design, Deploy, Inventory, Operational, End of Life. Status examples: In use, Defective, plus asset pairs such as Operational/In use and In Stock/Defective. The complete matrix is not in the harvested pages. Read `life_cycle_control` on the instance (column/table structure is general platform knowledge — verify on instance).
- The two fields may be references to stage/status tables rather than choices (general platform knowledge — verify on instance). Check `internal_type` in `sys_dictionary` before you filter.
- These legacy fields are auto-mapped to the pair (the legacy values are kept): Product Model Status, Asset State/Substate, Contract Status, CI Install Status, CI Operational Status, CI Hardware Status/Substatus. Mappings are inherited from parent tables.

Documented asset-to-CSDM alignment (conceptual phases):

| Asset / hardware asset status | CSDM life-cycle phase |
|---|---|
| Ordered | Plan / Design |
| In Stock → In Use | Build / Deploy |
| In Use / In Maintenance | Consume / Operate |
| Pending Disposal / Disposed | Retire |

Which value set applies to a class:
- **Tangible/physical** stage/status values apply to hardware-type classes such as `cmdb_ci_hardware`, `cmdb_ci_rack`, `cmdb_ci_storage_device`, `cmdb_ci_ip_device`, `cmdb_ci_peripheral`, `cmdb_ci_comm`, `cmdb_ci_facility_hardware`.
- **Intangible/logical** values apply to classes such as `cmdb_ci_business_app`, `cmdb_ci_service`, `cmdb_ci_database`, `cmdb_ci_ip_address`, `cmdb_ci_cluster`, `cmdb_ci_endpoint`, `cmdb_ci_lb_*`, `cmdb_ci_qualifier`, `cmdb_ci_vpc`, and others. The doc table has typos in some table names, so check against `sys_db_object`.

## Synchronisation between asset, CI, IBI

- Property `csdm.lifecycle.sync.between.ci.and.asset.activated`:
  - false (default): sync runs through legacy status/substatus.
  - true: the CSDM pair is synced directly and in both directions between asset and CI. It is set by "Enable life cycle sync", which also runs a one-time bulk alignment.
- After activation, a change to a CI's legacy status no longer updates the CI's CSDM pair, so the two can diverge. A CSDM dashboard report lists the divergent CIs.
- Mapping tables for legacy asset↔CI: `alm_hardware_state_mapping`, `alm_asset_ci_state_mapping`.
- Guidance for a model: if `life_cycle_stage` is filled, treat it as the CSDM source of truth. Also show `install_status` / `operational_status` because older reports use them.

## Sources

- Identification and Reconciliation Engine (IRE) — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/ire.html
- Explore IRE — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/exploring-ire.html
- Identification rules — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_IdentificationRules.html
- Detecting duplicate CIs — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/id-detect-dup-ci.html
- Dependent CIs management — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/manage-dependent-ci.html
- CMDB classifications and class dependency — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_CMDBClassifications.html
- Synchronize life cycle — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-life-cycle-standard-values.html
- Intangible/logical tables — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecy-tables-intang-logical.html
- Tangible/physical tables — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecy-tables-tang-physical.html
- Asset status values aligned to CSDM life cycle values — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecycle-map-csdm-to-asset.html
- Legacy status values — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-lifecycle-status-auto-updated.html
- Synchronizing life-cycle values — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/cmdb-asset-CI-IBI-sync-options.html
- Mapping data to CMDB tables — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-to-cmdb-mapping.html
- CMDB CI Lifecycle Management (legacy) — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-ci-lifecycle-mgmt.html
- Retirement definitions — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/life-cycle-rules.html
- Map asset state and CI hardware status — https://www.servicenow.com/docs/r/it-asset-management/asset-management/t_CreateAssetandCIHardwareStatusMapping.html
- Configuration Item [cmdb_ci] class — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/cmdb-table-property-descriptions.html
