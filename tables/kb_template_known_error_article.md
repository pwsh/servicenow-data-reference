---
table: kb_template_known_error_article
label: "Known Error article"
extends: kb_knowledge
ancestors: [kb_knowledge]
group: platform
display_field: display_number
release: brazil
kind: table
sources:
---

# Known Error article [`kb_template_known_error_article`]

**TL;DR:** Subclass found on the instance export (no docs page curated). Columns in this reference point at it; it inherits every column of its parent classes.

- Table name: `kb_template_known_error_article`  |  Label: Known Error article  |  Release: Brazil
- Class chain: `kb_template_known_error_article` → `kb_knowledge`
- Display field: `display_number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `kb_template_known_error_article`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `kb_cause` | Cause | html |  | instance |  |
| `kb_description` | Description | string |  | instance |  |
| `kb_workaround` | Workaround | html |  | instance |  |

## Inherited columns available on `kb_template_known_error_article`

These come from parent classes (or are platform system fields) and can be queried directly on `kb_template_known_error_article`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `number` | string |  | `kb_knowledge` |
| `short_description` | string |  | `kb_knowledge` |
| `text` | translated_html |  | `kb_knowledge` |
| `kb_knowledge_base` | reference | `kb_knowledge_base` | `kb_knowledge` |
| `kb_category` | reference | `kb_category` | `kb_knowledge` |
| `workflow_state` | workflow |  | `kb_knowledge` |
| `source` | reference | `task` | `kb_knowledge` |
| `valid_to` | glide_date |  | `kb_knowledge` |
| `version` | reference | `kb_version` | `kb_knowledge` |
| `active` | boolean |  | `kb_knowledge` |
| `article_id` | string |  | `kb_knowledge` |
| `article_type` | string |  | `kb_knowledge` |
| `author` | reference | `sys_user` | `kb_knowledge` |
| `base_version` | reference | `kb_knowledge` | `kb_knowledge` |
| `can_read_user_criteria` | glide_list | `user_criteria` | `kb_knowledge` |
| `cannot_read_user_criteria` | glide_list | `user_criteria` | `kb_knowledge` |
| `category` | string |  | `kb_knowledge` |
| `cmdb_ci` | reference | `cmdb_ci` | `kb_knowledge` |
| `comments` | journal_input |  | `kb_knowledge` |
| `description` | string |  | `kb_knowledge` |
| `direct` | boolean |  | `kb_knowledge` |
| `disable_commenting` | boolean |  | `kb_knowledge` |
| `disable_suggesting` | boolean |  | `kb_knowledge` |
| `display_attachments` | boolean |  | `kb_knowledge` |
| `display_number` | string |  | `kb_knowledge` |
| `editor_type` | string |  | `kb_knowledge` |
| `flagged` | boolean |  | `kb_knowledge` |
| `generated_with_now_assist` | boolean |  | `kb_knowledge` |
| `helpful_count` | integer |  | `kb_knowledge` |
| `image` | image |  | `kb_knowledge` |
| `instrumentation_metadata` | json |  | `kb_knowledge` |
| `latest` | boolean |  | `kb_knowledge` |
| `latest_aqi` | reference | `kb_article_checklist_summary` | `kb_knowledge` |
| `markdown` | markdown |  | `kb_knowledge` |
| `meta` | string |  | `kb_knowledge` |
| `meta_description` | string |  | `kb_knowledge` |
| `ownership_group` | reference | `sys_user_group` | `kb_knowledge` |
| `published` | glide_date |  | `kb_knowledge` |
| `rating` | decimal |  | `kb_knowledge` |
| `replacement_article` | reference | `kb_knowledge` | `kb_knowledge` |
| `retired` | glide_date |  | `kb_knowledge` |
| `revised_by` | reference | `sys_user` | `kb_knowledge` |
| `roles` | user_roles |  | `kb_knowledge` |
| `scheduled_publish_date` | glide_date_time |  | `kb_knowledge` |
| `summary` | reference | `kb_knowledge_summary` | `kb_knowledge` |
| `sys_view_count` | integer |  | `kb_knowledge` |
| `taxonomy_topic` | reference | `topic` | `kb_knowledge` |
| `topic` | string |  | `kb_knowledge` |
| `use_count` | integer |  | `kb_knowledge` |
| `view_as_allowed` | boolean |  | `kb_knowledge` |
| `wiki` | wiki_text |  | `kb_knowledge` |
| `sn_grc_source` | document_id |  | `kb_knowledge` |
| `sn_grc_target_table` | table_name |  | `kb_knowledge` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `kb_template_known_error_article` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `kb_knowledge_base` | `kb_knowledge_base` | `kb_knowledge_base.title` |
| `kb_category` | `kb_category` | `kb_category.?` |
| `source` | `task` | `source.number` |
| `version` | `kb_version` | `version.?` |
| `author` | `sys_user` | `author.name` |
| `base_version` | `kb_knowledge` | `base_version.display_number` |
| `can_read_user_criteria` | `user_criteria` | comma-separated sys_ids; split then join |
| `cannot_read_user_criteria` | `user_criteria` | comma-separated sys_ids; split then join |
| `cmdb_ci` | `cmdb_ci` | `cmdb_ci.name` |
| `latest_aqi` | `kb_article_checklist_summary` | `latest_aqi.?` |
| `ownership_group` | `sys_user_group` | `ownership_group.name` |
| `replacement_article` | `kb_knowledge` | `replacement_article.display_number` |
| `revised_by` | `sys_user` | `revised_by.name` |
| `summary` | `kb_knowledge_summary` | `summary.?` |
| `taxonomy_topic` | `topic` | `taxonomy_topic.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `kb_template_known_error_article` or its parents)

| From table | Column | Points at |
|---|---|---|
| `problem` | `primary_known_error_article` | `kb_template_known_error_article` |
| `kb_knowledge` | `base_version` | `kb_knowledge` |
| `kb_knowledge` | `replacement_article` | `kb_knowledge` |
| `sn_audit_engagement` | `kb_article` | `kb_knowledge` |
| `sn_audit_engagement` | `kb_article_draft` | `kb_knowledge` |
| `sn_compliance_policy` | `kb_article` | `kb_knowledge` |

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

