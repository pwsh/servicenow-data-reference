---
table: sn_grc_item
label: "Item"
extends: null
ancestors: []
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Profiles)
sources:
---

# Item [`sn_grc_item`]

> **Plugin table:** created by the **[GRC: Profiles](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** Parent class of controls and risks: one library record applied to one entity. It carries the owner, the state and the link to the entity.

- Table name: `sn_grc_item`  |  Label: Item  |  Release: Brazil
- Class chain: `sn_grc_item`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_compliance_control`, `sn_risk_risk`

## Columns defined on `sn_grc_item`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True while the control or risk is in use. |
| `additional_information` | Additional Information | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Extra free text. |
| `attestation` | Attestation | reference | `asmt_metric_type` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Classic questionnaire used to attest the item. |
| `category` | Category | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Category of the item. |
| `classification` | Classification | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Classification of the item. |
| `comments` | Additional comments | journal_input |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Journal comments. |
| `content` | Control objective/Risk statement | reference | `sn_grc_content` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The library record this item was created from: a control objective for a control, a risk statement for a risk. |
| `created_one_off` | Created Manually | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if somebody created the item by hand instead of generating it from content and entity. |
| `description` | Description | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Description of the item. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | GRC areas in whose workspaces the item appears. |
| `instance` | Instance of content | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if the item is an instance of a content record. |
| `item_function` | Function | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Standard item or common item. A common control is shared by several entities. |
| `name` | Name | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Name of the control or risk. |
| `number` | Number | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Record number. |
| `owner` | Owner | reference | `sys_user` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Person responsible for the control or risk. |
| `owning_group` | Owning group | reference | `sys_user_group` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Group responsible for the control or risk. |
| `profile` | Entity | reference | `sn_grc_profile` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The entity the control or risk applies to. Follow it to sn_grc_profile.cmdb_ci to reach the CI. |
| `profile_type` | Entity type | reference | `sn_grc_profile_type` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Entity type the item is attached to. |
| `respondents` | Respondents | glide_list | `sys_user` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | People who answer the attestation or assessment. |
| `retired_manually` | Retired manually | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if somebody retired the item by hand. |
| `smart_assessment` | Attestation | reference | `sn_smart_asmt_template` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Smart Assessment template used for attestation. |
| `source` | Source | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Text list of the entity types the item came from. |
| `source_list` | Entity type | glide_list | `sn_grc_profile_type` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Entity types the item came from. |
| `state` | State | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Workflow state; controls and risks define different values (see their own pages). |
| `status` | Status | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Result status; for controls compliant, non_compliant or not_applicable. |
| `sync_with_entity_owner` | Sync with entity owner | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | If true, the owner follows the owner of the entity. |
| `type` | Type | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Type of the item. |

## Inherited columns available on `sn_grc_item`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_grc_item`.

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

### Choice values for `sn_grc_item.item_function`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Standard |
| `1` | Common |

## Outgoing references from `sn_grc_item` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `attestation` | `asmt_metric_type` | `attestation.name` |
| `category` | `sn_grc_choice` | `category.?` |
| `classification` | `sn_grc_choice` | `classification.?` |
| `content` | `sn_grc_content` | `content.name` |
| `functional_domain` | `sn_grc_functional_domain` | comma-separated sys_ids; split then join |
| `owner` | `sys_user` | `owner.name` |
| `owning_group` | `sys_user_group` | `owning_group.name` |
| `profile` | `sn_grc_profile` | `profile.name` |
| `profile_type` | `sn_grc_profile_type` | `profile_type.?` |
| `respondents` | `sys_user` | comma-separated sys_ids; split then join |
| `smart_assessment` | `sn_smart_asmt_template` | `smart_assessment.?` |
| `source_list` | `sn_grc_profile_type` | comma-separated sys_ids; split then join |
| `type` | `sn_grc_choice` | `type.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_grc_item` or its parents)

| From table | Column | Points at |
|---|---|---|
| `asmt_assessment_instance` | `sn_grc_item` | `sn_grc_item` |
| `sn_grc_issue` | `item` | `sn_grc_item` |
| `sn_grc_m2m_issue_item` | `sn_grc_item` | `sn_grc_item` |

## Related tables and join paths

- `sn_grc_profile` — via sn_grc_item.profile -> sn_grc_profile. Entity, and through it the CI
- `sn_grc_content` — via sn_grc_item.content -> sn_grc_content. Control objective or risk statement
- `sn_grc_m2m_item_entity` — via sn_grc_m2m_item_entity.item -> sn_grc_item. Further entities of common items (not curated)
- `sn_grc_indicator` — via sn_grc_indicator.item -> sn_grc_item. Automated checks of the item (not curated)

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Profiles plugin.
- Instance check: label: The docs call this table "Control/Risk"; the instance label is "Item".
- Query the child table when you know the kind: sn_compliance_control or sn_risk_risk. Both inherit profile, content, owner, owning_group, state and status from here.
- A control objective that applies to 50 servers gives 50 controls. Count items for coverage and content for the number of requirements.
- Common controls (item_function = 1) are shared: extra entities are linked through sn_grc_m2m_item_entity, not through profile (label and structure; not checked in data).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

