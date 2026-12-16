---
table: sn_apm_tpm_technology_lifecycle
label: "TLM Technology Lifecycle"
extends: null
ancestors: []
group: portfolio
display_field: description
release: brazil
kind: table
availability: plugin (Technology Portfolio Management)
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-with-eaw.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-tpm.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-view-tech-lifecycle.html
---

# TLM Technology Lifecycle [`sn_apm_tpm_technology_lifecycle`]

> **Plugin table:** created by the **[Technology Portfolio Management](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** One technology (a software product version or a hardware model) with its vendor lifecycle dates. Use it to list what loses support and when.

- Table name: `sn_apm_tpm_technology_lifecycle`  |  Label: TLM Technology Lifecycle  |  Release: Brazil
- Class chain: `sn_apm_tpm_technology_lifecycle`
- Display field: `description` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_apm_tpm_technology_lifecycle`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `description` | Description | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Text that names the technology. Used as display value. |
| `discovered_model` | Discovered model | reference | `cmdb_sam_sw_discovery_model` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Software discovery model the product was recognized from. Only for software (inferred). |
| `earliest_lifecycle_date` | Earliest lifecycle date | glide_date |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Earliest of the known lifecycle dates of the technology (inferred from the label). |
| `eoes_date` | End of extended support date | glide_date |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Day on which extended vendor support ends. |
| `eol_date` | End of life date | glide_date |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Day on which the product reaches end of life. |
| `eos_date` | End of support date | glide_date |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Day on which regular vendor support ends. Often the first date to report on. |
| `ga_date` | GA date | glide_date |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Day the product became generally available. |
| `hardware_lifecycles` | Hardware lifecycles | glide_list | `cmdb_hardware_model_lifecycle` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Hardware lifecycle records behind the dates. List of sys_ids. |
| `hardware_model` | Product model | reference | `cmdb_model` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Product model, filled for hardware (inferred from the column name). |
| `match_exceptions` | Exception | integer |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Exception marker from matching the product to lifecycle data. Its numbers are not documented in the pages read. |
| `match_notes` | Match notes | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Explanation of how the lifecycle data was matched. |
| `match_status` | Match status | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Outcome of matching the product to lifecycle data. |
| `product_edition` | Product edition | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Edition of the software product. |
| `product_full_version` | Product full version | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Complete version number of the software product. |
| `product_version` | Product version | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Short version of the software product. |
| `run_id` | Run ID | GUID |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Technical identifier of the job run that wrote the row. |
| `software_lifecycles` | Software lifecycles | glide_list | `sam_sw_product_lifecycle` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Software lifecycle records behind the dates. List of sys_ids. |
| `software_product` | Software product | reference | `samp_sw_product` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Software product in Software Asset Management. Only for software. |
| `trm_risk` | TRM risk | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Risk that comes from the Technology Reference Model, the list of approved products (inferred). |
| `type` | Type | string (choice) |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Whether the technology is hardware or software. |
| `type_model_product` | Composite unique key | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Technical key, probably made of type, model and product. Keeps rows unique. |

## Inherited columns available on `sn_apm_tpm_technology_lifecycle`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_apm_tpm_technology_lifecycle`.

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

### Choice values for `sn_apm_tpm_technology_lifecycle.type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `hardware` | Hardware |
| `software` | Software |

## Outgoing references from `sn_apm_tpm_technology_lifecycle` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `discovered_model` | `cmdb_sam_sw_discovery_model` | `discovered_model.?` |
| `hardware_lifecycles` | `cmdb_hardware_model_lifecycle` | comma-separated sys_ids; split then join |
| `hardware_model` | `cmdb_model` | `hardware_model.display_name` |
| `software_lifecycles` | `sam_sw_product_lifecycle` | comma-separated sys_ids; split then join |
| `software_product` | `samp_sw_product` | `software_product.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_apm_tpm_technology_lifecycle` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_apm_tpm_discovered_technology` | `technology_lifecycle` | `sn_apm_tpm_technology_lifecycle` |

## Related tables and join paths

- `sn_apm_tpm_discovered_technology` — via sn_apm_tpm_discovered_technology.technology_lifecycle -> sn_apm_tpm_technology_lifecycle. Where the technology is used, by application and service
- `cmdb_model` — via sn_apm_tpm_technology_lifecycle.hardware_model -> cmdb_model. Hardware model
- `samp_sw_product` — via sn_apm_tpm_technology_lifecycle.software_product -> samp_sw_product. Software product

## Notes for models

- To list the applications affected by a date, join sn_apm_tpm_discovered_technology. It has technology_lifecycle, business_application, business_service and installed_on.
- An empty date means no date is known, not supported forever. Approximate or missing data is listed in sn_apm_tpm_technology_lifecycle_exception.
- A scheduled job fills the table. Software dates need a Software Asset Management plugin.
- The docs now call the feature Technology Lifecycle Management. Table names keep the old short name tpm.
- The checked instance has 11 rows.
- Instance check: plugin: Not on a base instance; created by the Technology Portfolio Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-with-eaw.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-tpm.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-view-tech-lifecycle.html
