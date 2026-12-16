---
table: sn_grc_content
label: "Content"
extends: null
ancestors: []
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Profiles)
sources:
---

# Content [`sn_grc_content`]

> **Plugin table:** created by the **[GRC: Profiles](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** Parent class of the GRC library: control objectives, citations and risk statements. A content record says what applies in general; the item created from it (sn_grc_item) says how it applies to one entity.

- Table name: `sn_grc_content`  |  Label: Content  |  Release: Brazil
- Class chain: `sn_grc_content`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_compliance_citation`, `sn_compliance_policy_statement`, `sn_risk_definition`

## Columns defined on `sn_grc_content`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True while the library record is in use. |
| `attestation` | Attestation | reference | `asmt_metric_type` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Classic questionnaire used to attest items created from this content. |
| `category` | Category | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Category of the content. |
| `classification` | Classification | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Classification of the content. |
| `comments` | Additional comments | journal_input |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Journal comments. |
| `content_provider` | Provider | reference | `sn_grc_provider` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Provider the content was imported from. |
| `current_version` | Current version | reference | `sn_grc_content` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | The current record when this one is a working draft. |
| `document` | Document | reference | `sn_grc_document` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Document the content belongs to: for a citation the authority document, for a risk statement the risk framework. |
| `effective_date` | Effective date | glide_date |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Date the content takes effect. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | GRC areas in whose workspaces the record appears. |
| `has_imported` | Imported | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if the record came from an import. |
| `issue_group_rule` | Issue group rule | reference | `sn_grc_issue_group_rule` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Rule that groups issues raised from this content. |
| `name` | Name | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Name of the control objective, citation or risk statement. |
| `order` | Order | integer |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Sort order. |
| `parent` | Parent | reference | `sn_grc_content` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Parent content record, for hierarchies of citations or risk statements. |
| `record_status` | Record nature | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Whether this is the current version or a working draft. Exclude staging to avoid counting drafts. |
| `reference` | Reference | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Reference number in the source, such as a paragraph number. |
| `revision_type` | Revision type | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Kind of change the draft makes. |
| `smart_assessment` | Attestation | reference | `sn_smart_asmt_template` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Smart Assessment template used for attestation. |
| `source` | Source | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Source system or provider name. |
| `source_id` | Source ID | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Identifier in the source. |
| `source_last_modified` | Source last modified | glide_date |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Last change date in the source. |
| `source_release_version` | Source release version | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Release of the source content. |
| `state` | State | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Workflow state; the list of values is defined on the child tables. |
| `type` | Type | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Type of the content. |

## Inherited columns available on `sn_grc_content`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_grc_content`.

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

### Choice values for `sn_grc_content.record_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `live` | Current version |
| `staging` | Working draft |

## Outgoing references from `sn_grc_content` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `attestation` | `asmt_metric_type` | `attestation.name` |
| `category` | `sn_grc_choice` | `category.?` |
| `classification` | `sn_grc_choice` | `classification.?` |
| `content_provider` | `sn_grc_provider` | `content_provider.?` |
| `current_version` | `sn_grc_content` | `current_version.name` |
| `document` | `sn_grc_document` | `document.name` |
| `functional_domain` | `sn_grc_functional_domain` | comma-separated sys_ids; split then join |
| `issue_group_rule` | `sn_grc_issue_group_rule` | `issue_group_rule.?` |
| `parent` | `sn_grc_content` | `parent.name` |
| `smart_assessment` | `sn_smart_asmt_template` | `smart_assessment.?` |
| `type` | `sn_grc_choice` | `type.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_grc_content` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_grc_content` | `current_version` | `sn_grc_content` |
| `sn_grc_content` | `parent` | `sn_grc_content` |
| `sn_grc_issue` | `content` | `sn_grc_content` |
| `sn_grc_item` | `content` | `sn_grc_content` |

## Related tables and join paths

- `sn_grc_item` — via sn_grc_item.content -> sn_grc_content. Controls and risks created from the content
- `sn_grc_document` — via sn_grc_content.document -> sn_grc_document. Document the content belongs to

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Profiles plugin.
- Query the child table when you know the kind: sn_compliance_policy_statement (control objective), sn_compliance_citation (requirement) or sn_risk_definition (risk statement).
- Working drafts are stored in the same table. Exclude record_status = staging to keep them out of counts.
- Content has no owner, no CI and no compliance status per system. Use the items for that.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

