---
table: sn_ti_observable
label: "Observable"
extends: null
ancestors: []
group: security
display_field: value
release: brazil
kind: table
availability: plugin (Threat Intelligence Support Common)
sources:
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/sec-inc-observables.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/show-related-items-for-si.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/sir-records.html
---

# Observable [`sn_ti_observable`]

> **Plugin table:** created by the **[Threat Intelligence Support Common](../plugins/security-incident-response.md)** plugin; not on a base instance.

**TL;DR:** One observable (indicator value): an IP address, domain, URL, file hash, email address or other artifact seen in an attack. Rows are shared: one observable can be linked to many security incidents, tasks and cases.

- Table name: `sn_ti_observable`  |  Label: Observable  |  Release: Brazil
- Class chain: `sn_ti_observable`
- Display field: `value` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_ti_observable`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `finding` | Finding | string (choice) |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Overall verdict from threat lookups: Clean, Malicious, Suspicious or Unknown (default). |
| `finding_expiry_time` | Finding expiry time | glide_date_time |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | When the current finding goes stale and should be looked up again. |
| `has_manual_finding_override` | Has manual finding override | boolean |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only: true while the finding was set by hand in precedence mode. The next system lookup that uses the override clears it. |
| `is_composition` | Is composition | boolean |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | True when the observable is a combination of other observables (children in sn_ti_m2m_observables). |
| `location` | Location | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only country where the IP is located or the URL is registered, filled by enrichment. |
| `malicious_attachment` | Secured attachment | reference | `sn_ti_attachment` | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Secured copy of the file for a file observable (sn_ti_attachment). |
| `mitre_data_source` | MITRE ATT&CK Data Source | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only text summary of MITRE ATT&CK data sources linked to the observable (inferred). |
| `mitre_group` | MITRE ATT&CK Adversary Group | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only text summary of MITRE ATT&CK adversary groups linked to the observable (inferred). |
| `mitre_information` | MITRE ATT&CK Information | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only MITRE ATT&CK information text for the observable (inferred). |
| `mitre_malware` | MITRE ATT&CK Procedure (Malware) | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only text summary of MITRE ATT&CK malware linked to the observable (inferred). |
| `mitre_platform` | Platforms(MITRE) | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only text summary of MITRE ATT&CK platforms (inferred). |
| `mitre_tactic` | MITRE ATT&CK Tactic | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only text summary of MITRE ATT&CK tactics linked to the observable (inferred). |
| `mitre_technique` | MITRE ATT&CK Technique | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only text summary of MITRE ATT&CK techniques; structured links are in sn_ti_stix2_m2m_observable_attack (inferred). |
| `mitre_tool` | MITRE ATT&CK Procedure (Tool) | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only text summary of MITRE ATT&CK tools linked to the observable (inferred). |
| `negation` | Must not be present | boolean |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Must not be present (label): in a composition, this part matches only when the value is absent. |
| `notes` | Notes | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Free-text analyst notes. |
| `operator` | Operator | string (choice) |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | How the parts of a composition combine: AND or OR. |
| `security_tags` | Security tags | glide_list | `sn_sec_cmn_security_tag` | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Read-only list of security tags (sn_sec_cmn_security_tag) applied to the observable. |
| `sighting_count` | Incident count | integer |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | How often the observable was sighted (label Incident count). Maintained by the system. |
| `type` | Observable type | reference | `sn_ti_observable_type` | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Observable type (sn_ti_observable_type), for example IPv4 address, URL or file hash. |
| `type_category` | Observable type category | reference | `sn_ti_observable_type_category` | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | Category of the type (sn_ti_observable_type_category), for example network or file. |
| `value` | Value | string |  | instance, plugin: [Threat Intelligence Support Common](../plugins/security-incident-response.md) | The observable itself: the IP, URL, hash, domain or address. Display value of the record. |

## Inherited columns available on `sn_ti_observable`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_ti_observable`.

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

### Choice values for `sn_ti_observable.finding`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Unknown` | Unknown |
| `Malicious` | Malicious |
| `Suspicious` | Suspicious |
| `Clean` | Clean |

### Choice values for `sn_ti_observable.operator`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `AND` | AND |
| `OR` | OR |

## Outgoing references from `sn_ti_observable` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `malicious_attachment` | `sn_ti_attachment` | `malicious_attachment.?` |
| `security_tags` | `sn_sec_cmn_security_tag` | comma-separated sys_ids; split then join |
| `type` | `sn_ti_observable_type` | `type.?` |
| `type_category` | `sn_ti_observable_type_category` | `type_category.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_ti_observable` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_ti_m2m_task_observable` | `observable` | `sn_ti_observable` |

## Related tables and join paths

- `sn_ti_m2m_task_observable` — via sn_ti_m2m_task_observable.observable -> sn_ti_observable. Tasks (security incidents, response tasks, cases) using the observable
- `sn_ti_lookup_result` — via sn_ti_lookup_result.observable -> sn_ti_observable. Threat lookup results per engine
- `sn_ti_sighting` — via sn_ti_sighting.observable -> sn_ti_observable. Sightings in the environment
- `sn_ti_m2m_observables` — via sn_ti_m2m_observables.parent / child -> sn_ti_observable. Compositions and related observables
- `sn_ti_m2m_observable_indicator` — via sn_ti_m2m_observable_indicator.observable -> sn_ti_observable. Indicators of compromise built on the observable
- `sn_ti_observable_type` — via sn_ti_observable.type -> sn_ti_observable_type. Observable type
- `sn_si_user_associated_observables` — via sn_si_user_associated_observables.observable -> sn_ti_observable. Which affected user interacted with it

## Notes for models

- Owned by Threat Intelligence Support Common (sn_ti), which Security Incident Response, Threat Intelligence and Vulnerability Response share. Not a task: it has no number, state or assignment.
- Link to work records through sn_ti_m2m_task_observable (task, observable, context), never through a column on the observable. One observable value is meant to exist once and be reused (inferred from the shared m2m design); deduplicate on type plus value.
- type references sn_ti_observable_type (40 rows on the checked PDI, for example IPv4 address, URL, domain name, file hash types, email address); type_category groups types (sn_ti_observable_type_category, 6 rows). Neither table is curated here; use display values.
- finding is the overall verdict from threat lookups: Clean, Malicious, Suspicious or Unknown (default). Individual lookup results are sn_ti_lookup_result rows (observable, finding, source_engine). An analyst can override the finding in precedence mode (has_manual_finding_override), which expires after the type's precedence window.
- Observables can be compositions: is_composition with operator AND/OR and child rows in sn_ti_m2m_observables (parent, child); negation marks a part that must be absent.
- Sightings (where the observable was seen in your environment) are sn_ti_sighting rows (observable); sn_ti_sighting.sighting_count holds the count per search. Similar security incidents are found through shared observables.
- File observables can carry the file itself in a secured attachment (malicious_attachment -> sn_ti_attachment), readable only with sn_ti.malicious_attachment_access.
- Instance check: plugin: Not on a base instance; created by the Threat Intelligence Support Common plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/security-incident-response/sec-inc-observables.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/show-related-items-for-si.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/sir-records.html
