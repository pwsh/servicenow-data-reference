---
table: sn_disco_certmgmt_cmdb_installed_certificate
label: "Installed Certificate"
extends: cmdb
ancestors: [cmdb]
group: cmdb-app
display_field: null
release: brazil
kind: table
availability: plugin (Certificate Inventory and Management)
sources:
  - https://www.servicenow.com/docs/r/it-operations-management/discovery/run-cert-discovery.html
---

# Installed Certificate [`sn_disco_certmgmt_cmdb_installed_certificate`]

> **Plugin table:** created by the **[Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md)** plugin; not on a base instance.

**TL;DR:** One place where a certificate was found, such as a port on a server. Use it to find which servers or load balancers are hit when a certificate expires.

- Table name: `sn_disco_certmgmt_cmdb_installed_certificate`  |  Label: Installed Certificate  |  Release: Brazil
- Class chain: `sn_disco_certmgmt_cmdb_installed_certificate` → `cmdb`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_disco_certmgmt_cmdb_installed_certificate`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `certificate` | Unique Certificate | reference | `cmdb_ci_certificate` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Unique certificate found at this place. Holds the expiry date and the names. |
| `discovery_method` | Discovery method | string (choice) |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | How the certificate was found: on the host, from a remote scan, by URL or from the authority. |
| `path` | Path | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Where the certificate was found, such as a file path. |
| `port` | Port | integer |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Network port on which the certificate was presented. |
| `server` | Server | reference | `cmdb_ci_server` | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | Server that holds the certificate. Load balancers are a server class and fit here too. |
| `source` | Source | string |  | instance, plugin: [Certificate Inventory and Management](../plugins/certificate-inventory-and-management.md) | IP address or URL that was scanned. Useful when server is empty. |

## Inherited columns available on `sn_disco_certmgmt_cmdb_installed_certificate`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_disco_certmgmt_cmdb_installed_certificate`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_disco_certmgmt_cmdb_installed_certificate.discovery_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Local` | Local |
| `Remote` | Remote |
| `URL` | URL |
| `trust` | CA Trust |

## Outgoing references from `sn_disco_certmgmt_cmdb_installed_certificate` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `certificate` | `cmdb_ci_certificate` | `certificate.subject_common_name` |
| `server` | `cmdb_ci_server` | `server.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_certificate` — via sn_disco_certmgmt_cmdb_installed_certificate.certificate -> cmdb_ci_certificate. Expiry date and names
- `cmdb_ci_server` — via sn_disco_certmgmt_cmdb_installed_certificate.server -> cmdb_ci_server. Server or load balancer

## Notes for models

- The checked instance has no rows, so nothing here was tested against data.
- Expiry date and names are on the certificate. Join certificate to cmdb_ci_certificate and filter on valid_to there.
- server points to cmdb_ci_server. Load balancers (cmdb_ci_lb) are a child of that class, so they fit in the same column. Use sys_class_name of the server to tell them apart.
- The table extends cmdb, not cmdb_ci. It does not appear in queries on cmdb_ci.
- For the responsible group take support_group of the server. The certificate has its own assignment_group.
- server can be empty for URL scans or certificates read from an authority (inferred). Use source in that case.
- Instance check: plugin: Not on a base instance; created by the Certificate Inventory and Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/discovery/run-cert-discovery.html
