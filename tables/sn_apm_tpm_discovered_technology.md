---
table: sn_apm_tpm_discovered_technology
label: "TLM Discovered Technology"
extends: null
ancestors: []
group: portfolio
display_field: business_service
release: brazil
kind: table
availability: plugin (Technology Portfolio Management)
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-tpm.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-tables.html
---

# TLM Discovered Technology [`sn_apm_tpm_discovered_technology`]

> **Plugin table:** created by the **[Technology Portfolio Management](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** One technology found in use: a software product or hardware model, with the application, the application service and the device that use it. The link between business applications and vendor lifecycle dates.

- Table name: `sn_apm_tpm_discovered_technology`  |  Label: TLM Discovered Technology  |  Release: Brazil
- Class chain: `sn_apm_tpm_discovered_technology`
- Display field: `business_service` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_apm_tpm_discovered_technology`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `business_application` | Business application | reference | `cmdb_ci_business_app` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Business application that uses the technology. Can be empty. |
| `business_service` | Application service | reference | `cmdb_ci_service` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Application service that uses the technology. |
| `description` | Description | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Text describing the technology. |
| `discovered_model` | Discovered model | reference | `cmdb_sam_sw_discovery_model` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Normalized software that was found. Used for software rows. |
| `hardware_model` | Product model | reference | `cmdb_model` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Hardware product model. Used for hardware rows. |
| `installed_on` | Server | reference | `cmdb_ci` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Device on which it was found. |
| `number` | Number | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Number of the record. |
| `run_id` | Run ID | GUID |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Technical ID of the analysis run that wrote the row. |
| `technology_lifecycle` | TLM technology lifecycle | reference | `sn_apm_tpm_technology_lifecycle` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Lifecycle record with the support and end of life dates. |
| `type` | Type | choice (choice) |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Whether the row is about software or hardware. |

## Inherited columns available on `sn_apm_tpm_discovered_technology`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_apm_tpm_discovered_technology`.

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

### Choice values for `sn_apm_tpm_discovered_technology.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `hardware` | Hardware |
| `software` | Software |

## Outgoing references from `sn_apm_tpm_discovered_technology` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `business_application` | `cmdb_ci_business_app` | `business_application.name` |
| `business_service` | `cmdb_ci_service` | `business_service.name` |
| `discovered_model` | `cmdb_sam_sw_discovery_model` | `discovered_model.?` |
| `hardware_model` | `cmdb_model` | `hardware_model.display_name` |
| `installed_on` | `cmdb_ci` | `installed_on.name` |
| `technology_lifecycle` | `sn_apm_tpm_technology_lifecycle` | `technology_lifecycle.description` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_apm_tpm_technology_lifecycle` — via sn_apm_tpm_discovered_technology.technology_lifecycle -> sn_apm_tpm_technology_lifecycle. Vendor lifecycle dates
- `cmdb_ci_business_app` — via sn_apm_tpm_discovered_technology.business_application -> cmdb_ci_business_app. Application that uses it
- `cmdb_ci_service` — via sn_apm_tpm_discovered_technology.business_service -> cmdb_ci_service. Application service that uses it
- `cmdb_ci` — via sn_apm_tpm_discovered_technology.installed_on -> cmdb_ci. Device it runs on
- `sn_apm_tpm_technology_risk` — via sn_apm_tpm_technology_risk.technology -> cmdb_ci_business_app. Monthly risk score of the same application

## Notes for models

- This is the table for the question which applications run on technology that loses support. Join technology_lifecycle for the dates.
- The same technology appears once per place where it is used, so count distinct technology_lifecycle or business_application.
- business_application can be empty when the service is not related to an application (inferred). Such rows still show a risk for the service.
- For software read discovered_model, for hardware read hardware_model. type tells which one applies.
- A scheduled analysis fills the table. An application without rows was not analyzed or has no known technology. That is not the same as safe.
- The dictionary marks both description and business_service as display field.
- The checked instance has 11 rows.
- Instance check: plugin: Not on a base instance; created by the Technology Portfolio Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-tpm.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-tables.html
