---
table: sys_user_has_skill
label: "User Skill"
extends: null
ancestors: []
group: people
display_field: skill
release: brazil
kind: table
availability: plugin (Skills Management)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/skills-management/exploring-skills-management.html
  - https://www.servicenow.com/docs/r/servicenow-platform/skills-management/assign-it-skills-users.html
  - https://www.servicenow.com/docs/r/servicenow-platform/skills-management/define-skill-level-type.html
---

# User Skill [`sys_user_has_skill`]

> **Plugin table:** created by the **[Skills Management](../plugins/itsm-applications.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One skill of one person, with the level and the dates it is valid.

- Table name: `sys_user_has_skill`  |  Label: User Skill  |  Release: Brazil
- Class chain: `sys_user_has_skill`
- Display field: `skill` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_user_has_skill`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Whether the person's skill assignment is valid now. |
| `included_in_skill` | Included in skill | reference | `sys_user_has_skill` | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | The person's broader skill that brought this one along. |
| `included_in_skill_instance` | Included in skill instance | reference | `cmn_skill_contains` | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Rule that links the broader skill with this one. |
| `inherited` | Inherited | boolean |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | True when the skill was not given directly but came through a group or broader skill. |
| `inherited_from` | Inherited from | reference | `sys_user_group` | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Group that passed on the skill. Empty for a direct assignment. |
| `skill` | Skill | reference | `cmn_skill` | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | The skill. |
| `skill_acquisition_date` | Skill acquisition date | glide_date |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Date the person gained the skill. |
| `skill_expiration_date` | Skill expiration date | glide_date |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Date the skill lapses, for example a certificate. Empty means no date was set. |
| `skill_level` | Skill level | reference | `cmn_skill_level` | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Proficiency of the person. Empty when no level was set. |
| `skill_level_inherited` | Skill level inherited | boolean |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Whether the level also came by inheritance. |
| `user` | User | reference | `sys_user` | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Person who has the skill. |

## Inherited columns available on `sys_user_has_skill`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_user_has_skill`.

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

## Outgoing references from `sys_user_has_skill` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `included_in_skill` | `sys_user_has_skill` | `included_in_skill.skill` |
| `included_in_skill_instance` | `cmn_skill_contains` | `included_in_skill_instance.?` |
| `inherited_from` | `sys_user_group` | `inherited_from.name` |
| `skill` | `cmn_skill` | `skill.name` |
| `skill_level` | `cmn_skill_level` | `skill_level.?` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_user_has_skill` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sys_user_has_skill` | `included_in_skill` | `sys_user_has_skill` |

## Related tables and join paths

- `sys_user` — via sys_user_has_skill.user -> sys_user. The person.
- `cmn_skill` — via sys_user_has_skill.skill -> cmn_skill. The skill.
- `sys_user_group` — via sys_user_has_skill.inherited_from -> sys_user_group. Group that gave it.

## Notes for models

- The same skill can come directly and through a group, so count distinct user and skill.
- Current skills: active is true and skill_expiration_date is empty or in the future. Whether expiry switches active off was not checked.
- An empty skill_level means the person has the skill without a rated level.
- Compare levels by the number on cmn_skill_level, and only within one level type.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/skills-management/exploring-skills-management.html
- https://www.servicenow.com/docs/r/servicenow-platform/skills-management/assign-it-skills-users.html
- https://www.servicenow.com/docs/r/servicenow-platform/skills-management/define-skill-level-type.html
