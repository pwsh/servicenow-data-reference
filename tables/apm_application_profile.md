---
table: apm_application_profile
label: "Profile"
extends: null
ancestors: []
group: portfolio
display_field: name
release: brazil
kind: table
availability: plugin (Enterprise Architecture)
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-attach-profile-indicators-with-application-scoring-profiles.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-application-form.html
---

# Profile [`apm_application_profile`]

> **Plugin table:** created by the **[Enterprise Architecture](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** A scoring profile: a named set of indicators with weights. Compare total scores only between items that use the same profile.

- Table name: `apm_application_profile`  |  Label: Profile  |  Release: Brazil
- Class chain: `apm_application_profile`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `apm_application_profile`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `ci_class` | CI Class | string (choice) |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Kind of item the profile scores: business application or business capability. |
| `description` | Description | string |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Explanation of what the profile is for. |
| `name` | Name | string |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Name of the scoring profile. |
| `realign_weights` | Realign Weightage | boolean |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | True if indicator weights are adjusted again (inferred from the label). When this happens is not documented in the pages read. |

## Inherited columns available on `apm_application_profile`

These come from parent classes (or are platform system fields) and can be queried directly on `apm_application_profile`.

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

### Choice values for `apm_application_profile.ci_class`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `cmdb_ci_business_app` | Business Application |
| `cmdb_ci_business_capability` | Business Capability |

## Outgoing references from `apm_application_profile` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `apm_application_profile` or its parents)

| From table | Column | Points at |
|---|---|---|
| `apm_application_profile_indicator` | `apm_application_profile` | `apm_application_profile` |
| `cmdb_ci_business_app` | `apm_application_profile` | `apm_application_profile` |

## Related tables and join paths

- `cmdb_ci_business_app` — via cmdb_ci_business_app.apm_application_profile -> apm_application_profile. Applications that use the profile
- `apm_application_profile_indicator` — via apm_application_profile_indicator.apm_application_profile -> apm_application_profile. Indicators and weights

## Notes for models

- The indicators and weights are in apm_application_profile_indicator, one row per indicator in a profile.
- Filter on ci_class to separate profiles for applications from those for capabilities.
- The checked instance has 2 rows.
- Instance check: plugin: Not on a base instance; created by the Enterprise Architecture plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-attach-profile-indicators-with-application-scoring-profiles.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-business-application-form.html
