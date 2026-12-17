---
table: sysrule
label: "Rule"
extends: sys_metadata
ancestors: [sys_metadata]
group: platform
display_field: name
release: brazil
kind: table
sources:
---

# Rule [`sysrule`]

**TL;DR:** Parent table of platform rules such as assignment rules. Holds the name and the execution order they share.

- Table name: `sysrule`  |  Label: Rule  |  Release: Brazil
- Class chain: `sysrule` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sysrule_assignment`

## Columns defined on `sysrule`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `description` | Description | string |  | instance | Free text about the rule. |
| `name` | Name | string |  | instance | Name of the rule. |
| `order` | Execution Order | integer |  | instance | Execution order. The lowest value goes first. |

## Inherited columns available on `sysrule`

These come from parent classes (or are platform system fields) and can be queried directly on `sysrule`.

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

## Outgoing references from `sysrule` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sysrule_assignment` — via sysrule_assignment extends sysrule. Assignment rules

## Notes for models

- Query the child table, for example sysrule_assignment. It returns these columns too.
- Rules run from the lowest order value to the highest (docs describe this for assignment rules).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

