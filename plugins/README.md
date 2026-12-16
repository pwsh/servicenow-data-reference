---
title: Plugins in this reference
kind: index
release: brazil
doc_type: plugin-index
---

# Plugins

Some tables and columns exist only after a plugin or Store app is installed. Each page here covers one install: what it is for, which tables, columns and choice values it added, and how to query them. Pages are listed in the order the plugins were installed on the checked instance.

| Plugin | Plugin ID | Export | Tables | Columns | Choices |
|---|---|---|---|---|---|
| [Discovery](discovery.md) | com.snc.discovery | `instance-discovery` | 238 | 1113 | 31 |
| [Software Asset Management](software-asset-management.md) | com.sn_samp_master | `instance-discovery` | 6 | 152 | 108 |
| [Service Mapping](service-mapping.md) | com.snc.service-mapping | `instance-servicemapping` | 3 | 9 | 5 |
| [Event Management](event-management.md) | com.glideapp.itom.snac | `instance-itsm` | 5 | 16 | 14 |
| [SOW ITSM Advanced Applications](itsm-applications.md) | sn_sow_itsm_adv_ct | `instance-itsm` | 1 | 12 | 12 |
| [Vulnerability Response Dependencies](vulnerability-response-dependencies.md) | com.snc.vul_dep | `instance-vr` | 0 | 0 | 0 |
| [GRC: GRC Profile Dependencies](grc-profile-dependencies.md) | com.snc.grc_profile_dep | `instance-grc` | 1 | 49 | 10 |
| [Security Incident Response Dependencies](security-incident-response-dependencies.md) | com.snc.si_dep | `instance-sir` | 4 | 83 | 49 |
| [GRC: Business Impact Analysis](business-impact-analysis.md) | sn_bia | `instance-bia` | 7 | 78 | 28 |
| [Vulnerability Response](vulnerability-response.md) | sn_vul | `instance-vr-app` | 14 | 674 | 527 |
| [Security Incident Response](security-incident-response.md) | sn_si | `instance-sir-app` | 7 | 98 | 10 |
| [AI Control Tower](ai-control-tower.md) | sn_ai_governance | `instance-modules` | 4 | 14 | 26 |
| [Configuration Compliance](configuration-compliance.md) | sn_vulc | `instance-modules` | 4 | 157 | 50 |
| [Customer Service Management](customer-service-management.md) | sn_customerservice | `instance-modules` | 5 | 111 | 61 |
| [Field Service Management](field-service-management.md) | sn_wm_core | `instance-modules` | 4 | 37 | 17 |
| [GRC: Audit Management](grc-audit-management.md) | sn_audit | `instance-modules` | 1 | 47 | 0 |
| [GRC: Policy and Compliance Management](grc-policy-and-compliance.md) | sn_compliance | `instance-modules` | 21 | 359 | 98 |
| [GRC: Risk Management](grc-risk-management.md) | sn_risk | `instance-modules` | 5 | 68 | 10 |
| [Project, Portfolio and Financial Management](project-and-financial-management.md) | com.snc.financial_planning_pmo | `instance-modules` | 2 | 29 | 21 |
| [Service Graph Connectors](service-graph-connectors.md) | sn_cmdb_int_util (Integration Commons for CMDB; each connector has its own scope) | `instance-modules` | 0 | 2 | 16 |
| [Smart Assessment Engine](smart-assessments.md) | sn_smart_asmt | `instance-modules` | 0 | 0 | 0 |
| [Third-party Risk Management](third-party-risk-management.md) | sn_vdr_risk_asmt | `instance-modules` | 1 | 49 | 8 |
| [Vulnerability Response Patch Orchestration](vulnerability-patch-orchestration.md) | sn_vul_patch_orch | `instance-modules` | 0 | 6 | 0 |

## How the inventory was made

What each plugin install added, from consecutive snapshots of one Brazil Patch 2 PDI. Only tables in each export's scope (curated tables, ancestors, subclasses, reference targets and --prefix families) are visible; a plugin's other tables need a --prefix or --catalog export.

The plugins were installed one after another on the same developer instance, with an export after each install. Each export was compared with the one before it. Anything new was counted as added by that install. Caveats:

- An export only sees tables in its scope. A plugin's other tables do not show up.
- Choice values carry no package, so they are tied to a plugin through their column.
- An install can pull in other plugins. Their items count toward the same step.
- Another instance may have other versions or customizations. `sys_dictionary` is the final word.

| Step | Installed | Compared with | Tables | Columns | Choices | Note |
|---|---|---|---|---|---|---|
| `instance-discovery` | Discovery (com.snc.discovery) | `instance-base` | 245 | 1264 | 141 | Compared with the base export, which predates sys_package in the export and covered fewer curated tables. Some classes listed here (for example Configuration Management (CMDB) subclasses of tables first curated later) may be base classes that only came into scope. Software Asset Management items first appear here too. Confirm with a --catalog export. |
| `instance-servicemapping` | Service Mapping (com.snc.service-mapping) | `instance-discovery` | 3 | 9 | 5 |  |
| `instance-itsm` | SOW ITSM Advanced Applications (sn_sow_itsm_adv_ct 9.4.2) and its required apps | `instance-servicemapping` | 6 | 28 | 26 |  |
| `instance-vr` | Vulnerability Response Dependencies (com.snc.vul_dep) | `instance-itsm` | 0 | 0 | 0 |  |
| `instance-grc` | GRC: GRC Profile Dependencies (com.snc.grc_profile_dep) | `instance-vr` | 1 | 49 | 10 | The Security Incident Response Dependencies install may already have been running while this export was taken. The instance catalog shows com.snc.grc_profile_dep requires com.snc.planned_task_v2, so planned_task belongs to this install. |
| `instance-sir` | Security Incident Response Dependencies (com.snc.si_dep) | `instance-grc` | 4 | 83 | 49 |  |
| `instance-bia` | GRC: Business Impact Analysis (store app sn_bia) | `instance-sir` | 2 | 41 | 28 |  |
| `instance-vr-app` | Vulnerability Response (store app sn_vul 30.10.4) | `instance-bia` | 5 | 181 | 527 | Between the previous export and this one, 901 dictionary entries that had been inactive became active, 890 of them from CMDB CI Class Models; most of the choice values listed on CI classes belong to those columns. The comparison lists only entries that did not exist before, so the activated columns are not under new_columns. The link to this install is inferred from timing. |
| `instance-sir-app` | Security Incident Response (store app sn_si 14.4.4) | `instance-vr-app` | 2 | 5 | 10 |  |
| `instance-modules` | Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors | `instance-sir-app` | 22 | 342 | 307 | Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it. |

## Recommended plugins to add

Plugins and store apps worth installing on the developer instance next, ordered by popularity in real deployments and by how much their data links to the tables already in the reference (CMDB CIs, people, groups, assets, task-based records). Apps that already have a page in this folder are not listed. Names marked (unverified) were not confirmed in the docs read.

| Priority | Plugin | ID | Kind | Area | Key tables |
|---|---|---|---|---|---|
| high | Common Service Data Model (CSDM) plugin | com.snc.cmdb.csdm.activation | plugin | CMDB / Data model | `life cycle columns on cmdb_ci and alm_asset (unverified)` |
| medium | Cloud Discovery (Cloud Discovery Workspace) | Part of Discovery (com.snc.discovery, already installed); workspace is an add-on, id unverified | plugin | IT Operations Management | `cmdb_ci_cloud_service_account`, `cmdb_ci_cloud_org`, `cmdb_ci_cloud_database`, `cmdb_ci_cloud_load_balancer`, `cmdb_ci_vm_instance` |
| medium | CMDB Health, CMDB Data Manager and Data Certification (CMDB Workspace) | Part of the CMDB / platform; CMDB Workspace scope sn_cmdb_ws | plugin | CMDB / Data quality | `sn_cmdb_ws_attestation_task_to_ci`, `cmdb_ci_end_of_life_ledger`, `cmdb_ci_state_management_task_to_ci`, `cmdb_health_* (unverified)` |
| low | Cloud Provisioning and Governance | Plugin id unverified | plugin | IT Operations Management | `unverified (cmdb_ci_cloud_* classes and cloud catalog item tables)` |
| low | Enterprise Asset Management | Store app, scope unverified | store_app | IT Asset Management | `unverified, see the install pages` |
| low | Hardware Asset Management Professional | sn_hamp (store app) | store_app | IT Asset Management | `sn_hamp_hw_product_model`, `sn_hamp_hw_manufacturer`, `sn_hamp_hw_product`, `sn_hamp_rma_request`, `sn_hamp_hardware_disposal`, `sn_hamp_asset_audit`, `sn_hamp_lifecycle_definition`, `sn_itam_common_asset_order`, `sn_itam_common_shipment` |
| low | HR Service Delivery | sn_hr_core and sn_hr_service_delivery (ids unverified); AI-native install bundle sn_hr_ia | plugin | Employee Workflow | `sn_hr_core_case (unverified)`, `sn_hr_core_profile (unverified)`, `sn_hr_core_task (unverified)`, `sn_hr_core_service (unverified)` |
| low | ITOM AIOps and Health Log Analytics | com.snc.pa.premium is a prerequisite for the HLA content; AIOps apps are installed through Setup Hub (ids unverified) | store_app | IT Operations Management | `em_alert (unverified)`, `em_event (unverified)`, `em_alert_group (unverified)` |
| low | Performance Analytics | com.snc.pa.premium (premium; base com.snc.pa unverified) | plugin | Platform | `pa_indicators`, `pa_scores`, `pa_dashboards (names unverified)` |

### Common Service Data Model (CSDM) plugin

- Why: Aligns lifecycle fields and service classes with CSDM, which is the model behind cmdb_ci_service*, service_offering and cmdb_ci_business_app already curated. Cheap to add and directly relevant. The docs say to map existing lifecycle data before activating.
- Links to: `cmdb_ci_service`, `service_offering`, `cmdb_ci_business_app`, `alm_asset`
- On a PDI: Plugin; should be installable. Back up or map lifecycle data first on any real instance.
- Export with: `--catalog (diff columns on curated tables)`
- Source: https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-enable.html
- Source: https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-conceptual-model.html

### Cloud Discovery (Cloud Discovery Workspace)

- Why: Cloud accounts, datacenters, VMs and storage land in the cmdb_ci tree (cmdb_ci_vm_instance and the cloud_* classes), which is core to this reference. Much of it may already be in place through Discovery; the workspace adds an operator view.
- Links to: `cmdb_ci`, `cmdb_ci_vm_instance`, `cmdb_ci_lb`
- On a PDI: Likely installable. Needs real cloud credentials to produce data, so on a PDI it adds class definitions but no records.
- Export with: `--catalog (compare with the Discovery snapshot)`
- Source: https://www.servicenow.com/docs/r/it-operations-management/cloud-discovery-workspace/install-cloud-ops-wrksp.html
- Source: https://www.servicenow.com/docs/r/it-operations-management/discovery/cloud-discovery-reference.html

### CMDB Health, CMDB Data Manager and Data Certification (CMDB Workspace)

- Why: Quality rules for the CIs already curated: staleness, orphans, duplicates, completeness, retirement and attestation. Stores results per CI and class, so reference value is in explaining what the health columns mean.
- Links to: `cmdb_ci`, `cmdb_rel_ci`, `sys_user`, `sys_user_group`
- On a PDI: Largely part of the base CMDB. CMDB Workspace may already be there; unknown.
- Export with: `--prefix sn_cmdb_ws_  (also --prefix cmdb_health_)`
- Source: https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/overview-cmdb-health.html
- Source: https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/components-cmdb-data-manager.html
- Source: https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_DataCertification.html

### Cloud Provisioning and Governance

- Why: Provisions cloud resources from the catalog and governs them. It uses sc_cat_item and sc_req_item (already curated) and creates cloud CIs, so it links the catalog side to the CMDB. Used less than Discovery in many shops.
- Links to: `sc_cat_item`, `sc_req_item`, `cmdb_ci`, `sys_user`
- On a PDI: Unknown. Needs cloud credentials to do anything useful.
- Export with: `--catalog`
- Source: https://www.servicenow.com/docs/r/it-operations-management/cloud-configuration-governance/cloud-management-v2-landing-page.html

### Enterprise Asset Management

- Why: Applies the asset model to non-IT assets (facilities, healthcare, OT). Lower priority until HAM is in.
- Links to: `alm_asset`, `cmdb_model`, `cmn_location`
- On a PDI: Store app, installed from All > System Applications > All Available Applications. The docs say entitlements are not needed on non-production instances, so a PDI should work (unconfirmed on this instance). Scope not confirmed.
- Export with: `--catalog (find tables after install)`
- Source: https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/installing-eam.html
- Source: https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/installed-with-eam.html

### Hardware Asset Management Professional

- Why: Extends alm_asset and alm_hardware, which are already curated, with lifecycle, RMA, disposal and refresh workflows and a hardware model library. Very commonly deployed with the CMDB. Shares the sn_itam_common_* order and shipment tables.
- Links to: `alm_asset`, `alm_hardware`, `cmdb_model`, `cmdb_ci_hardware`, `sys_user`, `cmn_location`, `cmn_cost_center`, `core_company`
- On a PDI: Not available on developer instances (confirmed on this one, 2026-12-15), although the docs say non-production instances need no entitlement. Documenting it needs an export from a licensed instance.
- Export with: `--prefix sn_hamp_  (also --prefix sn_itam_common_)`
- Source: https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/installing-ham-app.html
- Source: https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/install-ham.html
- Source: https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/installed-with-ham.html

### HR Service Delivery

- Why: HR cases and profiles on top of sys_user and cmn_department. Very commonly deployed, but its data is sensitive and has little CMDB overlap, so value is mostly the people and org side.
- Links to: `task`, `sys_user`, `cmn_department`, `cmn_location`, `sys_user_group`
- On a PDI: Likely installable on a PDI; the docs describe installing the whole foundation as one bundle. Table names here are unverified.
- Export with: `--prefix sn_hr_core_`
- Source: https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/install-native-ai-hrsd.html

### ITOM AIOps and Health Log Analytics

- Why: Builds on Event Management (installed): alerts, anomalies and log findings link to CIs and create incidents. Event Management is already there, so AIOps adds alert grouping and insight tables. Needs Performance Analytics.
- Links to: `cmdb_ci`, `incident`, `cmdb_ci_service`
- On a PDI: Unknown. Needs the full Performance Analytics subscription for HLA, and data to show anything.
- Export with: `--catalog`
- Source: https://www.servicenow.com/docs/r/it-operations-management/install-aiops-plugins.html
- Source: https://www.servicenow.com/docs/r/it-operations-management/health-log-analytics/hla-install.html

### Performance Analytics

- Why: Stores indicators and scores about incident, change and problem. It adds many pa_* tables but they hold metadata and time series, not entity data, so a data-oriented reference gains little. Needed as a prerequisite for some other apps.
- Links to: `incident`, `problem`, `change_request`, `sys_user_group`
- On a PDI: A non-production instance may activate it without a subscription (stated by the HLA docs).
- Export with: `--prefix pa_`
- Source: https://www.servicenow.com/docs/r/it-operations-management/health-log-analytics/hla-install.html

Plugin columns exist only where the plugin is installed. `sys_dictionary` on the target instance is the final word.
