---
table: cmn_skill
label: "Skill"
extends: sys_metadata
ancestors: [sys_metadata]
group: people
display_field: name
release: brazil
kind: table
availability: plugin (Skills Management)
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/skills-management/exploring-skills-management.html
  - https://www.servicenow.com/docs/r/servicenow-platform/skills-management/define-skill-level-type.html
---

# Skill [`cmn_skill`]

> **Plugin table:** created by the **[Skills Management](../plugins/itsm-applications.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** A skill that people or groups can have, such as a technology or a language.

- Table name: `cmn_skill`  |  Label: Skill  |  Release: Brazil
- Class chain: `cmn_skill` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmn_skill`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Whether the skill is in use. |
| `description` | Description | translated_text |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | What the skill covers. |
| `display_skill_name` | Display skill name | translated_text |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Name shown to users, translated. Use name for matching. |
| `keywords` | Keywords | string |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Search words for the skill. |
| `level_type` | Level type | reference | `cmn_skill_level_type` | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Scale of proficiency levels that fits this skill. |
| `name` | Name | string |  | instance, plugin: [Skills Management](../plugins/itsm-applications.md) | Name of the skill. |

## Inherited columns available on `cmn_skill`

These come from parent classes (or are platform system fields) and can be queried directly on `cmn_skill`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_name` | string |  | `sys_metadata` |
| `sys_package` | reference | `sys_package` | `sys_metadata` |
| `sys_policy` | string |  | `sys_metadata` |
| `sys_scope` | reference | `sys_scope` | `sys_metadata` |
| `sys_update_name` | string |  | `sys_metadata` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `cmn_skill` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `level_type` | `cmn_skill_level_type` | `level_type.?` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmn_skill` or its parents)

| From table | Column | Points at |
|---|---|---|
| `resource_plan` | `skills` | `cmn_skill` |
| `sys_user_has_skill` | `skill` | `cmn_skill` |
| `task` | `skills` | `cmn_skill` |

## Related tables and join paths

- `sys_user_has_skill` — via sys_user_has_skill.skill -> cmn_skill. People with the skill.
- `task` — via task.skills -> cmn_skill. Tickets that need the skill (list).

## Notes for models

- People are in sys_user_has_skill and groups in sys_group_has_skill.
- A skill can contain others (cmn_skill_contains). Who has the broad skill also has the contained ones.
- task.skills lists the skills a ticket needs.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/skills-management/exploring-skills-management.html
- https://www.servicenow.com/docs/r/servicenow-platform/skills-management/define-skill-level-type.html
