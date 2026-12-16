---
plugin: certificate-inventory-and-management
title: "Certificate Inventory and Management"
plugin_id: "sn_disco_certmgmt"
kind: store_app
labels: ["Certificate Inventory and Management"]
export: instance-planning
release: brazil
doc_type: plugin
---

# Certificate Inventory and Management

Finds TLS certificates, records where they are installed, and handles requests, renewals and revocations. Security and infrastructure teams use it to avoid outages from expired certificates.

## What it adds

- A record for each place where a certificate is installed.
- Two task tables: one for manual requests and one, with three child tables, for requests the platform sends to the certificate authority.
- Routing policies that choose the authority and the groups.
- Notification policies for expiring and expired certificates.

## Install and dependencies

- Name: Certificate Inventory and Management (`sn_disco_certmgmt`)
- Kind: store_app, version 4.5.0
- Checked in export `instance-planning`.
- Packages (`sys_package` names used in `plugin` tags): Certificate Inventory and Management
- Requires:
  - CMDB CI Class Models, which owns the certificate class
  - Discovery, to find certificates

## License

A store app. A paid subscription is normally needed in production (inferred, not checked in the docs). It installed on the developer instance.

## On the developer instance (PDI)

- Installed with the demo data option on 2026-12-16, but the certificate, installation and task tables are empty. Only setup rows exist: 12 certificate authorities, 7 API addresses and 6 notification policies.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | One certificate. The class belongs to the CMDB CI Class Models app. | Discovery, certificate import or a certificate authority scan. |
| [`sn_disco_certmgmt_cmdb_installed_certificate`](../tables/sn_disco_certmgmt_cmdb_installed_certificate.md) | One place where a certificate was found. | Certificate discovery. |
| [`sn_disco_certmgmt_certificate_task`](../tables/sn_disco_certmgmt_certificate_task.md) | One manual request or renewal. | A daily job before expiry, or users in the service catalog. |
| [`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) | One automated request, renewal or revocation. | Users in the service catalog, a scheduled job or an AI agent. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_disco_certmgmt_certificate_task`](../tables/sn_disco_certmgmt_certificate_task.md) | Certificate task | [`task`](../tables/task.md) | yes | A task in the manual certificate process: a request for a new certificate or a renewal that people carry out with the certificate authority. |
| [`sn_disco_certmgmt_cmdb_installed_certificate`](../tables/sn_disco_certmgmt_cmdb_installed_certificate.md) | Installed Certificate | [`cmdb`](../tables/cmdb.md) | yes | One place where a certificate was found, such as a port on a server. |
| [`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) | Certificate task | [`task`](../tables/task.md) | yes | A task in the automated certificate process, where the platform itself calls the certificate authority. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [certificate-inventory-and-management-catalog.md](certificate-inventory-and-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Certificate Inventory and Management | 21 | 246 | [`sn_disco_certmgmt_certificate_task`](../tables/sn_disco_certmgmt_certificate_task.md), [`sn_disco_certmgmt_cmdb_installed_certificate`](../tables/sn_disco_certmgmt_cmdb_installed_certificate.md), [`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) |

## Columns added to existing tables

_None found._

## Choices added

_None found._

## Columns of the new tables

### [`sn_disco_certmgmt_certificate_task`](../tables/sn_disco_certmgmt_certificate_task.md) Certificate task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `application` | Application | reference | [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md) | Application that uses the certificate. |
| `approver` | Approver | reference | [`sys_user`](../tables/sys_user.md) | Person who has to approve the request. |
| `certificate_authority` | Certificate authority | string |  | Authority that should issue the certificate. |
| `certificate_common_name` | Certificate common name | string |  | Main host name of the certificate. |
| `certificate_expiration_date` | Certificate expiration date | glide_date_time |  | When the certificate expires, as stored on the task. Prefer valid_to on the CI. |
| `certificate_format` | Certificate Format | string |  | File format wanted for the certificate. |
| `certificate_task_type` | Certificate task type | string |  | Whether a new certificate or a renewal is wanted. |
| `certificate_type` | Certificate type | string |  | Kind of certificate, by validation level or by number of names covered. |
| `csr` | Certificate Signing Request (CSR) | string |  | Text of the signing request. Leave out of reports. |
| `environment` | Environment | string |  | Environment in which the certificate will be used. |
| `externally_signed` | Externally signed | boolean |  | True if an outside authority signs the certificate. |
| `installer_group` | Installer group | reference | [`cmdb_ci_group`](../tables/cmdb_ci_group.md) | Group that installs the certificate. Points to a CI group, not to sys_user_group. |
| `maintenance_group` | Maintenance group | reference | [`cmdb_ci_group`](../tables/cmdb_ci_group.md) | Group that maintains the certificate. Points to a CI group, not to sys_user_group. |
| `other_certificate_authority` | Other certificate authority | string |  | Name of the authority when certificate_authority is Others. |
| `other_certificate_type` | Other certificate type | string |  | Kind of certificate when certificate_type is Others. |
| `requested_for` | Requested for | reference | [`sys_user`](../tables/sys_user.md) | Person the certificate is for. On renewals it comes from assigned_to of the certificate. |
| `root_issuer` | Root issuer | reference | [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | Certificate at the top of the chain of the one being renewed. |
| `subject_alternative_name` | Subject Alternative Name | string |  | Host names the certificate should cover, as text. |
| `validity_period` | Validity period (In Months) | integer |  | Requested lifetime in months. The automated task table uses days. |

### [`sn_disco_certmgmt_cmdb_installed_certificate`](../tables/sn_disco_certmgmt_cmdb_installed_certificate.md) Installed Certificate

Extends [`cmdb`](../tables/cmdb.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `certificate` | Unique Certificate | reference | [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | Unique certificate found at this place. Holds the expiry date and the names. |
| `discovery_method` | Discovery method | string |  | How the certificate was found: on the host, from a remote scan, by URL or from the authority. |
| `path` | Path | string |  | Where the certificate was found, such as a file path. |
| `port` | Port | integer |  | Network port on which the certificate was presented. |
| `server` | Server | reference | [`cmdb_ci_server`](../tables/cmdb_ci_server.md) | Server that holds the certificate. Load balancers are a server class and fit here too. |
| `source` | Source | string |  | IP address or URL that was scanned. Useful when server is empty. |

### [`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) Certificate task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `application` | Application | glide_list | [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md) | Applications that use the certificate. A list. |
| `application_server` | Application server | glide_list | [`cmdb_ci_app_server`](../tables/cmdb_ci_app_server.md) | Application servers that use the certificate. A list. |
| `application_services` | Application services | glide_list | [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md) | Application services that depend on the certificate. A list. |
| `approval_group` | Task Approval Group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that has to approve the task. |
| `auto_renew_days_before_expiry` | Auto renew days before expiry | integer |  | How many days before expiry the automatic renewal starts. |
| `auto_renew_enabled` | Auto renew enabled | boolean |  | True if renewal happens without a person asking for it. |
| `certificate` | Certificate | reference | [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | Certificate the task is about. Probably empty for a new request until it is issued (not checked). |
| `certificate_id` | Certificate id | string |  | Identifier of the certificate at the certificate authority. |
| `certificate_manager` | Certificate Manager | string |  | System that manages the certificate. The starting value is servicenow. |
| `certificate_owner` | Certificate owner | reference | [`sys_user`](../tables/sys_user.md) | Person the certificate is requested or renewed for. |
| `certificate_owner_group` | Certificate owner group | reference | [`sys_user_group`](../tables/sys_user_group.md) | Group that owns and uses the certificate. |
| `certificate_purpose` | Certificate purpose | string |  | Whether the certificate is for internal or external use. |
| `country` | Country | string |  | Country to put in the certificate request. |
| `credential_alias` | Credential alias | reference | `sys_alias` | Alias of the credentials used to call the certificate authority. |
| `csr` | Certificate signing request (CSR) | string |  | Text of the signing request sent to the authority. Leave out of reports. |
| `email` | Email Address | string |  | Email address to put in the certificate request. |
| `environment` | Environment | string |  | Environment in which the certificate will be used. |
| `flow_context_id` | Flow Execution Context Id | string |  | Technical identifier of the flow run that handles the task. |
| `key_algorithm` | Key Algorithm for CSR Generation | string |  | Key type and length for the signing request when CyberArk creates it. |
| `locality` | Locality | string |  | City to put in the certificate request. |
| `opened_through` | Opened through | string |  | How the task started: a catalog request, the scheduled job or an AI agent. |
| `order_id` | Order id | string |  | Order identifier at the certificate authority. |
| `organization` | Organization | string |  | Organization to put in the certificate request. |
| `organizational_unit` | Organizational unit | string |  | Department or unit to put in the certificate request. Free text. |
| `private_key_reference` | Private key reference | string |  | Identifier of the private key in the vault. Not the key itself. |
| `province` | Province | string |  | State or province to put in the certificate request. |
| `renewal_tracking` | Renewal tracking | string |  | Whether later renewal tasks are wanted, and with which priority. |
| `request_id` | Request id | string |  | Request identifier at the certificate authority. |
| `routing_policy` | Routing policy | reference | `sn_disco_certmgmt_routing_policy` | Policy that decides the authority, the approval and the assignment. |
| `subject_alternative_name` | Subject alternative name | string |  | Host names the certificate should cover. Plain text here, unlike on cmdb_ci_certificate. |
| `subject_common_name` | Subject common name | string |  | Main host name of the requested certificate. |
| `trigger_id` | Trigger id | string |  | Technical identifier set when the task was created. |
| `validity_period` | Validity period (In Days) | integer |  | Requested lifetime in days. The manual task table uses months. |
| `vault_type` | Vault type | string |  | Product that stores the private key. |

## Notes for models

- Expiry reports start from cmdb_ci_certificate.valid_to. Add sn_disco_certmgmt_cmdb_installed_certificate to see the servers and load balancers.
- Responsibility: assigned_to and assignment_group on the certificate first, then the support group of the server.
- Both task tables are labelled Certificate task. State 3 means Failed on sn_disco_certmgmt_task.
- An expired certificate without a replacement leads to one incident.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/discovery/cert-inventory-mgmt.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/cert-inventory-mgmt-workflow.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/run-cert-discovery.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/manual-cert-requests.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/automated-cert-requests.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/create-renew-cert-requests.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/maintain-cert-chain-relationships.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/archive-cert-task.html
- https://www.servicenow.com/docs/r/servicenow-platform/cmdb-ci-class-models/cmdb-ci-class-models-tls.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
