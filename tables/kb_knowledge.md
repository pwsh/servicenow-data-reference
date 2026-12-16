---
table: kb_knowledge
label: "Knowledge"
extends: null
ancestors: []
group: platform
display_field: display_number
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/known-error-article-form.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/create-known-error-from-problem.html
  - https://www.servicenow.com/docs/r/it-service-management/problem-management/c_createknowledge.html
---

# Knowledge [`kb_knowledge`]

**TL;DR:** Knowledge article. Only the columns relevant to known error articles from problems are listed here; the full knowledge model is out of scope.

- Table name: `kb_knowledge`  |  Label: Knowledge  |  Release: Brazil
- Class chain: `kb_knowledge`
- Display field: `display_number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `kb_template_known_error_article`

## Columns defined on `kb_knowledge`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `number` | Number | string |  | instance | Unique article number (read-only). |
| `short_description` | Short description | string |  | instance | Brief description of the article or known error. |
| `text` | Article body | translated_html |  | instance | Article content (the form calls it Description for known error articles). |
| `kb_knowledge_base` | Knowledge base | reference | `kb_knowledge_base` | instance | Knowledge base holding the article; known error articles default to the Known Error base. |
| `kb_category` | Category | reference | `kb_category` | instance | Knowledge category; for known errors it is copied from the problem category. |
| `workflow_state` | Workflow | workflow (choice) |  | instance | Publishing state of the article (read-only on the form). |
| `source` | Source task | reference | `task` | instance | Task from which the article was created (read-only). |
| `valid_to` | Valid to | glide_date |  | instance | Date after which the article is removed from search. |
| `version` | Version | reference | `kb_version` | instance | Article version managed by Knowledge Management. |
| `active` | Active | boolean |  | instance |  |
| `article_id` | Article ID | string |  | instance |  |
| `article_type` | Article type | string (choice) |  | instance |  |
| `author` | Author | reference | `sys_user` | instance |  |
| `base_version` | Base Version | reference | `kb_knowledge` | instance |  |
| `can_read_user_criteria` | Can Read | glide_list | `user_criteria` | instance |  |
| `cannot_read_user_criteria` | Cannot Read | glide_list | `user_criteria` | instance |  |
| `category` | Category | string (choice) |  | instance |  |
| `cmdb_ci` | Configuration item | reference | `cmdb_ci` | instance |  |
| `comments` | Comments | journal_input |  | instance |  |
| `description` | Description | string |  | instance |  |
| `direct` | Attachment link | boolean |  | instance |  |
| `disable_commenting` | Disable commenting | boolean |  | instance |  |
| `disable_suggesting` | Disable suggesting | boolean |  | instance |  |
| `display_attachments` | Display attachments | boolean |  | instance |  |
| `display_number` | Display number | string |  | instance |  |
| `editor_type` | Editor Type | string (choice) |  | instance |  |
| `flagged` | Flagged | boolean |  | instance |  |
| `generated_with_now_assist` | Generated With AI | boolean |  | instance |  |
| `helpful_count` | Helpful count | integer |  | instance |  |
| `image` | Image | image |  | instance |  |
| `instrumentation_metadata` | Instrumentation metadata | json |  | instance |  |
| `latest` | Latest | boolean |  | instance |  |
| `latest_aqi` | Latest AQI | reference | `kb_article_checklist_summary` | instance |  |
| `markdown` | Markdown | markdown |  | instance |  |
| `meta` | Meta | string |  | instance |  |
| `meta_description` | Meta Description | string |  | instance |  |
| `ownership_group` | Ownership Group | reference | `sys_user_group` | instance |  |
| `published` | Published | glide_date |  | instance |  |
| `rating` | Rating | decimal |  | instance |  |
| `replacement_article` | Replacement Article | reference | `kb_knowledge` | instance |  |
| `retired` | Retired | glide_date |  | instance |  |
| `revised_by` | Revised By | reference | `sys_user` | instance |  |
| `roles` | Roles | user_roles |  | instance |  |
| `scheduled_publish_date` | Scheduled publish date | glide_date_time |  | instance |  |
| `summary` | Summary | reference | `kb_knowledge_summary` | instance |  |
| `sys_view_count` | View count | integer |  | instance |  |
| `taxonomy_topic` | Taxonomy topic | reference | `topic` | instance |  |
| `topic` | Topic | string (choice) |  | instance |  |
| `use_count` | Use count | integer |  | instance |  |
| `view_as_allowed` | View as allowed | boolean |  | instance |  |
| `wiki` | Wiki | wiki_text |  | instance |  |
| `sn_grc_source` | Source | document_id |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Policy or audit the article was created from. |
| `sn_grc_target_table` | Target Table | table_name |  | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Table of the record in sn_grc_source. |

## Inherited columns available on `kb_knowledge`

These come from parent classes (or are platform system fields) and can be queried directly on `kb_knowledge`.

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

### Choice values for `kb_knowledge.workflow_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `draft` | Draft |
| `review` | Review |
| `scheduled_publish` | Scheduled for publish |
| `published` | Published |
| `pending_retirement` | Pending retirement |
| `retired` | Retired |
| `outdated` | Outdated |

### Choice values for `kb_knowledge.article_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `text` | HTML |
| `wiki` | Wiki |
| `markdown` | MarkDown |

### Choice values for `kb_knowledge.editor_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `TinyMCE` | TinyMCE |
| `ECE` | ECE |

### Choice values for `kb_knowledge.topic`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `General` | General |
| `Desktop` | Desktop |
| `Applications` | Applications |
| `Email` | Email |
| `Policies` | Policies |
| `FAQ` | FAQ |
| `News` | News |

## Outgoing references from `kb_knowledge` (resolve these to display values)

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

## Incoming references (tables that point at `kb_knowledge` or its parents)

| From table | Column | Points at |
|---|---|---|
| `kb_knowledge` | `base_version` | `kb_knowledge` |
| `kb_knowledge` | `replacement_article` | `kb_knowledge` |
| `sn_audit_engagement` | `kb_article` | `kb_knowledge` |
| `sn_audit_engagement` | `kb_article_draft` | `kb_knowledge` |
| `sn_compliance_policy` | `kb_article` | `kb_knowledge` |

## Related tables and join paths

- `problem` — via kb_knowledge.source -> problem. Problem the known error article was created from

## Notes for models

- Known error articles are rows of the child table kb_template_known_error_article (named in the known error article form page), stored in the knowledge base called Known Error. That child adds the Workaround and Cause fields; their column names are not documented and are not listed. Query kb_knowledge to include other article types.
- kb_knowledge.source (form label Source Task) points at the originating task, here the problem. The reverse pointer is problem.known_error_article (inferred name). Expiry is valid_to; after that date the article drops out of search.
- Publishing and retirement are driven by the workflow of the knowledge base; workflow_state values are not given in the docs. Typical values include draft, review, published, retired but this is inferred.
- This file is intentionally minimal: article body, versioning, ratings and permissions are not described.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/problem-management/known-error-article-form.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/create-known-error-from-problem.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/c_createknowledge.html
