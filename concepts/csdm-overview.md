---
title: CSDM overview — domains and the CMDB tables behind them
kind: concept
release: brazil
tags: [csdm, cmdb, business-application, business-service, technical-service, service-offering, service-instance, application-service, dynamic-ci-group, domains]
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-landing-page.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-conceptual-model.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-term-definitions.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-to-cmdb-mapping.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/ci-relationships.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/foundation-domain.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/ideation-strategy-domain.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/design-domain.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/build-domain.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/manage-tech-servs-domain.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/sell-consume-domain.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/manage-business-services-domain.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-dynamic-ci-groups-by-service.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-data-synchronize.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/application-services.html
updated: September 10, 2026
---

# CSDM overview

**TL;DR for models:** The CSDM (Common Service Data Model) says which CMDB table holds each service concept:
- Business application → `cmdb_ci_business_app` (not `cmdb_ci_appl`)
- Service instance / application service → `cmdb_ci_service_auto` and its subclasses
- Technology management (technical) service → `cmdb_ci_service_technical`
- Business service → `cmdb_ci_service_business`
- Offerings → `service_offering`
- Dynamic CI group → `cmdb_ci_query_based_service`

Canonical path: business application →(Uses/Consumes)→ service instance →(Depends on::Used by)→ application (`cmdb_ci_appl`) →(Runs on::Runs)→ infrastructure CI. These links are `cmdb_rel_ci` rows (see cmdb-relationships.md). Service → offering links are reference fields.

## Domains at a glance

| Domain | Purpose | Main tables | Operational (usable in Incident/Problem/Change)? |
|---|---|---|---|
| Foundation | Shared reference data | `core_company`, `business_unit`, `cmn_department`, `cmn_location`, `sys_user_group`, `sys_user`, `cmdb_model` (+ product model classes), `ast_contract`, `cmdb_ci_business_process`, `cmdb_group` | Not CIs, except business process. Not used in CMDB relationships |
| Ideation & Strategy | Ideas and planning (SPM) | `sn_align_core_planning_item`, `sn_align_core_product_idea` | No |
| Design & Planning | Architecture / APM | `cmdb_ci_business_capability`, `cmdb_ci_business_app`, `cmdb_ci_information_object` | No |
| Build & Integration | Agile/DevOps build artefacts | `cmdb_ci_sdlc_component` (Agile development component), AI system digital assets | No |
| Service Delivery | Provider view of deployed technology | `cmdb_ci_service_technical`, `service_offering` (technical), `cmdb_ci_query_based_service`, `cmdb_ci_service_auto` + subclasses, `cmdb_ci_appl`, infrastructure CIs | Yes |
| Service Consumption | Consumer view, catalog | `cmdb_ci_service_business`, `service_offering` (business), `sc_catalog` | Yes (business services/offerings) |
| Manage Portfolio | Overlay for service owners across domains | `spm_service_portfolio` via `spm_taxonomy_node` | n/a |

## Service types and their tables

| CSDM concept (current name / former name) | Table | Service classification | Notes |
|---|---|---|---|
| Business application | `cmdb_ci_business_app` | n/a | Portfolio record, manually maintained, not operational. Don't put it in `cmdb_ci_appl` |
| Business capability | `cmdb_ci_business_capability` | n/a | Hierarchy of at most 6 levels, no cycles |
| Information object | `cmdb_ci_information_object` | n/a | Data types (PII, PCI DSS, HIPAA) used by business apps |
| Business service | `cmdb_ci_service_business` (extends `cmdb_ci_service`) | Business Service | Single level, consumer-facing. Older data may still sit in plain `cmdb_ci_service` |
| Business service offering | `service_offering` | Business Service | Holds commitments/SLAs and subscriptions. At least one per operational service |
| Technology management service / Technical service | `cmdb_ci_service_technical` | Technical Service | Single level, provider-facing. Used for impact and change approvals |
| Technology management offering / Technical service offering | `service_offering` | Technical Service | Carries support group (incident) and technical approval group (change) |
| Service instance / Application service | `cmdb_ci_service_auto` (base) | Application Service | Logical deployed stack, one per environment/region. Uses logical life-cycle values |
| Dynamic CI group | `cmdb_ci_query_based_service` | Technical Service or Application Service | Members come from a CMDB group (`cmdb_group`) query. Can't contain groups |
| Application | `cmdb_ci_appl` and subclasses | n/a | Discovered software instance on one host. Infrastructure CI, not a portfolio |

Service instance subclasses and how they are created:

| Creation method | Table |
|---|---|
| Service Mapping (top-down) or manual / Application Service API / converted manual service | `cmdb_ci_service_discovered` (Mapped Application Service) |
| Dynamic CI group (query-based) | `cmdb_ci_query_based_service` |
| Tag-based | `cmdb_ci_service_by_tags` (one Service Delivery table lists `cmdb_ci_service_tags`; verify on instance) |
| Dynamic (calculated from `cmdb_rel_ci`) | `cmdb_ci_service_calculated` |
| New CSDM v5 types | `cmdb_ci_data_service_instance`, `cmdb_ci_network_service_instance`, `cmdb_ci_operational_process_service_instance`, `cmdb_ci_connection_service_instance`, `cmdb_ci_facility_service_instance` |

- Legacy Event Management manual services (`cmdb_ci_service_manual`) should be converted to application services.
- Querying `cmdb_ci_service_auto` returns every subclass, and `sys_class_name` tells you which one (see table-inheritance-and-storage.md).

## Canonical relationship path (business app → infrastructure)

As documented (parent first, then the `cmdb_rel_type.name`, then the child):

| # | Parent | Relationship / link | Child |
|---|---|---|---|
| 1 | Business capability | `Provided By::Provides` | Business application, or Business service |
| 2 | Business application | `Uses::Used by` (CSDM v5) — earlier versions and Enterprise Architecture Workspace: `Consumes::Consumed by` | Service instance (`cmdb_ci_service_auto`) |
| 3 | Business application | `Uses::Used by` | Information object |
| 4 | Business application | `Contains::Contained by` (optional) | Agile development component |
| 5 | Agile development component | `Contains::Contained by` (optional) | Service instance |
| 6 | Business service offering | `Depends on::Used by` | Service instance |
| 7 | Technology management offering | `Contains::Contained by` | Service instance, or Dynamic CI group |
| 8 | Service instance | `Depends on::Used by` (also data-flow types) | Service instance |
| 9 | Service instance | `Depends on::Used by` | Application (`cmdb_ci_appl`) |
| 10 | Application | `Runs on::Runs` | Infrastructure CI (server, VM, …) |

Reference-attribute links (not `cmdb_rel_ci` rows):
- Business service → business service offering
- Technology management service → technology management offering
- Service portfolio → business service
- Business application → business application (reference attribute)
- Dynamic CI group → its CMDB group and member CIs (related list)

Practical query sequence for "which servers support business app X":
1. In `cmdb_rel_ci`, take `parent=<bizapp sys_id>` and keep children whose class is under `cmdb_ci_service_auto`.
2. For each service instance, follow `Depends on::Used by` children, recursing through nested service instances, down to `cmdb_ci_appl` rows.
3. For each application, follow `Runs on::Runs` children to the hosts.
4. If a service instance is a dynamic CI group (`cmdb_ci_query_based_service`), its members come from the CMDB group query, not from rel rows.

## Dynamic CI groups — two uses

- **Technology management service use:** up to 10,000 similar but unrelated CIs (e.g. all Linux servers in a site), managed through a Technology management offering. No impact analysis is expected. Group attributes such as Support group, Change group and Managed by group are synchronised from the offering to the member CIs.
- **Service instance use:** the group *is* a service instance. Impact on any member affects the whole group and the services above it.
- A CI may belong to many dynamic CI groups. But a CI associated through a dynamic CI group should relate to only one Technology management service/offering, otherwise SLAs and support groups conflict.

## Group assignment attributes (who supports a CI)

- `cmdb_ci.support_group` and `cmdb_ci.change_control` (label Change Group, formerly Assignment Group; column name is general platform knowledge — verify on instance) point to `sys_user_group`. So does "Managed by group".
- Values may be synchronised from the Technology management offering through its dynamic CI group, or set per class in CI Class Manager. Offering-driven values overwrite class-level ones.

## Key definitions (glossary, paraphrased)

- **Application:** a deployed, typically discoverable program on infrastructure (e.g. Apache web server).
- **Business application:** all software and environments that together provide a business function (e.g. an online store). One business app → many service instances.
- **Service instance:** logical deployed application stack. It is many-to-many with applications.
- **Asset vs CI:** an asset's financial value is tracked. Many assets are CIs and many CIs are assets, but not all.
- **Service offering:** a service split by capability, availability, pricing and packaging (e.g. Standard vs Pro).

## Life-cycle note

- CSDM uses the `life_cycle_stage` / `life_cycle_stage_status` pair on CIs (see cmdb-identification-and-lifecycle.md).
- Business Application defines its own restricted stages (Ideation, Design, Operational, End of Life), but because `life_cycle_control` inheritance is aggregated it can also show inherited stages such as Deploy and Inventory.
- The mapping page names the class `cmdb_ci_business_application` in that passage while every other page uses `cmdb_ci_business_app`. Use `cmdb_ci_business_app` and verify in `sys_db_object`.

## Sources

- Common Service Data Model (CSDM) — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-landing-page.html
- CSDM data domains — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-conceptual-model.html
- CSDM glossary — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-term-definitions.html
- Mapping data to CMDB tables — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-to-cmdb-mapping.html
- CI relationships (CSDM) — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/ci-relationships.html
- Foundation domain — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/foundation-domain.html
- Ideation & Strategy domain — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/ideation-strategy-domain.html
- Design & Planning domain — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/design-domain.html
- Build & Integration domain — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/build-domain.html
- Service Delivery domain — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/manage-tech-servs-domain.html
- Service Consumption domain — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/sell-consume-domain.html
- Manage Portfolio domain — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/manage-business-services-domain.html
- Dynamic CI group and service type — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-dynamic-ci-groups-by-service.html
- Group assignment attributes — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-data-synchronize.html
- Service instances (Application services) — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/application-services.html
