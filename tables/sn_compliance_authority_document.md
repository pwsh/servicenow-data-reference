---
table: sn_compliance_authority_document
label: "Authority document"
extends: sn_grc_document
ancestors: [sn_grc_document]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Policy and Compliance Management)
sources:
---

# Authority document [`sn_compliance_authority_document`]

> **Plugin table:** created by the **[GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** An external law, regulation or standard the organisation must follow, such as ISO 27001 or PCI DSS. Its requirements are citations.

- Table name: `sn_compliance_authority_document`  |  Label: Authority document  |  Release: Brazil
- Class chain: `sn_compliance_authority_document` → `sn_grc_document`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_compliance_authority_document`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `common_name` | Common name | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Short or everyday name of the regulation or standard. |
| `compliance_score` | Compliance score (%) | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Compliance score of the document, in percent. |
| `url` | Url | url |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Link to the source document. |
| `version` | Version | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Version of the regulation or standard. |

## Inherited columns available on `sn_compliance_authority_document`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_compliance_authority_document`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `active` | boolean |  | `sn_grc_document` |
| `additional_information` | string |  | `sn_grc_document` |
| `approvers` | glide_list | `sys_user` | `sn_grc_document` |
| `category` | reference | `sn_grc_choice` | `sn_grc_document` |
| `classification` | reference | `sn_grc_choice` | `sn_grc_document` |
| `content_provider` | reference | `sn_grc_provider` | `sn_grc_document` |
| `description` | string |  | `sn_grc_document` |
| `functional_domain` | glide_list | `sn_grc_functional_domain` | `sn_grc_document` |
| `has_imported` | boolean |  | `sn_grc_document` |
| `name` | string |  | `sn_grc_document` |
| `number` | string |  | `sn_grc_document` |
| `owner` | reference | `sys_user` | `sn_grc_document` |
| `owning_group` | reference | `sys_user_group` | `sn_grc_document` |
| `reviewers` | glide_list | `sys_user` | `sn_grc_document` |
| `source` | string |  | `sn_grc_document` |
| `source_id` | string |  | `sn_grc_document` |
| `source_last_modified` | glide_date |  | `sn_grc_document` |
| `source_release_version` | string |  | `sn_grc_document` |
| `source_version` | string |  | `sn_grc_document` |
| `state` | string |  | `sn_grc_document` |
| `type` | reference | `sn_grc_choice` | `sn_grc_document` |
| `valid_from` | glide_date_time |  | `sn_grc_document` |
| `valid_to` | glide_date_time |  | `sn_grc_document` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `sn_compliance_authority_document` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `approvers` | `sys_user` | comma-separated sys_ids; split then join |
| `category` | `sn_grc_choice` | `category.?` |
| `classification` | `sn_grc_choice` | `classification.?` |
| `content_provider` | `sn_grc_provider` | `content_provider.?` |
| `functional_domain` | `sn_grc_functional_domain` | comma-separated sys_ids; split then join |
| `owner` | `sys_user` | `owner.name` |
| `owning_group` | `sys_user_group` | `owning_group.name` |
| `reviewers` | `sys_user` | comma-separated sys_ids; split then join |
| `type` | `sn_grc_choice` | `type.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_compliance_authority_document` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_grc_issue` | `authority_document` | `sn_compliance_authority_document` |
| `sn_grc_content` | `document` | `sn_grc_document` |
| `sn_grc_issue` | `document` | `sn_grc_document` |

## Related tables and join paths

- `sn_compliance_citation` — via sn_compliance_citation.document -> sn_compliance_authority_document. Requirements in the document

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Policy and Compliance Management plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

