---
title: Dictionary and metadata tables (sys_db_object, sys_dictionary, sys_documentation, sys_choice)
kind: concept
release: brazil
tags: [metadata, sys_db_object, super_class, sys_dictionary, internal_type, max_length, display, mandatory, sys_documentation, sys_choice, dictionary-override, sys_dictionary_override, dictionary-attributes, sys_id, global-fields, rest]
sources:
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DataDictionaryTables.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_SystemDictionary.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DictionaryEntryForm.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DictionaryOverrides.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DictionaryAttributes.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_GlobalDefaultFields.html
  - https://www.servicenow.com/docs/r/platform-administration/c_UniqueRecordIdentifier.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_FieldLabelTable.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_ChoicesTable.html
updated: September 10, 2026
---

# Dictionary and metadata tables

**TL;DR for models:** Tables are rows in `sys_db_object` (`name`, `label`, `super_class` → parent table). Columns are rows in `sys_dictionary` (`name` = table, `element` = column, `internal_type`, `reference`, `max_length`, `display`, `mandatory`). Labels per language are in `sys_documentation`; choice labels per language in `sys_choice`. A child table's dictionary holds only its own columns, so **walk `super_class` up to the root** to get the full column list, then apply `sys_dictionary_override` for the child.

## sys_db_object — tables

| Column | Meaning |
|---|---|
| `name` | table name, e.g. `cmdb_ci_linux_server` |
| `label` | singular label (English; translated label in `sys_documentation`) |
| `super_class` | reference to the parent table's `sys_db_object` row; empty for base tables |
| `sys_id` | id used by `super_class` references |
| `is_extendable` | can other tables extend it |
| `extension_model` | table per class / hierarchy / partition (see table-inheritance-and-storage.md) |
| `number_ref` | auto-number definition |

(Column names other than `name`/`label`/`super_class`: general platform knowledge — verify on instance.)

- UI: System Definition > Tables. Related links: Show Schema Map, Show List/Form.

## sys_dictionary — columns (and tables)

One row per column, plus one row per table with `internal_type = collection` and empty `element`.

| Column (internal) | Form label | Meaning |
|---|---|---|
| `name` | Table | table the column is defined on |
| `element` | Column name | column name, lowercase ASCII + `_`; custom global columns start `u_`, scoped ones `x_<scope>_` |
| `column_label` | Column label | English label (copied to `sys_documentation`) |
| `internal_type` | Type | field type (see field-types.md) |
| `max_length` | Max length | logical string length |
| `reference` | Reference | target table of a reference / glide_list |
| `reference_key` | Reference key | non-sys_id key (rare) |
| `reference_cascade_rule` | Reference cascade rule | clear/delete/restrict/none |
| `reference_qual`, `use_reference_qualifier`, `dynamic_ref_qual` | Reference qual… | picker filter |
| `display` | Display | this column is the table's display value |
| `mandatory` | Mandatory | required to save |
| `read_only` | Read only | UI read-only |
| `active` | Active | inactive columns are hidden in UI but still queryable and still hold data |
| `default_value` | Default value | default for new rows |
| `choice` | Choice | 0 none / 1 dropdown with None / 3 dropdown without None / suggestion (numeric codes general platform knowledge — verify on instance) |
| `choice_table`, `choice_field` | Choice table / field | borrow choices from another field |
| `dependent_on_field` | Dependent on field | e.g. document_id's table field |
| `virtual` / `calculation` | Calculated / Calculation | calculated or function field |
| `attributes` | Attributes | comma-separated attributes |
| `unique` | Unique | uniqueness enforced |
| `text_index`, `audit` | Text index / Audit | table-level options |

(Internal column names for form labels: general platform knowledge — verify on instance.)

- Dictionary changes apply to all extended tables unless overridden.
- Changing `sys_` tables' dictionary is high-risk.

### Observed on a Brazil instance: inherited columns repeated on child classes

On a Brazil Patch 2 instance, `sys_dictionary` holds a **separate row** (its own `sys_id`) for an inherited column on many CMDB child classes. For example, `cmdb_ci_lb_service` has its own `asset` and `assigned_to` rows, the same as `cmdb_ci`. Task tables do not do this: `incident` has rows only for its own columns. So:
- To list every column of a table, query `name` = the table **and** each ancestor (as in the REST recipe below), then de-duplicate on `element`. Take the row from the most specific table, because child rows may carry their own label or reference target.
- To find where a column is introduced, take the **highest** ancestor that has a row for it, not the first table you find.

## sys_documentation — labels (Language File)

| Column | Meaning |
|---|---|
| `name` | table |
| `element` | column (empty for the table label itself) |
| `language` | BCP 47 code, e.g. `en`, `de`, `pt-BR` |
| `label` / `plural` | field label / plural |
| `hint`, `help`, `url` | tooltip, reserved, info link |

- One row per table/column **per installed language**. Label for a child-table column may be defined on the child or inherited from the parent row. Use for column headers in the user's language (see localization-notes.md).

## sys_choice — choice lists

| Column | Meaning |
|---|---|
| `name` | table (form label "Table") |
| `element` | column |
| `language` | BCP 47 code |
| `value` | stored value — same in every language |
| `label` | text shown in that language |
| `sequence` | sort order |
| `inactive` | hidden choice (general platform knowledge — verify on instance) |
| `dependent_value` | parent choice for dependent lists (general platform knowledge — verify on instance) |

- Choices can be defined on a child table (`name` = child) to override the parent's list; look up the most specific table first, then ancestors.

## Dictionary overrides (`sys_dictionary_override`)

- Let a child table change, for an inherited column: reference qualifier, attributes, default value, calculation, dependency, **display value**, mandatory, read-only.
- Example: `task.priority` default 4, overridden to 5 for `incident` only.
- Overrides do **not** change type or `max_length` (general platform knowledge — verify on instance).
- Key columns: `name` (child table), `base_table`, `element`, plus `*_override` flags (general platform knowledge — verify on instance).

## Dictionary attributes most relevant to reading data

Attributes are a comma-separated `name=value` list in `sys_dictionary.attributes` (also in the Attributes related list, `sys_schema_attribute_m2m`, general platform knowledge — verify on instance).

| Attribute | Target | Why it matters when reading data |
|---|---|---|
| `extensions_only` | table | no rows of the base class itself (e.g. `task`); all rows are child classes |
| `ip_data_control` | ip field | storage notation of IP addresses |
| `scale` | decimal | number of decimal places |
| `format` | numeric | `glide_duration` or `none`; affects display only |
| `ref_ac_columns`, `ref_ac_order_by` | reference | extra columns shown in reference autocomplete; hints at useful identifying columns |
| `tree_picker` | reference to hierarchical table | table has a self-referencing `parent` |
| `show_all_tables` | document_id | may point to system tables |
| `base_table`, `skip_root` | table_name field | which tables a table-name field may contain |
| `no_audit` | field | no history in `sys_audit` |
| `i18n_locale_text_match`, `i18n_session_language_sortable` | string | case/accent sensitivity and sort by session language |
| `text_index_translations` | table | translated strings are indexed |
| `no_update` | table | no `sys_updated_*`/`sys_mod_count` columns |
| `global_visibility`, `no_separation` | table | domain separation behavior |
| `readable` | conditions field | stored value is an encoded query |
| `largeTable` / `smallTable` | table | performance hints |

## Global default (system) fields

All tables have: `sys_id` (GUID, 32 chars), `sys_created_on`, `sys_created_by` (string user_name), `sys_updated_on`, `sys_updated_by` (string), `sys_mod_count`. Extensible tables also have `sys_class_name`. A new unsaved record has sys_id `-1`.

## REST: read the full column list of a table including inherited fields

1. Walk the hierarchy:

```
GET /api/now/table/sys_db_object?sysparm_query=name=cmdb_ci_linux_server&sysparm_fields=name,super_class.name&sysparm_exclude_reference_link=true
# repeat with super_class.name until empty:
# cmdb_ci_linux_server -> cmdb_ci_server -> cmdb_ci_computer -> cmdb_ci_hardware -> cmdb_ci -> cmdb
```

2. Fetch columns for all tables in the chain in one call:

```
GET /api/now/table/sys_dictionary
  ?sysparm_query=nameINcmdb_ci_linux_server,cmdb_ci_server,cmdb_ci_computer,cmdb_ci_hardware,cmdb_ci,cmdb^elementISNOTEMPTY^ORDERBYname^ORDERBYelement
  &sysparm_fields=name,element,column_label,internal_type,reference,max_length,display,mandatory,active
  &sysparm_exclude_reference_link=true
```

3. If an `element` appears on several tables in the chain, the most specific table wins. Note: for table-per-partition hierarchies (`cmdb`), child tables may duplicate parent columns in the dictionary.
4. Apply overrides:

```
GET /api/now/table/sys_dictionary_override?sysparm_query=name=cmdb_ci_linux_server
```

5. Labels in a language:

```
GET /api/now/table/sys_documentation?sysparm_query=nameINcmdb_ci_linux_server,cmdb_ci_server,cmdb_ci_computer,cmdb_ci_hardware,cmdb_ci^language=de&sysparm_fields=name,element,label
```

6. Choices for a column:

```
GET /api/now/table/sys_choice?sysparm_query=name=cmdb_ci^element=install_status^language=en^ORDERBYsequence&sysparm_fields=value,label,sequence
```

- `internal_type` is a reference (to `sys_glide_object`); with `sysparm_display_value=false` it still returns the type name as its value (general platform knowledge — verify on instance).
- Alternative: `GET /api/now/doc/table/schema/<table>` or `/api/now/ui/meta/<table>` return merged metadata (general platform knowledge — verify on instance).

## Sources

- Data dictionary tables — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DataDictionaryTables.html
- System dictionary — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_SystemDictionary.html
- Dictionary entry form — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DictionaryEntryForm.html
- Dictionary overrides — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DictionaryOverrides.html
- Dictionary attributes — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DictionaryAttributes.html
- Global default fields — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_GlobalDefaultFields.html
- Unique record identifier (sys_id) — https://www.servicenow.com/docs/r/platform-administration/c_UniqueRecordIdentifier.html
- Field Label table — https://www.servicenow.com/docs/r/platform-administration/system-localization/r_FieldLabelTable.html
- Choice table — https://www.servicenow.com/docs/r/platform-administration/system-localization/r_ChoicesTable.html
