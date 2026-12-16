---
table: cmn_rota_member
label: "On-call Member"
extends: null
ancestors: []
group: oncall
display_field: member
release: brazil
kind: table
availability: plugin (On-Call Scheduling)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/managing-roster-members.html
  - https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
---

# On-call Member [`cmn_rota_member`]

> **Plugin table:** created by the **[On-Call Scheduling](../plugins/on-call-scheduling.md)** plugin; not on a base instance.

**TL;DR:** One person in one roster, with the dates of membership and the place in the rotation.

- Table name: `cmn_rota_member`  |  Label: On-call Member  |  Release: Brazil
- Class chain: `cmn_rota_member`
- Display field: `member` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_rota_member`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `from` | From | glide_date |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | First date the person belongs to the roster. Not the date of a duty turn. |
| `member` | Member | reference | `sys_user` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | The person in the rotation. |
| `order` | Order | integer |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Place in the rotation; decides whose turn follows whose. |
| `roster` | Roster | reference | `cmn_rota_roster` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Roster the person belongs to; leads to the shift and the group. |
| `rotation_schedule` | Rotation schedule | reference | `cmn_schedule` | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Schedule with this member's duty turns. Its entries show when the person is on call. |
| `to` | To | glide_date |  | instance, plugin: [On-Call Scheduling](../plugins/on-call-scheduling.md) | Last date in the roster. Empty means no end date. |

## Inherited columns available on `cmn_rota_member`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_rota_member`.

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

## Outgoing references from `cmn_rota_member` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `member` | `sys_user` | `member.name` |
| `roster` | `cmn_rota_roster` | `roster.name` |
| `rotation_schedule` | `cmn_schedule` | `rotation_schedule.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmn_rota_roster` — via cmn_rota_member.roster -> cmn_rota_roster. Roster, then shift and group.
- `sys_user` — via cmn_rota_member.member -> sys_user. The person.
- `cmn_schedule` — via cmn_rota_member.rotation_schedule -> cmn_schedule. Calendar with duty turns.

## Notes for models

- Membership is not duty. All members of a roster are listed here, while normally one of them is on call at a time.
- Filter current members with from <= today and to empty or >= today. Old rows can stay for history, so the same person may appear twice in a roster.
- Duty turns are entries in the member's own schedule: cmn_rota_member.rotation_schedule = cmn_schedule_span.schedule.
- Members should also be members of the shift's group. Compare with sys_user_grmember to find people who left the group.
- Instance check: plugin: Not on a base instance; created by the On-Call Scheduling plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/managing-roster-members.html
- https://www.servicenow.com/docs/r/it-service-management/on-call-scheduling/tables-oob-oncall.html
