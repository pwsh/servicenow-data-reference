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
| [Discovery](discovery.md) | com.snc.discovery | `instance-discovery` | 238 | 1112 | 31 |
| [Software Asset Management](software-asset-management.md) | com.sn_samp_master | `instance-discovery` | 6 | 152 | 108 |
| [Service Mapping](service-mapping.md) | com.snc.service-mapping | `instance-servicemapping` | 3 | 9 | 5 |
| [Event Management](event-management.md) | com.glideapp.itom.snac | `instance-itsm` | 5 | 16 | 14 |
| [SOW ITSM Advanced Applications](itsm-applications.md) | sn_sow_itsm_adv_ct | `instance-itsm` | 1 | 12 | 12 |
| [Vulnerability Response Dependencies](vulnerability-response-dependencies.md) | com.snc.vul_dep | `instance-vr` | 0 | 0 | 0 |
| [GRC: GRC Profile Dependencies](grc-profile-dependencies.md) | com.snc.grc_profile_dep | `instance-grc` | 1 | 49 | 10 |
| [Security Incident Response Dependencies](security-incident-response-dependencies.md) | com.snc.si_dep | `instance-sir` | 4 | 83 | 49 |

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

## Recommended plugins to add

Plugins and store apps worth installing on the developer instance next, ordered by popularity in real deployments and by how much their data links to the tables already in the reference (CMDB CIs, people, groups, assets, task-based records). Security and GRC apps come first because only their dependency plugins are installed, not the applications. Names marked (unverified) were not confirmed in the docs read.

| Priority | Plugin | ID | Kind | Area | Key tables |
|---|---|---|---|---|---|
| high | Common Service Data Model (CSDM) plugin | com.snc.cmdb.csdm.activation | plugin | CMDB / Data model | `life cycle columns on cmdb_ci and alm_asset (unverified)` |
| high | GRC: Policy and Compliance Management | com.sn_compliance (store app) | store_app | Governance, Risk and Compliance | `sn_compliance_policy (unverified)`, `sn_compliance_control`, `sn_compliance_policy_statement (unverified)`, `sn_compliance_control_objective (unverified)`, `sn_grc_profile (unverified)`, `sn_grc_item`, `sn_grc_content`, `sn_grc_document` |
| high | GRC: Risk Management | sn_risk (store app) | store_app | Governance, Risk and Compliance | `sn_risk_risk`, `sn_risk_definition`, `sn_risk_framework`, `sn_risk_response_task`, `sn_risk_mitigation_task`, `sn_risk_acceptance_task`, `sn_risk_avoidance_task`, `sn_risk_transfer_task`, `sn_risk_color_setting` |
| high | Hardware Asset Management Professional | sn_hamp (store app) | store_app | IT Asset Management | `sn_hamp_hw_product_model`, `sn_hamp_hw_manufacturer`, `sn_hamp_hw_product`, `sn_hamp_rma_request`, `sn_hamp_hardware_disposal`, `sn_hamp_asset_audit`, `sn_hamp_lifecycle_definition`, `sn_itam_common_asset_order`, `sn_itam_common_shipment` |
| high | Security Incident Response | sn_si (store app); dependency plugin com.snc.si_dep | store_app | Security Operations | `sn_si_incident`, `sn_si_task`, `sn_si_request`, `sn_si_scan_request`, `sn_si_incident_template`, `sn_si_task_template`, `sn_si_calculator`, `sn_si_m2m_task_affected_user (seen in a property value)`, `sn_ti_m2m_task_observables (seen in a property value)` |
| high | Vulnerability Response | sn_vul (store app) | store_app | Security Operations | `sn_vul_vulnerable_item`, `sn_vul_vulnerability`, `sn_vul_remediation_task`, `sn_vul_entry`, `sn_vul_third_party_entry`, `sn_vul_nvd_entry`, `sn_vul_detection`, `sn_vul_scanner`, `sn_vul_solution`, `sn_vul_software`, `sn_vul_assignment_rule` |
| medium | Cloud Discovery (Cloud Discovery Workspace) | Part of Discovery (com.snc.discovery, already installed); workspace is an add-on, id unverified | plugin | IT Operations Management | `cmdb_ci_cloud_service_account`, `cmdb_ci_cloud_org`, `cmdb_ci_cloud_database`, `cmdb_ci_cloud_load_balancer`, `cmdb_ci_vm_instance` |
| medium | CMDB Health, CMDB Data Manager and Data Certification (CMDB Workspace) | Part of the CMDB / platform; CMDB Workspace scope sn_cmdb_ws | plugin | CMDB / Data quality | `sn_cmdb_ws_attestation_task_to_ci`, `cmdb_ci_end_of_life_ledger`, `cmdb_ci_state_management_task_to_ci`, `cmdb_health_* (unverified)` |
| medium | Configuration Compliance | sn_vulc (store app, scope from table prefix; plugin id unverified) | store_app | Security Operations | `sn_vulc_result`, `sn_vulc_test`, `sn_vulc_policy`, `sn_vulc_policy_test`, `sn_vulc_result_group`, `sn_vulc_assignment_rule`, `sn_vulc_citation`, `sn_vulc_technology` |
| medium | Customer Service Management | com.sn_customerservice; bundled install com.sn_cs_sm (CSM with Service Management) | plugin | Customer Workflow | `sn_customerservice_case`, `sn_customerservice_task`, `customer_account`, `customer_contact`, `csm_consumer`, `sn_customerservice_escalation`, `sn_customerservice_case_entitlement` |
| medium | GRC: Third-party Risk Management (formerly Vendor Risk Management) | Store app, scope unverified (tables use sn_vdr_risk_asmt_* and sn_tprm_*); needs the Vendor Risk Management Dependencies plugin first | store_app | Governance, Risk and Compliance | `sn_vdr_risk_asmt_vendor_engagement`, `sn_vdr_risk_asmt_assessment`, `sn_vdr_risk_asmt_issue`, `sn_vdr_risk_asmt_vendor_risk_scoring`, `sn_tprm_dd_request`, `sn_vdr_risk_asmt_task`, `sn_smart_asmt_instance` |
| medium | Service Graph Connectors (Microsoft SCCM, Intune, AWS, Azure) | Store apps per source, for example sn_aws_integ for AWS (others unverified); Intune tables use the sn_intune_integrat_ prefix | store_app | CMDB / Integrations | `sn_intune_integrat_computer`, `sn_intune_integrat_devices`, `sn_intune_integrat_software`, `cmdb_ci_computer`, `cmdb_ci_spkg`, `cmdb_ci_aws_datacenter` |
| medium | Strategic Portfolio Management / PPM Standard | com.snc.financial_planning_pmo (PPM Standard) | plugin | Strategic Portfolio Management | `pm_project (unverified)`, `pm_project_task (unverified)`, `dmn_demand (unverified)`, `pm_portfolio (unverified)`, `fm_cost_plan (unverified)` |
| low | Cloud Provisioning and Governance | Plugin id unverified | plugin | IT Operations Management | `unverified (cmdb_ci_cloud_* classes and cloud catalog item tables)` |
| low | Enterprise Asset Management | Store app, scope unverified | store_app | IT Asset Management | `unverified, see the install pages` |
| low | Field Service Management | com.snc.work_management | plugin | Customer Workflow | `wm_order (unverified)`, `wm_task (unverified)`, `sm_order`, `sm_task` |
| low | GRC: Audit Management | com.sn_audit (store app) | store_app | Governance, Risk and Compliance | `sn_audit_engagement (unverified)`, `sn_audit_task (unverified)` |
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

### GRC: Policy and Compliance Management

- Why: The base of the GRC suite and the usual first GRC app. Controls and policies attach to entities (GRC profiles, backed by the installed grc_profile_dep plugin), and entities map to CMDB classes, so it links to cmdb_ci, users and groups. The dependency plugin does not install the app: com.snc.grc_profile_dep gives only the profile and dependency foundation.
- Links to: `cmdb_ci (via profile entities, unverified)`, `sys_user`, `sys_user_group`, `core_company`, `cmn_department`, `sys_attachment`
- On a PDI: Store app, installed from All > System Applications > All Available Applications. The docs say entitlements are not needed on non-production instances, so a PDI should work (unconfirmed on this instance). Docs: the Dependencies plugin activates automatically when the core app is activated. Content packs (UCF, DORA, AI regulation) are separate store apps.
- Export with: `--prefix sn_compliance_  (also --prefix sn_grc_)`
- Source: https://www.servicenow.com/docs/r/governance-risk-compliance/policy-and-compliance-management/t_ActivateGRCPandC.html
- Source: https://www.servicenow.com/docs/r/governance-risk-compliance/download-grc-first-time.html
- Source: https://www.servicenow.com/docs/r/governance-risk-compliance/activate-entitled-grc-app.html

### GRC: Risk Management

- Why: Risk register on top of the same entity model. sn_risk_risk links to entities, controls, and issues, and to the org tables already curated. Install after Policy and Compliance so controls exist.
- Links to: `sys_user`, `sys_user_group`, `cmn_department`, `cmdb_ci (via entities, unverified)`, `sn_compliance_control`, `task (response tasks, unverified parent)`
- On a PDI: Store app, installed from All > System Applications > All Available Applications. The docs say entitlements are not needed on non-production instances, so a PDI should work (unconfirmed on this instance). Advanced Risk (risk assessment) is a separate store app on top.
- Export with: `--prefix sn_risk_`
- Source: https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/t_ActivateGRCRisk.html
- Source: https://www.servicenow.com/docs/r/governance-risk-compliance/grc-risk-management-workspace/r_TableInsWRisk.html

### Hardware Asset Management Professional

- Why: Extends alm_asset and alm_hardware, which are already curated, with lifecycle, RMA, disposal and refresh workflows and a hardware model library. Very commonly deployed with the CMDB. Shares the sn_itam_common_* order and shipment tables.
- Links to: `alm_asset`, `alm_hardware`, `cmdb_model`, `cmdb_ci_hardware`, `sys_user`, `cmn_location`, `cmn_cost_center`, `core_company`
- On a PDI: Store app, installed from All > System Applications > All Available Applications. The docs say entitlements are not needed on non-production instances, so a PDI should work (unconfirmed on this instance). May also be offered through Product Hub; the docs list Otto for Setup (sn_ia) or Setup Hub (sn_ia_base) as optional entry points. Demo data is included.
- Export with: `--prefix sn_hamp_  (also --prefix sn_itam_common_)`
- Source: https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/installing-ham-app.html
- Source: https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/install-ham.html
- Source: https://www.servicenow.com/docs/r/it-asset-management/hardware-asset-management/installed-with-ham.html

### Security Incident Response

- Why: Second most common security app, and a direct sibling of incident. sn_si_incident extends task, so the task model, task_ci links, journals, approvals and SLAs already curated carry over. The installed com.snc.si_dep is only the dependency plugin. Installing sn_si pulls in the Security Incident Response Workspace and the shared sn_sec_cmn and sn_ti (threat intelligence) tables.
- Links to: `task`, `incident (related records, unverified)`, `sys_user`, `sys_user_group`, `cmdb_ci (affected CIs, table name unverified)`, `sys_journal_field`, `task_sla`, `sysapproval_approver`
- On a PDI: Store app, installed from All > System Applications > All Available Applications. The docs say entitlements are not needed on non-production instances, so a PDI should work (unconfirmed on this instance). Install from the store, then run Security Incident > Analyst Workspace Setup > Setup Assistant (needs sn_secops_setup.admin). Version 13.4.5 and later auto-installs the workspace.
- Export with: `--prefix sn_si_  (also --prefix sn_ti_ and sn_sec_cmn_)`
- Source: https://www.servicenow.com/docs/r/security-management/security-incident-response/install-and-configure-sir.html
- Source: https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html

### Vulnerability Response

- Why: The most widely deployed security app. Every vulnerable item points at a CI, so it ties directly to the CMDB tree already curated, and remediation tasks extend task. The installed dependency plugin com.snc.vul_dep is only a prerequisite: it does not install sn_vul, so the sn_vul_* tables are still absent. Note the docs describe a migration path to Unified Security Exposure Management; versions below v30 stay on classic VR.
- Links to: `cmdb_ci (sn_vul_vulnerable_item.cmdb_ci)`, `task (remediation task, unverified parent)`, `sys_user`, `sys_user_group`, `change_request (sn_vul_action_create_cr flow, unverified link)`, `cmdb_software_instance (unverified)`
- On a PDI: Store app, installed from All > System Applications > All Available Applications. The docs say entitlements are not needed on non-production instances, so a PDI should work (unconfirmed on this instance). Needs the Vulnerability Response Dependencies plugin (already present as com.snc.vul_dep) and benefits from demo data. Third-party scanner integrations (Qualys, Rapid7, Tenable) are separate store apps and are not needed to get the tables.
- Export with: `--prefix sn_vul_`
- Source: https://www.servicenow.com/docs/r/security-management/vulnerability-response/install-and-configure-vr.html
- Source: https://www.servicenow.com/docs/r/security-management/vulnerability-response/installed-with-vr.html
- Source: https://www.servicenow.com/docs/r/security-management/vulnerability-response/cj-vr-setup.html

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

### Configuration Compliance

- Why: Pairs with Vulnerability Response: it records test results for policies and benchmarks against CIs and groups results into remediation tasks. Useful once sn_vul exists, so the CI-to-findings pattern can be shown for both vulnerabilities and misconfigurations.
- Links to: `cmdb_ci (result CI, unverified)`, `sys_user_group`, `change_request (sn_vulc_action_create_cr, unverified)`, `sn_vul_* tables (shared remediation framework)`
- On a PDI: Sold as a separate subscription and depends on Vulnerability Response. Store install on a PDI is probably possible after VR; unknown.
- Export with: `--prefix sn_vulc_`
- Source: https://www.servicenow.com/docs/r/security-management/configuration-compliance/install-and-configure-cc.html
- Source: https://www.servicenow.com/docs/r/security-management/configuration-compliance/installed-with-config-compliance.html

### Customer Service Management

- Why: Case-based service for external customers. sn_customerservice_case extends task, and it adds customer_account and customer_contact next to sys_user and core_company, so it complements the internal ITSM tables. Very popular outside IT.
- Links to: `task`, `sys_user`, `core_company`, `cmdb_ci (case CI, unverified)`, `incident`, `sys_attachment`, `task_sla`
- On a PDI: Subscription product, but the docs say the app includes demo data and pulls dependencies; PDI install is probably possible. Unknown for the full set.
- Export with: `--prefix sn_customerservice_  (also customer_account, customer_contact as extra tables)`
- Source: https://www.servicenow.com/docs/r/customer-service-management/install-csm-with-service-management.html
- Source: https://www.servicenow.com/docs/r/customer-service-management/r_TIWCustomerService.html
- Source: https://www.servicenow.com/docs/r/customer-service-management/customer-data-model.html

### GRC: Third-party Risk Management (formerly Vendor Risk Management)

- Why: Assesses vendors. Engagements and assessments hang off core_company, which is already curated, so it adds a vendor-risk view of companies and their contracts. Unlike the other GRC apps, the dependency plugin must be activated manually before the app.
- Links to: `core_company`, `sn_compliance_control`, `sn_risk_risk`, `sys_user`, `contract_sla (unverified link)`
- On a PDI: Store app, installed from All > System Applications > All Available Applications. The docs say entitlements are not needed on non-production instances, so a PDI should work (unconfirmed on this instance). Also installs the Explicit Roles plugin, which changes role behaviour on the instance. Do this knowingly.
- Export with: `--prefix sn_vdr_  (also --prefix sn_tprm_)`
- Source: https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/tprm-data-model.html
- Source: https://www.servicenow.com/docs/r/governance-risk-compliance/third-party-risk-management/vrm-and-explicit-roles-plugin.html
- Source: https://www.servicenow.com/docs/r/governance-risk-compliance/download-grc-first-time.html

### Service Graph Connectors (Microsoft SCCM, Intune, AWS, Azure)

- Why: These write into the CMDB through the Identification and Reconciliation Engine, so they are the practical way to fill the cmdb_ci tree without Discovery probes. SCCM and Intune target cmdb_ci_computer, cmdb_ci_spkg, cmdb_ci_network_adapter and cmdb_ci_ip_address. AWS and Azure target the cloud classes. They mostly add import staging tables, not new CI classes, so the schema gain is small but the data is valuable.
- Links to: `cmdb_ci_computer`, `cmdb_ci_spkg`, `cmdb_ci_network_adapter`, `cmdb_ci_ip_address`, `cmdb_ci_vm_instance`, `cmdb_software_instance`
- On a PDI: Probably installable from the store, but they need live endpoints (SCCM server, Intune tenant, cloud accounts) to load data. Unknown which are free.
- Export with: `--prefix sn_intune_integrat_  (SCCM, AWS and Azure staging prefixes unverified)`
- Source: https://www.servicenow.com/docs/r/servicenow-platform/service-graph-connectors/cmdb-sgc-available.html
- Source: https://www.servicenow.com/docs/r/servicenow-platform/service-graph-connectors/cmdb-integration-intune.html
- Source: https://www.servicenow.com/docs/r/servicenow-platform/service-graph-connectors/cmdb-sccm-classes.html
- Source: https://www.servicenow.com/docs/r/servicenow-platform/service-graph-connectors/cmdb-integration-aws-sg.html

### Strategic Portfolio Management / PPM Standard

- Why: Project, demand, portfolio and cost plan tables. pm_project extends planned_task, which the reference already has, and demand links to cmdb_ci_business_app and cost centers. Larger than the others.
- Links to: `planned_task`, `task`, `cmdb_ci_business_app`, `cmn_cost_center`, `cmn_department`, `sys_user`
- On a PDI: Plugin, should be installable on a PDI. Strategic Planning and Portfolio Planning are further store add-ons.
- Export with: `--prefix pm_  (and --prefix dmn_)`
- Source: https://www.servicenow.com/docs/r/it-business-management/ppm-collaboration/t_ActivateProjectPortfolioSuiteWithFinancials.html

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

### Field Service Management

- Why: Activates work orders and dependencies. The core tables (sm_order, sm_task) are already in the reference from an earlier pass; the plugin adds scheduling, questionnaires, time recording and mobile. Work orders link to CIs, locations and assets.
- Links to: `task`, `cmdb_ci`, `cmn_location`, `alm_asset`, `sys_user`, `sys_user_group`
- On a PDI: Separate subscription but a plugin, so a PDI install is likely. Related plugins (com.snc.dynamic_scheduling, com.snc.automatic_assignment, com.sn_fsm_mobile) come with it.
- Export with: `--prefix wm_  (and --prefix sm_)`
- Source: https://www.servicenow.com/docs/r/field-service-management/t_ActivateFieldServiceManagement.html

### GRC: Audit Management

- Why: Engagement-based internal audit tied to controls and risks. Smaller footprint than P&C and Risk; the third core GRC app that auto-activates its dependency plugin.
- Links to: `sn_compliance_control`, `sn_risk_risk`, `sys_user`, `sys_user_group`
- On a PDI: Store app, installed from All > System Applications > All Available Applications. The docs say entitlements are not needed on non-production instances, so a PDI should work (unconfirmed on this instance). Table names were not checked in the docs pages read.
- Export with: `--prefix sn_audit_`
- Source: https://www.servicenow.com/docs/r/governance-risk-compliance/audit-management/t_ActivateGRCAudit.html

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
