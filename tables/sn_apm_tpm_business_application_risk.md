---
table: sn_apm_tpm_business_application_risk
label: "Business Application Risk"
extends: null
ancestors: []
group: portfolio
display_field: null
release: brazil
kind: table
availability: plugin (Enterprise Architecture)
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-technology-risk-calc.html
---

# Business Application Risk [`sn_apm_tpm_business_application_risk`]

> **Plugin table:** created by the **[Enterprise Architecture](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** Current technology risk level of a business application, as low, moderate, high or not assessed. The simplest table for a list of applications on outdated technology.

- Table name: `sn_apm_tpm_business_application_risk`  |  Label: Business Application Risk  |  Release: Brazil
- Class chain: `sn_apm_tpm_business_application_risk`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_apm_tpm_business_application_risk`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cmdb_ci_business_app` | Business Application | reference | `cmdb_ci_business_app` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Business application the risk level is about. Join here for owner, department and criticality. |
| `risk` | Risk | string (choice) |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Current technology risk level. NA means not assessed, which is not the same as low. |

## Inherited columns available on `sn_apm_tpm_business_application_risk`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_apm_tpm_business_application_risk`.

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

### Choice values for `sn_apm_tpm_business_application_risk.risk`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `low` | Low |
| `moderate` | Moderate |
| `high` | High |
| `NA` | Not Assessed |

## Outgoing references from `sn_apm_tpm_business_application_risk` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `cmdb_ci_business_app` | `cmdb_ci_business_app` | `cmdb_ci_business_app.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_business_app` — via sn_apm_tpm_business_application_risk.cmdb_ci_business_app -> cmdb_ci_business_app. Application
- `sn_apm_tpm_technology_risk` — via sn_apm_tpm_technology_risk.technology -> cmdb_ci_business_app. Score per month, where table_name is the business application table

## Notes for models

- Two results exist. This table holds one word per application without a date. sn_apm_tpm_technology_risk holds a numeric score per month. They are calculated differently, so do not mix them.
- The level comes from below: software and hardware models, then production application services, then the application. One high item makes the application high.
- To find the cause, go from the application to its application services in cmdb_rel_ci, then to sn_apm_tpm_service_software_model and the model risk tables sn_apm_tpm_software_model_risk and sn_apm_tpm_hardware_model_risk (not curated).
- Treat NA as a gap in the data, not as safe.
- The docs pages read describe the calculation but do not name this table.
- The checked instance has 83 rows and 87 business applications.
- Instance check: plugin: Not on a base instance; created by the Enterprise Architecture plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-technology-risk-calc.html
