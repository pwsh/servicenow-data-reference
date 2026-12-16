---
table: cmdb_outage_ci_mtom
label: "Affected CIs"
extends: null
ancestors: []
group: cmdb-service
display_field: null
release: brazil
kind: table
sources:
---

# Affected CIs [`cmdb_outage_ci_mtom`]

**TL;DR:** Links an outage to a further CI it affected, one row per CI. The main CI of the outage is on the outage itself.

- Table name: `cmdb_outage_ci_mtom`  |  Label: Affected CIs  |  Release: Brazil
- Class chain: `cmdb_outage_ci_mtom`
- Display field: `None` (reference fields pointing here show this value)
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_outage_ci_mtom`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `ci_item` | Configuration Item | reference | `cmdb_ci` | instance | CI that was affected. |
| `outage` | Outage | reference | `cmdb_ci_outage` | instance | Outage that affected the CI. |

## Inherited columns available on `cmdb_outage_ci_mtom`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_outage_ci_mtom`.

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

## Outgoing references from `cmdb_outage_ci_mtom` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `ci_item` | `cmdb_ci` | `ci_item.name` |
| `outage` | `cmdb_ci_outage` | `outage.short_description` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_ci_outage` — via cmdb_outage_ci_mtom.outage -> cmdb_ci_outage. Times, type and main CI
- `cmdb_ci` — via cmdb_outage_ci_mtom.ci_item -> cmdb_ci. Affected CI

## Notes for models

- The main CI (cmdb_ci_outage.cmdb_ci) can also be listed here, so remove doubles before you count (inferred).
- A CI listed here was affected. That does not prove that it was fully down. Read the type of the outage.
- Joining outages to this table repeats the outage. Do not add up durations after the join.
- Times and type are on the outage. This table has no columns of its own besides the two references.
- No docs page names this table. The text rests on its label and references.
- The checked instance has no rows, although it has 407 outages.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

