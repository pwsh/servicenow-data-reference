---
table: sn_bia_dependency
label: "Dependency"
extends: null
ancestors: []
group: grc
display_field: depends_on
release: brazil
kind: table
availability: plugin (GRC: Business Impact Analysis)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/configure-element-definition-bia-uib-ws.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/add-dependencies-automatically.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/identify-dependent-items-bia.html
---

# Dependency [`sn_bia_dependency`]

> **Plugin table:** created by the **[GRC: Business Impact Analysis](../plugins/business-impact-analysis.md)** plugin; not on a base instance.

**TL;DR:** One dependency of a business impact analysis: an item (usually a CI, location or other element) that the analysed process or application needs, with the recovery time and data backup it requires from that item and, when the item has its own BIA, that BIA's RTO, RPO and tier.

- Table name: `sn_bia_dependency`  |  Label: Dependency  |  Release: Brazil
- Class chain: `sn_bia_dependency`
- Display field: `depends_on` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_bia_dependency`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `additional_details` | Additional details | glide_var |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Extra answers for this dependency, defined per element definition as element variables (sn_bcm_element_variable). |
| `comment` | Comment | string |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Free-text comment on the dependency. |
| `configuration_item` | Configuration item | reference | `cmdb_ci` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | The depended-on item as a CI reference, when it is a CI; read-only. |
| `dependency_group` | Dependency Group | reference | `sn_bia_dependency_group` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Dependency group (assessment section) of the owning BIA this row belongs to. |
| `depends_on` | Depends on | document_id |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | The depended-on record (document_id); display field. Pair with depends_on_table. |
| `depends_on_table` | Depends on table | table_name |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Table of the depended-on record, set from the group's element definition. |
| `description_of_use` | Description of Use | string |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | How the analysed process uses this item. |
| `element_definition` | Element definition | reference | `sn_bcm_element_definition` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Element definition (kind of item) of the row; read-only, taken from the group. |
| `impact_analysis` | Impact analysis | reference | `sn_bia_analysis` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | BIA that owns this dependency; read-only. |
| `recovery_point_objective` | Related item finalized RPO | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Finalized RPO of the related item's BIA (copy); read-only. |
| `recovery_tier` | Related item recovery tier | reference | `sn_bcm_recovery_tier` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Recovery tier of the related item's BIA (copy); read-only. |
| `recovery_time_objective` | Related item finalized RTO | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Finalized RTO of the related item's BIA (copy); read-only. |
| `related_item_bia` | Related item BIA | reference | `sn_bia_analysis` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | The depended-on item's own BIA, if any; read-only. |
| `relationship_source` | Primary source | string (choice) |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Where the dependency came from; default manual, otherwise a synchronisation source such as the CMDB (values inferred). |
| `required_data_backup` | Required Data Backup | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Data-loss window the owning process can accept for this item (required RPO). |
| `required_recovery_timeframe` | Required Recovery Timeframe | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | How soon the owning process needs this item back (required RTO). |
| `state` | State | string (choice) |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Assessment state of the dependency row; default pending (other values not exported). |
| `status_in_source` | Status in source | string (choice) |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Whether the relationship still exists in its source, such as the CMDB: valid or invalid. |
| `synchronized_on` | Synchronized on | glide_date_time |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | When the row was last synchronised with its source. |

## Inherited columns available on `sn_bia_dependency`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_bia_dependency`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_bia_dependency.status_in_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `valid` | Valid |
| `invalid` | Invalid |

## Outgoing references from `sn_bia_dependency` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `configuration_item` | `cmdb_ci` | `configuration_item.name` |
| `dependency_group` | `sn_bia_dependency_group` | `dependency_group.?` |
| `element_definition` | `sn_bcm_element_definition` | `element_definition.?` |
| `impact_analysis` | `sn_bia_analysis` | `impact_analysis.name` |
| `recovery_point_objective` | `sn_bcm_timeframe` | `recovery_point_objective.name` |
| `recovery_tier` | `sn_bcm_recovery_tier` | `recovery_tier.name` |
| `recovery_time_objective` | `sn_bcm_timeframe` | `recovery_time_objective.name` |
| `related_item_bia` | `sn_bia_analysis` | `related_item_bia.name` |
| `required_data_backup` | `sn_bcm_timeframe` | `required_data_backup.name` |
| `required_recovery_timeframe` | `sn_bcm_timeframe` | `required_recovery_timeframe.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_bia_analysis` — via sn_bia_dependency.impact_analysis -> sn_bia_analysis. Owning BIA
- `sn_bia_analysis` — via sn_bia_dependency.related_item_bia -> sn_bia_analysis. BIA of the depended-on item
- `cmdb_ci` — via sn_bia_dependency.configuration_item -> cmdb_ci. Depended-on CI
- `sn_bcm_timeframe` — via sn_bia_dependency.required_recovery_timeframe / required_data_backup / recovery_time_objective / recovery_point_objective -> sn_bcm_timeframe. Required and actual recovery timeframes
- `sn_bcm_recovery_tier` — via sn_bia_dependency.recovery_tier -> sn_bcm_recovery_tier. Tier of the related item's BIA
- `sn_bia_dependency_group` — via sn_bia_dependency.dependency_group -> sn_bia_dependency_group. Section of the dependency assessment
- `sn_bcm_element_definition` — via sn_bia_dependency.element_definition -> sn_bcm_element_definition. Kind of element (source table and filter)

## Notes for models

- Two different links to sn_bia_analysis: impact_analysis is the BIA that owns the row (the analysed element depends on the item); related_item_bia is the BIA of the depended-on item, if one exists. Walking related_item_bia gives a BIA-to-BIA dependency chain.
- The item itself is depends_on (document_id) + depends_on_table; display field is depends_on. configuration_item (read-only) holds the same item as a cmdb_ci reference when it is a CI, so use configuration_item for CMDB joins and depends_on for non-CI elements such as locations (inferred from the field set).
- recovery_time_objective, recovery_point_objective and recovery_tier on this table are COPIES of the related item's BIA values (labels 'Related item finalized RTO/RPO', 'Related item recovery tier'); they are read-only. required_recovery_timeframe and required_data_backup are what the owning BIA needs from the item. A gap exists when the related item's finalized RTO is longer (larger starts_at) than required_recovery_timeframe.
- Every RTO/RPO-like column here references sn_bcm_timeframe. A timeframe's name is free text ('4 Hours', '1 Week'), so never sort or compare by name: compare sn_bcm_timeframe.starts_at (glide_duration; smaller = shorter = stricter). The reference pickers on the instance are ordered by starts_at too.
- dependency_group -> sn_bia_dependency_group groups rows by element definition (for example Business applications, Locations, Servers); element_definition is copied from it. additional_details is a variable-set field whose questions come from sn_bcm_element_variable for that element definition.
- Rows can be added by hand or pulled from the CMDB relationship graph by the Update dependencies action / scheduled job (sn_bia_dependency_update / snapshot). relationship_source says where a row came from (default manual), status_in_source whether the source relationship still exists, synchronized_on when it was last checked. The choice lists for relationship_source and state are not in the export; values seen elsewhere in the app are cmdb, bia_upstream and bia_downstream (sn_bcm_dependency_update.source), so treat those as likely (inferred).
- Not a task and no number; extends nothing.
- Instance check: plugin: Not on a base instance; created by the GRC: Business Impact Analysis plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/configure-element-definition-bia-uib-ws.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/add-dependencies-automatically.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/identify-dependent-items-bia.html
