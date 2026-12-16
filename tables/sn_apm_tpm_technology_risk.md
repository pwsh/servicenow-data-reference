---
table: sn_apm_tpm_technology_risk
label: "TLM Technology Risk"
extends: null
ancestors: []
group: portfolio
display_field: null
release: brazil
kind: table
availability: plugin (Technology Portfolio Management)
sources:
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-schedule-job-generate-tpm-risk.html
  - https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-with-eaw.html
---

# TLM Technology Risk [`sn_apm_tpm_technology_risk`]

> **Plugin table:** created by the **[Technology Portfolio Management](../plugins/enterprise-architecture.md)** plugin; not on a base instance.

**TL;DR:** Lifecycle risk score per month of a business application, an application service, a software product or a hardware model. The main table for end-of-life risk per application over time.

- Table name: `sn_apm_tpm_technology_risk`  |  Label: TLM Technology Risk  |  Release: Brazil
- Class chain: `sn_apm_tpm_technology_risk`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_apm_tpm_technology_risk`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `fiscal_period` | Fiscal period | reference | `fiscal_period` | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Month the risk score is for. Filter on one month. |
| `product_edition` | Product edition | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Edition, for rows about a software product (inferred). |
| `product_version` | Product version | string |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Version, for rows about a software product (inferred). |
| `risk_score` | Risk score | integer |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Lifecycle risk score. A product or model has at most 100. Services and applications are sums and can be higher. |
| `table_name` | Table Name | table_name |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | Table of the scored record. Use it to separate applications, services, products and models. |
| `technology` | Technology | document_id |  | instance, plugin: [Technology Portfolio Management](../plugins/enterprise-architecture.md) | The scored record itself. Holds a sys_id from the table in table_name. |

## Inherited columns available on `sn_apm_tpm_technology_risk`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_apm_tpm_technology_risk`.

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

## Outgoing references from `sn_apm_tpm_technology_risk` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `fiscal_period` | `fiscal_period` | `fiscal_period.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_business_app` — via sn_apm_tpm_technology_risk.technology -> cmdb_ci_business_app. When table_name is the business application table
- `fiscal_period` — via sn_apm_tpm_technology_risk.fiscal_period -> fiscal_period. Period of the score

## Notes for models

- For business applications filter table_name = cmdb_ci_business_app and join technology to cmdb_ci_business_app.sys_id.
- Never add up all rows: the score of an application is already the sum of its services, and a service is the sum of its products and models.
- Scores are made for fiscal periods of type month. Pick one fiscal_period for a current list.
- The score of a product or model uses three dates: regular support, extended support and end of life. Those dates are in sn_apm_tpm_technology_lifecycle, without a direct reference from here.
- For a plain low, moderate or high level use sn_apm_tpm_business_application_risk.
- The checked instance has 17 rows.
- Instance check: plugin: Not on a base instance; created by the Technology Portfolio Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-schedule-job-generate-tpm-risk.html
- https://www.servicenow.com/docs/r/application-portfolio-management/eaw-installed-with-eaw.html
