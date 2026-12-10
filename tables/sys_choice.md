---
table: sys_choice
label: "Choice"
extends: null
ancestors: []
group: platform
display_field: label
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_ChoicesTable.html
---

# Choice [`sys_choice`]

**TL;DR:** Choice-list entries: the stored value and its per-language label for a table column. Use it to turn install_status=1 into 'Installed' (or the German label).

- Table name: `sys_choice`  |  Label: Choice  |  Release: Brazil
- Class chain: `sys_choice`
- Display field: `label` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_choice`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Table | table_name |  | instance | Table the choice list belongs to (a subclass may override its parent's list). |
| `element` | Element | string |  | instance | Column name, e.g. install_status. |
| `value` | Value | string |  | instance | Stored value (language-invariant; filter on this). |
| `label` | Label | string |  | instance | Display label in the row's language. |
| `language` | Language | string |  | instance | Language code, e.g. en, de. |
| `sequence` | Sequence | integer |  | instance | Display order. |
| `inactive` | Inactive | boolean |  | instance | Inactive choices should not be offered but may still appear in old data. |
| `dependent_value` | Dependent value | string |  | instance | For dependent choice lists, the controlling field's value. |
| `hint` | Hint | string |  | instance |  |
| `synonyms` | Synonyms | string |  | instance |  |

## Inherited columns available on `sys_choice`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_choice`.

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

## Outgoing references from `sys_choice` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Notes for models

- Lookup order: name = actual sys_class_name of the row, then the table that defines the column; language = target, then 'en'.
- Several rows can share (name, element, value, language) when dependent values exist — dedupe.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/system-localization/r_ChoicesTable.html
