---
table: sn_grc_document
label: "Document"
extends: null
ancestors: []
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Profiles)
sources:
---

# Document [`sn_grc_document`]

> **Plugin table:** created by the **[GRC: Profiles](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** Parent class of GRC documents: policies, authority documents (laws and standards) and risk frameworks.

- Table name: `sn_grc_document`  |  Label: Document  |  Release: Brazil
- Class chain: `sn_grc_document`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `sn_compliance_authority_document`, `sn_compliance_policy`

## Columns defined on `sn_grc_document`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True while the document is in use. |
| `additional_information` | Additional information | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Extra free text. |
| `approvers` | Approvers | glide_list | `sys_user` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | People who approve the document. |
| `category` | Category | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Category of the document. |
| `classification` | Classification | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Classification of the document. |
| `content_provider` | Provider | reference | `sn_grc_provider` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Provider the document was imported from. |
| `description` | Description | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Description of the document. |
| `functional_domain` | Functional domain | glide_list | `sn_grc_functional_domain` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | GRC areas in whose workspaces the document appears. |
| `has_imported` | Imported | boolean |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | True if the record came from an import. |
| `name` | Name | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Document name. |
| `number` | Number | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Record number. |
| `owner` | Owner | reference | `sys_user` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Person responsible for the document. |
| `owning_group` | Owning group | reference | `sys_user_group` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Group responsible for the document. |
| `reviewers` | Reviewers | glide_list | `sys_user` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | People who review the document. |
| `source` | Source | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Source system or provider name. |
| `source_id` | Source ID | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Identifier in the source. |
| `source_last_modified` | Source last modified | glide_date |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Last change date in the source. |
| `source_release_version` | Source release version | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Release of the source content. |
| `source_version` | Source version | string |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Version of the document in the source. |
| `state` | State | string (choice) |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Workflow state; the list of values is defined on the child tables. |
| `type` | Type | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Type of the document. |
| `valid_from` | Valid from | glide_date_time |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Start of validity. |
| `valid_to` | Valid to | glide_date_time |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | End of validity. |

## Inherited columns available on `sn_grc_document`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_grc_document`.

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

## Outgoing references from `sn_grc_document` (resolve these to display values)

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

## Incoming references (tables that point at `sn_grc_document` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_grc_content` | `document` | `sn_grc_document` |
| `sn_grc_issue` | `document` | `sn_grc_document` |

## Related tables and join paths

- `sn_grc_content` — via sn_grc_content.document -> sn_grc_document. Citations or risk statements in the document

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Profiles plugin.
- Query the child table when you know the kind: sn_compliance_policy, sn_compliance_authority_document or sn_risk_framework (no columns of its own, not curated).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

