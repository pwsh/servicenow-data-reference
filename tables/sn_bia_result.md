---
table: sn_bia_result
label: "Result"
extends: null
ancestors: []
group: grc
display_field: disruption_duration
release: brazil
kind: table
availability: plugin (GRC: Business Impact Analysis)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-calculation.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/bia-impact-categories.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
---

# Result [`sn_bia_result`]

> **Plugin table:** created by the **[GRC: Business Impact Analysis](../plugins/business-impact-analysis.md)** plugin; not on a base instance.

**TL;DR:** One cell of a BIA's impact grid: for one impact category of one analysis and one disruption duration, the impact rating chosen (for example 'after 24 hours the revenue impact is High').

- Table name: `sn_bia_result`  |  Label: Result  |  Release: Brazil
- Class chain: `sn_bia_result`
- Display field: `disruption_duration` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_bia_result`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `additional_note` | Additional note | string |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Optional note explaining the chosen rating. |
| `category_result` | Category Result | reference | `sn_bia_category_result` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Category result this cell belongs to (one per impact category per BIA); read-only. |
| `disruption_duration` | Disruption Duration | reference | `sn_bcm_timeframe` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | How long the disruption lasts in this cell (timeframe); display field. |
| `impact_analysis` | Impact analysis | reference | `sn_bia_analysis` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | BIA the result belongs to; read-only. |
| `impact_rating` | Impact Rating | reference | `sn_bcm_impact_rating` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Rating given for this category at this duration; carries value and tolerable flag. |

## Inherited columns available on `sn_bia_result`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_bia_result`.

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

## Outgoing references from `sn_bia_result` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `category_result` | `sn_bia_category_result` | `category_result.?` |
| `disruption_duration` | `sn_bcm_timeframe` | `disruption_duration.name` |
| `impact_analysis` | `sn_bia_analysis` | `impact_analysis.name` |
| `impact_rating` | `sn_bcm_impact_rating` | `impact_rating.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_bia_analysis` — via sn_bia_result.impact_analysis -> sn_bia_analysis. Owning BIA
- `sn_bia_category_result` — via sn_bia_result.category_result -> sn_bia_category_result. Impact category and its score
- `sn_bcm_timeframe` — via sn_bia_result.disruption_duration -> sn_bcm_timeframe. Length of the disruption
- `sn_bcm_impact_rating` — via sn_bia_result.impact_rating -> sn_bcm_impact_rating. Rating with value and tolerable flag

## Notes for models

- Grain: impact analysis x impact category (via category_result -> sn_bia_category_result) x disruption duration (sn_bcm_timeframe). The category itself is on the category result (category_result.impact_category), not on this row.
- Display field is disruption_duration (a timeframe name). Sort rows by disruption_duration.starts_at, not by name.
- impact_rating -> sn_bcm_impact_rating carries a numeric value and a tolerable flag. Per the docs the first duration whose rating is not tolerable becomes the category's tolerable downtime (sn_bia_category_result.tolerable_downtime), and the lowest of those across RTO categories becomes the BIA's calculated RTO.
- Used by legacy assessments; smart-assessment answers go to sn_bia_impact_analysis_response (inferred from the two table shapes).
- Instance check: plugin: Not on a base instance; created by the GRC: Business Impact Analysis plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-calculation.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/bia-impact-categories.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
