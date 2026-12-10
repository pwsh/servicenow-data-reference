---
table: cmdb_rel_type
label: "CI Relationship Type"
extends: sys_metadata
ancestors: [sys_metadata]
group: cmdb-rel
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_CIRelationships.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_SuggestedRelationshipModel.html
---

# CI Relationship Type [`cmdb_rel_type`]

**TL;DR:** Definition of a relationship type with a descriptor for each direction.

- Table name: `cmdb_rel_type`  |  Label: CI Relationship Type  |  Release: Brazil
- Class chain: `cmdb_rel_type` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_rel_type`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Combined descriptor name, 'parent_descriptor::child_descriptor'. |
| `parent_descriptor` | Parent descriptor | translated_field |  | instance | Wording read from parent to child. |
| `child_descriptor` | Child descriptor | translated_field |  | instance | Wording read from child to parent. |
| `end_point` | End point | boolean |  | instance |  |

## Inherited columns available on `cmdb_rel_type`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_rel_type`.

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

## Outgoing references from `cmdb_rel_type` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_rel_type` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_rel_ci` | `type` | `cmdb_rel_type` |

## Related tables and join paths

- `cmdb_rel_ci` — via cmdb_rel_ci.type -> this. Relationships using the type

## Notes for models

- name has the form 'parent_descriptor::child_descriptor', e.g. 'Runs on::Runs' or 'Depends on::Used by'. Some docs write ' :: ' with spaces.
- parent_descriptor is the phrase from the parent's perspective; child_descriptor from the child's.
- Suggested types per class live in cmdb_rel_type_suggest; governance rules restrict valid combinations.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_CIRelationships.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_SuggestedRelationshipModel.html
