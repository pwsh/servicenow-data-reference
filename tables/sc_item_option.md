---
table: sc_item_option
label: "Options"
extends: null
ancestors: []
group: task-link
display_field: value
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
---

# Options [`sc_item_option`]

**TL;DR:** One answer a requester gave on a catalog request form. Each row holds the typed or chosen value of one form question.

- Table name: `sc_item_option`  |  Label: Options  |  Release: Brazil
- Class chain: `sc_item_option`
- Display field: `value` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sc_item_option`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `value` | Value | string |  | instance | The stored answer. Search it for free text typed on request forms. |
| `item_option_new` | Question | reference | `item_option_new` | instance | The form question (catalog variable) that was answered. |
| `order` | Order | integer |  | instance | Position of the question on the form. |
| `cart_item` | Cart item | reference | `sc_cart_item` | instance | Cart line the answer was first entered on, before the request was submitted. |
| `sc_cat_item_option` | Sc cat item option | reference | `sc_cat_item_option` | instance | Older kind of catalog option that the answer belongs to. |
| `generated_ai` | AI Assisted | boolean |  | instance | True if AI filled in the answer. |

## Inherited columns available on `sc_item_option`

These come from parent classes (or are platform system fields) and can be queried directly on `sc_item_option`.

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

## Outgoing references from `sc_item_option` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `item_option_new` | `item_option_new` | `item_option_new.?` |
| `cart_item` | `sc_cart_item` | `cart_item.?` |
| `sc_cat_item_option` | `sc_cat_item_option` | `sc_cat_item_option.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sc_item_option` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sc_item_option_mtom` | `sc_item_option` | `sc_item_option` |

## Related tables and join paths

- `sc_item_option_mtom` — via sc_item_option_mtom.sc_item_option -> this. Links the answer to the requested item

## Notes for models

- The answer belongs to a requested item through sc_item_option_mtom. There is no direct reference to sc_req_item here.
- value holds what was stored, not what was shown. For a reference or choice question it is a sys_id or an internal value.
- The question text is not on this row. item_option_new points at the question (not curated); its display value is the question.
- Multi-row variable sets store their answers elsewhere (sc_multi_row_question_answer, not curated).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/request-management/request-management-architecture.html
