---
table: sn_grc_profile
label: "Entity"
extends: null
ancestors: []
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Profiles)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/grc-common-functions/what-is-an-entity.html
---

# Entity [`sn_grc_profile`]

> **Plugin table:** created by the **[GRC: Profiles](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** An entity: anything the organisation wants to manage risk and compliance for, such as a server, a business application, a process, a department or a supplier. Controls, risks and issues are attached to entities, so this table is the bridge between GRC and the CMDB.

- Table name: `sn_grc_profile`  |  Label: Entity  |  Release: Brazil
- Class chain: `sn_grc_profile`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_grc_profile`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True while the entity is in scope for GRC. |
| `alm_asset` | Asset | reference | `alm_asset` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The asset this entity stands for, when its source is an asset. |
| `applies_to` | Applies to record | document_id |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The source record the entity stands for; read it together with table. |
| `ast_contract` | Contract | reference | `ast_contract` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The contract this entity stands for, when its source is a contract. |
| `attestation_frequency` | Attestation frequency | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | How often the controls of this entity must be attested. |
| `audit_entry` | Audit entry | boolean |  | instance, plugin: [GRC: Audit Management Workspace](../plugins/grc-audit-management.md) | True for records kept by internal audit (third line) and hidden from second-line users. |
| `auto_update_entity_name` | Auto sync entity name | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | If true, the name follows the source record. |
| `auto_update_entity_owner` | Auto update owner and class | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | If true, owner and class follow the source record. |
| `cmdb_ci` | Configuration item | reference | `cmdb_ci` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The configuration item this entity stands for. This is the direct link from GRC to the CMDB; it is empty when the source is not a CI. |
| `cmn_department` | Department | reference | `cmn_department` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The department this entity stands for, when its source is a department. |
| `cmn_location` | Location | reference | `cmn_location` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The location this entity stands for, when its source is a location. |
| `comments` | Additional comments | journal_input |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Journal comments. |
| `compliance_score` | Compliance score (%) | integer |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Compliance score of the entity, in percent. |
| `core_company` | Company | reference | `core_company` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The company or third party this entity stands for, when its source is a company. |
| `description` | Description | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Free-text description. |
| `framework` | Framework | glide_list | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Frameworks the entity is assigned to. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | GRC areas in whose workspaces the entity appears. |
| `generates_target` | Generate target | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Whether a target record is created for the entity. |
| `has_downstream_controls` | Has downstream controls | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if entities below this one have controls. |
| `name` | Name | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Entity name, normally the display value of the source record. |
| `owned_by` | Owner | reference | `sys_user` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Person accountable for the entity. |
| `owner_field_in_source_table` | Source field for owner | field_name |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Field of the source table the owner is copied from. |
| `owner_last_synched_on` | Owner last synched on | glide_date_time |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | When the owner was last copied from the source record. |
| `profile_class` | Class | reference | `sn_grc_profile_class` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Entity class (for example business application or location) used to group entities and build the hierarchy. |
| `refers_to_existing_table` | Refers to existing record | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if the entity stands for an existing record, so applies_to must be filled. |
| `sn_risk_calculated_score` | Calculated score | reference | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Calculated risk score of the entity. |
| `sn_risk_residual_score` | Residual score | reference | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Risk score of the entity after responses and controls. |
| `sn_risk_score` | Inherent score | reference | `sn_risk_criteria` | instance, plugin: [GRC: Risk Management](../plugins/grc-risk-management.md) | Inherent risk score of the entity, before responses and controls. |
| `source` | Source | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | What created the entity. |
| `table` | Table | table_name |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Table of the source record in applies_to. |
| `task` | Task | reference | `task` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The task this entity stands for, when its source is a task such as a project. |
| `tried_populating_owner_source_while_upgrade` | Tried populating owner source while upgrading | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Internal upgrade flag. |

## Inherited columns available on `sn_grc_profile`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_grc_profile`.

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

### Choice values for `sn_grc_profile.attestation_frequency`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `-- None --` | -- None -- |
| `daily` | Daily |
| `weekly` | Weekly |
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `semi_annually` | Semi-annually |
| `annually` | Annually |

## Outgoing references from `sn_grc_profile` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `alm_asset` | `alm_asset` | `alm_asset.display_name` |
| `ast_contract` | `ast_contract` | `ast_contract.vendor_contract` |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `cmn_department` | `cmn_department` | `cmn_department.name` |
| `cmn_location` | `cmn_location` | `cmn_location.name` |
| `core_company` | `core_company` | `core_company.name` |
| `framework` | `sn_grc_choice` | comma-separated sys_ids; split then join |
| `functional_domain` | `sn_grc_functional_domain` | comma-separated sys_ids; split then join |
| `owned_by` | `sys_user` | `owned_by.name` |
| `profile_class` | `sn_grc_profile_class` | `profile_class.?` |
| `sn_risk_calculated_score` | `sn_risk_criteria` | `sn_risk_calculated_score.?` |
| `sn_risk_residual_score` | `sn_risk_criteria` | `sn_risk_residual_score.?` |
| `sn_risk_score` | `sn_risk_criteria` | `sn_risk_score.?` |
| `task` | `task` | `task.number` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_grc_profile` or its parents)

| From table | Column | Points at |
|---|---|---|
| `asmt_assessment_instance` | `sn_grc_profile` | `sn_grc_profile` |
| `sn_grc_issue` | `profile` | `sn_grc_profile` |
| `sn_grc_item` | `profile` | `sn_grc_profile` |

## Related tables and join paths

- `cmdb_ci` — via sn_grc_profile.cmdb_ci -> cmdb_ci. The CI the entity stands for
- `sn_grc_item` — via sn_grc_item.profile -> sn_grc_profile. Controls and risks of the entity
- `sn_grc_issue` — via sn_grc_issue.profile -> sn_grc_profile. Issues raised on the entity
- `sn_grc_m2m_profile_profile` — via sn_grc_m2m_profile_profile.upstream_profile / downstream_profile -> sn_grc_profile. Entity hierarchy (not curated)
- `sn_grc_m2m_profile_profile_type` — via sn_grc_m2m_profile_profile_type.profile -> sn_grc_profile. Entity types the entity is in (not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Profiles plugin.
- The table name says profile but the label is Entity. Older texts call entities profiles.
- Path from GRC to a CI: sn_grc_item.profile or sn_grc_issue.profile -> sn_grc_profile.cmdb_ci -> cmdb_ci.
- An entity stands for exactly one source record, given by table and applies_to. The typed columns (cmdb_ci, alm_asset, cmn_department, cmn_location, core_company, ast_contract, task) make that record joinable without reading applies_to. Only the one that fits the source is expected to be filled (inferred from the structure; not checked in data).
- owned_by is the owner of the entity. It can be copied from the source record, but it is a separate value: cmdb_ci.owned_by can differ.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/grc-common-functions/what-is-an-entity.html
