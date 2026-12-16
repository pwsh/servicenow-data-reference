---
table: sn_compliance_policy
label: "Policy"
extends: sn_grc_document
ancestors: [sn_grc_document]
group: grc
display_field: name
release: brazil
kind: table
availability: plugin (GRC: Policy and Compliance Management)
sources:
---

# Policy [`sn_compliance_policy`]

> **Plugin table:** created by the **[GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md)** plugin; not on a base instance.

**TL;DR:** An internal policy, standard or procedure, with its owner, approval, validity and publication.

- Table name: `sn_compliance_policy`  |  Label: Policy  |  Release: Brazil
- Class chain: `sn_compliance_policy` → `sn_grc_document`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_compliance_policy`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `allow_decline` | Allow users to decline policy | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | If true, users may decline to acknowledge the policy. |
| `allow_request_exception` | Allow users to request exception | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | If true, users may ask for an exception while acknowledging. |
| `approval_method` | Approval method | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Whether approvers are picked by hand or by a rule. |
| `approval_rule` | Approval rule | reference | `sn_grc_appr_approval_configuration` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Approval rule that applies. |
| `article_template` | Policy template | reference | `sn_compliance_article_template` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Template for the published article. |
| `audience` | Audience | reference | `sn_grc_audience` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | People who must acknowledge the policy. |
| `collection_frequency` | Frequency | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | How often acknowledgement is requested. |
| `comments` | Additional comments | journal_input |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Journal comments. |
| `compliance_score` | Compliance score (%) | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Compliance score of the policy, in percent. |
| `connect_document` | Connect document | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if an external document is connected. |
| `contributors` | Contributors | glide_list | `sys_user` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | People who help write the policy. |
| `enable_redlining` | Enable redlining | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if tracked changes in a connected document are allowed. |
| `first_run_date` | First acknowledgement | glide_date |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Date of the first acknowledgement request. |
| `has_downstream_controls` | Has downstream controls | boolean |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | True if control objectives under the policy have controls. |
| `kb_article` | Published policy | reference | `kb_knowledge` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | The knowledge article that holds the published policy. |
| `kb_knowledge_base` | Policy knowledge base | reference | `kb_knowledge_base` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Knowledge base the policy is published to. |
| `last_sync_date` | Last sync date | string |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | When the connected document was last synchronised. |
| `maximum_exception_duration` | Maximum exception duration (days) | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Longest allowed exception, in days. |
| `next_run_time` | Next acknowledgement | glide_date |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Date of the next acknowledgement request. |
| `number_of_days_to_respond` | Number of days to respond | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Days users have to respond. |
| `parent` | Parent | reference | `sn_compliance_policy` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Parent policy. |
| `policy_category` | Policy categories | glide_list | `sn_compliance_policy_category` | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Categories used to filter policies. |
| `policy_text` | Policy text | html |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Full text of the policy. |
| `publish_count` | Publish count | integer |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | How many times the policy was published. |
| `redlining_state` | Redlining state | string (choice) |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Progress of the tracked-changes process. |
| `url` | Reference material URL | url |  | instance, plugin: [GRC: Policy and Compliance Management](../plugins/grc-policy-and-compliance.md) | Link to reference material. |

## Inherited columns available on `sn_compliance_policy`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_compliance_policy`.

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

### Choice values for `sn_compliance_policy.approval_method`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `manual` | Select approvers |
| `dynamic` | Use approval rule |

### Choice values for `sn_compliance_policy.collection_frequency`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `monthly` | Monthly |
| `quarterly` | Quarterly |
| `semi_annually` | Semi-annually |
| `annually` | Annually |

### Choice values for `sn_compliance_policy.redlining_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `initiated` | Initiated |
| `document_connected` | Document connected |
| `removed_comments` | Removed comments |
| `document_formatted` | Document formatted |
| `pdf_attached` | PDF attached |
| `document_prepared` | Document prepared |

## Outgoing references from `sn_compliance_policy` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `approval_rule` | `sn_grc_appr_approval_configuration` | `approval_rule.?` |
| `article_template` | `sn_compliance_article_template` | `article_template.?` |
| `audience` | `sn_grc_audience` | `audience.?` |
| `contributors` | `sys_user` | comma-separated sys_ids; split then join |
| `kb_article` | `kb_knowledge` | `kb_article.display_number` |
| `kb_knowledge_base` | `kb_knowledge_base` | `kb_knowledge_base.title` |
| `parent` | `sn_compliance_policy` | `parent.name` |
| `policy_category` | `sn_compliance_policy_category` | comma-separated sys_ids; split then join |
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

## Incoming references (tables that point at `sn_compliance_policy` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_compliance_policy` | `parent` | `sn_compliance_policy` |
| `sn_grc_issue` | `policy` | `sn_compliance_policy` |
| `sn_grc_content` | `document` | `sn_grc_document` |
| `sn_grc_issue` | `document` | `sn_grc_document` |

## Related tables and join paths

- `sn_compliance_policy_statement` — via sn_compliance_m2m_policy_policy_statement.document -> sn_compliance_policy, .content -> sn_compliance_policy_statement. Control objectives of the policy (link table not curated)
- `sn_compliance_policy_exception` — via sn_compliance_policy_exception.policy -> sn_compliance_policy. Approved or requested exceptions (not curated)
- `kb_knowledge` — via sn_compliance_policy.kb_article -> kb_knowledge. Published text

## Notes for models

- Instance check: plugin: Not on a base instance; created by the GRC: Policy and Compliance Management plugin.
- State values (sn_grc_document.state on this table): draft, review, awaiting_approval, published, retired. Filter on published for policies in force.
- A policy reaches controls through control objectives: sn_compliance_m2m_policy_policy_statement links document (the policy) and content (the control objective); the controls then reference the control objective through sn_grc_item.content.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

