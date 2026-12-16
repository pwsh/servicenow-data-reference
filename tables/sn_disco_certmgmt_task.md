---
table: sn_disco_certmgmt_task
label: "Certificate task"
extends: task
ancestors: [task]
group: cmdb-app
display_field: number
release: brazil
kind: table
availability: plugin (Certificate Inventory and Management)
sources:
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/automated-cert-requests.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/run-cert-discovery.html
---

# Certificate task [`sn_disco_certmgmt_task`]

> **Plugin table:** created by the **[Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md)** plugin; not on a base instance.

**TL;DR:** A task in the automated certificate process, where the platform itself calls the certificate authority. New, renewal and revocation tasks are child tables.

- Table name: `sn_disco_certmgmt_task`  |  Label: Certificate task  |  Release: Brazil
- Class chain: `sn_disco_certmgmt_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_disco_certmgmt_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `application` | Application | glide_list | `cmdb_ci_appl` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Applications that use the certificate. A list. |
| `application_server` | Application server | glide_list | `cmdb_ci_app_server` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Application servers that use the certificate. A list. |
| `application_services` | Application services | glide_list | `cmdb_ci_service_auto` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Application services that depend on the certificate. A list. |
| `approval_group` | Task Approval Group | reference | `sys_user_group` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Group that has to approve the task. |
| `auto_renew_days_before_expiry` | Auto renew days before expiry | integer |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | How many days before expiry the automatic renewal starts. |
| `auto_renew_enabled` | Auto renew enabled | boolean |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | True if renewal happens without a person asking for it. |
| `certificate` | Certificate | reference | `cmdb_ci_certificate` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Certificate the task is about. Probably empty for a new request until it is issued (not checked). |
| `certificate_id` | Certificate id | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Identifier of the certificate at the certificate authority. |
| `certificate_manager` | Certificate Manager | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | System that manages the certificate. The starting value is servicenow. |
| `certificate_owner` | Certificate owner | reference | `sys_user` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Person the certificate is requested or renewed for. |
| `certificate_owner_group` | Certificate owner group | reference | `sys_user_group` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Group that owns and uses the certificate. |
| `certificate_purpose` | Certificate purpose | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Whether the certificate is for internal or external use. |
| `country` | Country | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Country to put in the certificate request. |
| `credential_alias` | Credential alias | reference | `sys_alias` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Alias of the credentials used to call the certificate authority. |
| `csr` | Certificate signing request (CSR) | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Text of the signing request sent to the authority. Leave out of reports. |
| `email` | Email Address | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Email address to put in the certificate request. |
| `environment` | Environment | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Environment in which the certificate will be used. |
| `flow_context_id` | Flow Execution Context Id | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Technical identifier of the flow run that handles the task. |
| `key_algorithm` | Key Algorithm for CSR Generation | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Key type and length for the signing request when CyberArk creates it. |
| `locality` | Locality | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | City to put in the certificate request. |
| `opened_through` | Opened through | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | How the task started: a catalog request, the scheduled job or an AI agent. |
| `order_id` | Order id | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Order identifier at the certificate authority. |
| `organization` | Organization | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Organization to put in the certificate request. |
| `organizational_unit` | Organizational unit | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Department or unit to put in the certificate request. Free text. |
| `private_key_reference` | Private key reference | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Identifier of the private key in the vault. Not the key itself. |
| `province` | Province | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | State or province to put in the certificate request. |
| `renewal_tracking` | Renewal tracking | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Whether later renewal tasks are wanted, and with which priority. |
| `request_id` | Request id | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Request identifier at the certificate authority. |
| `routing_policy` | Routing policy | reference | `sn_disco_certmgmt_routing_policy` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Policy that decides the authority, the approval and the assignment. |
| `subject_alternative_name` | Subject alternative name | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Host names the certificate should cover. Plain text here, unlike on cmdb_ci_certificate. |
| `subject_common_name` | Subject common name | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Main host name of the requested certificate. |
| `trigger_id` | Trigger id | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Technical identifier set when the task was created. |
| `validity_period` | Validity period (In Days) | integer |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Requested lifetime in days. The manual task table uses months. |
| `vault_type` | Vault type | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Product that stores the private key. |

## Inherited columns available on `sn_disco_certmgmt_task`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_disco_certmgmt_task`.

| Column | Type | References | Defined on |
|---|---|---|---|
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

### Choice values for `sn_disco_certmgmt_task.certificate_purpose`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `internal` | Internal |
| `external` | External |

### Choice values for `sn_disco_certmgmt_task.environment`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `development` | Development |
| `disaster_recovery` | Disaster recovery |
| `production` | Production |
| `sub_production` | Sub-Production |

### Choice values for `sn_disco_certmgmt_task.opened_through`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `service_catalog` | Semi-Automated |
| `scheduled_job` | Fully-Automated |
| `ai_agent` | AI Agent Assisted |

### Choice values for `sn_disco_certmgmt_task.renewal_tracking`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `priority1` | Create priority 1 tasks |
| `priority3` | Create priority 3 tasks |
| `none` | Do not create renewal tasks |

## Outgoing references from `sn_disco_certmgmt_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `application` | `cmdb_ci_appl` | comma-separated sys_ids; split then join |
| `application_server` | `cmdb_ci_app_server` | comma-separated sys_ids; split then join |
| `application_services` | `cmdb_ci_service_auto` | comma-separated sys_ids; split then join |
| `approval_group` | `sys_user_group` | `approval_group.name` |
| `certificate` | `cmdb_ci_certificate` | `certificate.subject_common_name` |
| `certificate_owner` | `sys_user` | `certificate_owner.name` |
| `certificate_owner_group` | `sys_user_group` | `certificate_owner_group.name` |
| `credential_alias` | `sys_alias` | `credential_alias.?` |
| `routing_policy` | `sn_disco_certmgmt_routing_policy` | `routing_policy.?` |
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

## Incoming references (tables that point at `sn_disco_certmgmt_task` or its parents)

| From table | Column | Points at |
|---|---|---|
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

- `cmdb_ci_certificate` — via sn_disco_certmgmt_task.certificate -> cmdb_ci_certificate. Certificate
- `sys_user` — via sn_disco_certmgmt_task.certificate_owner -> sys_user. Owner
- `sys_user_group` — via sn_disco_certmgmt_task.certificate_owner_group / approval_group -> sys_user_group. Owner and approval group
- `cmdb_ci_appl` — via sn_disco_certmgmt_task.application -> cmdb_ci_appl. Applications (list)
- `task` — via extends task. Number, assignment, dates

## Notes for models

- The checked instance has no rows, so nothing here was tested against data.
- Two tables have the label Certificate task. This one is for the automated process, sn_disco_certmgmt_certificate_task is for the manual one. A complete report needs both.
- State values differ from other tasks: 1 Work In Progress, 2 Completed, 3 Failed. Do not reuse the usual rule that 3 means closed complete.
- sys_class_name shows the kind: sn_disco_certmgmt_new_task, sn_disco_certmgmt_renew_task or sn_disco_certmgmt_revoke_task.
- validity_period is in days here and in months on the manual table.
- application, application_server and application_services are lists.
- Instance check: plugin: Not on a base instance; created by the Certificate Inventory and Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/discovery/automated-cert-requests.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/run-cert-discovery.html
