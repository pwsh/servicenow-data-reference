---
title: Display values vs stored values
kind: concept
release: brazil
tags: [display-value, display-field, sys_dictionary.display, sysparm_display_value, sysparm_exclude_reference_link, choice-label, sys_choice, export, automatic-matching, time-zone]
sources:
  - https://www.servicenow.com/docs/r/platform-administration/c_DisplayValues.html
  - https://www.servicenow.com/docs/r/platform-administration/t_SelectTheDisplayValue.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_AutomaticMatchingOfDisplayValues.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/query-parameters-display-value.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/system-properties-display-value-header.html
  - https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DictionaryEntryForm.html
  - https://www.servicenow.com/docs/r/platform-user-interface/c_EncodedQueryStrings.html
updated: September 10, 2026
---

# Display values

**TL;DR for models:** The database stores *values* (sys_ids for references, choice values, UTC datetimes); users see *display values* (the referenced record's display field, choice labels, local-time dates). Rule: **filter and join on values / sys_ids; show display values.** A table's display field is the `sys_dictionary` column with `display=true` (child overrides parent), else `name`, else `number`, else a property default, else `sys_created_on`. In the Table API use `sysparm_display_value=false|true|all`.

## Value vs display value by field type

| Field type | Stored value | Display value |
|---|---|---|
| `reference` | target `sys_id` (32 chars) | target record's display field, e.g. `sys_user.name` |
| `glide_list` | comma-separated sys_ids | comma-separated display values |
| `choice` | choice value, e.g. `1`, `email` | `sys_choice.label` in user's language, e.g. `Installed` |
| `glide_date_time` | UTC `YYYY-MM-DD HH:MM:SS` | user's time zone and date/time format |
| `boolean` | `true`/`false` | `true`/`false` (may be localized in UI) |
| encrypted text | ciphertext | decrypted per encryption context |
| `currency` | amount (reference currency) | formatted with symbol in session currency/locale |
| numbers | raw number | locale-formatted (`format` attribute can disable grouping) |

Example from the docs: `task.assigned_to` stores `46b87022a9fe198101a78787e40d7547`; the display field of `sys_user` is `name`; the UI shows "Charlie Whitherspoon".

## How a table's display field is chosen

Reference fields look for the display value in this order:

1. Field with `display=true` in `sys_dictionary` on the lowest (most specific) sub-table.
2. Field with `display=true` on the parent table (extended tables inherit it).
3. A field named `name`, `u_name` or `x_name`.
4. A field named `number`, `u_number` or `x_number`.
5. The field named in system property `glide.record.display_value_default`.
6. The referenced record's Created on (`sys_created_on`).

- Only one field per table can have `display=true`; setting it clears the flag on others.
- A child table can use a different display field via a dictionary override.
- Task tables use `number` by default.
- Best practice: display field should be required and unique — but often it is not (e.g. `cmdb_ci.name` can repeat). **Do not use display values as join keys.**

### Query to find the display field of a table (REST)

```
GET /api/now/table/sys_dictionary?sysparm_query=name=cmdb_ci_server^display=true&sysparm_fields=name,element
```

If empty, repeat for each ancestor in `sys_db_object.super_class` (see dictionary-and-metadata-tables.md), then apply fallbacks 3–6.

## Display values in the Table API

`sysparm_display_value` (default `false`):

| Value | Reference field in JSON | Choice field | Date |
|---|---|---|---|
| `false` | `{"link": ".../api/now/table/sys_user/<sys_id>", "value": "<sys_id>"}` | `"1"` | UTC |
| `true` | `{"link": "...", "display_value": "Fred Luddy"}` (general platform knowledge — verify on instance for exact keys) | `"Installed"` | user TZ/format |
| `all` | `{"display_value": "Fred Luddy", "link": "...", "value": "<sys_id>"}`; non-reference fields become `{"display_value": ..., "value": ...}` (general platform knowledge — verify on instance) | both | both |

- `sysparm_exclude_reference_link=true` removes the `link` sub-key; with `display_value=false` references then come back as plain sys_id strings (general platform knowledge — verify on instance).
- Display values may cost performance (extra lookups).
- Display values depend on the **calling user's** language, time zone and date format.
- In name-value filter parameters (not `sysparm_query`) the API also accepts display values for choice/reference fields, e.g. `&state=closed`. Prefer real values.
- Writes: `sysparm_input_display_value=true` lets you send display values; otherwise send values.
- Recommended pattern for LLM tooling: `sysparm_display_value=all` + `sysparm_exclude_reference_link=true` gives both the key and the readable text in one call.

## Display values in exports (CSV/Excel/JSON/XLSX)

| Format | Property | Default |
|---|---|---|
| CSV | `glide.export.csv.raw.value` | `false` (display values; also truncates to 32000 chars) |
| CSV header | `glide.export.csv.column_header_label` | `false` (column names) |
| Excel | `glide.export.excel.display_value` / `.column_header_label` | `true` / `true` |
| XLSX | `glide.export.xlsx.display_value` / `.column_header_label` | `true` / `true` |
| JSON | `glide.json.return_displayValue` | `false` (raw values) |

URL parameters override properties: `sysparm_display_value=true|false` (CSV/XLS/XLSX/XML), `displayvalue=true|false|all` (JSON export), `sysparm_export_column_header_label=true|false`.

## Choice labels vs choice values

- Rows store the value; labels live in `sys_choice` keyed by table (`name`), `element`, `value`, `language`.
- Encoded queries must use the value: `install_status=1`, not `install_status=Installed`.
- Labels can differ per language and per child table; values are invariant. See localization-notes.md.

## Automatic matching of display values (XML import)

- When importing XML, a reference carries `display_value="John Smith"` plus a sys_id. If a local record with the same display value exists, the import uses the local sys_id.
- Applies only to `sys_user`, `sys_user_group`, `sys_user_role`, `sys_group_has_role`.
- Implication: the same person may have different sys_ids on different instances; match cross-instance data on stable business keys (`user_name`, `email`), not sys_id.

## Rule of thumb for answering data questions

1. Find the stored value: resolve user-provided names to sys_ids/choice values first (query the target table by `name`, or `sys_choice` by `label`).
2. Filter/join on those values.
3. Present display values (dot-walk `ref.name`, join, or `sysparm_display_value`).
4. Keep sys_ids in output when the caller may need to follow up.

## Sources

- Display values — https://www.servicenow.com/docs/r/platform-administration/c_DisplayValues.html
- Select a field as the table display value — https://www.servicenow.com/docs/r/platform-administration/t_SelectTheDisplayValue.html
- Automatic matching of display values — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_AutomaticMatchingOfDisplayValues.html
- Query parameters for display value and header — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/query-parameters-display-value.html
- System properties for display value and header — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/system-properties-display-value-header.html
- Table API — https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html
- Dictionary entry form — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DictionaryEntryForm.html
- Encoded query strings — https://www.servicenow.com/docs/r/platform-user-interface/c_EncodedQueryStrings.html
