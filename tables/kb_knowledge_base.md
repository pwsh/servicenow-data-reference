---
table: kb_knowledge_base
label: "Knowledge Base"
extends: null
ancestors: []
group: platform
display_field: title
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/knowledge-management/create-a-knowledgebase.html
  - https://www.servicenow.com/docs/r/servicenow-platform/knowledge-management/Installed-with-km-core.html
---

# Knowledge Base [`kb_knowledge_base`]

**TL;DR:** A collection of knowledge articles with its own owner, managers and rules.

- Table name: `kb_knowledge_base`  |  Label: Knowledge Base  |  Release: Brazil
- Class chain: `kb_knowledge_base`
- Display field: `title` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `kb_knowledge_base`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance | Whether the knowledge base is in use. |
| `application` | Application | reference | `sys_scope` | instance | Application scope that owns the knowledge base. |
| `approval_description` | Approval description | translated_text |  | instance | Text that explains who approves articles. |
| `article_validity` | Article Validity | integer |  | instance | Days until a new article expires by default. Empty leads to a date far in the future. |
| `card_color` | Card color | color |  | instance | Display color of the knowledge base. |
| `checklist` | Checklist | reference | `kb_quality_checklist` | instance | Quality checklist used to rate articles. |
| `data_policy` | Data policy | reference | `sys_data_policy2` | instance | Technical data policy that belongs to the knowledge base. |
| `description` | Description | translated_text |  | instance | What the knowledge base is about. |
| `disable_category_editing` | Disable category editing | boolean |  | instance | True when only knowledge managers may change categories. |
| `disable_commenting` | Disable commenting | boolean |  | instance | True when readers cannot comment. |
| `disable_mark_as_helpful` | Disable mark as helpful | boolean |  | instance | True when readers cannot vote an article helpful. |
| `disable_rating` | Disable rating | boolean |  | instance | True when readers cannot give stars. |
| `disable_suggesting` | Disable suggesting | boolean |  | instance | True when readers cannot flag articles. |
| `enable_socialqa` | Enable social questions and answers | boolean |  | instance | Whether questions and answers between users are allowed. |
| `icon` | Icon | user_image |  | instance | Picture of the knowledge base. |
| `kb_managers` | Managers | glide_list | `sys_user` | instance | People who manage the content, as a list. |
| `kb_publish_flow` | Publish flow | reference | `sys_hub_flow` | instance, plugin: [Knowledge Management Artifacts](../plugins/features-active-by-default.md) | Flow used to publish an article. |
| `kb_retire_flow` | Retire flow | reference | `sys_hub_flow` | instance, plugin: [Knowledge Management Artifacts](../plugins/features-active-by-default.md) | Flow used to retire an article. |
| `kb_version` | Release version | string (choice) |  | instance | Technical version of the knowledge feature. Not a content version. |
| `mandatory_fields` | Mandatory fields | slushbucket |  | instance | Article fields that authors must fill in. |
| `order` | Order | integer |  | instance | Sort position, used for pinned articles. |
| `owner` | Owner | reference | `sys_user` | instance | Person responsible for the knowledge base. Managers are in kb_managers. |
| `question_annotation` | Question annotation | translated_html |  | instance | Help text shown with questions. |
| `table` | Table | table_name |  | instance | Table that holds the articles, normally kb_knowledge. |
| `template` | Set default knowledge field values | template_value |  | instance | Preset field values for new articles. |
| `title` | Title | translated_text |  | instance | Name of the knowledge base. |

## Inherited columns available on `kb_knowledge_base`

These come from parent classes (or are platform system fields) and can be queried directly on `kb_knowledge_base`.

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

### Choice values for `kb_knowledge_base.kb_version`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `2` | 2 |
| `3` | 3 |

## Outgoing references from `kb_knowledge_base` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `application` | `sys_scope` | `application.?` |
| `checklist` | `kb_quality_checklist` | `checklist.?` |
| `data_policy` | `sys_data_policy2` | `data_policy.?` |
| `kb_managers` | `sys_user` | comma-separated sys_ids; split then join |
| `kb_publish_flow` | `sys_hub_flow` | `kb_publish_flow.?` |
| `kb_retire_flow` | `sys_hub_flow` | `kb_retire_flow.?` |
| `owner` | `sys_user` | `owner.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `kb_knowledge_base` or its parents)

| From table | Column | Points at |
|---|---|---|
| `kb_knowledge` | `kb_knowledge_base` | `kb_knowledge_base` |
| `sn_audit_engagement` | `kb_knowledge_base` | `kb_knowledge_base` |
| `sn_compliance_policy` | `kb_knowledge_base` | `kb_knowledge_base` |

## Related tables and join paths

- `kb_knowledge` — via kb_knowledge.kb_knowledge_base -> kb_knowledge_base. Articles in it.
- `sys_user` — via kb_knowledge_base.owner -> sys_user. Responsible person.
- `sys_user` — via kb_knowledge_base.kb_managers -> sys_user. Managers (list).

## Notes for models

- Articles point here with kb_knowledge.kb_knowledge_base.
- Who may read or write is not on this row. It is in kb_uc_can_read_mtom, kb_uc_can_contribute_mtom and their cannot counterparts.
- article_validity sets the valid-to date of new articles. Without it they get the year 2100, so they never look expired.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/servicenow-platform/knowledge-management/create-a-knowledgebase.html
- https://www.servicenow.com/docs/r/servicenow-platform/knowledge-management/Installed-with-km-core.html
