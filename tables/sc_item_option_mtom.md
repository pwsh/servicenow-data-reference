---
table: sc_item_option_mtom
label: "Variable Ownership"
extends: null
ancestors: []
group: task-link
display_field: sc_item_option
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
---

# Variable Ownership [`sc_item_option_mtom`]

**TL;DR:** Links each request form answer to the requested item it was given for.

- Table name: `sc_item_option_mtom`  |  Label: Variable Ownership  |  Release: Brazil
- Class chain: `sc_item_option_mtom`
- Display field: `sc_item_option` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sc_item_option_mtom`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `request_item` | Parent Item | reference | `sc_req_item` | instance | The requested item the answer belongs to. |
| `sc_item_option` | Dependent Item | reference | `sc_item_option` | instance | The answer. |

## Inherited columns available on `sc_item_option_mtom`

These come from parent classes (or are platform system fields) and can be queried directly on `sc_item_option_mtom`.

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

## Outgoing references from `sc_item_option_mtom` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `request_item` | `sc_req_item` | `request_item.number` |
| `sc_item_option` | `sc_item_option` | `sc_item_option.value` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `sc_req_item` — via request_item -> sc_req_item. The requested item
- `sc_item_option` — via sc_item_option -> sc_item_option. The answer

## Notes for models

- Join: sc_req_item.sys_id = request_item, then sc_item_option = sc_item_option.sys_id.
- One requested item has one row per question, so aggregate before joining to other lists.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
