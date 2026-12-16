---
table: apm_application_profile_indicator
label: "Profile Indicator"
extends: null
ancestors: []
group: portfolio
display_field: apm_metric
release: brazil
kind: table
availability: plugin (Enterprise Architecture)
sources:
---

# Profile Indicator [`apm_application_profile_indicator`]

> **Plugin table:** created by the **[Enterprise Architecture](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** Puts an indicator into a scoring profile and gives it a weight. Use it to get from an indicator score to the name of the indicator.

- Table name: `apm_application_profile_indicator`  |  Label: Profile Indicator  |  Release: Brazil
- Class chain: `apm_application_profile_indicator`
- Display field: `apm_metric` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `apm_application_profile_indicator`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `apm_application_profile` | Profile | reference | `apm_application_profile` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Scoring profile the indicator belongs to. |
| `apm_metric` | Indicator | reference | `apm_metric` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | The indicator. Join here for its name. |
| `evaluate_profile_applications` | Evaluate With In Scoring Profile Applications | boolean |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Whether scores are worked out against the other applications of the same profile (inferred from the label). |
| `use_in_app_score_calc` | Used in CI score calculation | boolean |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | True if the indicator counts toward the total score. |
| `weightage` | Weightage | float |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Weight of the indicator in the total. Compare only within one profile. |

## Inherited columns available on `apm_application_profile_indicator`

These come from parent classes (or are platform system fields) and can be queried directly on `apm_application_profile_indicator`.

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

## Outgoing references from `apm_application_profile_indicator` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `apm_application_profile` | `apm_application_profile` | `apm_application_profile.name` |
| `apm_metric` | `apm_metric` | `apm_metric.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `apm_application_profile_indicator` or its parents)

| From table | Column | Points at |
|---|---|---|
| `apm_app_indicator_score` | `apm_application_profile_indicator` | `apm_application_profile_indicator` |

## Related tables and join paths

- `apm_metric` — via apm_application_profile_indicator.apm_metric -> apm_metric. Name, direction and source of the indicator
- `apm_application_profile` — via apm_application_profile_indicator.apm_application_profile -> apm_application_profile. Scoring profile
- `apm_app_indicator_score` — via apm_app_indicator_score.apm_application_profile_indicator -> apm_application_profile_indicator. Scores

## Notes for models

- Join path: apm_app_indicator_score.apm_application_profile_indicator, then apm_metric for the name of the indicator and apm_application_profile for the profile.
- One indicator can be in several profiles with different weights. Keep the profile in the result.
- To rebuild a total score use only rows where use_in_app_score_calc is true (inferred from the label).
- The display field is a reference, so lists show the name of the indicator.
- No docs page names this table. The text rests on names, types and references.
- The checked instance has 17 rows.
- Instance check: plugin: Not on a base instance; created by the Enterprise Architecture plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

