---
table: cmdb_rel_ci
label: "CI Relationship"
extends: null
ancestors: []
group: cmdb-rel
display_field: type
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_CIRelationships.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_SuggestedRelationshipModel.html
---

# CI Relationship [`cmdb_rel_ci`]

**TL;DR:** One directed link between a parent CI and a child CI with a relationship type. Used for dependency, hosting and containment modeling.

- Table name: `cmdb_rel_ci`  |  Label: CI Relationship  |  Release: Brazil
- Class chain: `cmdb_rel_ci`
- Display field: `type` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_rel_ci`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `parent` | Parent | reference | `cmdb_ci` | instance | Parent CI of the relationship. |
| `child` | Child | reference | `cmdb_ci` | instance | Child CI of the relationship. |
| `type` | Type | reference | `cmdb_rel_type` | instance | Relationship type record. |
| `connection_strength` | Connection strength | string (choice) |  | instance | Strength of the connection (used in impact calculation). |
| `percent_outage` | Percent outage | integer |  | instance | Share of outage propagated to the parent (used in impact calculation). |
| `port` | Port | integer |  | instance | Port used by the connection, when applicable. |

## Inherited columns available on `cmdb_rel_ci`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_rel_ci`.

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

### Choice values for `cmdb_rel_ci.connection_strength`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `always` | Always |
| `cluster` | Cluster |
| `infrequent` | Infrequent |
| `occasional` | Occasional |

## Outgoing references from `cmdb_rel_ci` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `parent` | `cmdb_ci` | `parent.name` |
| `child` | `cmdb_ci` | `child.name` |
| `type` | `cmdb_rel_type` | `type.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `cmdb_rel_type` — via cmdb_rel_ci.type -> cmdb_rel_type. Type and descriptors
- `cmdb_ci` — via cmdb_rel_ci.parent / child -> cmdb_ci. Endpoints
- `sys_rel_source` — via sys_rel_source tracks sources of non-dependent rows. Provenance

## Notes for models

- Relationship direction: in cmdb_rel_ci the parent_descriptor of the type reads from the parent's point of view. 'Runs on::Runs' with parent=Tomcat, child=Linux server means 'Tomcat runs on the server'. Query the child side for 'what does X depend on'.
- Docs: a relationship = parent CI, child CI, type. Example: '[Server1] [Managed by] [Server2]' means Server1 is the child, Server2 the parent.
- Key types: Runs on::Runs (app=parent, host=child), Depends on::Used by (parent depends on child), Contains::Contained by (container=parent), Hosted on::Hosts, Members::Member of, Manages::Managed by, Owns::Owned by, Connects to::Connected by, Uses::Used by, Consumes::Consumed by, Virtualized by::Virtualizes.
- CSDM chain: business app Uses/Consumes service instance; service instance Depends on::Used by application; application Runs on::Runs server; offerings Depends on::Used by service instance.
- Relation qualifiers add two rows (parent->qualifier, qualifier->child) of cmdb_ci_qualifier. Non-dependent relationship provenance is in sys_rel_source. Governance and suggestions: cmdb_rel_type_suggest.
- Column names parent, child, type are well-known platform names; docs describe the concepts only. connection_strength, percent_outage and port are inferred from general platform knowledge. Join: type -> cmdb_rel_type.name like 'Runs on::Runs'.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_CIRelationships.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_SuggestedRelationshipModel.html
