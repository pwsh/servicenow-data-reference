---
table: sn_compliance_citation
label: "Citation"
extends: sn_grc_content
ancestors: [sn_grc_content]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Policy and Compliance Management)
sources:
---

# Citation [`sn_compliance_citation`]

> **Plugin table:** created by the **[GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** One requirement in a law, regulation or standard, such as a numbered paragraph.

- Table name: `sn_compliance_citation`  |  Label: Citation  |  Release: Brazil
- Class chain: `sn_compliance_citation` → `sn_grc_content`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_compliance_citation`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `additional_info` | Additional information | simple_name_values |  | instance, plugin: [Unified Content Management](../plugins/grc-policy-and-compliance.md) | Extra name and value pairs. |
| `authority_section` | Authority section | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Section of the authority document. |
| `compliance_score` | Compliance score (%) | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Compliance score of the citation, in percent. |
| `description` | Description | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Text of the requirement. |
| `has_downstream_controls` | Has downstream controls | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if controls exist for the citation. |
| `related_references` | Related references | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | References to other standards. |
| `series` | GRI series | reference (choice) | `sn_grc_choice` | instance, plugin: [Unified Content Management](../plugins/grc-policy-and-compliance.md) | GRI series, for sustainability reporting. |
| `standard` | GRI standard | reference (choice) | `sn_grc_choice` | instance, plugin: [Unified Content Management](../plugins/grc-policy-and-compliance.md) | GRI standard, for sustainability reporting. |
| `supplemental_guidance` | Supplemental guidance | html |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Extra guidance. |

## Inherited columns available on `sn_compliance_citation`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_compliance_citation`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `active` | boolean |  | `sn_grc_content` |
| `attestation` | reference | `asmt_metric_type` | `sn_grc_content` |
| `category` | reference | `sn_grc_choice` | `sn_grc_content` |
| `classification` | reference | `sn_grc_choice` | `sn_grc_content` |
| `comments` | journal_input |  | `sn_grc_content` |
| `content_provider` | reference | `sn_grc_provider` | `sn_grc_content` |
| `current_version` | reference | `sn_grc_content` | `sn_grc_content` |
| `document` | reference | `sn_grc_document` | `sn_grc_content` |
| `effective_date` | glide_date |  | `sn_grc_content` |
| `functional_domain` | glide_list | `sn_grc_functional_domain` | `sn_grc_content` |
| `has_imported` | boolean |  | `sn_grc_content` |
| `issue_group_rule` | reference | `sn_grc_issue_group_rule` | `sn_grc_content` |
| `name` | string |  | `sn_grc_content` |
| `order` | integer |  | `sn_grc_content` |
| `parent` | reference | `sn_grc_content` | `sn_grc_content` |
| `record_status` | string |  | `sn_grc_content` |
| `reference` | string |  | `sn_grc_content` |
| `revision_type` | string |  | `sn_grc_content` |
| `smart_assessment` | reference | `sn_smart_asmt_template` | `sn_grc_content` |
| `source` | string |  | `sn_grc_content` |
| `source_id` | string |  | `sn_grc_content` |
| `source_last_modified` | glide_date |  | `sn_grc_content` |
| `source_release_version` | string |  | `sn_grc_content` |
| `state` | string |  | `sn_grc_content` |
| `type` | reference | `sn_grc_choice` | `sn_grc_content` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `sn_compliance_citation` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `series` | `sn_grc_choice` | `series.?` |
| `standard` | `sn_grc_choice` | `standard.?` |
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

## Incoming references (tables that point at `sn_compliance_citation` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_compliance_m2m_statement_citation` | `sn_compliance_citation` | `sn_compliance_citation` |
| `sn_grc_content` | `current_version` | `sn_grc_content` |
| `sn_grc_content` | `parent` | `sn_grc_content` |
| `sn_grc_issue` | `content` | `sn_grc_content` |
| `sn_grc_item` | `content` | `sn_grc_content` |

## Related tables and join paths

- `sn_compliance_authority_document` — via sn_compliance_citation.document -> sn_compliance_authority_document. Law or standard
- `sn_compliance_policy_statement` — via sn_compliance_m2m_statement_citation. Control objectives that cover it

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Policy and Compliance Management plugin.
- The authority document is in the inherited column document; the paragraph number is in reference.
- Citations are linked to control objectives, not directly to controls.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

