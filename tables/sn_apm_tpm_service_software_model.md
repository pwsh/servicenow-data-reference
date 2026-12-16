---
table: sn_apm_tpm_service_software_model
label: "Application Service Software Model"
extends: null
ancestors: []
group: portfolio
display_field: null
release: brazil
kind: table
availability: plugin (Enterprise Architecture)
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-technology-risk-calc.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-tpm.html
---

# Application Service Software Model [`sn_apm_tpm_service_software_model`]

> **Plugin table:** created by the **[Enterprise Architecture](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** Links an application service to a software model and version it runs on. Use it to find which services and applications depend on a software product.

- Table name: `sn_apm_tpm_service_software_model`  |  Label: Application Service Software Model  |  Release: Brazil
- Class chain: `sn_apm_tpm_service_software_model`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_apm_tpm_service_software_model`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `business_service` | Application Service | reference | `cmdb_ci_service` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Application service that runs the software, not the business application itself. |
| `full_version` | Lifecycle Full Version | string |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Full version of the software, used to find its lifecycle dates. |
| `ignore_risk` | Ignore Technical Risk | boolean |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | True if this software is left out of the risk calculation. Exclude or flag these rows in risk reports. |
| `primary_model` | Primary Software Model | boolean |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | True for the main software model of the application service. |
| `software_model` | Software Model | reference | `cmdb_software_product_model` | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | Software model the application service uses. |
| `system_suggested` | System Suggested | boolean |  | instance, plugin: [Enterprise Architecture](../plugins/enterprise-architecture.md) | True if the system proposed the link, false if a person added it (inferred). |

## Inherited columns available on `sn_apm_tpm_service_software_model`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_apm_tpm_service_software_model`.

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

## Outgoing references from `sn_apm_tpm_service_software_model` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `business_service` | `cmdb_ci_service` | `business_service.name` |
| `software_model` | `cmdb_software_product_model` | `software_model.display_name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_service` — via sn_apm_tpm_service_software_model.business_service -> cmdb_ci_service. Application service
- `cmdb_software_product_model` — via sn_apm_tpm_service_software_model.software_model -> cmdb_software_product_model. Software model
- `sn_apm_tpm_software_model_risk` — via sn_apm_tpm_software_model_risk.software_model -> cmdb_software_product_model. Risk of the same model. Match full_version too

## Notes for models

- One service can have many rows, one per software model and version. Count distinct services.
- The row points to the application service. Reach the business application through cmdb_rel_ci.
- Leave out rows with ignore_risk = true when you rebuild the risk level.
- Hardware is in a separate table, sn_apm_tpm_app_service_hardware_model (not curated).
- The checked instance has 35 rows.
- Instance check: plugin: Not on a base instance; created by the Enterprise Architecture plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-technology-risk-calc.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-tpm.html
