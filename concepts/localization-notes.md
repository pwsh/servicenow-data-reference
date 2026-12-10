---
title: Localization notes for reading ServiceNow data in other languages
kind: concept
release: brazil
tags: [localization, i18n, translation, sys_language, sys_documentation, sys_choice, sys_translated, sys_translated_text, sys_ui_message, translated_field, translated_text, preferred_language, display-value, date-format, time-zone, bcp47]
sources:
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/translation-and-localization.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_TranslationTables.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_LanguagesTable.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_ChoicesTable.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_TranslatedNameFieldTable.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_FieldLabelTable.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/r_TranslatedText.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/c_UseTranslatedText.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/translate-choice-label.html
  - https://www.servicenow.com/docs/r/platform-administration/system-localization/system-localization-reference.html
  - https://www.servicenow.com/docs/r/platform-administration/t_SelectTheDisplayValue.html
  - https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html
updated: September 10, 2026
---

# Localization notes

**TL;DR for models:** This reference is English-first. Table names, column names, sys_ids and choice **values** are the same in every language; only labels and some text change. Filter and join on values; fetch labels for the target language from `sys_documentation` (field/table labels) and `sys_choice` (choice labels) using a BCP 47 `language` code. Translated record text lives in `sys_translated` (`translated_field`) and `sys_translated_text` (`translated_text`/`translated_html`). API display values come back in the API user's language, time zone and date format.

## What is language-invariant vs translated

| Item | Varies by language? | Where the translation lives |
|---|---|---|
| Table name (`cmdb_ci_server`) | no | — |
| Column name (`install_status`) | no | — |
| `sys_id` | no | — |
| Choice value (`1`) | no | — |
| Table label ("Server") | yes | `sys_documentation` (row with empty `element`) |
| Column label ("Status") | yes | `sys_documentation` |
| Choice label ("Installed") | yes | `sys_choice` |
| `translated_field` value (≤255 chars, names/titles) | yes | `sys_translated` |
| `translated_text` / `translated_html` value (long text, up to ~65,000 chars) | yes | `sys_translated_text` |
| UI/system messages | yes | `sys_ui_message` |
| Plain `string` values (e.g. `cmdb_ci.name`, `sys_user.name`) | **no** — stored once as entered | — |
| Dates/numbers/currency formatting | per user preference/locale | user profile, locale |

## Translation tables

| Table | Key columns (as documented) | Purpose |
|---|---|---|
| `sys_language` | Name, ID (BCP 47 code), Text Direction, Active, Fallback | languages available; exists after an I18N plugin is active |
| `sys_documentation` | Table (`name`), Element, Language, Label, Plural, Hint, Help, URL | table and field labels, one row per language |
| `sys_choice` | Table (`name`), Element, Language, Value, Label, Sequence | choice labels; Value identical across languages |
| `sys_translated` | Table, Element, Label (translated), Language, Value (English source text) | translations for `translated_field` columns, matched by English value |
| `sys_translated_text` | Document (record sys_id), Field name, Language, Table name, Value | translations for `translated_text`/`translated_html` columns, per record |
| `sys_ui_message` | key, language, message (general platform knowledge — verify on instance) | UI messages |

- Physical column names for "Table" are `name` in `sys_documentation`/`sys_choice`/`sys_translated`, and `tablename`/`documentkey`/`fieldname` in `sys_translated_text` (general platform knowledge — verify on instance).
- Language codes are BCP 47: `en`, `de`, `fr`, `pt-BR`, `es-MX`, `tr`. Fallback language is used when no translation exists.

## How translated record values are stored

- `translated_text` / `translated_html`: the **English** text is in the record's own column; other languages are rows in `sys_translated_text` keyed by record sys_id + field + language. Typical use: Service Catalog names, descriptions, variables.
- `translated_field`: the record stores the English value; `sys_translated` maps (table, element, English value, language) → label, so one translation applies to every record with that value.
- If a table's display field is translated and a language lacks a translation, autocomplete will not offer that record in that language.

### Lookup example: German label of a translated_text field

```
GET /api/now/table/sys_translated_text
    ?sysparm_query=tablename=sc_cat_item^documentkey=<item_sys_id>^fieldname=name^language=de
    &sysparm_fields=value
```

(column names general platform knowledge — verify on instance)

## Display values and the session language

- REST `sysparm_display_value=true|all` and exports return labels and choice labels in the **calling user's** language (`sys_user.preferred_language`, general platform knowledge — verify on instance), and dates in that user's time zone and date/time format.
- From the Brazil release, Date format and Time format can be set both in the user profile and in Preferences > Language & Region; time zone stays in the user profile.
- Therefore the same API call can return "Installed" for one integration user and "Installiert" for another. For deterministic output, request values (`sysparm_display_value=false`) and translate labels yourself, or run the integration as a user with a fixed language.
- Column header labels in exports (`sysparm_export_column_header_label=true`) are also localized.

## Guidance for a model answering in a non-English language

1. Map the user's words to **values** first:
   - Choice label → value: `GET /api/now/table/sys_choice?sysparm_query=name=cmdb_ci^element=install_status^language=<lang>^label=<text>` (check ancestors' tables if not found on the child table).
   - Field label → column: `sys_documentation` with `language=<lang>` and `label=<text>`.
   - Record names (users, CIs, groups) are not translated: search `name`/`user_name` as typed.
2. Query with values and sys_ids only (encoded queries never use labels).
3. Present results with labels for the target language from `sys_documentation`/`sys_choice`; fall back to `sys_language.fallback`, then English.
4. Format dates: stored UTC → convert to the reader's time zone; state the zone explicitly.
5. Numbers/currency: stored values use `.` as decimal separator; format for the locale only on output. Currency amounts may be in reference currency; see field-types.md.
6. Sorting by labels in a non-English language may differ from DB order (`i18n_session_language_sortable` attribute).

**German labels in this reference.** Columns and choice values checked against a Brazil instance carry `label_de` in `schema/*.json` when the German label differs from the English one. Choice tables in `tables/*.md` show it as "Label (de)". It is a worked example of the lookups above: for other languages, query `sys_documentation` / `sys_choice` with that `language`. German labels come from the base instance's language plugin; customised instances can differ.

## Sources

- Translation and localization — https://www.servicenow.com/docs/r/platform-administration/system-localization/translation-and-localization.html
- Translation tables — https://www.servicenow.com/docs/r/platform-administration/system-localization/r_TranslationTables.html
- Languages table — https://www.servicenow.com/docs/r/platform-administration/system-localization/r_LanguagesTable.html
- Choice table — https://www.servicenow.com/docs/r/platform-administration/system-localization/r_ChoicesTable.html
- Translated Name / Field table — https://www.servicenow.com/docs/r/platform-administration/system-localization/r_TranslatedNameFieldTable.html
- Field Label table — https://www.servicenow.com/docs/r/platform-administration/system-localization/r_FieldLabelTable.html
- Translated text table — https://www.servicenow.com/docs/r/platform-administration/system-localization/r_TranslatedText.html
- Translating text fields — https://www.servicenow.com/docs/r/platform-administration/system-localization/c_UseTranslatedText.html
- Translate a choice label — https://www.servicenow.com/docs/r/platform-administration/system-localization/translate-choice-label.html
- System Localization reference — https://www.servicenow.com/docs/r/platform-administration/system-localization/system-localization-reference.html
- Select a field as the table display value — https://www.servicenow.com/docs/r/platform-administration/t_SelectTheDisplayValue.html
- Table API — https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html
