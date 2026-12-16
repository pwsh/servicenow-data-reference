---
plugin: certificate-inventory-and-management
title: "Certificate Inventory and Management"
plugin_id: "sn_disco_certmgmt"
kind: store_app
labels: ["Certificate Inventory and Management"]
export: instance-planning
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Certificate Inventory and Management: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [certificate-inventory-and-management.md](certificate-inventory-and-management.md).

## Certificate Inventory and Management

21 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_disco_certmgmt_ca` | Certificate Authority | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  | Supported certificate authorities. |
| `sn_disco_certmgmt_ca_api_url` | Certificate Authority API URL | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `certificate_authority`→`sn_disco_certmgmt_ca` |  |
| `sn_disco_certmgmt_cert_url` | Certificate URL | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `certificate`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | Web addresses to scan, each with the certificate it uses. |
| `sn_disco_certmgmt_cert_url_sched_m2m` | Scheduled Certificate URL | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `cert_url`→`sn_disco_certmgmt_cert_url`, `schedule`→`discovery_schedule` |  |
| `sn_disco_certmgmt_certificate_ca_credentials` | Certificate Management Credentials | `discovery_credentials` | 18 | `keystore`→`sys_certificate` |  |
| `sn_disco_certmgmt_certificate_extension` | Certificate Extension |  | 14 | `certificate`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md), `certificate_authority`→`sn_disco_certmgmt_ca`, `credential_alias`→`sys_alias` | Order number, serial number and status from the certificate authority. |
| `sn_disco_certmgmt_certificate_history` | Discovered Certificate |  | 15 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `server_certificate`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md), `status`→`discovery_status` | Each discovery result, with the CI, host name and port. Labelled Discovered Certificate. |
| `sn_disco_certmgmt_certificate_metadata` | Certificate metadata |  | 16 | `certificate`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md), `renew_certificate_task`→`sn_disco_certmgmt_renew_task` | Automatic renewal settings and planned renewal date of a certificate. |
| [`sn_disco_certmgmt_certificate_task`](../tables/sn_disco_certmgmt_certificate_task.md) | Certificate task | [`task`](../tables/task.md) | 19 | `application`→[`cmdb_ci_appl`](../tables/cmdb_ci_appl.md), `approver`→[`sys_user`](../tables/sys_user.md), `installer_group`→[`cmdb_ci_group`](../tables/cmdb_ci_group.md), `maintenance_group`→[`cmdb_ci_group`](../tables/cmdb_ci_group.md), `requested_for`→[`sys_user`](../tables/sys_user.md), `root_issuer`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | A task in the manual certificate process: a request for a new certificate or a renewal that people carry out with the certificate authority. |
| [`sn_disco_certmgmt_cmdb_installed_certificate`](../tables/sn_disco_certmgmt_cmdb_installed_certificate.md) | Installed Certificate | [`cmdb`](../tables/cmdb.md) | 6 | `certificate`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md), `server`→[`cmdb_ci_server`](../tables/cmdb_ci_server.md) | One place where a certificate was found, such as a port on a server. |
| `sn_disco_certmgmt_dns_challenge` | DNS Challenge |  | 10 | `dns_task`→`sn_disco_certmgmt_dns_task` |  |
| `sn_disco_certmgmt_dns_task` | DNS Task | [`task`](../tables/task.md) | 3 | `certificate_task`→[`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) | Task to prove control of a domain. State 1 in progress, 2 completed, 3 failed. |
| `sn_disco_certmgmt_microsoft_teams_channel` | Certificate Microsoft Teams channel |  | 10 |  |  |
| `sn_disco_certmgmt_microsoft_teams_notifications` | [Deprecated] Certificate Microsoft Teams notification |  | 12 | `team`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_disco_certmgmt_new_task` | New certificate task | [`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) | 2 | `dns_task`→`sn_disco_certmgmt_dns_task` | Automated request for a new certificate. |
| `sn_disco_certmgmt_notification_policy` | Certificate notification policy |  | 18 | `email_event`→`sysevent_register`, `email_recipient_groups`→[`sys_user_group`](../tables/sys_user_group.md), `email_recipients`→[`sys_user`](../tables/sys_user.md), `ms_teams_channel`→`sn_disco_certmgmt_microsoft_teams_channel` | Who is told about expiring certificates, and how. |
| `sn_disco_certmgmt_renew_task` | Renew certificate task | [`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) | 3 | `dns_task`→`sn_disco_certmgmt_dns_task`, `renewed_certificate`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | Automated renewal. renewed_certificate points to the new certificate. |
| `sn_disco_certmgmt_revoke_task` | Revoke certificate task | [`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) | 1 |  | Automated revocation, with the reason. |
| `sn_disco_certmgmt_routing_policy` | Certificate Routing Policy |  | 42 | `approval_group`→[`sys_user_group`](../tables/sys_user_group.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `ca_api_url`→`sn_disco_certmgmt_ca_api_url`, `certificate_authority`→`sn_disco_certmgmt_ca`, `credential_alias`→`sys_alias`, `dns_challenge_action`→`sys_hub_action_type_definition`, `dns_task_assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `mid_server`→`ecc_agent` | Rules that choose the authority, approval group and assignment group. |
| [`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) | Certificate task | [`task`](../tables/task.md) | 34 | `application`→[`cmdb_ci_appl`](../tables/cmdb_ci_appl.md), `application_server`→[`cmdb_ci_app_server`](../tables/cmdb_ci_app_server.md), `application_services`→[`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md), `approval_group`→[`sys_user_group`](../tables/sys_user_group.md), `certificate`→[`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md), `certificate_owner`→[`sys_user`](../tables/sys_user.md), `certificate_owner_group`→[`sys_user_group`](../tables/sys_user_group.md), `credential_alias`→`sys_alias`, `routing_policy`→`sn_disco_certmgmt_routing_policy` | A task in the automated certificate process, where the platform itself calls the certificate authority. |
| `sn_disco_certmgmt_uid_to_task_map` | Certificate Request UID to Task Map |  | 8 | `certificate_task`→[`sn_disco_certmgmt_task`](../tables/sn_disco_certmgmt_task.md) |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
