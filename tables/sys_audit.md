---
table: sys_audit
label: "Audit Record"
extends: null
ancestors: []
group: journal
display_field: fieldname
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/api-reference/server-api-reference/HistoryWalkerScopedAPI.html
---

# Audit Record [`sys_audit`]

**TL;DR:** One audited field change on a record: which table/record, which field, old and new value, and who changed it. Only for tables with auditing on.

- Table name: `sys_audit`  |  Label: Audit Record  |  Release: Brazil
- Class chain: `sys_audit`
- Display field: `fieldname` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_audit`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `tablename` | Table name | string |  | inferred (name inferred) | Table of the audited record. |
| `documentkey` | Document key | GUID |  | inferred (name inferred) | sys_id of the audited record. |
| `fieldname` | Field name | string |  | inferred (name inferred) | Column that changed. |
| `oldvalue` | Old value | string |  | inferred (name inferred) | Value before the change. |
| `newvalue` | New value | string |  | inferred (name inferred) | Value after the change. |
| `user` | User | string |  | inferred (name inferred) | User name who made the change. |
| `reason` | Reason | string |  | inferred (name inferred) | Optional reason or note about the change. |
| `record_checkpoint` | Record checkpoint | integer |  | documented | Checkpoint number matching the record's update count; used by the history walker. |
| `internal_checkpoint` | Internal checkpoint | integer |  | documented | Internal checkpoint used by the checkpoint walker. |

## Inherited columns available on `sys_audit`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_audit`.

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

## Outgoing references from `sys_audit` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sys_journal_field` — via element_id = documentkey. Comments and work notes

## Notes for models

- documentkey is the record's sys_id; tablename the table. oldvalue/newvalue are text; for reference fields they hold sys_ids, not display values.
- Docs (HistoryWalker) name the sys_audit columns record_checkpoint and internal_checkpoint (checkpoints tied to task.sys_mod_count); other column names are inferred.
- sys_audit is huge: filter by tablename + documentkey (+ fieldname) first. Journal fields are shown regardless of audit setting and are not audited here (see sys_journal_field).
- Related, inferred from docs mentions: sys_history_set (per-record cached history, names its sys_history_line table) and sys_history_line (ordered history rows, generated from sys_audit, used by the history walker). They are caches built on demand, not primary data; sys_audit_relation and sys_audit_delete also exist.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/api-reference/server-api-reference/HistoryWalkerScopedAPI.html
