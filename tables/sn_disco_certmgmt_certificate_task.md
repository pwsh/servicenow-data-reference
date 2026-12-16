---
table: sn_disco_certmgmt_certificate_task
label: "Certificate task"
extends: task
ancestors: [task]
group: cmdb-app
display_field: number
release: brazil
kind: table
availability: plugin (Certificate Inventory and Management)
sources:
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/manual-cert-requests.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/create-renew-cert-requests.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/archive-cert-task.html
---

# Certificate task [`sn_disco_certmgmt_certificate_task`]

> **Plugin table:** created by the **[Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md)** plugin; not on a base instance.

**TL;DR:** A task in the manual certificate process: a request for a new certificate or a renewal that people carry out with the certificate authority.

- Table name: `sn_disco_certmgmt_certificate_task`  |  Label: Certificate task  |  Release: Brazil
- Class chain: `sn_disco_certmgmt_certificate_task` → `task`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_disco_certmgmt_certificate_task`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `application` | Application | reference | `cmdb_ci_appl` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Application that uses the certificate. |
| `approver` | Approver | reference | `sys_user` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Person who has to approve the request. |
| `certificate_authority` | Certificate authority | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Authority that should issue the certificate. |
| `certificate_common_name` | Certificate common name | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Main host name of the certificate. |
| `certificate_expiration_date` | Certificate expiration date | glide_date_time |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | When the certificate expires, as stored on the task. Prefer valid_to on the CI. |
| `certificate_format` | Certificate Format | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | File format wanted for the certificate. |
| `certificate_task_type` | Certificate task type | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Whether a new certificate or a renewal is wanted. |
| `certificate_type` | Certificate type | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Kind of certificate, by validation level or by number of names covered. |
| `csr` | Certificate Signing Request (CSR) | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Text of the signing request. Leave out of reports. |
| `environment` | Environment | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Environment in which the certificate will be used. |
| `externally_signed` | Externally signed | boolean |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | True if an outside authority signs the certificate. |
| `installer_group` | Installer group | reference | `cmdb_ci_group` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Group that installs the certificate. Points to a CI group, not to sys_user_group. |
| `maintenance_group` | Maintenance group | reference | `cmdb_ci_group` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Group that maintains the certificate. Points to a CI group, not to sys_user_group. |
| `other_certificate_authority` | Other certificate authority | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Name of the authority when certificate_authority is Others. |
| `other_certificate_type` | Other certificate type | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Kind of certificate when certificate_type is Others. |
| `requested_for` | Requested for | reference | `sys_user` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Person the certificate is for. On renewals it comes from assigned_to of the certificate. |
| `root_issuer` | Root issuer | reference | `cmdb_ci_certificate` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Certificate at the top of the chain of the one being renewed. |
| `subject_alternative_name` | Subject Alternative Name | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Host names the certificate should cover, as text. |
| `validity_period` | Validity period (In Months) | integer |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Requested lifetime in months. The automated task table uses days. |

## Inherited columns available on `sn_disco_certmgmt_certificate_task`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_disco_certmgmt_certificate_task`.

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

### Choice values for `sn_disco_certmgmt_certificate_task.certificate_authority`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `sectigo_comodo_certificate_authority` | Sectigo (Comodo) Certificate Authority |
| `geotrust_certificate_authority` | GeoTrust Certificate Authority |
| `rapidssl_certificate_authority` | RapidSSL Certificate Authority |
| `entrust_certificate_authority` | Entrust Certificate Authority |
| `symantec_certificate_authority` | Symantec Certificate Authority |
| `thawte_certificate_authority` | Thawte Certificate Authority |
| `others` | Others |

### Choice values for `sn_disco_certmgmt_certificate_task.certificate_format`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `PEM` | PEM |
| `DER` | DER |
| `PKCS12` | PKCS12 |

### Choice values for `sn_disco_certmgmt_certificate_task.certificate_task_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `new` | New |
| `renewal` | Renewal |

### Choice values for `sn_disco_certmgmt_certificate_task.certificate_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `organization_validated_certificate` | Organization Validated Certificate (OV SSL) |
| `domain_validated_certificate` | Domain Validated Certificate (DV SSL) |
| `extended_validation_certificate` | Extended Validation Certificate (EV SSL) |
| `single_name_ssl_certificate` | Single-name SSL Certificate |
| `subject_alternative_name_certificate` | Subject Alternative Name / Multi-Domain SSL Certificate (MDC) |
| `wildcard_ssl_certificate` | Wildcard SSL Certificate |
| `multi_domain_wildcard_ssl_certificate` | Multi Domain Wildcard SSL Certificate |
| `unified_communications_certificate` | Unified Communications Certificate (UCC) |
| `others` | Others |

### Choice values for `sn_disco_certmgmt_certificate_task.environment`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `development` | Development |
| `disaster_recovery` | Disaster recovery |
| `production` | Production |
| `sub_production` | Sub-Production |

## Outgoing references from `sn_disco_certmgmt_certificate_task` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `application` | `cmdb_ci_appl` | `application.name` |
| `approver` | `sys_user` | `approver.name` |
| `installer_group` | `cmdb_ci_group` | `installer_group.name` |
| `maintenance_group` | `cmdb_ci_group` | `maintenance_group.name` |
| `requested_for` | `sys_user` | `requested_for.name` |
| `root_issuer` | `cmdb_ci_certificate` | `root_issuer.subject_common_name` |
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

## Incoming references (tables that point at `sn_disco_certmgmt_certificate_task` or its parents)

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

- `cmdb_ci_group` — via sn_disco_certmgmt_certificate_task.installer_group / maintenance_group -> cmdb_ci_group. CI groups
- `cmdb_ci_appl` — via sn_disco_certmgmt_certificate_task.application -> cmdb_ci_appl. Application
- `sys_user` — via sn_disco_certmgmt_certificate_task.requested_for / approver -> sys_user. People
- `cmdb_ci_certificate` — via sn_disco_certmgmt_certificate_task.root_issuer -> cmdb_ci_certificate. Root certificate only
- `task` — via extends task. Number, state, assignment, priority

## Notes for models

- The checked instance has no rows, so nothing here was tested against data.
- Two tables have the label Certificate task. The automated process uses sn_disco_certmgmt_task.
- The columns added by this table hold no reference to the certificate itself. Match on certificate_common_name, or see whether cmdb_ci from task is filled (not checked).
- Renewal tasks are created by a daily job, by default 60 days before expiry, with priority 3. No second task is made while one exists for the certificate.
- On renewals assigned_to and requested_for come from assigned_to of the certificate, and assignment_group is copied too.
- installer_group and maintenance_group point to cmdb_ci_group, not to sys_user_group. Use assignment_group from task for people.
- An archive rule for closed tasks older than a year exists but is off by default.
- Instance check: plugin: Not on a base instance; created by the Certificate Inventory and Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/discovery/manual-cert-requests.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/create-renew-cert-requests.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/archive-cert-task.html
