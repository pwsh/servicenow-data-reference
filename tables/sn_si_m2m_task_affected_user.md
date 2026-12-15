---
table: sn_si_m2m_task_affected_user
label: "Task Affected User"
extends: null
ancestors: []
group: security
display_field: user
release: brazil
kind: table
availability: plugin (Security Incident Response)
sources:
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/show-affected-items-for-si.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/view-unmatched-affected-user-for-si.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
  - https://www.servicenow.com/docs/r/security-management/security-incident-response/urp-about.html
---

# Task Affected User [`sn_si_m2m_task_affected_user`]

> **Plugin table:** created by the **[Security Incident Response](../plugins/security-incident-response.md)** plugin; not on a base instance.

**TL;DR:** Link table listing the users affected by a security incident or response task, with phishing-specific flags (received the email, clicked).

- Table name: `sn_si_m2m_task_affected_user`  |  Label: Task Affected User  |  Release: Brazil
- Class chain: `sn_si_m2m_task_affected_user`
- Display field: `user` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_si_m2m_task_affected_user`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `child_incident_created` | Child Incident Created | boolean |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | True once a child security incident was created for this user (used by phishing handling). |
| `email` | Email | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Email address of the affected user as found in the source data. |
| `phished` | Phished | boolean |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | True when the user received the phishing email. |
| `task` | Task | reference | `task` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | The security incident or response task the user is affected by. |
| `user` | User | reference | `sys_user` | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | The affected user (sys_user). Display value of the row. |
| `user_id` | User ID | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | User ID as found in the source data (inferred: kept for matching). |
| `user_interaction` | User Interaction | string |  | instance, plugin: [Security Incident Response](../plugins/security-incident-response.md) | Whether the user clicked links in the phishing email; default Unknown. Free text, no choice list on the instance. |

## Inherited columns available on `sn_si_m2m_task_affected_user`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_si_m2m_task_affected_user`.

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

## Outgoing references from `sn_si_m2m_task_affected_user` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `task` | `task` | `task.number` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sn_si_incident` — via sn_si_m2m_task_affected_user.task -> sn_si_incident. The security incident (task is a task reference)
- `sys_user` — via sn_si_m2m_task_affected_user.user -> sys_user. The affected user
- `sn_si_user_associated_observables` — via sn_si_user_associated_observables.affected_user -> sn_si_m2m_task_affected_user. Observables the user interacted with

## Notes for models

- This is the Affected Users related list. sn_si_incident.affected_user is only one main user; read this table for all of them.
- task references task: rows can belong to a security incident or to a response task. Filter task.sys_class_name=sn_si_incident for incident-level users.
- Adding affected users triggers a risk score recalculation on the security incident.
- People who cannot be matched to sys_user go to sn_si_unmatched_user (security_incident, user text) instead.
- sn_si_user_associated_observables.affected_user points at rows of this table, recording which observable a user interacted with and when.
- Instance check: plugin: Not on a base instance; created by the Security Incident Response plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/security-incident-response/show-affected-items-for-si.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/view-unmatched-affected-user-for-si.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/installed-with-sir.html
- https://www.servicenow.com/docs/r/security-management/security-incident-response/urp-about.html
