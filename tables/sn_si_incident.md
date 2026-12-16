---
table: sn_si_incident
label: "Security Incident"
extends: sm_order
ancestors: [sm_order, task]
group: security
display_field: number
release: brazil
kind: table
availability: plugin (Security Incident Response)
sources:
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/what-is-sir.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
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
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/calculate-si-severity.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/sir-records.html
---

# Security Incident [`sn_si_incident`]

> **Plugin table:** created by the **[Security Incident Response](../plugins/security-incident-response.md)** plugin; not on a base instance.

**TL;DR:** One security incident: a suspected or confirmed security event that the security team triages, analyses, contains, eradicates, recovers from and reviews. It is the main record of the Security Incident Response (SIR) app; response tasks, affected CIs and users, observables and linked IT records all hang off it.

- Table name: `sn_si_incident`  |  Label: Security Incident  |  Release: Brazil
- Class chain: `sn_si_incident` → `sm_order` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_si_incident`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `affected_user` | Affected user | reference | `sys_user` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | The main user affected by the incident. Further affected users are rows in sn_si_m2m_task_affected_user. |
| `alert_rule` | Alert Rule | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Name of the rule in the source security tool (SIEM, EDR) that fired and produced the incident. Free text. |
| `alert_sensor` | Alert Sensor | reference (choice) | `sn_si_alert_sensor` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | The security product or sensor the alert came from (sn_si_alert_sensor, for example an EDR or SIEM name). |
| `allowed_groups` | Allowed groups | glide_list | `sys_user_group` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Groups whose members may open the incident while enforce_restriction is true. Only groups of type security incident can be picked. |
| `allowed_members` | Allowed members | glide_list | `sys_user` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Users who may open the incident while enforce_restriction is true. Only users who already hold an sn_si role can be picked. |
| `attack_vector` | Attack Vector | glide_list | `sn_si_attack_vector` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | How the attack got in: a list of sn_si_attack_vector entries (comma-separated sys_ids). |
| `automation_activity` | Automation activity | journal |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Journal where automated steps (flows, integrations, playbooks) log what they did on the incident (inferred from the label). |
| `business_criticality` | Business impact | integer (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Business impact (label): 1 Critical, 2 High, 3 Non-critical (default). Recalculated from priority and risk when those change. |
| `change_request` | Change request | reference | `change_request` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | One change request linked to the incident, for example created with Create Change (inferred). More changes can be linked through sn_si_m2m_related_change_request. |
| `close_code` | Close code | string (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Why the incident was closed: 100 Investigation completed, 101 Threat mitigated, 102 Patched vulnerability, 2 False positive, 1 Invalid vulnerability, -100 Not resolved. Stored as a string. |
| `confidence_score` | Confidence score | decimal |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only decimal confidence of an automated (machine learning or AI) assessment of the incident (inferred). |
| `department` | Business Unit | glide_list | `cmn_department` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Business units (cmn_department) affected by the incident; a list of sys_ids. |
| `dest_ip` | Destination IP | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Destination IP address taken from the alert. Free text, not an observable record. |
| `enforce_restriction` | Enforce restriction | boolean |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | When true, only sn_si.admin and the allowed members and groups can see the incident. |
| `external_risk_score` | External risk score | integer |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Risk score supplied by an external security tool, kept beside the internal risk_score. |
| `external_url` | External URL | url |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Link to the alert or case in the source tool. |
| `functional_impact` | Functional Impact | string (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Functional impact: high, medium or low. Not on the base form. |
| `incident` | Incident | reference | `incident` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | One ITSM incident linked to the security incident, for example created with Create Incident (inferred). More incidents can be linked through sn_si_m2m_related_incident. |
| `incident_detection_date` | Incident Detection Date | glide_date_time |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | When the source tool detected the incident, mapped in by integrations. Can be earlier than opened_at. |
| `information_impact` | Information Impact | glide_list (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Kinds of data impact: privacy_breach, proprietary_breach, integrity_loss (multi-select, stored comma-separated). Not on the base form. |
| `integration_source` | Integration Source | glide_list | `sn_sec_core_integration_item` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Security integrations (sn_sec_core_integration_item) that created or fed the incident. |
| `last_updated_from_src` | Last Updated From Source | string (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only: which channel made the last update (sir_classic, sir_newui, sir_workspace or automation). |
| `malware_hash` | Malware hash | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | File hash from the alert. Free text, not an observable record. |
| `malware_url` | Malware URL | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Malicious URL from the alert. Free text, not an observable record. |
| `mitre_data_source` | MITRE ATT&CK Data Source | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only text summary of the MITRE ATT&CK data sources mapped to the incident (inferred: rolled up from the linked attack patterns). |
| `mitre_group` | MITRE ATT&CK Adversary Group | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only text summary of the MITRE ATT&CK adversary groups mapped to the incident (inferred). |
| `mitre_malware` | MITRE ATT&CK Procedure (Malware) | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only text summary of MITRE ATT&CK malware procedures mapped to the incident (inferred). |
| `mitre_platform` | Platforms(MITRE) | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only text summary of the MITRE ATT&CK platforms involved (inferred). |
| `mitre_tactic` | MITRE ATT&CK Tactic | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only text summary of the MITRE ATT&CK tactics mapped to the incident (inferred). |
| `mitre_technique` | MITRE ATT&CK Technique | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only text summary of the MITRE ATT&CK techniques mapped to the incident (inferred). The structured links are in sn_ti_stix2_m2m_incident_attack. |
| `mitre_tool` | MITRE ATT&CK Procedure (Tool) | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only text summary of MITRE ATT&CK tool procedures mapped to the incident (inferred). |
| `new_pir_respondents` | New respondents | glide_list | `sys_user` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | System-maintained list of users newly added to the post-incident review assessment, so only they get the new request. |
| `other_ioc` | Other IoC | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Any other indicator from the alert, as free text. |
| `parent_security_incident` | Parent security incident | reference | `sn_si_incident` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | The main security incident this one is grouped under (child to parent). Use task.parent instead for a parent outside SIR, such as a major incident. |
| `phish_email` | Phish Email | reference (choice) | `sn_si_phishing_email` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only: the phishing email record (sn_si_phishing_email) this incident was created from by user-reported phishing. |
| `pia` | Post-incident analysis | html |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Post-incident analysis text (HTML), for example one generated with the AI assistant (inferred). |
| `pir` | Post incident report | html |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only post-incident review report (HTML) generated at closure from the review data. |
| `pir_respondents` | Request assessments | glide_list | `sys_user` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Users asked to fill in the post-incident review assessment (label Request assessments). |
| `prediction` | Machine learning Prediction | string (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only machine learning prediction stored on the incident (inferred: for example a suggested category or verdict). |
| `problem` | Problem | reference | `problem` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | One problem linked to the security incident, for example created with Create Problem (inferred). More problems can be linked through sn_si_m2m_related_problem. |
| `recoverability` | Recoverability | string (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | How hard recovery is: regular, supplemented, extended or not_recoverable. Not on the base form. |
| `referrer_url` | Referrer URL | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Referrer URL from the alert (web traffic). Free text. |
| `risk` | Risk | integer (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Risk if not dealt with: 1 Very High, 2 High, 3 Moderate (default), 4 Low, 5 None. Set by the severity calculators or by hand. |
| `risk_change` | Risk change | string (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Whether the risk score last went up or down (up, down; default down). |
| `risk_score` | Risk score | integer |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Calculated 0-100 rank for ordering work, from priority, category, threat lookup results, affected users and services and vulnerable items. Recalculated on save unless risk_score_override is true. |
| `risk_score_override` | Override risk score | boolean |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | When true the risk score is kept as entered and not recalculated. Set automatically when someone types a risk score. |
| `security_incident_self` | Security incident self | reference | `sn_si_incident` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Internal reference of the incident to itself, used by the assessment trigger. Ignore in queries. |
| `security_tags` | Security tags | glide_list | `sn_sec_cmn_security_tag` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read-only list of security tags (sn_sec_cmn_security_tag) applied to the incident. |
| `severity` | Severity | integer (choice) |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Severity: 1 High, 2 Medium (default), 3 Low. Set by the severity calculators or by hand. |
| `source_ip` | Source IP | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Source IP address taken from the alert. Free text, not an observable record. |
| `special_access_read` | Read access | glide_list | `sys_user` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Read access (label): users outside Security Operations who may read the incident and add work notes. |
| `special_access_write` | Privileged access | glide_list | `sys_user` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Privileged access (label): users outside Security Operations who may see and edit the incident and its related data. |
| `vulnerability` | Vulnerability | reference | `sn_vul_entry` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | The vulnerability library entry (sn_vul_entry, for example a CVE) exploited in the incident. Needs Vulnerability Response for useful data. |

## Inherited columns available on `sn_si_incident`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_si_incident`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `asset` | reference | `alm_asset` | `sm_order` |
| `assigned_vendor` | reference | `core_company` | `sm_order` |
| `billable` | boolean |  | `sm_order` |
| `caller` | reference | `sys_user` | `sm_order` |
| `category` | string |  | `sm_order` |
| `estimated_end` | glide_date_time |  | `sm_order` |
| `expected_end` | glide_date_time |  | `sm_order` |
| `has_appointment` | boolean |  | `sm_order` |
| `initiated_from` | reference | `task` | `sm_order` |
| `is_catalog` | boolean |  | `sm_order` |
| `opened_for` | reference | `sys_user` | `sm_order` |
| `previous_agent` | reference | `sys_user` | `sm_order` |
| `qualification_group` | reference | `sys_user_group` | `sm_order` |
| `request_category` | reference | `sm_category` | `sm_order` |
| `request_type` | string |  | `sm_order` |
| `requested_due_by` | glide_date_time |  | `sm_order` |
| `secure_notes` | glide_encrypted |  | `sm_order` |
| `sla_suspended` | boolean |  | `sm_order` |
| `sla_suspended_for` | string |  | `sm_order` |
| `sla_suspended_on` | glide_date_time |  | `sm_order` |
| `sla_suspended_reason` | string |  | `sm_order` |
| `spam` | boolean |  | `sm_order` |
| `subcategory` | string |  | `sm_order` |
| `substate` | integer |  | `sm_order` |
| `task_created` | boolean |  | `sm_order` |
| `template` | reference | `cmdb_model` | `sm_order` |
| `template_workflow_invoked` | boolean |  | `sm_order` |
| `vendor_reference` | string |  | `sm_order` |
| `number` | string |  | `task` |
| `short_description` | string |  | `task` |
| `description` | string |  | `task` |
| `state` | integer |  | `task` |
| `active` | boolean |  | `task` |
| `priority` | integer |  | `task` |
| `impact` | integer |  | `task` |
| `urgency` | integer |  | `task` |
| `assignment_group` | reference | `sys_user_group` | `task` |
| `assigned_to` | reference | `sys_user` | `task` |
| `opened_by` | reference | `sys_user` | `task` |
| `opened_at` | glide_date_time |  | `task` |
| `closed_by` | reference | `sys_user` | `task` |
| `closed_at` | glide_date_time |  | `task` |
| `close_notes` | string |  | `task` |
| `cmdb_ci` | reference | `cmdb_ci` | `task` |
| `business_service` | reference | `cmdb_ci_service` | `task` |
| `service_offering` | reference | `service_offering` | `task` |
| `company` | reference | `core_company` | `task` |
| `location` | reference | `cmn_location` | `task` |
| `parent` | reference | `task` | `task` |
| `work_notes` | journal_input |  | `task` |
| `comments` | journal_input |  | `task` |
| `work_notes_list` | glide_list | `sys_user` | `task` |
| `watch_list` | glide_list | `sys_user` | `task` |
| `comments_and_work_notes` | journal_list |  | `task` |
| `approval_history` | journal |  | `task` |
| `approval` | string |  | `task` |
| `due_date` | glide_date_time |  | `task` |
| `expected_start` | glide_date_time |  | `task` |
| `work_start` | glide_date_time |  | `task` |
| `work_end` | glide_date_time |  | `task` |
| `follow_up` | glide_date_time |  | `task` |
| `sla_due` | due_date |  | `task` |
| `made_sla` | boolean |  | `task` |
| `escalation` | integer |  | `task` |
| `time_worked` | timer |  | `task` |
| `contact_type` | string |  | `task` |
| `correlation_id` | string |  | `task` |
| `correlation_display` | string |  | `task` |
| `upon_approval` | string |  | `task` |
| `upon_reject` | string |  | `task` |
| `knowledge` | boolean |  | `task` |
| `reassignment_count` | integer |  | `task` |
| `group_list` | glide_list | `sys_user_group` | `task` |
| `additional_assignee_list` | glide_list | `sys_user` | `task` |
| `business_duration` | glide_duration |  | `task` |
| `calendar_duration` | glide_duration |  | `task` |
| `order` | integer |  | `task` |
| `delivery_plan` | reference | `sc_cat_item_delivery_plan` | `task` |
| `delivery_task` | reference | `sc_cat_item_delivery_task` | `task` |
| `activity_due` | due_date |  | `task` |
| `approval_set` | glide_date_time |  | `task` |
| `user_input` | user_input |  | `task` |
| `wf_activity` | reference | `wf_activity` | `task` |
| `rejection_goto` | reference | `task` | `task` |
| `route_reason` | integer |  | `task` |
| `contract` | reference | `ast_contract` | `task` |
| `task_effective_number` | string |  | `task` |
| `universal_request` | reference | `task` | `task` |
| `skills` | glide_list | `cmn_skill` | `task` |
| `sn_esign_document` | reference | `sys_attachment` | `task` |
| `sn_esign_esignature_configuration` | reference | `sn_esign_configuration` | `task` |
| `sn_hr_le_activity` | reference | `sn_hr_le_activity_base` | `task` |
| `cmdb_ci_business_app` | reference | `cmdb_ci_business_app` | `task` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_si_incident.business_criticality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Non-critical |

### Choice values for `sn_si_incident.close_code`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `100` | Investigation completed |
| `101` | Threat mitigated |
| `102` | Patched vulnerability |
| `1` | Invalid vulnerability |
| `-100` | Not resolved |
| `2` | False positive |

### Choice values for `sn_si_incident.functional_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `low` | Low |
| `medium` | Medium |
| `high` | High |

### Choice values for `sn_si_incident.information_impact`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `privacy_breach` | Privacy Breach |
| `proprietary_breach` | Proprietary Breach |
| `integrity_loss` | Integrity Loss |

### Choice values for `sn_si_incident.last_updated_from_src`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `sir_classic` | SIR Classic UI |
| `sir_newui` | SIR New UI |
| `sir_workspace` | SIR Workspace |
| `automation` | Automation |

### Choice values for `sn_si_incident.recoverability`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `regular` | Regular |
| `supplemented` | Supplemented |
| `extended` | Extended |
| `not_recoverable` | Not Recoverable |

### Choice values for `sn_si_incident.risk`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Very High |
| `2` | High |
| `3` | Moderate |
| `4` | Low |
| `5` | None |

### Choice values for `sn_si_incident.risk_change`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `up` | Up |
| `down` | Down |

### Choice values for `sn_si_incident.severity`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - High |
| `2` | 2 - Medium |
| `3` | 3 - Low |

## Outgoing references from `sn_si_incident` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `affected_user` | `sys_user` | `affected_user.name` |
| `alert_sensor` | `sn_si_alert_sensor` | `alert_sensor.?` |
| `allowed_groups` | `sys_user_group` | comma-separated sys_ids; split then join |
| `allowed_members` | `sys_user` | comma-separated sys_ids; split then join |
| `attack_vector` | `sn_si_attack_vector` | comma-separated sys_ids; split then join |
| `change_request` | `change_request` | `change_request.number` |
| `department` | `cmn_department` | comma-separated sys_ids; split then join |
| `incident` | `incident` | `incident.number` |
| `integration_source` | `sn_sec_core_integration_item` | comma-separated sys_ids; split then join |
| `new_pir_respondents` | `sys_user` | comma-separated sys_ids; split then join |
| `parent_security_incident` | `sn_si_incident` | `parent_security_incident.number` |
| `phish_email` | `sn_si_phishing_email` | `phish_email.?` |
| `pir_respondents` | `sys_user` | comma-separated sys_ids; split then join |
| `problem` | `problem` | `problem.number` |
| `security_incident_self` | `sn_si_incident` | `security_incident_self.number` |
| `security_tags` | `sn_sec_cmn_security_tag` | comma-separated sys_ids; split then join |
| `special_access_read` | `sys_user` | comma-separated sys_ids; split then join |
| `special_access_write` | `sys_user` | comma-separated sys_ids; split then join |
| `vulnerability` | `sn_vul_entry` | `vulnerability.classification` |
| `asset` | `alm_asset` | `asset.display_name` |
| `assigned_vendor` | `core_company` | `assigned_vendor.name` |
| `caller` | `sys_user` | `caller.name` |
| `initiated_from` | `task` | `initiated_from.number` |
| `opened_for` | `sys_user` | `opened_for.name` |
| `previous_agent` | `sys_user` | `previous_agent.name` |
| `qualification_group` | `sys_user_group` | `qualification_group.name` |
| `request_category` | `sm_category` | `request_category.?` |
| `template` | `cmdb_model` | `template.display_name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `opened_by` | `sys_user` | `opened_by.name` |
| `closed_by` | `sys_user` | `closed_by.name` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `business_service` | `cmdb_ci_service` | `business_service.name` |
| `service_offering` | `service_offering` | `service_offering.name` |
| `company` | `core_company` | `company.name` |
| `location` | `cmn_location` | `location.name` |
| `parent` | `task` | `parent.number` |
| `work_notes_list` | `sys_user` | comma-separated sys_ids; split then join |
| `watch_list` | `sys_user` | comma-separated sys_ids; split then join |
| `group_list` | `sys_user_group` | comma-separated sys_ids; split then join |
| `additional_assignee_list` | `sys_user` | comma-separated sys_ids; split then join |
| `delivery_plan` | `sc_cat_item_delivery_plan` | `delivery_plan.?` |
| `delivery_task` | `sc_cat_item_delivery_task` | `delivery_task.?` |
| `wf_activity` | `wf_activity` | `wf_activity.?` |
| `rejection_goto` | `task` | `rejection_goto.number` |
| `contract` | `ast_contract` | `contract.vendor_contract` |
| `universal_request` | `task` | `universal_request.number` |
| `skills` | `cmn_skill` | comma-separated sys_ids; split then join |
| `sn_esign_document` | `sys_attachment` | `sn_esign_document.file_name` |
| `sn_esign_esignature_configuration` | `sn_esign_configuration` | `sn_esign_esignature_configuration.?` |
| `sn_hr_le_activity` | `sn_hr_le_activity_base` | `sn_hr_le_activity.?` |
| `cmdb_ci_business_app` | `cmdb_ci_business_app` | `cmdb_ci_business_app.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_si_incident` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_si_incident` | `parent_security_incident` | `sn_si_incident` |
| `sn_si_incident` | `security_incident_self` | `sn_si_incident` |
| `asmt_assessment_instance` | `task_id` | `task` |
| `cmdb_ci_outage` | `task_number` | `task` |
| `cmdb_health_result` | `additional_tasks` | `task` |
| `cmdb_health_result` | `task` | `task` |
| `comm_plan` | `source` | `task` |
| `dmn_demand` | `related_records` | `task` |
| `fm_expense_line` | `task` | `task` |
| `kb_knowledge` | `source` | `task` |
| `problem` | `first_reported_by_task` | `task` |
| `resource_plan` | `task` | `task` |
| `sm_order` | `initiated_from` | `task` |
| `sm_task` | `initiated_from` | `task` |
| `sn_grc_profile` | `task` | `task` |
| `sn_hr_core_case` | `initiated_from` | `task` |
| `sn_hr_core_case` | `transferred_to` | `task` |
| `sn_hr_core_task` | `depends_on` | `task` |
| `sn_si_m2m_task_affected_user` | `task` | `task` |
| `sn_ti_m2m_task_observable` | `task` | `task` |
| `sysapproval_approver` | `sysapproval` | `task` |
| `task` | `parent` | `task` |
| `task` | `rejection_goto` | `task` |
| `task` | `universal_request` | `task` |
| `task_ci` | `task` | `task` |
| `task_cmdb_ci_business_app` | `task` | `task` |
| `task_cmdb_ci_service` | `task` | `task` |
| `task_outage` | `task` | `task` |
| `task_service_offering` | `task` | `task` |
| `task_sla` | `task` | `task` |
| `time_card` | `task` | `task` |

## Related tables and join paths

- `sn_si_task` — via sn_si_task.parent -> sn_si_incident. Response tasks of the incident
- `task_ci` — via task_ci.task -> sn_si_incident. Affected configuration items
- `task_cmdb_ci_service` — via task_cmdb_ci_service.task -> sn_si_incident. Affected (impacted) services
- `cmdb_ci` — via sn_si_incident.cmdb_ci -> cmdb_ci. Primary configuration item
- `sn_si_m2m_task_affected_user` — via sn_si_m2m_task_affected_user.task -> sn_si_incident. Affected users (many)
- `sn_si_unmatched_user` — via sn_si_unmatched_user.security_incident -> sn_si_incident. Affected users with no sys_user match
- `sn_ti_m2m_task_observable` — via sn_ti_m2m_task_observable.task -> sn_si_incident. Observables (IoCs) of the incident
- `sn_ti_m2m_task_sighting` — via sn_ti_m2m_task_sighting.task -> sn_si_incident. Sightings of observables
- `sn_ti_stix2_m2m_incident_attack` — via sn_ti_stix2_m2m_incident_attack.incident -> sn_si_incident. MITRE ATT&CK attack patterns and tactics
- `incident` — via sn_si_incident.incident -> incident. Single linked ITSM incident
- `problem` — via sn_si_incident.problem -> problem. Single linked problem
- `change_request` — via sn_si_incident.change_request -> change_request. Single linked change
- `sn_si_m2m_related_incident` — via sn_si_m2m_related_incident.security_incident -> sn_si_incident. Further linked ITSM incidents (column incident)
- `sn_si_m2m_related_problem` — via sn_si_m2m_related_problem.security_incident -> sn_si_incident. Further linked problems (column problem)
- `sn_si_m2m_related_change_request` — via sn_si_m2m_related_change_request.security_incident -> sn_si_incident. Further linked changes (column change_request)
- `sn_si_incident` — via sn_si_incident.parent_security_incident -> sn_si_incident. Parent and child security incidents
- `sn_si_phishing_email` — via sn_si_incident.phish_email -> sn_si_phishing_email; sn_si_phishing_email.security_incident -> sn_si_incident. Reported phishing email(s)
- `sn_vul_entry` — via sn_si_incident.vulnerability -> sn_vul_entry. Exploited vulnerability (Vulnerability Response)
- `sn_si_m2m_incident_customerservice_case` — via sn_si_m2m_incident_customerservice_case.sn_si_incident -> sn_si_incident. Linked customer service cases
- `sn_ti_m2m_case_task` — via sn_ti_m2m_case_task.task -> sn_si_incident. Security cases the incident was added to
- `sn_si_audit_log` — via sn_si_audit_log.task -> sn_si_incident. Enrichment and user-action audit log
- `sn_si_alert_sensor` — via sn_si_incident.alert_sensor -> sn_si_alert_sensor. Security tool the alert came from

## Notes for models

- Extends sm_order (Service Order, Service Management Core), NOT incident. It is a sibling of incident under task, so incident columns (caller_id, incident_state, problem_id, caused_by, rfc) do not exist here. The requester is caller/opened_for (from sm_order) or opened_by; the main affected person is affected_user.
- State values on sn_si_incident (sys_choice on this table, not task's): 10 Draft, 16 Analysis, 18 Contain, 19 Eradicate, 20 Recover, 100 Review, 3 Closed, 7 Cancelled. Use active=true for open incidents rather than state numbers. Substate: 1 Pending Problem, 2 Pending Change, 3 Pending Incident. Property sn_si.rollup_task_state (default true) moves the incident to Contain when a response task goes to Work In Progress.
- Category and subcategory have their own SIR choice lists on this table (for example Phishing, Malicious code activity, Denial of Service, Unauthorized access, malware, failed_login, ai_threat). Some values are the label text itself, so store/compare the value, not the label. Choosing a category can start the matching workflow template. contact_type (label Source) has SIR values such as siem, endpoint_security, ids_ips, firewall, email, threat_intelligence_security_center, vulnerability_response.
- Links to ITSM records, two mechanisms: (1) single references incident, problem and change_request on the security incident (the form's Create Incident / Create Problem / Create Change actions fill them, inferred from the column hints and the docs that say the new record is linked); (2) many-to-many tables sn_si_m2m_related_incident, sn_si_m2m_related_problem and sn_si_m2m_related_change_request (column security_incident plus incident / problem / change_request), used by the workspace's Link action under Other Records > IT records (inferred from table names and the docs). Read both. State changes on the linked IT record do not change the security incident; work notes on it are copied to the security incident (documented).
- Parent links, two columns: parent_security_incident groups security incidents under a main security incident (Child Security Incidents related list). The inherited task.parent is for a parent outside SIR, such as a major incident, problem or change. Closing or cancelling a parent closes or cancels its active children and cancels their active response tasks; parent work notes go to active children.
- Response tasks are sn_si_task rows whose inherited parent column points at the security incident (the task form's Parent field is the security incident; documented). There is no dedicated security_incident column on sn_si_task.
- Affected CIs: the standard task_ci table (task_ci.task = the security incident, ci_item = the CI); the primary CI is the inherited cmdb_ci. Affected services: task_cmdb_ci_service (computed by Refresh Impacted Services, optionally in the background via sn_si.refresh_impacted.event). Affected users: sn_si_m2m_task_affected_user (task, user); the single affected_user column is only the main one. Users that match no sys_user row are kept as text in sn_si_unmatched_user.
- Observables (IoCs such as IPs, hashes, URLs, domains, email addresses) are shared sn_ti_observable rows linked through sn_ti_m2m_task_observable (task, observable, context). The text columns source_ip, dest_ip, malware_hash, malware_url, referrer_url and other_ioc are free-text copies from the alert and are not observable records. Sightings link through sn_ti_m2m_task_sighting, IoCs through sn_ti_m2m_task_indicator, MITRE ATT&CK attack patterns through sn_ti_stix2_m2m_incident_attack.
- Restricted access: when enforce_restriction is true only sn_si.admin and the users in allowed_members or members of allowed_groups can see the record, even through search. special_access_read (label Read access) and special_access_write (label Privileged access) grant read-plus-work-notes or edit rights to people outside Security Operations. These glide_list columns hold comma-separated sys_ids; ACLs, not the columns, enforce them, so a query run as an admin still returns restricted rows.
- Scores: priority (task, 1 Critical to 5 Planning) orders the work; severity (1 High, 2 Medium, 3 Low), risk (1 Very High to 5 None) and business_criticality (label Business impact; 1 Critical, 2 High, 3 Non-critical) are set by severity calculators and calculator groups (sn_si_severity_calculator, sn_si_calculator); risk_score (0-100) is a separate rank recalculated when priority, business impact, affected users, services or vulnerable items change, unless risk_score_override is true. Colour bands in lists: 0-49 green, 50-79 orange, 80-100 red (properties sn_si.risk.score.*).
- Security incidents arrive from many channels: analysts on the form or SIR Workspace, the Security Incident catalog (is_catalog, templates in sn_si_incident_template), conversion of a security request (sn_si_request), SIEM/EDR/monitoring integrations through the import table sn_si_incident_import and its transform map (integration_source, alert_sensor, alert_rule, incident_detection_date record the source), and user-reported phishing (phish_email points at the sn_si_phishing_email row).
- vulnerability references sn_vul_entry, the Vulnerability Response library entry (for example a CVE); vulnerable items and vulnerability groups appear as related lists only when Vulnerability Response is installed.
- Number prefix is SIR (for example SIR0010001; inferred from common usage, sys_number was not exported).
- Instance check: plugin: Not on a base instance; created by the Security Incident Response plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/security-incident-response/what-is-sir.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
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
- https://www.servicenow.com/docs/r/security-management/security-incident-response/calculate-si-severity.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/sir-records.html
