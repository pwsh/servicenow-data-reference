---
plugin: security-incident-response
title: "Security Incident Response"
plugin_id: "sn_si"
kind: store_app
labels: ["Security Incident Response", "Security Incident Response Workspace", "Threat Intelligence Support Common"]
export: instance-sir-app
release: brazil
doc_type: plugin
---

# Security Incident Response

Security Incident Response (SIR) is the Security Operations app in which a security team runs a security incident from intake and triage through analysis, containment, eradication, recovery and post-incident review. Its records are security incidents with response tasks, affected CIs and users, observables (indicators such as IPs, hashes and URLs) and links to ITSM incidents, problems and changes. Security analysts work them in the SIR Workspace; SIEM, EDR, email and threat-intelligence integrations create and enrich them.

## What it adds

- Security incident (sn_si_incident, extends sm_order) with its own state model (Draft, Analysis, Contain, Eradicate, Recover, Review, Closed, Cancelled), SIR categories and sources, severity, risk, business impact and a calculated 0-100 risk score.
- Response tasks (sn_si_task, extends sm_task), linked to the incident through the inherited parent column; playbooks and task templates create them.
- Affected users (sn_si_m2m_task_affected_user, plus sn_si_unmatched_user for people not in sys_user); affected CIs and services use the platform tables task_ci and task_cmdb_ci_service.
- Many-to-many links from a security incident to ITSM incidents, problems and changes (sn_si_m2m_related_incident, _problem, _change_request), next to the single incident, problem and change_request reference columns.
- Threat intelligence data model shared with other Security Operations apps (Threat Intelligence Support Common): observables (sn_ti_observable) linked to tasks through sn_ti_m2m_task_observable, threat lookup results, sightings, indicators of compromise, security cases and the STIX 2 / MITRE ATT&CK and D3FEND libraries.
- Intake channels: Security Incident catalog and templates, inbound security requests (sn_si_request) that can be converted to incidents, an import table (sn_si_incident_import) for SIEM and monitoring tools, and user-reported phishing (sn_si_phishing_email with headers and deny-rule audit), which can merge duplicate reports into one incident.
- Restricted access per incident (enforce_restriction, allowed members and groups) and special read or privileged access for people outside Security Operations.
- Calculators (severity, risk score, calculator groups), runbook documents (knowledge articles shown by condition), enrichment result tables (host details, running processes and services, network statistics, logged-on users, firewall logs, malware results), EDR profiles and host isolation entries.
- Post-incident review: assessment respondents, assignment rules (sn_si_pir_condition), generated report (pir), report templates with branding and timeline settings, and knowledge article creation.
- Security Incident Response Workspace configuration tables (sn_si_aw_*): quick filters, entry-point lists, relationship graph settings, conference call defaults and user preferences.

## Install and dependencies

- Name: Security Incident Response (`sn_si`)
- Kind: store_app, version 14.4.4
- Checked in export `instance-sir-app`. The installer recorded: Security Incident Response (store app sn_si 14.4.4).
- Installed with it: Security Incident Response Workspace (package); Threat Intelligence Support Common (package, shared with Vulnerability Response and Threat Intelligence)
- Packages (`sys_package` names used in `plugin` tags): Security Incident Response, Security Incident Response Workspace, Threat Intelligence Support Common
- Requires:
  - Security Incident Response Dependencies (com.snc.si_dep), installed earlier on the same PDI (see security-incident-response-dependencies.md); it brought Service Management Core (sm_order, sm_task), which the security incident and task tables extend.
  - Security Support Common (sn_sec_cmn) and Security Support Core (com.snc.security_support.core, sn_sec_core_*): shared Security Operations framework (integrations, capabilities, calculators, enrichment base tables, security tags, filter groups, email search). Shared with Vulnerability Response, which was installed first on this PDI; those packages are not in this file's labels and are covered by the Vulnerability Response plugin files (inferred from install order).
  - The Security Integration Framework package (4 tables) is present on the PDI. The vendor integrations and spokes (SIEM, EDR, email, threat lookup) are separate store apps that write to the import, enrichment and lookup tables; none was installed on the PDI (inferred from the table design and the docs' integration pages).
  - Optional: Vulnerability Response (sn_vul_entry and vulnerable items on the incident), Event Management (CI events and alerts lists), Customer Service Management (sn_customerservice_case link), Threat Intelligence (full sn_ti features), Major Security Incident Management (sn_msi roles).

## License

Part of the Security Operations product family: a Security Incident Response subscription is needed in production. The app can be installed from the store on a personal developer instance (PDI) for development and testing.

## On the developer instance (PDI)

- Installed from the ServiceNow Store (application manager) as Security Incident Response 14.4.4 on the Brazil Patch 2 PDI, after Vulnerability Response (sn_vul 30.10.4). The step export instance-sir-app was compared with instance-vr-app.
- That comparison only covers tables already in the reference's scope: it lists two new tables (sn_si_request and sn_ti_case), 5 new columns and 10 new choices. The full family comes from the --prefix export (inventory app_tables): Security Incident Response 55 tables, Security Incident Response Workspace 16, Threat Intelligence Support Common 146.
- Row counts after the install: no security incidents, tasks, observables or phishing emails (no demo data was loaded). Configuration rows exist: 40 incident templates, 8 attack vectors, 11 alert sensors, 8 calculators in 3 groups, 4 severity calculators, 3 process definitions, 8 runbook documents, 40 observable types in 6 categories, 3 observable context types, 16 indicator types, 2 indicators, 84 attack mechanisms and 3,266 observable extracted extensions.
- Some Threat Intelligence Support Common tables (for example sn_ti_observable) may already have been present from the Vulnerability Response install; the package export does not record which install created each table (inferred).

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_si_incident`](../tables/sn_si_incident.md) | A security incident under investigation, with its scores, restrictions, MITRE summary and links to ITSM records. | Security analysts (form, SIR Workspace), the Security Incident catalog, conversion of security requests, SIEM/EDR/monitoring integrations through sn_si_incident_import, user-reported phishing flows, calculators and playbooks. |
| [`sn_si_task`](../tables/sn_si_task.md) | A response task for one action on a security incident. | Analysts, playbooks and workflow templates (sn_si_task_template), assignees in other departments. |
| [`sn_ti_observable`](../tables/sn_ti_observable.md) | One indicator value (IP, URL, domain, hash, email address) shared across incidents, tasks and cases. | Analysts, observable extraction from incidents and emails, integrations, threat intelligence feeds; threat lookups update its finding. |
| [`sn_ti_m2m_task_observable`](../tables/sn_ti_m2m_task_observable.md) | Link of an observable to a task, with its context. | Analysts and automatic extraction when observables are added to an incident or task. |
| `sn_ti_sighting` | Where and how often an observable was seen in the environment, per sighting search. | Sighting search integrations (SIEM, EDR, email search) run from the incident or a playbook. |
| [`sn_si_m2m_task_affected_user`](../tables/sn_si_m2m_task_affected_user.md) | A user affected by a security incident or response task, with phishing flags. | Analysts, phishing playbooks and email search results. |
| `sn_si_phishing_email` | An email a user reported as phishing, with body, recipients, extracted observables and processing state. | Inbound email processing and ingestion rules for user-reported phishing, the EML upload record producer, the Report Phish add-in. |
| `sn_si_request` | An inbound security request of lower urgency (for example a badge or a scan), which can be converted to a security incident. | Requesters through the catalog, analysts. |
| `sn_si_scan_request` | A threat lookup or vulnerability scan request for files, URLs, IPs or hashes. | Analysts from an incident or the Security Incident catalog. |
| `sn_ti_case` | A security case that groups security incidents, observables and tasks for deeper analysis (campaign, adversary or tag). | Threat analysts; Add to Security Case on an incident. |
| `sn_si_audit_log` | Audit messages for enrichment runs and user actions on a task. | Enrichment and orchestration scripts, user actions. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_si_incident`](../tables/sn_si_incident.md) | Security Incident | [`sm_order`](../tables/sm_order.md) | yes | One security incident: a suspected or confirmed security event that the security team triages, analyses, contains, eradicates, recovers from and reviews. |
| [`sn_si_m2m_task_affected_user`](../tables/sn_si_m2m_task_affected_user.md) | Task Affected User |  | yes | Link table listing the users affected by a security incident or response task, with phishing-specific flags (received the email, clicked). |
| `sn_si_request` | Security Request | [`task`](../tables/task.md) | no | Security Request, extends task. A lower-priority inbound security request (for example a new badge or a lookup); states 1 Draft, 16 Assigned, 3 Closed; can be converted to a security incident. |
| [`sn_si_task`](../tables/sn_si_task.md) | Security Incident Response Task | [`sm_task`](../tables/sm_task.md) | yes | A security incident response task: one piece of work done for a security incident (for example isolate a host, reset a password, collect evidence), assignable to security staff or to other departments. |
| `sn_ti_case` | Security Case | [`task`](../tables/task.md) | no | Security Case, extends task. Groups incidents, observables and tasks for deeper threat analysis; case_type campaign (default), adversary or tag; rating 1 Critical to 4 Low. |
| [`sn_ti_m2m_task_observable`](../tables/sn_ti_m2m_task_observable.md) | Task Observable |  | yes | Link table between a task (usually a security incident, also response tasks and security cases) and an observable, with the role (context) the observable plays in that task. |
| [`sn_ti_observable`](../tables/sn_ti_observable.md) | Observable |  | yes | One observable (indicator value): an IP address, domain, URL, file hash, email address or other artifact seen in an attack. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [security-incident-response-catalog.md](security-incident-response-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Security Incident Response | 55 | 570 | [`sn_si_incident`](../tables/sn_si_incident.md), [`sn_si_m2m_task_affected_user`](../tables/sn_si_m2m_task_affected_user.md), [`sn_si_task`](../tables/sn_si_task.md) |
| Security Incident Response Workspace | 16 | 144 |  |
| Threat Intelligence Support Common | 146 | 1391 | [`sn_ti_m2m_task_observable`](../tables/sn_ti_m2m_task_observable.md), [`sn_ti_observable`](../tables/sn_ti_observable.md) |

## Columns added to existing tables

_None found._

## Choices added

### `sn_si_request.state`

| Value | Label |
|---|---|
| `1` | Draft |
| `16` | Assigned |
| `3` | Closed |

### `sn_ti_case.case_type`

| Value | Label |
|---|---|
| `adversary` | Adversary |
| `campaign` | Campaign |
| `tag` | Tag |

### `sn_ti_case.rating`

| Value | Label |
|---|---|
| `1` | Critical |
| `2` | High |
| `3` | Medium |
| `4` | Low |

## Columns of the new tables

### [`sn_si_incident`](../tables/sn_si_incident.md) Security Incident

Extends [`sm_order`](../tables/sm_order.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `affected_user` | Affected user | reference | [`sys_user`](../tables/sys_user.md) | The main user affected by the incident. Further affected users are rows in sn_si_m2m_task_affected_user. |
| `alert_rule` | Alert Rule | string |  | Name of the rule in the source security tool (SIEM, EDR) that fired and produced the incident. Free text. |
| `alert_sensor` | Alert Sensor | reference | `sn_si_alert_sensor` | The security product or sensor the alert came from (sn_si_alert_sensor, for example an EDR or SIEM name). |
| `allowed_groups` | Allowed groups | glide_list | [`sys_user_group`](../tables/sys_user_group.md) | Groups whose members may open the incident while enforce_restriction is true. Only groups of type security incident can be picked. |
| `allowed_members` | Allowed members | glide_list | [`sys_user`](../tables/sys_user.md) | Users who may open the incident while enforce_restriction is true. Only users who already hold an sn_si role can be picked. |
| `attack_vector` | Attack Vector | glide_list | `sn_si_attack_vector` | How the attack got in: a list of sn_si_attack_vector entries (comma-separated sys_ids). |
| `automation_activity` | Automation activity | journal |  | Journal where automated steps (flows, integrations, playbooks) log what they did on the incident (inferred from the label). |
| `business_criticality` | Business impact | integer |  | Business impact (label): 1 Critical, 2 High, 3 Non-critical (default). Recalculated from priority and risk when those change. |
| `change_request` | Change request | reference | [`change_request`](../tables/change_request.md) | One change request linked to the incident, for example created with Create Change (inferred). More changes can be linked through sn_si_m2m_related_change_request. |
| `close_code` | Close code | string |  | Why the incident was closed: 100 Investigation completed, 101 Threat mitigated, 102 Patched vulnerability, 2 False positive, 1 Invalid vulnerability, -100 Not resolved. Stored as a string. |
| `confidence_score` | Confidence score | decimal |  | Read-only decimal confidence of an automated (machine learning or AI) assessment of the incident (inferred). |
| `department` | Business Unit | glide_list | [`cmn_department`](../tables/cmn_department.md) | Business units (cmn_department) affected by the incident; a list of sys_ids. |
| `dest_ip` | Destination IP | string |  | Destination IP address taken from the alert. Free text, not an observable record. |
| `enforce_restriction` | Enforce restriction | boolean |  | When true, only sn_si.admin and the allowed members and groups can see the incident. |
| `external_risk_score` | External risk score | integer |  | Risk score supplied by an external security tool, kept beside the internal risk_score. |
| `external_url` | External URL | url |  | Link to the alert or case in the source tool. |
| `functional_impact` | Functional Impact | string |  | Functional impact: high, medium or low. Not on the base form. |
| `incident` | Incident | reference | [`incident`](../tables/incident.md) | One ITSM incident linked to the security incident, for example created with Create Incident (inferred). More incidents can be linked through sn_si_m2m_related_incident. |
| `incident_detection_date` | Incident Detection Date | glide_date_time |  | When the source tool detected the incident, mapped in by integrations. Can be earlier than opened_at. |
| `information_impact` | Information Impact | glide_list |  | Kinds of data impact: privacy_breach, proprietary_breach, integrity_loss (multi-select, stored comma-separated). Not on the base form. |
| `integration_source` | Integration Source | glide_list | `sn_sec_core_integration_item` | Security integrations (sn_sec_core_integration_item) that created or fed the incident. |
| `last_updated_from_src` | Last Updated From Source | string |  | Read-only: which channel made the last update (sir_classic, sir_newui, sir_workspace or automation). |
| `malware_hash` | Malware hash | string |  | File hash from the alert. Free text, not an observable record. |
| `malware_url` | Malware URL | string |  | Malicious URL from the alert. Free text, not an observable record. |
| `mitre_data_source` | MITRE ATT&CK Data Source | string |  | Read-only text summary of the MITRE ATT&CK data sources mapped to the incident (inferred: rolled up from the linked attack patterns). |
| `mitre_group` | MITRE ATT&CK Adversary Group | string |  | Read-only text summary of the MITRE ATT&CK adversary groups mapped to the incident (inferred). |
| `mitre_malware` | MITRE ATT&CK Procedure (Malware) | string |  | Read-only text summary of MITRE ATT&CK malware procedures mapped to the incident (inferred). |
| `mitre_platform` | Platforms(MITRE) | string |  | Read-only text summary of the MITRE ATT&CK platforms involved (inferred). |
| `mitre_tactic` | MITRE ATT&CK Tactic | string |  | Read-only text summary of the MITRE ATT&CK tactics mapped to the incident (inferred). |
| `mitre_technique` | MITRE ATT&CK Technique | string |  | Read-only text summary of the MITRE ATT&CK techniques mapped to the incident (inferred). The structured links are in sn_ti_stix2_m2m_incident_attack. |
| `mitre_tool` | MITRE ATT&CK Procedure (Tool) | string |  | Read-only text summary of MITRE ATT&CK tool procedures mapped to the incident (inferred). |
| `new_pir_respondents` | New respondents | glide_list | [`sys_user`](../tables/sys_user.md) | System-maintained list of users newly added to the post-incident review assessment, so only they get the new request. |
| `other_ioc` | Other IoC | string |  | Any other indicator from the alert, as free text. |
| `parent_security_incident` | Parent security incident | reference | [`sn_si_incident`](../tables/sn_si_incident.md) | The main security incident this one is grouped under (child to parent). Use task.parent instead for a parent outside SIR, such as a major incident. |
| `phish_email` | Phish Email | reference | `sn_si_phishing_email` | Read-only: the phishing email record (sn_si_phishing_email) this incident was created from by user-reported phishing. |
| `pia` | Post-incident analysis | html |  | Post-incident analysis text (HTML), for example one generated with the AI assistant (inferred). |
| `pir` | Post incident report | html |  | Read-only post-incident review report (HTML) generated at closure from the review data. |
| `pir_respondents` | Request assessments | glide_list | [`sys_user`](../tables/sys_user.md) | Users asked to fill in the post-incident review assessment (label Request assessments). |
| `prediction` | Machine learning Prediction | string |  | Read-only machine learning prediction stored on the incident (inferred: for example a suggested category or verdict). |
| `problem` | Problem | reference | [`problem`](../tables/problem.md) | One problem linked to the security incident, for example created with Create Problem (inferred). More problems can be linked through sn_si_m2m_related_problem. |
| `recoverability` | Recoverability | string |  | How hard recovery is: regular, supplemented, extended or not_recoverable. Not on the base form. |
| `referrer_url` | Referrer URL | string |  | Referrer URL from the alert (web traffic). Free text. |
| `risk` | Risk | integer |  | Risk if not dealt with: 1 Very High, 2 High, 3 Moderate (default), 4 Low, 5 None. Set by the severity calculators or by hand. |
| `risk_change` | Risk change | string |  | Whether the risk score last went up or down (up, down; default down). |
| `risk_score` | Risk score | integer |  | Calculated 0-100 rank for ordering work, from priority, category, threat lookup results, affected users and services and vulnerable items. Recalculated on save unless risk_score_override is true. |
| `risk_score_override` | Override risk score | boolean |  | When true the risk score is kept as entered and not recalculated. Set automatically when someone types a risk score. |
| `security_incident_self` | Security incident self | reference | [`sn_si_incident`](../tables/sn_si_incident.md) | Internal reference of the incident to itself, used by the assessment trigger. Ignore in queries. |
| `security_tags` | Security tags | glide_list | `sn_sec_cmn_security_tag` | Read-only list of security tags (sn_sec_cmn_security_tag) applied to the incident. |
| `severity` | Severity | integer |  | Severity: 1 High, 2 Medium (default), 3 Low. Set by the severity calculators or by hand. |
| `source_ip` | Source IP | string |  | Source IP address taken from the alert. Free text, not an observable record. |
| `special_access_read` | Read access | glide_list | [`sys_user`](../tables/sys_user.md) | Read access (label): users outside Security Operations who may read the incident and add work notes. |
| `special_access_write` | Privileged access | glide_list | [`sys_user`](../tables/sys_user.md) | Privileged access (label): users outside Security Operations who may see and edit the incident and its related data. |
| `vulnerability` | Vulnerability | reference | [`sn_vul_entry`](../tables/sn_vul_entry.md) | The vulnerability library entry (sn_vul_entry, for example a CVE) exploited in the incident. Needs Vulnerability Response for useful data. |

### [`sn_si_m2m_task_affected_user`](../tables/sn_si_m2m_task_affected_user.md) Task Affected User

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `child_incident_created` | Child Incident Created | boolean |  | True once a child security incident was created for this user (used by phishing handling). |
| `email` | Email | string |  | Email address of the affected user as found in the source data. |
| `phished` | Phished | boolean |  | True when the user received the phishing email. |
| `task` | Task | reference | [`task`](../tables/task.md) | The security incident or response task the user is affected by. |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | The affected user (sys_user). Display value of the row. |
| `user_id` | User ID | string |  | User ID as found in the source data (inferred: kept for matching). |
| `user_interaction` | User Interaction | string |  | Whether the user clicked links in the phishing email; default Unknown. Free text, no choice list on the instance. |

### `sn_si_request` Security Request

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `spam` | Spam | boolean |  | True when the request was marked as spam. |

### [`sn_si_task`](../tables/sn_si_task.md) Security Incident Response Task

Extends [`sm_task`](../tables/sm_task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `access_to_security_incident` | Access to security incident | boolean |  | When true, an assignee outside the security team may also read the parent security incident. |
| `affected_user` | Affected user | reference | [`sys_user`](../tables/sys_user.md) | The user this task concerns, for example whose account must be reset. |
| `flow_context_id` | Flow context id | reference | `sys_flow_context` | Read-only: the flow run (sys_flow_context) that created or drives this task. |
| `outcome` | Outcome | string |  | Answer recorded on the task: yes or no. Playbooks and workflow templates branch on it (inferred). |
| `outcome_type` | Outcome type | string |  | Kind of answer the task expects; only yes_no (Yes/No) is defined. |
| `security_tags` | Security tags | glide_list | `sn_sec_cmn_security_tag` | Read-only list of security tags (sn_sec_cmn_security_tag) applied to the task. |
| `si_state` | Security Incident State | integer |  | State of the security incident as seen from the task, using the incident's state values (10 Draft to 3 Closed); inferred to be a copy kept for filtering. |

### `sn_ti_case` Security Case

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `case_type` | Case type | string |  | Kind of case: campaign (default), adversary or tag. |
| `last_seen` | Last seen | glide_date_time |  | When activity linked to the case was last seen. |
| `rating` | Rating | integer |  | Case rating: 1 Critical, 2 High (default), 3 Medium, 4 Low. |
| `security_tags` | Security tags | glide_list | `sn_sec_cmn_security_tag` | Security tags (sn_sec_cmn_security_tag) applied to the case. |

### [`sn_ti_m2m_task_observable`](../tables/sn_ti_m2m_task_observable.md) Task Observable

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `context` | Context | reference | `sn_ti_observable_context_type` | Role of the observable in this task (sn_ti_observable_context_type), for example source or destination. |
| `lookup_requested` | Lookup requested | boolean |  | True once a threat lookup was requested for this observable from this task. |
| `observable` | Observable | reference | [`sn_ti_observable`](../tables/sn_ti_observable.md) | The observable (sn_ti_observable). |
| `task` | Task | reference | [`task`](../tables/task.md) | The task the observable belongs to: usually a security incident, also a response task or security case. |

### [`sn_ti_observable`](../tables/sn_ti_observable.md) Observable

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `finding` | Finding | string |  | Overall verdict from threat lookups: Clean, Malicious, Suspicious or Unknown (default). |
| `finding_expiry_time` | Finding expiry time | glide_date_time |  | When the current finding goes stale and should be looked up again. |
| `has_manual_finding_override` | Has manual finding override | boolean |  | Read-only: true while the finding was set by hand in precedence mode. The next system lookup that uses the override clears it. |
| `is_composition` | Is composition | boolean |  | True when the observable is a combination of other observables (children in sn_ti_m2m_observables). |
| `location` | Location | string |  | Read-only country where the IP is located or the URL is registered, filled by enrichment. |
| `malicious_attachment` | Secured attachment | reference | `sn_ti_attachment` | Secured copy of the file for a file observable (sn_ti_attachment). |
| `mitre_data_source` | MITRE ATT&CK Data Source | string |  | Read-only text summary of MITRE ATT&CK data sources linked to the observable (inferred). |
| `mitre_group` | MITRE ATT&CK Adversary Group | string |  | Read-only text summary of MITRE ATT&CK adversary groups linked to the observable (inferred). |
| `mitre_information` | MITRE ATT&CK Information | string |  | Read-only MITRE ATT&CK information text for the observable (inferred). |
| `mitre_malware` | MITRE ATT&CK Procedure (Malware) | string |  | Read-only text summary of MITRE ATT&CK malware linked to the observable (inferred). |
| `mitre_platform` | Platforms(MITRE) | string |  | Read-only text summary of MITRE ATT&CK platforms (inferred). |
| `mitre_tactic` | MITRE ATT&CK Tactic | string |  | Read-only text summary of MITRE ATT&CK tactics linked to the observable (inferred). |
| `mitre_technique` | MITRE ATT&CK Technique | string |  | Read-only text summary of MITRE ATT&CK techniques; structured links are in sn_ti_stix2_m2m_observable_attack (inferred). |
| `mitre_tool` | MITRE ATT&CK Procedure (Tool) | string |  | Read-only text summary of MITRE ATT&CK tools linked to the observable (inferred). |
| `negation` | Must not be present | boolean |  | Must not be present (label): in a composition, this part matches only when the value is absent. |
| `notes` | Notes | string |  | Free-text analyst notes. |
| `operator` | Operator | string |  | How the parts of a composition combine: AND or OR. |
| `security_tags` | Security tags | glide_list | `sn_sec_cmn_security_tag` | Read-only list of security tags (sn_sec_cmn_security_tag) applied to the observable. |
| `sighting_count` | Incident count | integer |  | How often the observable was sighted (label Incident count). Maintained by the system. |
| `type` | Observable type | reference | `sn_ti_observable_type` | Observable type (sn_ti_observable_type), for example IPv4 address, URL or file hash. |
| `type_category` | Observable type category | reference | `sn_ti_observable_type_category` | Category of the type (sn_ti_observable_type_category), for example network or file. |
| `value` | Value | string |  | The observable itself: the IP, URL, hash, domain or address. Display value of the record. |

## Notes for models

- sn_si_incident extends sm_order and sn_si_task extends sm_task (Service Management Core), not incident or task directly. A query on incident never returns security incidents; a query on task with sys_class_name=sn_si_incident does.
- Response task to incident: sn_si_task.parent (inherited). Incident to ITSM records: the single columns incident, problem, change_request plus the m2m tables sn_si_m2m_related_incident, _problem, _change_request. Read both mechanisms.
- Affected CIs: task_ci; affected services: task_cmdb_ci_service; affected users: sn_si_m2m_task_affected_user; observables: sn_ti_m2m_task_observable -> sn_ti_observable. All link tables reference task, so they also hold rows for response tasks, security cases and other task types.
- Access to SIR data is controlled by sn_si roles and ACLs; admins without an sn_si role may be locked out (administrator lockdown), and per-incident restrictions (enforce_restriction) hide individual incidents. A REST or reporting account needs sn_si.read at least (inferred) and may still miss restricted incidents.
- Example query: queries/20-security-incidents-with-cis-and-observables.md.
- Many columns on sn_si_incident (source_ip, dest_ip, malware_hash, malware_url, mitre_*) are text copies for display; the structured data is in the observable and STIX link tables.

## Sources

- https://www.servicenow.com/docs/r/security-management/security-incident-response/what-is-sir.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/install-and-configure-sir.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/security-incident-details-form.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/c_ParentChildRelationships.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/restrict-access-security-incidents.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/t_CrtChgOrPrbFromSI.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/security-incident-response-other-records.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/show-affected-items-for-si.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/show-related-items-for-si.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/view-unmatched-affected-user-for-si.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/sec-inc-observables.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/urp-about.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/c_3rdPartyAlertMonToolInteg.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/t_CreateSecurityIncidentRequest.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/create_response_task.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/add-sec-inc-to-case.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/sir-records.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
