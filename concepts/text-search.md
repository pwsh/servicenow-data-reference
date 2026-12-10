---
title: Keyword and text search across tasks, work notes and CI names (LIKE, 123TEXTQUERY321, Zing, SQL)
kind: concept
release: brazil
tags: [text-search, keyword, LIKE, STARTSWITH, CONTAINS, 123TEXTQUERY321, 123TEXTINDEXGROUP321, IR_AND_OR_QUERY, zing, ai-search, text-index, stop-words, wildcard, stemming, ts_weight, no_text_index, sys_journal_field, ILIKE, full-text, union-aggregate]
sources:
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/c_ZingTextSearch.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/features-zing.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/c_GlobalTextSearch.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/global-search-default-tables.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/set-global-text-search-properties.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/c_SearchProcess.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/zing-filters-search-results.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/c_DocumentScoring.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/zing-indexes-words.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/c_PunctuationForSearchResults.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/index-multiple-tables.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/index-attributes.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/stop-words-removed-from-queries.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/stemming-matches-derived-words.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/search-synonyms-expand-results.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/c_BooleanOperators.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/c_PhraseSearches.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/c_Wildcards.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/configure-single-table-for-indexing.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/configure-table-query-mode.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/t_RegenerateATextIndexForATable.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/c_SearchingForAttachments.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/remove-index-child-table.html
  - https://www.servicenow.com/docs/r/platform-administration/search-administration/t_DebugZing.html
  - https://www.servicenow.com/docs/r/platform-user-interface/c_EncodedQueryStrings.html
  - https://www.servicenow.com/docs/r/api-reference/server-api-reference/c_GlideRecordAPI.html
updated: December 10, 2026
---

# Keyword and text search across tasks, work notes and CI names

**TL;DR for models:** There are two ways to search text.
- **Field filters** (`short_descriptionLIKEvpn`, `nameSTARTSWITHlnx`) are exact substring matches on named columns. They are predictable, but `LIKE` on big text columns, and above all on `sys_journal_field.value`, is slow.
- **Text index (Zing) search** (`123TEXTQUERY321=vpn` in an encoded query) uses the table's text index. It is ranked, word-based, stemmed and drops stop words, so it is not a substring match.

For a complete keyword audit over description, `short_description`, `close_notes`, work notes, comments and CI names, run **one query per source**, `UNION` the results keyed by task `sys_id`, then aggregate.

## Option 1: encoded-query field filters (LIKE, STARTSWITH)

| Operator | Meaning | Example |
|---|---|---|
| `LIKE` | contains substring | `short_descriptionLIKEvpn` |
| `NOT LIKE` | does not contain | `descriptionNOT LIKEtest` |
| `STARTSWITH` / `ENDSWITH` | prefix / suffix | `numberSTARTSWITHINC00` |
| `^OR` | OR with the previous condition | `short_descriptionLIKEvpn^ORdescriptionLIKEvpn` |

- On reference fields, `LIKE` / `STARTSWITH` compare the **display value**: `cmdb_ciLIKEweb01` matches CIs whose name contains `web01`. Dot-walk for other fields: `cmdb_ci.nameLIKEweb`. See query-syntax.md.
- In GlideRecord `addQuery(name, operator, value)`, use `CONTAINS` instead of `LIKE` (documented). In an encoded query string, use `LIKE`.
- Case sensitivity depends on the database collation. ServiceNow string matches are normally case-insensitive (general platform knowledge — verify on instance).
- There are no wildcards inside `LIKE` values. `LIKE` is already a contains match, and `%` / `*` are literal characters here (general platform knowledge — verify on instance).
- Work notes and comments are **not** columns you can `LIKE` on the task. Query `sys_journal_field` with `element_id`, `element` and `valueLIKE…` (see journals-and-history.md).

## Option 2: text index query (123TEXTQUERY321, Zing)

- Documented reserved names in encoded queries and in `addQuery` / `addEncodedQuery`:
  - `123TEXTQUERY321=<terms>`: search the table's text index (e.g. `123TEXTQUERY321=email`).
  - `123TEXTINDEXGROUP321=<group>`: search a text index group (`ts_index_group`). The `task` table and its children **cannot** be in a text index group.
- REST example: `GET /api/now/table/incident?sysparm_query=active=true^123TEXTQUERY321=vpn timeout`.
- List "Keywords" filter: the list UI encodes keyword search as `IR_AND_OR_QUERY=<terms>`. Related forms `IR_AND_QUERY` / `IR_OR_QUERY` exist. These are not in the Brazil sources (general platform knowledge — verify on instance). Prefer the documented `123TEXTQUERY321`.
- Only **one** Keywords condition is allowed per condition set. When OR conditions are used, the Keywords field is disabled (documented).
- Results are filtered by ACLs and ranked by score. With text search, the row count may not be computed (`forceCount` exists on GlideRecord for this).

## What is indexed (per table)

- Text-indexed by default: tables with a Text Index record (System Definition > Text Indexes), including `task`, `sys_user`, and knowledge, core-data and Connect tables. Indexing a table also indexes **all child tables**. Turn a child off with the `no_text_index` attribute on the child's collection record. Clearing the inherited Text index option has no effect.
- Excluded fields: names starting `sys_` (except `sys_class_name`, `sys_tags`); types Date, Date/Time, Duration, True/False, Workflow; fields with `no_text_index=true`; Edge-encrypted fields.
- Reference **display values** are indexed. After renaming a user, group or CI, old names keep matching until the index is regenerated (documented for display-value changes). Indexes are maintained on a daily schedule.
- Whether journal entries (work notes and comments) are part of a task's index entry is not stated in the sources. It is usually yes (general platform knowledge — verify on instance). Test with a known phrase.
- Attachments are searched only on tables with `attachment_index=true` (default: `kb_knowledge`). Turning it on for `task` re-indexes the hierarchy, which can take hours. Supported types include .doc/.docx, .pdf, .txt, .htm/.html, .xls/.xlsx and .ppt/.pptx.
- Index formats: V3 (default for tasks), or V4 (BM25 scoring, needed for index groups; default for `sc_cat_item`, `kb_knowledge`, `kb_social_qa_question`, `sys_user` on new instances).

## Zing matching rules (as documented)

| Topic | Rule |
|---|---|
| Multi-word query | implicit AND between terms (table query mode can be AND, OR or AND_OR, with partial-match rules such as `3<70%`) |
| Boolean | `OR` or `|`, `AND`, `NOT` / `-term` / `!term`. Operators are case-sensitive (`or` is a normal word). `NOT` can't exclude everything |
| Phrase | `"email password"` matches exact order. Stop words, punctuation and wildcards inside quotes are ignored |
| Wildcards | `%` = exactly one character, `*` = zero or more. Allowed anywhere, several per word. More than `glide.ts.max_wildcard_expansion` (500) matching words asks the user to refine. Use only with multi-character words. List search needs "for text" selected |
| Stop words | system-wide list (see `/ts_stop_list.do`) plus per-table lists. Searching only a system stop word returns nothing. Auto stop words via `text_index_auto_stop` with a threshold |
| Minimum length | junk filter (`text_index_filter_junk`, on by default): single-character words and 2-digit numbers are not indexed or searched (CJK characters excepted) |
| Stemming | Porter stemmer, one language per instance (`glide.ts.stemming_language`: English / French / German). Reindex after changing it |
| Punctuation | kept inside company names (`H&R`, `Coca-Cola`), host names, IPv4 addresses, product and record numbers (`INC0012345`). Otherwise converted to spaces |
| Synonyms | off until configured. Expanded terms weigh 10% by default (`glide.ts.synonym.expanded.boost`). Not transitive |
| Scoring | frequency + sequence (10^n for n in-order terms) × field `ts_weight`. Defaults: `task.number`=50, `task.short_description`=10, others 1, max 255. Optional TF-IDF (V3) or BM25 (V4) |

Global search properties: `glide.ui.text_search.rowcount` (10 per table preview, Core UI). `glide.ir.query_method` must stay `simple`. `glide.ui.no_text_search` excludes `sys_journal_field`, `sys_audit`, `sys_attachment_doc` and similar tables from search groups. Exact match on a `number` with a `sys_number` prefix jumps straight to the record. Debug with System Diagnostics > Session Debug > Debug Text Search (`ts_word` holds the stemmed terms).

## AI Search vs Zing (data angle only)

- The docs call Zing **legacy**. **AI Search** is the default engine for platform record data (Next Experience global search, portals). AI Search keeps its own external index and configuration. It does not change how `123TEXTQUERY321` works in GlideRecord or the Table API, which use the Zing text index (general platform knowledge — verify on instance).
- For reproducible extraction, don't depend on either ranking engine. Use explicit field filters, or warehouse SQL.

## Performance cautions

- `sys_journal_field` can hold many rows per task. Avoid `valueLIKE…` across the whole table. Restrict first by `element_id IN (…)` (task sys_ids from a narrower query), by `name` (table), `element` and `sys_created_on`, then apply `LIKE`.
- `LIKE '%term%'` cannot use B-tree indexes on any database. Expect full scans on `task.description` too.
- Querying `task` scans all classes. Add `sys_class_name` and `active` / date filters.
- Text index queries are fast but approximate. Confirm critical hits with an exact `LIKE` on the candidate rows.

## SQL warehouse equivalents (general platform knowledge — verify on your platform)

| Dialect | Case-insensitive contains | Full-text option |
|---|---|---|
| PostgreSQL | `col ILIKE '%vpn%'` | `to_tsvector('english', col) @@ plainto_tsquery('vpn')` + GIN index; `pg_trgm` for fast `ILIKE` |
| Snowflake | `col ILIKE '%vpn%'`, `CONTAINS(LOWER(col),'vpn')` | `SEARCH(col, 'vpn')` with a search optimization service |
| BigQuery | `CONTAINS_SUBSTR(col,'vpn')`, `LOWER(col) LIKE '%vpn%'` | `SEARCH(col,'vpn')` with a search index |
| SQL Server | `col LIKE '%vpn%'` (collation decides case) | `CONTAINS(col,'vpn')` with a full-text index |
| Databricks / Spark | `col ILIKE '%vpn%'`, `lower(col) LIKE` | none built in; precompute tokens |
| Oracle | `UPPER(col) LIKE '%VPN%'` | Oracle Text `CONTAINS(col,'vpn')>0` |

Escape `%` and `_` in user input. Word-boundary matching needs a regex (`~*`, `REGEXP_LIKE`, `RLIKE`).

## Recipe: keyword across task text, work notes, comments and related CI names

Pattern: one SELECT per source with a `matched_in` tag → `UNION ALL` → aggregate per task. Shown here in PostgreSQL syntax:

```sql
WITH kw AS (SELECT '%vpn%'::text AS p),
hits AS (
  SELECT t.sys_id AS task_id, 'short_description' AS matched_in FROM task t, kw WHERE t.short_description ILIKE kw.p
  UNION ALL SELECT t.sys_id, 'description' FROM task t, kw WHERE t.description ILIKE kw.p
  UNION ALL SELECT t.sys_id, 'close_notes' FROM task t, kw WHERE t.close_notes ILIKE kw.p
  UNION ALL SELECT j.element_id, j.element             -- 'work_notes' / 'comments'
            FROM sys_journal_field j, kw
            WHERE j.element IN ('work_notes','comments') AND j.value ILIKE kw.p
  UNION ALL SELECT t.sys_id, 'primary_ci_name' FROM task t JOIN cmdb_ci c ON c.sys_id = t.cmdb_ci, kw WHERE c.name ILIKE kw.p
  UNION ALL SELECT x.task, 'affected_ci_name' FROM task_ci x JOIN cmdb_ci c ON c.sys_id = x.ci_item, kw WHERE c.name ILIKE kw.p
  UNION ALL SELECT x.task, 'impacted_service_name' FROM task_cmdb_ci_service x JOIN cmdb_ci c ON c.sys_id = x.cmdb_ci_service, kw WHERE c.name ILIKE kw.p
)
SELECT t.sys_id, t.number, t.sys_class_name, t.state, t.short_description,
       STRING_AGG(DISTINCT h.matched_in, ',') AS matched_in, COUNT(*) AS hit_count
FROM hits h JOIN task t ON t.sys_id = h.task_id
GROUP BY t.sys_id, t.number, t.sys_class_name, t.state, t.short_description
ORDER BY hit_count DESC;
```

- `close_notes` is a task column (Resolution notes on incident). If your replica splits classes into separate tables, read it from `incident` (see table-inheritance-and-storage.md).
- Restrict `sys_journal_field` first, e.g. `j.name IN ('incident','change_request')` or a `sys_created_on` window, so the scan stays small.
- On the instance, run the same pattern as separate Table API calls (`task` with `^OR` LIKE conditions; `sys_journal_field` with `valueLIKE`; `task_ci` with `ci_item.nameLIKE`; `task_cmdb_ci_service` with `cmdb_ci_service.nameLIKE`) and merge the results client-side by task sys_id. To widen recall, add a `123TEXTQUERY321` query on `task` as one more source.
- Report `matched_in` so a reader can see *why* each task matched.

## Sources

- Zing text indexing and search engine — https://www.servicenow.com/docs/r/platform-administration/search-administration/c_ZingTextSearch.html
- Features of Zing — https://www.servicenow.com/docs/r/platform-administration/search-administration/features-zing.html
- Global search finds records from multiple tables — https://www.servicenow.com/docs/r/platform-administration/search-administration/c_GlobalTextSearch.html
- Default display fields for global search tables — https://www.servicenow.com/docs/r/platform-administration/search-administration/global-search-default-tables.html
- Set global text search properties — https://www.servicenow.com/docs/r/platform-administration/search-administration/set-global-text-search-properties.html
- Zing generates search results in four phases — https://www.servicenow.com/docs/r/platform-administration/search-administration/c_SearchProcess.html
- Zing filters search results with access controls — https://www.servicenow.com/docs/r/platform-administration/search-administration/zing-filters-search-results.html
- Zing computes document scores — https://www.servicenow.com/docs/r/platform-administration/search-administration/c_DocumentScoring.html
- Zing indexes words — https://www.servicenow.com/docs/r/platform-administration/search-administration/zing-indexes-words.html
- Zing indexes punctuation — https://www.servicenow.com/docs/r/platform-administration/search-administration/c_PunctuationForSearchResults.html
- Text index group across multiple tables — https://www.servicenow.com/docs/r/platform-administration/search-administration/index-multiple-tables.html
- Zing index and search dictionary attributes — https://www.servicenow.com/docs/r/platform-administration/search-administration/index-attributes.html
- Zing removes stop words — https://www.servicenow.com/docs/r/platform-administration/search-administration/stop-words-removed-from-queries.html
- Zing stemming — https://www.servicenow.com/docs/r/platform-administration/search-administration/stemming-matches-derived-words.html
- Zing synonyms — https://www.servicenow.com/docs/r/platform-administration/search-administration/search-synonyms-expand-results.html
- Boolean operators — https://www.servicenow.com/docs/r/platform-administration/search-administration/c_BooleanOperators.html
- Phrase searches — https://www.servicenow.com/docs/r/platform-administration/search-administration/c_PhraseSearches.html
- Wildcard characters — https://www.servicenow.com/docs/r/platform-administration/search-administration/c_Wildcards.html
- Configure a table for indexing and searching — https://www.servicenow.com/docs/r/platform-administration/search-administration/configure-single-table-for-indexing.html
- Change the query mode of an indexed table — https://www.servicenow.com/docs/r/platform-administration/search-administration/configure-table-query-mode.html
- Regenerate a text index for a table — https://www.servicenow.com/docs/r/platform-administration/search-administration/t_RegenerateATextIndexForATable.html
- Zing can include attachments — https://www.servicenow.com/docs/r/platform-administration/search-administration/c_SearchingForAttachments.html
- Remove the text index for a child table — https://www.servicenow.com/docs/r/platform-administration/search-administration/remove-index-child-table.html
- Debug Zing — https://www.servicenow.com/docs/r/platform-administration/search-administration/t_DebugZing.html
- Encoded query strings — https://www.servicenow.com/docs/r/platform-user-interface/c_EncodedQueryStrings.html
- GlideRecord - Global — https://www.servicenow.com/docs/r/api-reference/server-api-reference/c_GlideRecordAPI.html
