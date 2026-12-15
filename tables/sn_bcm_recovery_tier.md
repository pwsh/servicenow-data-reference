---
table: sn_bcm_recovery_tier
label: "Recovery Tier"
extends: sys_metadata
ancestors: [sys_metadata]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Business Continuity Management - Core)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/recovery-tier-record-form.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-recovery-tiers.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-calculation.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/configure-recovery-tier-bia-uib-ws.html
---

# Recovery Tier [`sn_bcm_recovery_tier`]

> **Plugin table:** created by the **[GRC: Business Continuity Management - Core](../plugins/business-impact-analysis.md)** plugin; not on a base instance.

**TL;DR:** A recovery tier (criticality class such as Mission Critical, Business Critical, Essential, Non-essential) defined by the set of RTO timeframes that fall into it. BIAs and their dependencies carry the tier that matches their RTO.

- Table name: `sn_bcm_recovery_tier`  |  Label: Recovery Tier  |  Release: Brazil
- Class chain: `sn_bcm_recovery_tier` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_bcm_recovery_tier`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance, plugin: [GRC: Business Continuity Management - Core](../plugins/business-impact-analysis.md) | Tier name, for example Mission Critical; display field. |
| `recovery_time_objectives` | Recovery time objectives | glide_list | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Continuity Management - Core](../plugins/business-impact-analysis.md) | Timeframes (sn_bcm_timeframe) whose RTO falls into this tier; comma-separated sys_ids. Mandatory. |

## Inherited columns available on `sn_bcm_recovery_tier`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_bcm_recovery_tier`.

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

## Outgoing references from `sn_bcm_recovery_tier` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `recovery_time_objectives` | `sn_bcm_timeframe` | comma-separated sys_ids; split then join |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_bcm_recovery_tier` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_bia_analysis` | `recovery_tier` | `sn_bcm_recovery_tier` |
| `sn_bia_dependency` | `recovery_tier` | `sn_bcm_recovery_tier` |

## Related tables and join paths

- `sn_bcm_timeframe` — via sn_bcm_recovery_tier.recovery_time_objectives (glide_list) -> sn_bcm_timeframe. RTO timeframes that make up the tier
- `sn_bia_analysis` — via sn_bia_analysis.recovery_tier -> sn_bcm_recovery_tier. BIAs in this tier
- `sn_bia_dependency` — via sn_bia_dependency.recovery_tier -> sn_bcm_recovery_tier. Tier of a dependency's own BIA

## Notes for models

- recovery_time_objectives is a glide_list of sn_bcm_timeframe sys_ids (comma-separated). To find the tier of an RTO, match the timeframe sys_id inside that list; to rank tiers, use the smallest starts_at among their timeframes (there is no order column on the tier).
- Per the docs the application assigns the tier automatically from the calculated RTO; an RTO whose timeframe is in no tier cannot be calculated, so every timeframe used as an RTO should belong to one tier.
- Extends sys_metadata: tiers are configuration records captured in update sets. The checked PDI had 0 tiers after the install (no demo data), so tiers must be created before RTOs are calculated.
- Instance check: plugin: Not on a base instance; created by the GRC: Business Continuity Management - Core plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/recovery-tier-record-form.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-recovery-tiers.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-calculation.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/configure-recovery-tier-bia-uib-ws.html
