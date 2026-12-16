---
table: cmdb_ci_certificate
label: "Unique Certificate"
extends: cmdb_ci
ancestors: [cmdb_ci, cmdb]
group: cmdb-app
display_field: subject_common_name
release: brazil
kind: table
availability: plugin (CMDB CI Class Models)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-tls.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/manual-cert-requests.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/run-cert-discovery.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/maintain-cert-chain-relationships.html
---

# Unique Certificate [`cmdb_ci_certificate`]

> **Plugin table:** created by the **[CMDB CI Class Models](../plugins/discovery.md)** plugin; not on a base instance.

**TL;DR:** One TLS certificate, stored once however many places use it. This is the table for expiry reports.

- Table name: `cmdb_ci_certificate`  |  Label: Unique Certificate  |  Release: Brazil
- Class chain: `cmdb_ci_certificate` → `cmdb_ci` → `cmdb`
- Display field: `subject_common_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_ci_certificate`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `cert_template` | Certificate Template | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Template at the certificate authority from which the certificate was issued. |
| `certificate_file` | Certificate file | file_attachment |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | The certificate itself as a file. Leave out of exports. |
| `effective_revocation_date` | Effective Revocation Date | glide_date_time |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | When the revocation took effect. Empty if not revoked. |
| `fingerprint` | Fingerprint | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Hash that identifies the certificate. Best key for matching the same certificate across sources. |
| `fingerprint_algorithm` | Fingerprint algorithm | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Method used to calculate the fingerprint. |
| `is_ca` | Is certificate authority | boolean |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | True for certificates of an authority, such as root and intermediate. Exclude them when you list server certificates. |
| `is_self_signed` | Is self-signed | boolean |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | True if the certificate signed itself instead of being issued by an authority. |
| `issuer` | Issuer | reference | `cmdb_ci_certificate` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Certificate that signed this one. Can be empty when the chain is incomplete. |
| `issuer_common_name` | Issuer common name | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Short name of the issuer. Use it to group by certificate authority. |
| `issuer_distinguished_name` | Issuer distinguished name | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Full name of the issuer with organization and country. |
| `key_size` | Key size | integer |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Length of the key in bits. Use it to find weak keys. |
| `other_state` | Other state | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | State in words, for when state is Other (inferred). |
| `renewal_tracking` | Renewal tracking | string (choice) |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Whether renewal tasks are created before expiry, and with which priority. |
| `request_resolution_date` | Request Resolution Date | glide_date_time |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | When the certificate authority settled the request. |
| `request_revocation_date` | Request Revocation Date | glide_date_time |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | When someone asked for the revocation. The revocation itself has its own date. |
| `request_submission_date` | Request Submission Date | glide_date_time |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | When the certificate was requested. |
| `request_type` | Request Type | string (choice) |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Format in which the certificate was requested. Technical. |
| `requester_name` | Requester Name | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Requester as plain text. Not a link to sys_user. |
| `revocation_reason` | Revocation Reason | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Why the certificate was revoked. |
| `root_issuer` | Root issuer | reference | `cmdb_ci_certificate` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Certificate at the top of the chain. |
| `service_type` | Service type | string (choice) |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Whether the certificate protects internal or external services. |
| `signature_algorithm` | Signature algorithm | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Method used for the signature. Use it to find outdated ones such as SHA-1. |
| `state` | State | string (choice) |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Life stage of the certificate. Has no value for expired, so compare valid_to with today. |
| `subject_alternative_name` | Subject alternative name | glide_list | `certificate_domain` | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | All host names the certificate covers, as links to certificate_domain. A list. |
| `subject_common_name` | Subject common name | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Main host name of the certificate. Use it as the label. |
| `subject_country` | Subject country | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Country of the certificate holder as a two-letter code. |
| `subject_distinguished_name` | Subject distinguished name | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Full name of the holder, with all parts in one text. |
| `subject_email` | Subject email | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Email address given for the holder. |
| `subject_locality` | Subject locality | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | City of the certificate holder. |
| `subject_organization` | Subject organization | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Organization the certificate was issued to. |
| `subject_organizational_unit` | Subject organizational unit | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Department or unit named in the certificate. Free text, not a link to cmn_department. |
| `subject_state` | Subject state | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | State or province of the holder. Not the state of the certificate. |
| `template_enrollment_flags` | Template Enrollment Flags | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Technical flags of the authority's template. |
| `thumb_print` | Certificate ThumbPrint | string |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Thumbprint of the certificate. Prefer fingerprint for matching. |
| `valid_from` | Valid from | glide_date_time |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | First moment the certificate is valid. |
| `valid_to` | Valid to | glide_date_time |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | Expiry date and time. Main column for expiry reports. |
| `version` | Version | integer |  | instance, plugin: [CMDB CI Class Models](../plugins/discovery.md) | X.509 version number. Technical. |

## Inherited columns available on `cmdb_ci_certificate`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_ci_certificate`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `name` | string |  | `cmdb_ci` |
| `asset_tag` | string |  | `cmdb_ci` |
| `serial_number` | string |  | `cmdb_ci` |
| `model_number` | string |  | `cmdb_ci` |
| `model_id` | reference | `cmdb_model` | `cmdb_ci` |
| `manufacturer` | reference | `core_company` | `cmdb_ci` |
| `vendor` | reference | `core_company` | `cmdb_ci` |
| `company` | reference | `core_company` | `cmdb_ci` |
| `owned_by` | reference | `sys_user` | `cmdb_ci` |
| `managed_by` | reference | `sys_user` | `cmdb_ci` |
| `assigned_to` | reference | `sys_user` | `cmdb_ci` |
| `supported_by` | reference | `sys_user` | `cmdb_ci` |
| `support_group` | reference | `sys_user_group` | `cmdb_ci` |
| `assignment_group` | reference | `sys_user_group` | `cmdb_ci` |
| `change_control` | reference | `sys_user_group` | `cmdb_ci` |
| `cost_center` | reference | `cmn_cost_center` | `cmdb_ci` |
| `department` | reference | `cmn_department` | `cmdb_ci` |
| `location` | reference | `cmn_location` | `cmdb_ci` |
| `asset` | reference | `alm_asset` | `cmdb_ci` |
| `maintenance_schedule` | reference | `cmn_schedule` | `cmdb_ci` |
| `schedule` | reference | `cmn_schedule` | `cmdb_ci` |
| `install_status` | integer |  | `cmdb_ci` |
| `operational_status` | integer |  | `cmdb_ci` |
| `category` | string |  | `cmdb_ci` |
| `subcategory` | string |  | `cmdb_ci` |
| `short_description` | string |  | `cmdb_ci` |
| `comments` | string |  | `cmdb_ci` |
| `attributes` | string |  | `cmdb_ci` |
| `ip_address` | ip_addr |  | `cmdb_ci` |
| `mac_address` | string |  | `cmdb_ci` |
| `fqdn` | string |  | `cmdb_ci` |
| `dns_domain` | string |  | `cmdb_ci` |
| `discovery_source` | string |  | `cmdb_ci` |
| `first_discovered` | glide_date_time |  | `cmdb_ci` |
| `last_discovered` | glide_date_time |  | `cmdb_ci` |
| `correlation_id` | string |  | `cmdb_ci` |
| `start_date` | glide_date_time |  | `cmdb_ci` |
| `install_date` | glide_date_time |  | `cmdb_ci` |
| `assigned` | glide_date_time |  | `cmdb_ci` |
| `checked_in` | glide_date_time |  | `cmdb_ci` |
| `checked_out` | glide_date_time |  | `cmdb_ci` |
| `due` | glide_date_time |  | `cmdb_ci` |
| `due_in` | string |  | `cmdb_ci` |
| `order_date` | glide_date_time |  | `cmdb_ci` |
| `delivery_date` | glide_date_time |  | `cmdb_ci` |
| `purchase_date` | glide_date |  | `cmdb_ci` |
| `warranty_expiration` | glide_date |  | `cmdb_ci` |
| `cost` | float |  | `cmdb_ci` |
| `cost_cc` | string |  | `cmdb_ci` |
| `gl_account` | string |  | `cmdb_ci` |
| `po_number` | string |  | `cmdb_ci` |
| `invoice_number` | string |  | `cmdb_ci` |
| `lease_id` | string |  | `cmdb_ci` |
| `justification` | string |  | `cmdb_ci` |
| `fault_count` | integer |  | `cmdb_ci` |
| `can_print` | boolean |  | `cmdb_ci` |
| `monitor` | boolean |  | `cmdb_ci` |
| `skip_sync` | boolean |  | `cmdb_ci` |
| `unverified` | boolean |  | `cmdb_ci` |
| `duplicate_of` | reference | `cmdb_ci` | `cmdb_ci` |
| `attestation_score` | integer |  | `cmdb_ci` |
| `attestation_status` | string |  | `cmdb_ci` |
| `attested` | boolean |  | `cmdb_ci` |
| `attested_by` | reference | `sys_user` | `cmdb_ci` |
| `attested_date` | glide_date_time |  | `cmdb_ci` |
| `business_unit` | reference | `business_unit` | `cmdb_ci` |
| `environment` | string |  | `cmdb_ci` |
| `life_cycle_stage` | reference | `life_cycle_stage` | `cmdb_ci` |
| `life_cycle_stage_status` | reference | `life_cycle_stage_status` | `cmdb_ci` |
| `managed_by_group` | reference | `sys_user_group` | `cmdb_ci` |
| `product_instance_id` | string |  | `cmdb_ci` |
| `cmdb_ot_entity` | reference | `cmdb_ot_entity` | `cmdb_ci` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `cmdb_ci_certificate.renewal_tracking`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `priority1` | Create priority 1 tasks |
| `priority3` | Create priority 3 tasks |
| `none` | Do not create renewal tasks |

### Choice values for `cmdb_ci_certificate.request_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `pkcs10` | PKCS10 |
| `pkcs7` | PKCS7 |
| `cmc` | CMC |
| `cert` | CERT |
| `scep` | SCEP |
| `other` | Other |

### Choice values for `cmdb_ci_certificate.service_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `external` | External |
| `internal` | Internal |

### Choice values for `cmdb_ci_certificate.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `issued` | Issued |
| `installed` | Installed |
| `revoked` | Revoked |
| `retired` | Retired |
| `other` | Other |

## Outgoing references from `cmdb_ci_certificate` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `issuer` | `cmdb_ci_certificate` | `issuer.subject_common_name` |
| `root_issuer` | `cmdb_ci_certificate` | `root_issuer.subject_common_name` |
| `subject_alternative_name` | `certificate_domain` | comma-separated sys_ids; split then join |
| `model_id` | `cmdb_model` | `model_id.display_name` |
| `manufacturer` | `core_company` | `manufacturer.name` |
| `vendor` | `core_company` | `vendor.name` |
| `company` | `core_company` | `company.name` |
| `owned_by` | `sys_user` | `owned_by.name` |
| `managed_by` | `sys_user` | `managed_by.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `supported_by` | `sys_user` | `supported_by.name` |
| `support_group` | `sys_user_group` | `support_group.name` |
| `assignment_group` | `sys_user_group` | `assignment_group.name` |
| `change_control` | `sys_user_group` | `change_control.name` |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `department` | `cmn_department` | `department.name` |
| `location` | `cmn_location` | `location.name` |
| `asset` | `alm_asset` | `asset.display_name` |
| `maintenance_schedule` | `cmn_schedule` | `maintenance_schedule.name` |
| `schedule` | `cmn_schedule` | `schedule.name` |
| `duplicate_of` | `cmdb_ci` | `duplicate_of.name` |
| `attested_by` | `sys_user` | `attested_by.name` |
| `business_unit` | `business_unit` | `business_unit.name` |
| `life_cycle_stage` | `life_cycle_stage` | `life_cycle_stage.?` |
| `life_cycle_stage_status` | `life_cycle_stage_status` | `life_cycle_stage_status.?` |
| `managed_by_group` | `sys_user_group` | `managed_by_group.name` |
| `cmdb_ot_entity` | `cmdb_ot_entity` | `cmdb_ot_entity.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_ci_certificate` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_certificate` | `issuer` | `cmdb_ci_certificate` |
| `cmdb_ci_certificate` | `root_issuer` | `cmdb_ci_certificate` |
| `sn_disco_certmgmt_certificate_task` | `root_issuer` | `cmdb_ci_certificate` |
| `sn_disco_certmgmt_cmdb_installed_certificate` | `certificate` | `cmdb_ci_certificate` |
| `sn_disco_certmgmt_task` | `certificate` | `cmdb_ci_certificate` |
| `alm_asset` | `ci` | `cmdb_ci` |
| `alm_entitlement` | `allocated_to` | `cmdb_ci` |
| `apm_app_indicator_score` | `cmdb_ci_business_app` | `cmdb_ci` |
| `apm_app_score` | `cmdb_ci_business_app` | `cmdb_ci` |
| `cmdb_ci` | `duplicate_of` | `cmdb_ci` |
| `cmdb_ci_db_catalog` | `database_instance` | `cmdb_ci` |
| `cmdb_ci_ip_address` | `owned_by_cmdb_ci` | `cmdb_ci` |
| `cmdb_ci_lb_interface` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_pool` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_pool_member` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_service` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_lb_vlan` | `load_balancer` | `cmdb_ci` |
| `cmdb_ci_network_adapter` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_ci_outage` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_health_result` | `ci` | `cmdb_ci` |
| `cmdb_key_value` | `configuration_item` | `cmdb_ci` |
| `cmdb_outage_ci_mtom` | `ci_item` | `cmdb_ci` |
| `cmdb_rel_ci` | `child` | `cmdb_ci` |
| `cmdb_rel_ci` | `parent` | `cmdb_ci` |
| `cmdb_sam_sw_install` | `installed_on` | `cmdb_ci` |
| `cmdb_serial_number` | `cmdb_ci` | `cmdb_ci` |
| `cmdb_software_instance` | `installed_on` | `cmdb_ci` |
| `contract_rel_ci` | `ci_item` | `cmdb_ci` |
| `fm_expense_line` | `ci` | `cmdb_ci` |
| `incident_alert` | `source_ci` | `cmdb_ci` |
| `kb_knowledge` | `cmdb_ci` | `cmdb_ci` |
| `sc_req_item` | `configuration_item` | `cmdb_ci` |
| `sn_apm_tpm_discovered_technology` | `installed_on` | `cmdb_ci` |
| `sn_bia_dependency` | `configuration_item` | `cmdb_ci` |
| `sn_devops_step` | `configuration_item` | `cmdb_ci` |
| `sn_grc_profile` | `cmdb_ci` | `cmdb_ci` |
| `sn_vul_app_vulnerable_item` | `cmdb_ci` | `cmdb_ci` |
| `sn_vul_detection` | `cmdb_ci` | `cmdb_ci` |
| `sn_vul_remediation_task` | `cmdb_ci` | `cmdb_ci` |
| `sn_vul_vulnerable_item` | `cmdb_ci` | `cmdb_ci` |
| `sn_vulc_result` | `cmdb_ci` | `cmdb_ci` |
| `svc_ci_assoc` | `ci_id` | `cmdb_ci` |
| `task` | `cmdb_ci` | `cmdb_ci` |
| `task_ci` | `ci_item` | `cmdb_ci` |
| `task_ci` | `swapped_ci` | `cmdb_ci` |
| `task_cmdb_ci_service` | `cmdb_ci_service` | `cmdb_ci` |

## Related tables and join paths

- `sn_disco_certmgmt_cmdb_installed_certificate` — via sn_disco_certmgmt_cmdb_installed_certificate.certificate -> cmdb_ci_certificate. Where it is installed
- `sn_disco_certmgmt_task` — via sn_disco_certmgmt_task.certificate -> cmdb_ci_certificate. Automated request, renewal and revocation
- `cmdb_ci_certificate` — via cmdb_ci_certificate.issuer / root_issuer -> cmdb_ci_certificate. Certificate chain
- `sys_user` — via cmdb_ci_certificate.assigned_to -> sys_user. Responsible person
- `sys_user_group` — via cmdb_ci_certificate.assignment_group -> sys_user_group. Responsible group

## Notes for models

- The checked instance has no rows, so nothing here was tested against data.
- Expiry report: filter on valid_to, leave out state revoked and retired, and leave out is_ca = true if you want server certificates only. No state value means expired.
- Responsible people: the docs say renewal tasks take assigned_to and assignment_group from the certificate. Both are inherited from cmdb_ci. If they are empty, use the owner or support group of the server.
- Where it is installed: sn_disco_certmgmt_cmdb_installed_certificate.certificate points here, and its server column points to the server or load balancer. One certificate can have many installations, so count distinct certificates.
- A renewed certificate is normally a new row with a new fingerprint (inferred). Check for a later certificate with the same common name before you raise an alarm.
- A daily job creates renewal tasks, by default 60 days before expiry, and an incident when a certificate expires without a replacement. The default of renewal_tracking in the export is none, so check the setting on your instance.
- Rows come from discovery or import. The docs say they cannot be added by hand.
- Instance check: plugin: Not on a base instance; created by the CMDB CI Class Models plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-tls.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/manual-cert-requests.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/run-cert-discovery.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/maintain-cert-chain-relationships.html
