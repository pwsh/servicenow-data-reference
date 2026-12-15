---
table: sn_bcm_timeframe
label: "Recovery Timeframe"
extends: sys_metadata
ancestors: [sys_metadata]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Business Continuity Management - Core)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/configure-recovery-timeframe-bia-uib-ws.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-recovery-tiers.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
---

# Recovery Timeframe [`sn_bcm_timeframe`]

> **Plugin table:** created by the **[GRC: Business Continuity Management - Core](../plugins/business-impact-analysis.md)** plugin; not on a base instance.

**TL;DR:** A named recovery timeframe (for example Immediately, 4 Hours, 1 Week) with the duration at which it starts. All RTO, RPO, MTPD, disruption-duration and required-recovery fields in BCM point here.

- Table name: `sn_bcm_timeframe`  |  Label: Recovery Timeframe  |  Release: Brazil
- Class chain: `sn_bcm_timeframe` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_bcm_timeframe`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance, plugin: [GRC: Business Continuity Management - Core](../plugins/business-impact-analysis.md) | Label of the timeframe, for example '4 Hours'; display field. Free text, not sortable. |
| `starts_at` | Starts at | glide_duration |  | instance, plugin: [GRC: Business Continuity Management - Core](../plugins/business-impact-analysis.md) | Duration from the disruption at which this timeframe starts; the sort key for comparing RTOs and RPOs. Mandatory. |

## Inherited columns available on `sn_bcm_timeframe`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_bcm_timeframe`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_name` | string |  | `sys_metadata` |
| `sys_package` | reference | `sys_package` | `sys_metadata` |
| `sys_policy` | string |  | `sys_metadata` |
| `sys_scope` | reference | `sys_scope` | `sys_metadata` |
| `sys_update_name` | string |  | `sys_metadata` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `sn_bcm_timeframe` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_bcm_timeframe` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_bcm_recovery_tier` | `recovery_time_objectives` | `sn_bcm_timeframe` |
| `sn_bia_analysis` | `adjusted_rpo` | `sn_bcm_timeframe` |
| `sn_bia_analysis` | `adjusted_rto` | `sn_bcm_timeframe` |
| `sn_bia_analysis` | `finalized_rpo` | `sn_bcm_timeframe` |
| `sn_bia_analysis` | `finalized_rto` | `sn_bcm_timeframe` |
| `sn_bia_analysis` | `maximum_tolerable_period_of_disruption` | `sn_bcm_timeframe` |
| `sn_bia_analysis` | `recovery_point_objective` | `sn_bcm_timeframe` |
| `sn_bia_analysis` | `recovery_time_objective` | `sn_bcm_timeframe` |
| `sn_bia_dependency` | `recovery_point_objective` | `sn_bcm_timeframe` |
| `sn_bia_dependency` | `recovery_time_objective` | `sn_bcm_timeframe` |
| `sn_bia_dependency` | `required_data_backup` | `sn_bcm_timeframe` |
| `sn_bia_dependency` | `required_recovery_timeframe` | `sn_bcm_timeframe` |
| `sn_bia_result` | `disruption_duration` | `sn_bcm_timeframe` |

## Related tables and join paths

- `sn_bia_analysis` — via sn_bia_analysis.finalized_rto / finalized_rpo / recovery_time_objective / recovery_point_objective / adjusted_rto / adjusted_rpo / maximum_tolerable_period_of_disruption -> sn_bcm_timeframe. Recovery objectives of a BIA
- `sn_bia_dependency` — via sn_bia_dependency.required_recovery_timeframe / required_data_backup / recovery_time_objective / recovery_point_objective -> sn_bcm_timeframe. Required and actual recovery of a dependency
- `sn_bia_result` — via sn_bia_result.disruption_duration -> sn_bcm_timeframe. Columns of the impact grid
- `sn_bcm_recovery_tier` — via sn_bcm_recovery_tier.recovery_time_objectives (glide_list) -> sn_bcm_timeframe. Tier that a timeframe belongs to

## Notes for models

- Sort and compare timeframes by starts_at (glide_duration, marked as the order column), never by name: '1 Week' < '4 Hours' as text. starts_at is mandatory. In REST with sysparm_display_value=false a duration comes back as a date-time offset from 1970-01-01 00:00:00 (for example 1970-01-01 04:00:00 = 4 hours); in a warehouse copy convert it to seconds before comparing.
- Extends sys_metadata: timeframes are configuration records captured in update sets. Domain-separated (sys_domain).
- A timeframe is listed in at most one recovery tier per the docs (sn_bcm_recovery_tier.recovery_time_objectives). Impact categories list the timeframes they rate (sn_bcm_impact_category.applicable_timeframes) and a maximum (max_rto_value).
- The checked PDI had 9 timeframe rows after the install. The docs' example set is Immediately, 1 Hour, 4 Hours, 8 Hours, 24 Hours, 72 Hours, 1 Week, 2 Weeks and 1 Month; that these are the 9 rows is inferred (row values were not exported).
- Instance check: plugin: Not on a base instance; created by the GRC: Business Continuity Management - Core plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/configure-recovery-timeframe-bia-uib-ws.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-recovery-tiers.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
