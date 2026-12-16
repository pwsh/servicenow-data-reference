---
plugin: security-incident-response
title: "Security Incident Response"
plugin_id: "sn_si"
kind: store_app
labels: ["Security Incident Response", "Security Incident Response Workspace", "Threat Intelligence Support Common"]
export: instance-sir-app
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Security Incident Response: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [security-incident-response.md](security-incident-response.md).

## Security Incident Response

55 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_si_alert_sensor` | Security Incident Alert Sensor |  | 7 |  | List of alert sources (security products) referenced by sn_si_incident.alert_sensor. 11 rows on the PDI. |
| `sn_si_approval_entry` | Approval Entry |  | 15 | `capability`→`sn_sec_cmn_capability`, `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `integration`→`sn_sec_core_integration_item`, `task`→[`sn_si_incident`](../tables/sn_si_incident.md) | An approval request raised before an automated response action (capability) runs against a CI for a security incident; states requested, approved, rejected, cancelled. |
| `sn_si_asmt_trigger` | Assessment Configurations | [`sys_metadata`](../tables/sys_metadata.md) | 2 |  |  |
| `sn_si_asmt_trigger_rule` | Assessment Trigger Condition | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `asmt_trigger`→`sn_si_asmt_trigger` |  |
| `sn_si_attack_vector` | Security Incident Attack Vectors |  | 9 |  | List of attack vectors (name, description, active) picked on the incident's attack_vector field. 8 rows on the PDI. |
| `sn_si_audit_log` | Security Incident Audit Log |  | 12 | `logged_by`→[`sys_user`](../tables/sys_user.md), `task`→[`task`](../tables/task.md) | Audit messages per task: type GENERAL, ENRICHMENT or USER_ACTION, action text, inputs, who and when. |
| `sn_si_brand_template` | Branding Template | [`sys_metadata`](../tables/sys_metadata.md) | 10 |  |  |
| `sn_si_calculator` | Security Incident Calculator | `sn_sec_cmn_calculator` | 0 |  | Security incident calculator (extends sn_sec_cmn_calculator): sets incident fields when its condition matches. 8 rows on the PDI. |
| `sn_si_calculator_group` | Security Incident Calculator Group | `sn_sec_cmn_calculator_group` | 0 |  | Group of calculators; groups are evaluated in order and at most one calculator per group applies. 3 rows on the PDI. |
| `sn_si_ci_service_cache` | CI Service Cache |  | 8 | `ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Pre-calculated CI-to-service mapping used to find affected services quickly (sn_si.critical_service.calculator.use_cache). |
| `sn_si_critical_ci_cache` | Critical CI Cache |  | 6 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md) | Pre-calculated list of business-critical CIs used by the critical service calculator. |
| `sn_si_edr_profile` | EDR Profile |  | 12 | `flow_processor`→`sys_hub_flow`, `sys_scope`→`sys_scope` | Configuration of an endpoint detection and response (EDR) integration profile and the flow it runs. |
| `sn_si_edr_runtime_option` | EDR Profile Runtime Option |  | 16 | `edr_profile`→`sn_si_edr_profile` |  |
| `sn_si_enrichment_additional_actions` | Additional Actions | `sn_sec_cmn_enrichment_data_base` | 4 | `capability`→`sn_sec_cmn_capability` |  |
| `sn_si_enrichment_firewall` | Firewall Log | `sn_sec_cmn_enrichment_data_base` | 11 |  |  |
| `sn_si_enrichment_host_details` | Host Details | `sn_sec_cmn_enrichment_data_base` | 16 | `incident`→[`task`](../tables/task.md) | Enrichment results (extends sn_sec_cmn_enrichment_data_base): host details returned by an EDR for a CI; the incident column references task. Sister tables sn_si_enrichment_running_processes, _running_service, _network_statistics, _logged_on_user, _firewall, _malware, _additional_actions and sn_si_get_file hold other result types. |
| `sn_si_enrichment_logged_on_user` | Logged On User | `sn_sec_cmn_enrichment_data_base` | 7 | `incident`→[`task`](../tables/task.md) |  |
| `sn_si_enrichment_malware` | Malware Results | `sn_sec_cmn_enrichment_data_base` | 6 |  |  |
| `sn_si_enrichment_network_statistics` | Network Statistics | `sn_sec_cmn_enrichment_data_base` | 12 |  |  |
| `sn_si_enrichment_running_processes` | Running Processes | `sn_sec_cmn_enrichment_data_base` | 16 |  |  |
| `sn_si_enrichment_running_service` | Running Services | `sn_sec_cmn_enrichment_data_base` | 9 |  |  |
| `sn_si_feed_configuration` | News Feed Configuration |  | 13 |  | Defines what the security incident news feed shows. |
| `sn_si_get_file` | Get File | `sn_sec_cmn_enrichment_data_base` | 4 | `incident`→[`task`](../tables/task.md) |  |
| [`sn_si_incident`](../tables/sn_si_incident.md) | Security Incident | [`sm_order`](../tables/sm_order.md) | 53 | `affected_user`→[`sys_user`](../tables/sys_user.md), `alert_sensor`→`sn_si_alert_sensor`, `allowed_groups`→[`sys_user_group`](../tables/sys_user_group.md), `allowed_members`→[`sys_user`](../tables/sys_user.md), `attack_vector`→`sn_si_attack_vector`, `change_request`→[`change_request`](../tables/change_request.md), `department`→[`cmn_department`](../tables/cmn_department.md), `incident`→[`incident`](../tables/incident.md), `integration_source`→`sn_sec_core_integration_item`, `new_pir_respondents`→[`sys_user`](../tables/sys_user.md), `parent_security_incident`→[`sn_si_incident`](../tables/sn_si_incident.md), `phish_email`→`sn_si_phishing_email`, `pir_respondents`→[`sys_user`](../tables/sys_user.md), `problem`→[`problem`](../tables/problem.md), `security_incident_self`→[`sn_si_incident`](../tables/sn_si_incident.md), `security_tags`→`sn_sec_cmn_security_tag`, `special_access_read`→[`sys_user`](../tables/sys_user.md), `special_access_write`→[`sys_user`](../tables/sys_user.md), `vulnerability`→[`sn_vul_entry`](../tables/sn_vul_entry.md) | One security incident: a suspected or confirmed security event that the security team triages, analyses, contains, eradicates, recovers from and reviews. |
| `sn_si_incident_import` | Security Incident Import | `sys_import_set_row` | 47 |  | Import set table (extends sys_import_set_row) that integrations write to through REST; a transform map turns rows into security incidents and matches CIs by sys_id, name, FQDN or IP. |
| `sn_si_incident_template` | Security Incident Template | `cmdb_serviceorder_product_model` | 0 |  | Security incident template (extends cmdb_serviceorder_product_model), used by catalog items to create pre-filled incidents. 40 rows on the PDI. |
| `sn_si_isolate_host_entry` | Isolate Host Entries |  | 17 | `ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `source`→`sn_sec_core_integration_item`, `source_task_id`→[`sn_si_incident`](../tables/sn_si_incident.md) | Request to isolate (or release) a host through an EDR integration: CI, vendor, status (Pending, Isolating, Isolated, Failed, Rejected, Removed) and the security incident. |
| `sn_si_license_administration` | License Administration |  | 10 |  |  |
| `sn_si_m2m_incident_customerservice_case` | Security Incident Related Customer Service Case |  | 8 | `sn_customerservice_case`→[`sn_customerservice_case`](../tables/sn_customerservice_case.md), `sn_si_incident`→[`sn_si_incident`](../tables/sn_si_incident.md) | Links a security incident to a customer service case (needs Customer Service Management). |
| `sn_si_m2m_incident_email_search` | Security Incident Email Search |  | 8 | `sn_sec_cmn_email_search`→`sn_sec_cmn_email_search`, `sn_si_incident`→[`sn_si_incident`](../tables/sn_si_incident.md) | Links a security incident to an email search (sn_sec_cmn_email_search) run for it, for example to find copies of a phishing email. |
| `sn_si_m2m_incident_enrichment` | Security Incident Related Enrichment Data |  | 8 | `sn_sec_cmn_enrichment`→`sn_sec_cmn_enrichment`, `sn_si_incident`→[`sn_si_incident`](../tables/sn_si_incident.md) | Links a security incident to enrichment data records (sn_sec_cmn_enrichment). |
| `sn_si_m2m_related_change_request` | Related Change Request |  | 8 | `change_request`→[`change_request`](../tables/change_request.md), `security_incident`→[`sn_si_incident`](../tables/sn_si_incident.md) | Many-to-many link between a security incident and a change request (security_incident, change_request). |
| `sn_si_m2m_related_incident` | Related Incident |  | 8 | `incident`→[`incident`](../tables/incident.md), `security_incident`→[`sn_si_incident`](../tables/sn_si_incident.md) | Many-to-many link between a security incident and an ITSM incident (security_incident, incident). |
| `sn_si_m2m_related_problem` | Related Problem |  | 8 | `problem`→[`problem`](../tables/problem.md), `security_incident`→[`sn_si_incident`](../tables/sn_si_incident.md) | Many-to-many link between a security incident and a problem (security_incident, problem). |
| [`sn_si_m2m_task_affected_user`](../tables/sn_si_m2m_task_affected_user.md) | Task Affected User |  | 13 | `task`→[`task`](../tables/task.md), `user`→[`sys_user`](../tables/sys_user.md) | Link table listing the users affected by a security incident or response task, with phishing-specific flags (received the email, clicked). |
| `sn_si_phishing_email` | Security Incident Phishing Email |  | 21 | `matched_rule`→`sn_sec_cmn_email_action`, `reported_by`→[`sys_user`](../tables/sys_user.md), `security_incident`→[`sn_si_incident`](../tables/sn_si_incident.md) | One email reported as phishing: sender, recipients, subject, body, extracted observables, matched ingestion rule, reporter and the security incident it became. States 5 Draft, 10 New, 15 Processed. |
| `sn_si_phishing_email_deny_audit` | Phishing Email Deny Rule Audit |  | 9 | `email_id`→`sys_email`, `rule_id`→`sn_sec_cmn_email_action` | Audit row for a reported email rejected by a deny rule (rule_id, email_id). |
| `sn_si_phishing_email_header` | Phishing Email Header |  | 9 | `phishing_email`→`sn_si_phishing_email` | One header key/value pair of a reported phishing email. |
| `sn_si_pir_condition` | Post Incident Review Assignment Rule |  | 12 | `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `users`→[`sys_user`](../tables/sys_user.md) | Post-incident review assignment rule: picks the users or group asked to answer the review survey when an incident closes. |
| `sn_si_process_definition` | Security Incident Process Definition | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  | Configuration of a security incident process flow (states and transitions shown to analysts). The selector table picks which definition applies. |
| `sn_si_process_definition_selector` | Security Incident Process Definition Selector | [`sys_metadata`](../tables/sys_metadata.md) | 2 | `process`→`sn_si_process_definition` |  |
| `sn_si_report_config_rule` | Report Configurations | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `primary_report_template`→`sn_si_report_template`, `secondary_report_templates`→`sn_si_report_template` |  |
| `sn_si_report_instance` | Security Incident Report Instance |  | 14 | `report_template`→`sn_si_report_template`, `security_incident`→[`sn_si_incident`](../tables/sn_si_incident.md) | A generated report for one security incident from a report template. |
| `sn_si_report_template` | Report Template | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `branding_info`→`sn_si_brand_template` | Report template for security incident reports (sections, branding through sn_si_brand_template). |
| `sn_si_report_timeline_configuration` | Report Timeline Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 7 |  |  |
| `sn_si_request` | Security Request | [`task`](../tables/task.md) | 1 |  | Security Request, extends task. A lower-priority inbound security request (for example a new badge or a lookup); states 1 Draft, 16 Assigned, 3 Closed; can be converted to a security incident. |
| `sn_si_runbook_document` | Runbook Document |  | 13 | `filter_group`→`sn_sec_cmn_filter_group`, `kb_article`→[`kb_knowledge`](../tables/kb_knowledge.md), `kb_knowledge_base`→[`kb_knowledge_base`](../tables/kb_knowledge_base.md) | Shows a knowledge article as runbook guidance on security incidents or response tasks that match a condition or filter group. |
| `sn_si_scan_request` | Security Scan Request | `sn_si_request` | 13 |  | Security Scan Request, extends sn_si_request. A threat lookup or vulnerability scan request listing IPs, URLs and hashes to check; the source record is a document_id (source_table, source_id). |
| `sn_si_severity_calculator` | Severity Calculator | [`sys_metadata`](../tables/sys_metadata.md) | 16 | `sys_overrides`→`risk_conditions` | Rule that sets severity, impact, priority and risk on a security incident when its condition matches; first match by order wins. |
| [`sn_si_task`](../tables/sn_si_task.md) | Security Incident Response Task | [`sm_task`](../tables/sm_task.md) | 7 | `affected_user`→[`sys_user`](../tables/sys_user.md), `flow_context_id`→`sys_flow_context`, `security_tags`→`sn_sec_cmn_security_tag` | A security incident response task: one piece of work done for a security incident (for example isolate a host, reset a password, collect evidence), assignable to security staff or to other departments. |
| `sn_si_task_template` | Security Incident Response Task Template | `cmdb_servicetask_product_model` | 0 |  | Response task template (extends cmdb_servicetask_product_model), used to create sets of response tasks for a kind of incident. |
| `sn_si_template_script` | Template Script | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `sn_si_unmatched_user` | Security Incident Unmatched User |  | 8 | `security_incident`→[`sn_si_incident`](../tables/sn_si_incident.md) | An affected person that could not be matched to a sys_user row, kept as text against the security incident. |
| `sn_si_user_associated_observables` | User Associated Observables |  | 11 | `affected_user`→[`sn_si_m2m_task_affected_user`](../tables/sn_si_m2m_task_affected_user.md), `email_sighting_search`→`sn_sec_cmn_email_search_result_entry`, `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `observable_sighting_search`→`sn_ti_sighting_details` | Which affected user (row of sn_si_m2m_task_affected_user) interacted with which observable and when, from email or sighting searches. |
| `sn_si_wf_activity_outcome_evaluator` | Template Workflow Activity Outcome Evaluator |  | 10 | `capability`→`sn_sec_cmn_integration_capability` | Maps an integration capability to a script that sets a response task's outcome automatically. |

## Security Incident Response Workspace

16 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_si_aw_admin_event_config` | Admin Event Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 16 |  |  |
| `sn_si_aw_admin_event_popover_field` | Admin Event Popover Field | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `admin_event_config`→`sn_si_aw_admin_event_config` |  |
| `sn_si_aw_bulk_close_review_si` | Bulk Close Review SI |  | 8 |  |  |
| `sn_si_aw_conference_config` | Conference Call Config |  | 13 | `default_groups`→[`sys_user_group`](../tables/sys_user_group.md), `default_users`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_si_aw_entry_point_associated_list_group` | Entry Point Associated List Group | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |
| `sn_si_aw_entry_point_associated_rel_list_config` | Associated List Config | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `entry_point_associated_list_group`→`sn_si_aw_entry_point_associated_list_group`, `entry_point_config`→`sn_si_aw_entry_point_config` |  |
| `sn_si_aw_entry_point_config` | Entry Point List Config | [`sys_metadata`](../tables/sys_metadata.md) | 7 |  |  |
| `sn_si_aw_flow_to_process_result` | Generate Process Result |  | 12 | `backup_flow`→`sys_hub_flow`, `flow`→`sys_hub_flow`, `process`→`sys_pd_process_definition` |  |
| `sn_si_aw_nodemap_config` | Relationship Graph Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 11 |  | Relationship graph settings: which related tables appear as nodes in the workspace graph. |
| `sn_si_aw_nodemap_saved_view` | Node Map Saved View |  | 10 | `security_incident`→[`task`](../tables/task.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_si_aw_quick_filters` | Quick Filters |  | 14 |  | SIR Workspace quick filters for incident and task lists. |
| `sn_si_aw_quick_link` | Quick Link |  | 10 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_si_aw_st_affected_user` | Affected User |  | 4 | `task`→[`task`](../tables/task.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_si_aw_st_child_si` | Child Security Incident |  | 4 | `parent_security_incident`→[`sn_si_incident`](../tables/sn_si_incident.md), `task`→[`task`](../tables/task.md) | Workspace helper table listing child security incidents for the related list (parent_security_incident, task, state). |
| `sn_si_aw_st_similar_si` | Similar Security Incident |  | 4 | `parent_task`→[`task`](../tables/task.md), `task`→[`task`](../tables/task.md) | Workspace helper table listing similar security incidents (sharing observables) for a parent task. |
| `sn_si_aw_user_preferences` | User Preferences |  | 9 | `user`→[`sys_user`](../tables/sys_user.md) |  |

## Threat Intelligence Support Common

146 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_ti_alert_rules_mitre_attack_technique_mapping` | Detection Rules - MITRE ATT&CK Mapping |  | 20 | `alert_sensor`→`sn_si_alert_sensor`, `tactic`→`sn_ti_stix2_kill_chain_phase`, `technique`→`sn_ti_stix2_attack_pattern`, `techniques`→`sn_ti_stix2_attack_pattern` |  |
| `sn_ti_attachment` | Secured Attachment |  | 12 | `attachment`→[`sys_attachment`](../tables/sys_attachment.md) | Secured attachment holding a suspicious file for a file observable; access needs sn_ti.malicious_attachment_access. |
| `sn_ti_attack_mechanism` | Attack Mechanism |  | 13 | `parent`→`sn_ti_attack_mechanism` |  |
| `sn_ti_attack_mode` | Attack Mode/Method |  | 19 | `attack_mechanism`→`sn_ti_attack_mechanism`, `intended_effect`→`sn_ti_intended_effect`, `malware_type`→`sn_ti_malware_type`, `security_tags`→`sn_sec_cmn_security_tag`, `source`→`sn_ti_source`, `threat_actor_type`→`sn_ti_threat_actor_type` |  |
| `sn_ti_attack_vit_count` | Technique - VIT Count |  | 10 | `technique`→`sn_ti_stix2_attack_pattern` |  |
| `sn_ti_cap_execution_sandbox_config` | Capability associated Sandbox Configuration |  | 9 | `capability_execution`→`sn_sec_cmn_capability_execution`, `sandbox_configuration`→`sn_ti_sandbox_configuration` |  |
| `sn_ti_case` | Security Case | [`task`](../tables/task.md) | 4 | `security_tags`→`sn_sec_cmn_security_tag` | Security Case, extends task. Groups incidents, observables and tasks for deeper threat analysis; case_type campaign (default), adversary or tag; rating 1 Critical to 4 Low. |
| `sn_ti_case_ioc` | Security Case IoC |  | 12 | `sn_ti_case`→`sn_ti_case` | An IoC attached to a security case: document_id to the IoC record plus value, type and rating. |
| `sn_ti_case_relationship_exclusion` | Security Case Relationship Exclusion |  | 10 | `sn_ti_case`→`sn_ti_case` |  |
| `sn_ti_cve_vit_computation_details` | CVE VIT Computation Details |  | 6 |  |  |
| `sn_ti_cve_vul_count` | CVE-VIT Count |  | 8 | `cve`→[`sn_vul_nvd_entry`](../tables/sn_vul_nvd_entry.md) |  |
| `sn_ti_defend_artifact` | Defend Artifact |  | 10 |  |  |
| `sn_ti_defend_tactic` | Defend Tactic |  | 10 |  |  |
| `sn_ti_defend_technique` | Defend Technique |  | 16 | `defend_tactic`→`sn_ti_defend_tactic`, `parent_defend_technique`→`sn_ti_defend_technique` |  |
| `sn_ti_discovery_method` | Discovery Method |  | 10 |  |  |
| `sn_ti_feed` | Feed |  | 11 |  |  |
| `sn_ti_indicator` | Indicator of Compromise |  | 21 | `created_by_ref`→`sn_ti_stix2_identity`, `security_tags`→`sn_sec_cmn_security_tag` | Indicator of Compromise: a STIX-style pattern (pattern, pattern_type) with title, first/last seen, counts and active/revoked flags. Linked to observables through sn_ti_m2m_observable_indicator and to tasks through sn_ti_m2m_task_indicator. |
| `sn_ti_indicator_metadata` | Indicator of Compromise Metadata |  | 9 | `indicator`→`sn_ti_indicator` |  |
| `sn_ti_indicator_type` | Indicator Type |  | 11 |  |  |
| `sn_ti_intended_effect` | Intended Effect |  | 10 |  |  |
| `sn_ti_ip_result` | IP Lookup Result |  | 11 | `scan`→`sn_ti_scan` |  |
| `sn_ti_lookup_result` | Threat Lookup Result | `sn_sec_cmn_enrichment_data_base` | 10 | `mitre_technique`→`sn_ti_stix2_attack_pattern`, `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md) | One threat lookup result for an observable from one engine (finding, result, source engine, first found, MITRE techniques). Extends sn_sec_cmn_enrichment_data_base. |
| `sn_ti_m2m_attack_mode_attack_mode` | Related Attack Mode/Method |  | 9 | `child`→`sn_ti_attack_mode`, `parent`→`sn_ti_attack_mode` |  |
| `sn_ti_m2m_case_task` | Security Case Related Task |  | 8 | `sn_ti_case`→`sn_ti_case`, `task`→[`task`](../tables/task.md) | Links a security case to tasks (security incidents and others). |
| `sn_ti_m2m_defend_attack_technique` | Defend ATTACK Technique |  | 9 | `attack_tactic`→`sn_ti_stix2_kill_chain_phase`, `attack_technique`→`sn_ti_stix2_attack_pattern`, `defend_technique`→`sn_ti_defend_technique` |  |
| `sn_ti_m2m_defend_technique_artifact` | Defend Technique Artifact |  | 10 | `defend_artifact`→`sn_ti_defend_artifact`, `defend_technique`→`sn_ti_defend_technique` |  |
| `sn_ti_m2m_ind_type_obs_type` | Supported Observable Types |  | 8 | `indicator_type`→`sn_ti_indicator_type`, `observable_type`→`sn_ti_observable_type` |  |
| `sn_ti_m2m_indicator_attack_mode` | Indicator Attack Mode/Method |  | 9 | `attack_mode`→`sn_ti_attack_mode`, `indicator`→`sn_ti_indicator` |  |
| `sn_ti_m2m_indicator_indicator_type` | Associated Indicator Types |  | 8 | `indicator`→`sn_ti_indicator`, `type`→`sn_ti_indicator_type` |  |
| `sn_ti_m2m_indicator_source` | Indicator Source |  | 11 | `indicator`→`sn_ti_indicator`, `source`→`sn_ti_source` |  |
| `sn_ti_m2m_observable_indicator` | Observable Indicator |  | 9 | `indicator`→`sn_ti_indicator`, `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md) | Links an observable to an indicator of compromise. |
| `sn_ti_m2m_observables` | Related Observables |  | 8 | `child`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `parent`→[`sn_ti_observable`](../tables/sn_ti_observable.md) | Parent/child link between observables (compositions and related observables). |
| `sn_ti_m2m_sighting_ci` | Sighting Configuration Items |  | 8 | `configuration_item`→[`cmdb_ci`](../tables/cmdb_ci.md), `sighting`→`sn_ti_sighting` | Links a sighting to the CMDB CIs on which the observable was seen (configuration_item). |
| `sn_ti_m2m_task_attack_mode` | Task Attack Mode/Method |  | 8 | `attack_mode`→`sn_ti_attack_mode`, `task`→[`task`](../tables/task.md) | Links a task to an attack mode or method (sn_ti_attack_mode). |
| `sn_ti_m2m_task_defend_technique` | Related Defend Technique |  | 10 | `defend_technique`→`sn_ti_defend_technique`, `task`→[`sn_si_incident`](../tables/sn_si_incident.md) | Links a security incident to a MITRE D3FEND defensive technique. |
| `sn_ti_m2m_task_indicator` | Task Indicator |  | 8 | `indicator`→`sn_ti_indicator`, `task`→[`task`](../tables/task.md) | Links a task to an indicator of compromise. |
| `sn_ti_m2m_task_intrusion_set` | Associated Intrusion Set |  | 8 | `intrusion_set`→`sn_ti_stix2_intrusion_set`, `task`→[`task`](../tables/task.md) | Links a task to a STIX intrusion set. |
| [`sn_ti_m2m_task_observable`](../tables/sn_ti_m2m_task_observable.md) | Task Observable |  | 10 | `context`→`sn_ti_observable_context_type`, `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `task`→[`task`](../tables/task.md) | Link table between a task (usually a security incident, also response tasks and security cases) and an observable, with the role (context) the observable plays in that task. |
| `sn_ti_m2m_task_sighting` | Task Sighting |  | 8 | `sighting`→`sn_ti_sighting`, `task`→[`task`](../tables/task.md) | Links a task (security incident) to a sighting. |
| `sn_ti_m2m_task_threat_actor` | Associated Threat Actor |  | 8 | `task`→[`task`](../tables/task.md), `threat_actor`→`sn_ti_stix2_threat_actor` | Links a task to a STIX threat actor. |
| `sn_ti_malware_type` | Malware type |  | 10 |  |  |
| `sn_ti_mitre_att_ck_data_component` | MITRE ATT&CK Data Component | `sn_ti_stix2_object` | 5 | `data_source`→`sn_ti_mitre_att_ck_data_source` |  |
| `sn_ti_mitre_att_ck_data_source` | MITRE ATT&CK Data Source | `sn_ti_stix2_object` | 5 |  |  |
| `sn_ti_mitre_collection_import_queue` | MITRE Collection Import Queue |  | 15 | `import_set`→`sys_import_set`, `integration_process`→`sn_sec_cmn_integration_process`, `mitre_collection`→`sn_ti_taxii_collection` |  |
| `sn_ti_mitre_collection_import_staging` | MITRE Collection Import Staging | `sys_import_set_row` | 2 |  |  |
| `sn_ti_mitre_control_mapping` | MITRE ATT&CK Data Source Mapping |  | 14 | `alert_sensor`→`sn_si_alert_sensor`, `attack`→`sn_ti_stix2_attack_pattern`, `data_source`→`sn_ti_mitre_data_source`, `kill_chain_phase`→`sn_ti_stix2_kill_chain_phase`, `source`→`sn_sec_cmn_integration` |  |
| `sn_ti_mitre_coverage_definition` | MITRE ATT&CK Technique Detection Coverage Definition |  | 10 |  |  |
| `sn_ti_mitre_coverage_mapping` | MITRE ATT&CK Technique Detection Coverage Mapping |  | 10 | `coverage_def`→`sn_ti_mitre_coverage_definition`, `source`→`sn_sec_cmn_integration`, `technique`→`sn_ti_stix2_attack_pattern` | Which MITRE ATT&CK techniques a detection source covers, for coverage heat maps. |
| `sn_ti_mitre_data_component_mapping` | MITRE ATT&CK Data Source/Data Component Mapping |  | 15 | `alert_sensor`→`sn_si_alert_sensor`, `attack`→`sn_ti_stix2_attack_pattern`, `data_component`→`sn_ti_mitre_att_ck_data_component`, `data_source`→`sn_ti_mitre_att_ck_data_source`, `kill_chain_phase`→`sn_ti_stix2_kill_chain_phase`, `source`→`sn_ti_taxii_collection` |  |
| `sn_ti_mitre_data_source` | MITRE ATT&CK Data Source |  | 10 |  |  |
| `sn_ti_mitre_mitigation_coverage_calculator` | MITRE ATT&CK Technique Mitigation Coverage Calculator |  | 9 |  |  |
| `sn_ti_mitre_mitigation_coverage_definition` | MITRE ATT&CK Technique Mitigation Coverage Definition |  | 12 |  |  |
| `sn_ti_mitre_mitigation_coverage_mapping` | MITRE ATT&CK Technique Mitigation Coverage Mapping |  | 19 | `coverage_def`→`sn_ti_mitre_mitigation_coverage_definition`, `mitigation`→`sn_ti_stix2_course_of_action`, `source`→`sn_ti_taxii_collection`, `technique`→`sn_ti_stix2_attack_pattern` |  |
| `sn_ti_mitre_platform` | MITRE ATT&CK Platform |  | 7 |  |  |
| `sn_ti_mitre_tech_extraction_rule` | MITRE ATT&CK Technique Extraction Rule |  | 22 | `import_field`→[`sys_dictionary`](../tables/sys_dictionary.md), `import_table`→[`sys_db_object`](../tables/sys_db_object.md) |  |
| `sn_ti_mitre_view_profile` | MITRE ATT&CK Navigator View Profile |  | 11 | `default_custom_view`→[`sys_attachment`](../tables/sys_attachment.md), `mitre_collection`→`sn_ti_taxii_collection`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| [`sn_ti_observable`](../tables/sn_ti_observable.md) | Observable |  | 28 | `malicious_attachment`→`sn_ti_attachment`, `security_tags`→`sn_sec_cmn_security_tag`, `type`→`sn_ti_observable_type`, `type_category`→`sn_ti_observable_type_category` | One observable (indicator value): an IP address, domain, URL, file hash, email address or other artifact seen in an attack. |
| `sn_ti_observable_audit` | Observable Audit |  | 12 | `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md) |  |
| `sn_ti_observable_context_type` | Observable Context Type |  | 11 |  | Roles an observable can play in a task (for example source or destination); referenced by sn_ti_m2m_task_observable.context. 3 rows on the PDI. |
| `sn_ti_observable_enrichment_result` | Observable Enrichment Result | `sn_sec_cmn_enrichment_data_base` | 2 | `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md) |  |
| `sn_ti_observable_extracted_extension` | Observable Extracted Extension |  | 9 |  |  |
| `sn_ti_observable_outofthebox_pattern` | Observable OutOfTheBox Pattern |  | 9 | `targetted_observable_type`→`sn_ti_observable_type` |  |
| `sn_ti_observable_source` | Observable Source |  | 9 | `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `source`→`sn_ti_source` |  |
| `sn_ti_observable_type` | Observable Type |  | 14 | `type_category`→`sn_ti_observable_type_category` | Observable types (name, value, category, validation script, precedence window). 40 rows on the PDI. |
| `sn_ti_observable_type_category` | Observable Type Category |  | 9 |  | Categories of observable types. 6 rows on the PDI. |
| `sn_ti_rate_limit` | Rate Limit | `sn_sec_cmn_rate_limit` | 0 |  |  |
| `sn_ti_sandbox_configuration` | Sandbox Configuration |  | 11 | `cap_implementation`→`sn_sec_cmn_capability_implementation` |  |
| `sn_ti_sandbox_runtime_option` | Sandbox Runtime Option |  | 14 | `sandbox_configuration`→`sn_ti_sandbox_configuration` |  |
| `sn_ti_sandbox_submission_results` | Sandbox Submission Results |  | 15 | `sandbox_configuration`→`sn_ti_sandbox_configuration`, `task_observable`→[`sn_ti_m2m_task_observable`](../tables/sn_ti_m2m_task_observable.md) |  |
| `sn_ti_scan` | Lookup | `sn_sec_cmn_scan` | 9 | `sys_attachment`→[`sys_attachment`](../tables/sys_attachment.md), `type`→`sn_ti_scan_type` | A threat lookup run (extends sn_sec_cmn_scan): value or attachment to check, type, result pending/passed/failed/timeout/unknown. |
| `sn_ti_scan_q_entry` | Lookup Queue Entry | `sn_sec_cmn_scan_q_entry` | 0 |  |  |
| `sn_ti_scan_result` | Lookup Result |  | 11 | `scan`→`sn_ti_scan` |  |
| `sn_ti_scan_type` | Lookup Type | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `default_scanner`→`sn_ti_supported_scan_type` |  |
| `sn_ti_scanner` | Lookup Source | `sn_sec_cmn_scanner` | 0 |  |  |
| `sn_ti_scanner_rate_limit` | Source Rate Limit | `sn_sec_cmn_scanner_rate_limit` | 0 |  |  |
| `sn_ti_sighting` | Sighting |  | 18 | `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `sighting_search_detail`→`sn_ti_sighting_search_detail` | A sighting: how often an observable was seen, from which source, with the search query and unmatched hosts; is_local separates own-environment sightings from shared ones. |
| `sn_ti_sighting_details` | Sighting Details |  | 19 | `sighting`→`sn_ti_sighting` |  |
| `sn_ti_sighting_search` | Sightings Search Result |  | 16 | `task`→[`task`](../tables/task.md) | One sightings search run for a task over a date range, with internal/external sighting and matched-CI counts. |
| `sn_ti_sighting_search_detail` | Sightings Search Detail |  | 12 | `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `sighting_search`→`sn_ti_sighting_search` |  |
| `sn_ti_sightings_inv_canvas` | Sighting Search Data |  | 17 | `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `sighting_search`→`sn_ti_sighting_search`, `sighting_search_detail`→`sn_ti_sighting_search_detail`, `task`→[`task`](../tables/task.md) |  |
| `sn_ti_source` | Threat Intelligence Source | `sn_sec_cmn_rest_integration` | 7 | `sn_ti_attack_mode`→`sn_ti_attack_mode`, `sn_ti_indicator`→`sn_ti_indicator`, `sn_ti_indicator_type`→`sn_ti_indicator_type`, `sn_ti_observable_type`→`sn_ti_observable_type` | Threat intelligence source (extends sn_sec_cmn_rest_integration). TAXII collections (sn_ti_taxii_collection) extend it. |
| `sn_ti_stix2_attack_motivation` | Attack Motivation |  | 9 |  |  |
| `sn_ti_stix2_attack_pattern` | Attack Pattern | `sn_ti_stix2_object` | 24 | `data_component`→`sn_ti_mitre_att_ck_data_component`, `x_mitre_data_source`→`sn_ti_mitre_data_source`, `x_mitre_platforms`→`sn_ti_mitre_platform` | STIX attack pattern; holds the MITRE ATT&CK techniques (with data sources, platforms, data components). |
| `sn_ti_stix2_campaign` | Campaign | `sn_ti_stix2_object` | 6 |  |  |
| `sn_ti_stix2_course_of_action` | Course of Action | `sn_ti_stix2_object` | 4 |  |  |
| `sn_ti_stix2_external_reference` | External Reference |  | 14 | `object`→`sn_ti_stix2_object`, `threat_source`→`sn_sec_cmn_integration` |  |
| `sn_ti_stix2_identity` | Identity | `sn_ti_stix2_object` | 6 |  |  |
| `sn_ti_stix2_indicator_external_reference` | Indicator External Reference |  | 14 | `indicator`→`sn_ti_indicator`, `threat_source`→`sn_sec_cmn_integration` |  |
| `sn_ti_stix2_indicator_sighting` | Indicator Sighting | `sn_ti_stix2_sighting` | 1 | `sighting_of`→`sn_ti_indicator` |  |
| `sn_ti_stix2_infrastructure` | Infrastructure | `sn_ti_stix2_object` | 5 |  |  |
| `sn_ti_stix2_infrastructure_type` | Infrastructure Type |  | 11 |  |  |
| `sn_ti_stix2_intrusion_set` | Intrusion Set | `sn_ti_stix2_object` | 8 | `primary_motivation`→`sn_ti_stix2_attack_motivation` |  |
| `sn_ti_stix2_kill_chain` | KIll Chain |  | 9 |  |  |
| `sn_ti_stix2_kill_chain_phase` | Kill Chain Phase |  | 20 | `kill_chain`→`sn_ti_stix2_kill_chain`, `matrix`→`sn_ti_stix2_matrix`, `source`→`sn_sec_cmn_integration` | Kill chain phases, including the MITRE ATT&CK tactics. |
| `sn_ti_stix2_location` | Location | `sn_ti_stix2_object` | 11 |  |  |
| `sn_ti_stix2_m2m_attack_nvd` | Related CVE |  | 9 | `attack`→`sn_ti_stix2_attack_pattern`, `cve`→[`sn_vul_nvd_entry`](../tables/sn_vul_nvd_entry.md) |  |
| `sn_ti_stix2_m2m_case_attack` | Related Attack Pattern |  | 11 | `attack`→`sn_ti_stix2_attack_pattern`, `case`→`sn_ti_case`, `tactic`→`sn_ti_stix2_kill_chain_phase` |  |
| `sn_ti_stix2_m2m_incident_attack` | Related Attack Pattern |  | 11 | `attack`→`sn_ti_stix2_attack_pattern`, `incident`→[`sn_si_incident`](../tables/sn_si_incident.md), `tactic`→`sn_ti_stix2_kill_chain_phase` | Links a security incident to MITRE ATT&CK attack patterns (technique) and tactics (kill chain phase). |
| `sn_ti_stix2_m2m_indicator_kill_chain_phase` | Associated Kill Chain Phase |  | 8 | `indicator`→`sn_ti_indicator`, `kill_chain_phase`→`sn_ti_stix2_kill_chain_phase` |  |
| `sn_ti_stix2_m2m_infra_type` | Associated Infrastructure Type |  | 8 | `infrastructure`→`sn_ti_stix2_infrastructure`, `infrastructure_type`→`sn_ti_stix2_infrastructure_type` |  |
| `sn_ti_stix2_m2m_lookup_attack` | Related Attack Pattern |  | 11 | `attack`→`sn_ti_stix2_attack_pattern`, `lookup`→`sn_ti_lookup_result`, `tactic`→`sn_ti_stix2_kill_chain_phase` |  |
| `sn_ti_stix2_m2m_malware_analysis_observable` | Reported Observable |  | 8 | `malware_analysis`→`sn_ti_stix2_malware_analysis`, `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md) |  |
| `sn_ti_stix2_m2m_malware_analysis_sw` | Installed software |  | 8 | `malware_analysis`→`sn_ti_stix2_malware_analysis`, `software`→[`sn_ti_observable`](../tables/sn_ti_observable.md) |  |
| `sn_ti_stix2_m2m_malware_capability` | Associated Malware Capabilty |  | 8 | `capability`→`sn_ti_stix2_malware_capability`, `malware`→`sn_ti_stix2_malware` |  |
| `sn_ti_stix2_m2m_malware_malware_type` | Associated Malware Type |  | 8 | `malware`→`sn_ti_stix2_malware`, `malware_type`→`sn_ti_malware_type` |  |
| `sn_ti_stix2_m2m_malware_observable` | Associated Observable |  | 8 | `malware`→`sn_ti_stix2_malware`, `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md) |  |
| `sn_ti_stix2_m2m_malware_operating_system` | Malware Operating System |  | 8 | `malware`→`sn_ti_stix2_malware`, `operating_system`→[`sn_ti_observable`](../tables/sn_ti_observable.md) |  |
| `sn_ti_stix2_m2m_object` | Object-Object Relationship | `sn_ti_stix2_object` | 8 | `source_ref`→`sn_ti_stix2_object`, `target_ref`→`sn_ti_stix2_object` |  |
| `sn_ti_stix2_m2m_object_attack_motivation` | Associated Attack Motivation |  | 8 | `attack_motivation`→`sn_ti_stix2_attack_motivation`, `object`→`sn_ti_stix2_object` |  |
| `sn_ti_stix2_m2m_object_indicator` | Object-Indicator Relationship | `sn_ti_stix2_object` | 6 | `indicator`→`sn_ti_indicator`, `object`→`sn_ti_stix2_object` |  |
| `sn_ti_stix2_m2m_object_kill_chain_phase` | Associated Kill Chain Phase |  | 8 | `kill_chain_phase`→`sn_ti_stix2_kill_chain_phase`, `object`→`sn_ti_stix2_object` |  |
| `sn_ti_stix2_m2m_object_observable` | Object-Observable Relationship | `sn_ti_stix2_object` | 6 | `object`→`sn_ti_stix2_object`, `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md) |  |
| `sn_ti_stix2_m2m_observable_attack` | Related Attack Pattern |  | 11 | `attack`→`sn_ti_stix2_attack_pattern`, `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `tactic`→`sn_ti_stix2_kill_chain_phase` |  |
| `sn_ti_stix2_m2m_observed_data_observable` | Associated Observable |  | 8 | `observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `observed_data`→`sn_ti_stix2_observed_data` |  |
| `sn_ti_stix2_m2m_report_report_type` | Associated Report Type |  | 8 | `report`→`sn_ti_stix2_threat_report`, `report_type`→`sn_ti_stix2_report_type` |  |
| `sn_ti_stix2_m2m_sighting_identity` | Identity Sighting |  | 8 | `identity`→`sn_ti_stix2_identity`, `sighting`→`sn_ti_stix2_sighting` |  |
| `sn_ti_stix2_m2m_sighting_observed_data` | Observed Data Sighting |  | 8 | `observed_data`→`sn_ti_stix2_observed_data`, `sighting`→`sn_ti_stix2_sighting` |  |
| `sn_ti_stix2_m2m_task_attack_pattern` | Task Attack Pattern |  | 8 | `attack_pattern`→`sn_ti_stix2_attack_pattern`, `task`→[`task`](../tables/task.md) |  |
| `sn_ti_stix2_m2m_threat_actor_threat_actor_role` | Associated Threat Actor Role |  | 8 | `threat_actor`→`sn_ti_stix2_threat_actor`, `threat_actor_role`→`sn_ti_stix2_threat_actor_role` |  |
| `sn_ti_stix2_m2m_threat_actor_threat_actor_type` | Associated Threat Actor Type |  | 8 | `threat_actor`→`sn_ti_stix2_threat_actor`, `threat_actor_type`→`sn_ti_threat_actor_type` |  |
| `sn_ti_stix2_m2m_tool_tool_type` | Associated Tool Type |  | 8 | `tool`→`sn_ti_stix2_tool`, `tool_type`→`sn_ti_stix2_tool_type` |  |
| `sn_ti_stix2_malware` | Malware | `sn_ti_stix2_object` | 11 | `x_mitre_platforms`→`sn_ti_mitre_platform` |  |
| `sn_ti_stix2_malware_analysis` | Malware Analysis | `sn_ti_stix2_object` | 14 | `analysed_observable`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `host_vm`→[`sn_ti_observable`](../tables/sn_ti_observable.md), `operating_system`→[`sn_ti_observable`](../tables/sn_ti_observable.md) |  |
| `sn_ti_stix2_malware_capability` | Malware Capability |  | 9 |  |  |
| `sn_ti_stix2_marking_definition` | Marking Definition | `sn_ti_stix2_object` | 3 |  |  |
| `sn_ti_stix2_matrix` | Matrix | `sn_ti_stix2_object` | 2 |  |  |
| `sn_ti_stix2_object` | STIX V2 Object |  | 25 | `created_by_ref`→`sn_ti_stix2_identity`, `source`→`sn_sec_cmn_integration` | Base table of the STIX 2 object family (sn_ti_stix2_*): attack patterns, campaigns, malware, tools, threat actors, intrusion sets, identities, locations, reports, observed data and sightings all extend it; sn_ti_stix2_m2m_* tables link them to each other, to observables, to indicators and to incidents. |
| `sn_ti_stix2_object_sighting` | Object Sighting | `sn_ti_stix2_sighting` | 1 | `sighting_of`→`sn_ti_stix2_object` |  |
| `sn_ti_stix2_observed_data` | Observed Data | `sn_ti_stix2_object` | 3 |  |  |
| `sn_ti_stix2_report_type` | Report Type |  | 11 |  |  |
| `sn_ti_stix2_sighting` | STIX V2 Sighting | `sn_ti_stix2_object` | 5 |  |  |
| `sn_ti_stix2_threat_actor` | Threat Actor | `sn_ti_stix2_object` | 9 | `primary_motivation`→`sn_ti_stix2_attack_motivation` |  |
| `sn_ti_stix2_threat_actor_role` | Threat Actor Role |  | 9 |  |  |
| `sn_ti_stix2_threat_grouping` | Threat Grouping | `sn_ti_stix2_object` | 3 |  |  |
| `sn_ti_stix2_threat_note` | Threat Note | `sn_ti_stix2_object` | 3 |  |  |
| `sn_ti_stix2_threat_opinion` | Threat Opinion | `sn_ti_stix2_object` | 3 |  |  |
| `sn_ti_stix2_threat_report` | Threat Report | `sn_ti_stix2_object` | 3 |  |  |
| `sn_ti_stix2_tool` | Tool | `sn_ti_stix2_object` | 7 | `x_mitre_platforms`→`sn_ti_mitre_platform` |  |
| `sn_ti_stix2_tool_type` | Tool Type |  | 11 |  |  |
| `sn_ti_stix2_vulnerability` | Vulnerability | `sn_ti_stix2_object` | 2 |  |  |
| `sn_ti_supported_scan_type` | Supported Lookup Type | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `enrichment_mapping`→`sn_sec_cmn_enrichment_data_mapping`, `scan_type`→`sn_ti_scan_type`, `scanner`→`sn_ti_scanner` |  |
| `sn_ti_taxii_collection` | TAXII Collection | `sn_ti_source` | 4 | `taxii_profile`→`sn_ti_taxii_profile` |  |
| `sn_ti_taxii_profile` | TAXII Profile | [`sys_metadata`](../tables/sys_metadata.md) | 13 | `coll_info_rest_message`→`sys_rest_message`, `coll_info_rest_method`→`sys_rest_message_fn`, `disc_rest_message`→`sys_rest_message`, `disc_rest_method`→`sys_rest_message_fn` |  |
| `sn_ti_threat_actor_type` | Threat Actor Type |  | 10 |  |  |
| `sn_ti_threat_group_technique_definition` | Threat Group-Technique Heat Map Definition |  | 11 |  |  |
| `sn_ti_threat_lookup_finding_calculator` | Threat Lookup Finding Calculator |  | 10 | `observable_type`→`sn_ti_observable_type`, `threat_lookup_vendor`→`sn_sec_core_integration_item` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
