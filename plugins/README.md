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
| [Discovery](discovery.md) | com.snc.discovery | `instance-discovery` | 239 | 1127 | 31 |
| [Software Asset Management](software-asset-management.md) | com.sn_samp_master | `instance-discovery` | 7 | 222 | 108 |
| [Service Mapping](service-mapping.md) | com.snc.service-mapping | `instance-servicemapping` | 3 | 9 | 5 |
| [Event Management](event-management.md) | com.glideapp.itom.snac | `instance-itsm` | 5 | 16 | 14 |
| [SOW ITSM Advanced Applications](itsm-applications.md) | sn_sow_itsm_adv_ct | `instance-itsm` | 3 | 29 | 12 |
| [Vulnerability Response Dependencies](vulnerability-response-dependencies.md) | com.snc.vul_dep | `instance-vr` | 0 | 0 | 0 |
| [GRC: GRC Profile Dependencies](grc-profile-dependencies.md) | com.snc.grc_profile_dep | `instance-grc` | 1 | 49 | 10 |
| [Security Incident Response Dependencies](security-incident-response-dependencies.md) | com.snc.si_dep | `instance-sir` | 4 | 83 | 49 |
| [GRC: Business Impact Analysis](business-impact-analysis.md) | sn_bia | `instance-bia` | 7 | 78 | 28 |
| [Vulnerability Response](vulnerability-response.md) | sn_vul | `instance-vr-app` | 14 | 674 | 527 |
| [Security Incident Response](security-incident-response.md) | sn_si | `instance-sir-app` | 7 | 98 | 10 |
| [AI Control Tower](ai-control-tower.md) | sn_ai_governance | `instance-modules` | 4 | 14 | 26 |
| [Configuration Compliance](configuration-compliance.md) | sn_vulc | `instance-modules` | 4 | 177 | 88 |
| [Customer Service Management](customer-service-management.md) | sn_customerservice | `instance-modules` | 6 | 180 | 61 |
| [Field Service Management](field-service-management.md) | sn_wm_core | `instance-modules` | 6 | 60 | 17 |
| [GRC: Audit Management](grc-audit-management.md) | sn_audit | `instance-modules` | 3 | 50 | 0 |
| [GRC: Policy and Compliance Management](grc-policy-and-compliance.md) | sn_compliance | `instance-modules` | 26 | 422 | 170 |
| [GRC: Risk Management](grc-risk-management.md) | sn_risk | `instance-modules` | 6 | 75 | 37 |
| [Project, Portfolio and Financial Management](project-and-financial-management.md) | com.snc.financial_planning_pmo | `instance-modules` | 9 | 297 | 21 |
| [Service Graph Connectors](service-graph-connectors.md) | sn_cmdb_int_util (Integration Commons for CMDB; each connector has its own scope) | `instance-modules` | 0 | 4 | 16 |
| [Smart Assessment Engine](smart-assessments.md) | sn_smart_asmt | `instance-modules` | 0 | 0 | 0 |
| [Third-party Risk Management](third-party-risk-management.md) | sn_vdr_risk_asmt | `instance-modules` | 3 | 91 | 8 |
| [Vulnerability Response Patch Orchestration](vulnerability-patch-orchestration.md) | sn_vul_patch_orch | `instance-modules` | 0 | 6 | 0 |
| [AIOps Experience](aiops-experience.md) | sn_sow_aiops | `instance-hr` | 0 | 0 | 0 |
| [Cloud Discovery Workspace](cloud-discovery-workspace.md) | sn_cloud_ops_ws | `instance-hr` | 0 | 0 | 0 |
| [CSDM Activation](csdm-activation.md) | com.snc.cmdb.csdm.activation | `instance-hr` | 0 | 0 | 0 |
| [Employee Center Pro and Content Publishing](employee-center.md) | com.sn_ex_employee_center_pro | `instance-hr` | 2 | 16 | 3 |
| [HR Service Delivery](hr-service-delivery.md) | com.sn_hr_core | `instance-hr` | 13 | 275 | 74 |
| [Performance Analytics](performance-analytics.md) | com.snc.pa.premium | `instance-hr` | 11 | 155 | 0 |
| [Certificate Inventory and Management](certificate-inventory-and-management.md) | sn_disco_certmgmt | `instance-planning` | 3 | 59 | 0 |
| [Change Risk Assessment](change-risk-assessment.md) | com.snc.change_management.risk_assessment | `instance-planning` | 1 | 6 | 0 |
| [Contracts Core](contracts-core.md) | sn_cm_core | `instance-planning` | 1 | 37 | 0 |
| [DevOps Change Velocity](devops-change-velocity.md) | sn_devops_chgvlcty | `instance-planning` | 16 | 228 | 1 |
| [Enterprise Architecture](enterprise-architecture.md) | com.snc.apm | `instance-planning` | 10 | 92 | 0 |
| [Features that were already active](features-active-by-default.md) | several | `instance-planning` | 13 | 383 | 0 |
| [Firewall Audits and Reporting](firewall-audits-and-reporting.md) | sn_disco_firewall | `instance-planning` | 2 | 30 | 0 |
| [Major Incident Management](major-incident-management.md) | com.snc.incident.mim | `instance-planning` | 4 | 50 | 0 |
| [On-Call Scheduling](on-call-scheduling.md) | com.snc.on_call_rotation | `instance-planning` | 8 | 100 | 0 |
| [Procurement](procurement.md) | com.snc.procurement | `instance-planning` | 4 | 74 | 0 |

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
| `instance-modules` | Several store apps in one step: GRC (compliance, risk, audit, third-party risk), Configuration Compliance, Customer Service, Field Service, project and financial management, AI Control Tower and Service Graph Connectors | `instance-sir-app` | 47 | 787 | 444 | Many apps were installed before this export, so it shows which package owns each table and column but not which install brought it. |
| `instance-hr` | HR Service Delivery (core, Employee Relations, Lifecycle Events), Performance Analytics Premium, CSDM Activation, AIOps Experience and Cloud Discovery Workspace | `instance-modules` | 4 | 125 | 85 | Several plugins and store apps were installed before this export, so it shows which package owns each table and column but not which install brought it. |
| `instance-outage` | unknown | `instance-hr` | 1 | 38 | 20 |  |

## Recommended plugins to add

Plugins and store apps worth installing on the developer instance next, ordered by popularity in real deployments and by how much their data links to the tables already in the reference (CMDB CIs, people, groups, assets, task-based records). Apps that already have a page in this folder are not listed. Names marked (unverified) were not confirmed in the docs read.

| Priority | Plugin | ID | Kind | Area | Key tables |
|---|---|---|---|---|---|
| medium | CMDB Health, CMDB Data Manager and Data Certification (CMDB Workspace) | Part of the CMDB / platform; CMDB Workspace scope sn_cmdb_ws | plugin | CMDB / Data quality | `sn_cmdb_ws_attestation_task_to_ci`, `cmdb_ci_end_of_life_ledger`, `cmdb_ci_state_management_task_to_ci`, `cmdb_health_* (unverified)` |
| low | Cloud Provisioning and Governance | Plugin id unverified | plugin | IT Operations Management | `unverified (cmdb_ci_cloud_* classes and cloud catalog item tables)` |
| low | Enterprise Asset Management | sn_eam (store app) | store_app | IT Asset Management | `unverified, see the install pages` |
| low | Hardware Asset Management Professional | sn_hamp (store app) | store_app | IT Asset Management | `sn_hamp_hw_product_model`, `sn_hamp_hw_manufacturer`, `sn_hamp_hw_product`, `sn_hamp_rma_request`, `sn_hamp_hardware_disposal`, `sn_hamp_asset_audit`, `sn_hamp_lifecycle_definition`, `sn_itam_common_asset_order`, `sn_itam_common_shipment` |
| low | Health Log Analytics | sn_occ (store app) | store_app | IT Operations Management | `em_alert (unverified)`, `em_event (unverified)`, `em_alert_group (unverified)` |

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
- On a PDI: Not available on developer instances (confirmed on this one, 2026-12-16, version 11.0.1); its dependency sn_itam_common is not available either. Documenting it needs an export from a licensed instance.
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

### Health Log Analytics

- Why: Builds on Event Management (installed): alerts, anomalies and log findings link to CIs and create incidents. Event Management is already there, so AIOps adds alert grouping and insight tables. Needs Performance Analytics.
- Links to: `cmdb_ci`, `incident`, `cmdb_ci_service`
- On a PDI: sn_occ 40.5.2 did not install on this instance (2026-12-16): its dependency sn_hla_admin_exper is blocked. The AIOps Experience part is installed and has its own page.
- Export with: `--catalog`
- Source: https://www.servicenow.com/docs/r/it-operations-management/install-aiops-plugins.html
- Source: https://www.servicenow.com/docs/r/it-operations-management/health-log-analytics/hla-install.html

Plugin columns exist only where the plugin is installed. `sys_dictionary` on the target instance is the final word.
