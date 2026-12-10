---
table: kb_knowledge
label: "Knowledge"
extends: null
ancestors: []
group: platform
display_field: number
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
- Display field: `number` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `kb_knowledge`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `number` | Number | string |  | documented (name inferred) | Unique article number (read-only). |
| `short_description` | Short description | string |  | documented (name inferred) | Brief description of the article or known error. |
| `text` | Article body | html |  | inferred (name inferred) | Article content (the form calls it Description for known error articles). |
| `kb_knowledge_base` | Knowledge base | reference | `kb_knowledge_base` | documented (name inferred) | Knowledge base holding the article; known error articles default to the Known Error base. |
| `kb_category` | Category | reference | `kb_category` | documented (name inferred) | Knowledge category; for known errors it is copied from the problem category. |
| `workflow_state` | Workflow | string (choice) |  | documented (name inferred) | Publishing state of the article (read-only on the form). |
| `source` | Source Task | reference | `task` | documented (name inferred) | Task from which the article was created (read-only). |
| `valid_to` | Valid to | glide_date |  | documented (name inferred) | Date after which the article is removed from search. |
| `version` | Version | reference | `kb_version` | documented (name inferred) | Article version managed by Knowledge Management. |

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

## Outgoing references from `kb_knowledge` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `kb_knowledge_base` | `kb_knowledge_base` | `kb_knowledge_base.?` |
| `kb_category` | `kb_category` | `kb_category.?` |
| `source` | `task` | `source.number` |
| `version` | `kb_version` | `version.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `kb_knowledge` or its parents)

| From table | Column | Points at |
|---|---|---|
| `problem` | `known_error_article` | `kb_knowledge` |

## Related tables and join paths

- `problem` — via kb_knowledge.source -> problem. Problem the known error article was created from

## Notes for models

- Known error articles are rows of the child table kb_template_known_error_article (named in the known error article form page), stored in the knowledge base called Known Error. That child adds the Workaround and Cause fields; their column names are not documented and are not listed. Query kb_knowledge to include other article types.
- kb_knowledge.source (form label Source Task) points at the originating task, here the problem. The reverse pointer is problem.known_error_article (inferred name). Expiry is valid_to; after that date the article drops out of search.
- Publishing and retirement are driven by the workflow of the knowledge base; workflow_state values are not given in the docs. Typical values include draft, review, published, retired but this is inferred.
- This file is intentionally minimal: article body, versioning, ratings and permissions are not described.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/problem-management/known-error-article-form.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/create-known-error-from-problem.html
- https://www.servicenow.com/docs/r/it-service-management/problem-management/c_createknowledge.html
