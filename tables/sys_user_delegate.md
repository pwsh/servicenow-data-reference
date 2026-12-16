---
table: sys_user_delegate
label: "Delegate"
extends: null
ancestors: []
group: people
display_field: delegate
release: brazil
kind: table
availability: plugin (Delegation Plugin)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/self-service/c_ServiceDelegation.html
  - https://www.servicenow.com/docs/r/servicenow-platform/self-service/t_DelegateApprovalsTasks.html
---

# Delegate [`sys_user_delegate`]

> **Plugin table:** created by the **[Delegation Plugin](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** A temporary substitute: one person lets another handle approvals, tasks or emails.

- Table name: `sys_user_delegate`  |  Label: Delegate  |  Release: Brazil
- Class chain: `sys_user_delegate`
- Display field: `delegate` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_user_delegate`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `approvals` | Approvals | boolean |  | instance, plugin: [Delegation Plugin](../plugins/features-active-by-default.md) | The substitute may approve for the user. |
| `assignments` | Assignments | boolean |  | instance, plugin: [Delegation Plugin](../plugins/features-active-by-default.md) | The substitute may work on the user's assigned tasks. |
| `delegate` | Delegate | reference | `sys_user` | instance, plugin: [Delegation Plugin](../plugins/features-active-by-default.md) | The substitute, who acts for the user. |
| `ends` | Ends | glide_date_time |  | instance, plugin: [Delegation Plugin](../plugins/features-active-by-default.md) | When the delegation stops. |
| `invitations` | Meeting invitations | boolean |  | instance, plugin: [Delegation Plugin](../plugins/features-active-by-default.md) | The substitute gets copies of meeting invitations. |
| `notifications` | All notifications | boolean |  | instance, plugin: [Delegation Plugin](../plugins/features-active-by-default.md) | The substitute gets copies of other email notifications. |
| `starts` | Starts | glide_date_time |  | instance, plugin: [Delegation Plugin](../plugins/features-active-by-default.md) | When the delegation begins. |
| `user` | User | reference | `sys_user` | instance, plugin: [Delegation Plugin](../plugins/features-active-by-default.md) | The person who hands over the work. |

## Inherited columns available on `sys_user_delegate`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_user_delegate`.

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

## Outgoing references from `sys_user_delegate` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `delegate` | `sys_user` | `delegate.name` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sys_user` — via sys_user_delegate.user -> sys_user. Person who is replaced.
- `sys_user` — via sys_user_delegate.delegate -> sys_user. Substitute.
- `sysapproval_approver` — via sysapproval_approver.approver -> sys_user. Approvals that still name the original person.

## Notes for models

- The checked instance has no rows.
- Active today: starts <= now and (ends is empty or ends >= now).
- Approvals and tasks stay assigned to the original person. A delegate can act, but sysapproval_approver.approver does not change (inferred).
- Delegation does not chain: a delegate cannot pass the work to a third person.
- With approvals on but notifications off, the docs say the delegate does not receive the approvals.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/self-service/c_ServiceDelegation.html
- https://www.servicenow.com/docs/r/servicenow-platform/self-service/t_DelegateApprovalsTasks.html
