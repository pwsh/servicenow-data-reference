---
title: Field types (internal type names, labels, storage)
kind: concept
release: brazil
tags: [dictionary, field-types, internal_type, glide_date_time, utc, decimal, currency, string, max_length, choice, reference, glide_list, journal, sys_journal_field, ip_addr, sys_class_name, document_id, guid]
sources:
  - https://www.servicenow.com/docs/r/platform-administration/r_FieldTypes.html
  - https://www.servicenow.com/docs/r/platform-administration/r_DatabaseFieldTypes.html
  - https://www.servicenow.com/docs/r/platform-administration/c_JournalFields.html
  - https://www.servicenow.com/docs/r/platform-administration/currency-administration/currency.html
  - https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
  - https://www.servicenow.com/docs/r/platform-administration/r-IPAddressFieldType.html
  - https://www.servicenow.com/docs/r/platform-administration/condition-field-types.html
  - https://www.servicenow.com/docs/r/platform-administration/t_CreatingADocumentIDField.html
  - https://www.servicenow.com/docs/r/platform-administration/r_ValidDataTypeChanges.html
  - https://www.servicenow.com/docs/r/platform-administration/c_ChoiceLists.html
  - https://www.servicenow.com/docs/r/platform-administration/c_IntValsForDfltChoiceList.html
  - https://www.servicenow.com/docs/r/platform-administration/c_DetermValsAssocWChoicesScripting.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_GlobalDefaultFields.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DictionaryEntryForm.html
  - https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DictionaryAttributes.html
updated: September 10, 2026
---

# Field types

**TL;DR for models:** Every column's type is the `internal_type` on its `sys_dictionary` row (e.g. `reference`, `glide_date_time`, `choice`, `glide_list`). The UI label ("Date/Time", "List") differs from the internal name; always reason with the internal name. Key storage facts: `glide_date_time` is stored in UTC; `reference` stores a 32-char sys_id; `glide_list` stores comma-separated sys_ids; `choice` stores the choice **value** (not the label); journal text lives in `sys_journal_field`, not in the record row.

## Internal name vs label

- `sys_dictionary.internal_type` holds the internal name (it is itself a reference to the field-type table, general platform knowledge — verify on instance). Labels shown in Studio/forms are "Platform names".
- Several labels collide: `datetime` and `glide_date_time` are both labelled "Date/Time"; `date` is labelled "Other date"; `glide_date` is "Date". Use the internal name to disambiguate.
- The dictionary `Type` of `collection` means the `sys_dictionary` row describes the table itself, not a column.

## Compact type table (types that matter for data reading)

| internal_type | UI label | Physical storage (MySQL, per docs) | What the stored value looks like |
|---|---|---|---|
| `string` | String | VARCHAR(n) up to 255, MEDIUMTEXT from 256 | plain text |
| `choice` (dictionary type is often `string` or `integer` with a choice list) | Choice | VARCHAR(40) | choice **value**, e.g. `1`, `email` |
| `integer` | Integer | INTEGER | `3` |
| `longint` / `long` | Longint / Long | large integer (general platform knowledge — verify on instance) | `1234567890123` |
| `decimal` | Decimal | DECIMAL(15,2) (older instances 12,2); scale changeable via `scale` attribute | `12.34` |
| `float` | Floating Point Number | default scale 7 | `1.2345678` |
| `boolean` | True/False | TINYINT(1) | `true`/`false` in APIs (`1`/`0` in DB) |
| `glide_date` | Date | DATE | `2026-09-10` |
| `glide_date_time` | Date/Time | DATETIME, **UTC** | `2026-09-10 14:05:00` (UTC) |
| `date` | Other date | stored as entered, **no UTC conversion** | |
| `glide_time` | Time | DATETIME (date part 1970-01-01) | `1970-01-01 16:04:32` |
| `glide_duration` | Duration | DATETIME offset from epoch | `1970-01-03 04:00:00` = 2 days 4 h (general platform knowledge — verify on instance) |
| `due_date` | Due Date | DATETIME | |
| `reference` | Reference | VARCHAR(32) | target record sys_id |
| `glide_list` | List | MEDIUMTEXT | comma-separated sys_ids (or values) |
| `document_id` | Document ID | sys_id (32 chars) | sys_id; table name kept in a dependent field |
| `GUID` | Sys ID (GUID) | 32-char | `sys_id` column |
| `sys_class_name` | System Class Name | string | table name of the record's class, e.g. `cmdb_ci_linux_server` |
| `journal`, `journal_input`, `journal_list` | Journal… | MEDIUMTEXT (column usually empty) | entries in `sys_journal_field` |
| `currency`, `price` | Currency / Price | decimal, 4 decimal places + currency code | see Currency section |
| `currency2` | FX Currency | separate FX record (general platform knowledge — verify on instance) | |
| `ip_addr` | IP Address (Validated IPV4, IPV6) | VARCHAR(40) | canonical IP string |
| `ip_address` | IP address | variable char | IP string |
| `url` | URL | MEDIUMTEXT | |
| `html`, `translated_html`, `translated_text`, `translated_field` | … | text | English text in row; translations elsewhere (see localization-notes.md) |
| `table_name` / `field_name` | Table Name / Field Name | string | e.g. `cmdb_ci_server` / `name` |
| `conditions` | Conditions | string | encoded query (see query-syntax.md) |
| `user_image` | Image | VARCHAR(40) | attachment id |

## String lengths (`max_length`)

- `sys_dictionary.max_length` is a *logical* limit. The database type is the nearest physical type, so actual capacity may be larger.
- r_DatabaseFieldTypes: max_length 40 → VARCHAR(40); 41–255 → VARCHAR(n); 256 and above → MEDIUMTEXT.
- **Contradiction in sources:** the Dictionary entry form page says a length of 50 maps to VARCHAR(100) and 1000 maps to MEDIUMTEXT with ~4000 chars. Treat `max_length` as the guaranteed minimum, not the exact column width.
- UI: < 255 renders single-line, ≥ 255/256 multi-line.
- Oracle-backed instances cannot exceed 4000 via the UI.

## Dates and times (UTC rule)

- `glide_date_time` values are converted to UTC for storage. APIs return the raw UTC value unless display values are requested; display values use the session user's time zone and date format (see display-values.md).
- `date` ("Other date") keeps the entered value with no time-zone conversion.
- `glide_time` / `time` store the time on 1970-01-01; `time` is not DST-adjusted.
- `integer_time` stores `HHMMSS` as a 6-digit string.
- For SQL on replicated data: compare against UTC timestamps; convert to local time only for display.

## Decimal, float, currency

- `decimal`: two decimals by default (DECIMAL(15,2)); the `scale` dictionary attribute plus a larger `max_length` gives more decimals.
- `float`: default scale 7.
- `currency`: decimal with four digits after the point; on a form also shows a currency-type selector. Empty currency fields use the reference currency.
- A standard currency field logically carries: amount, 3-letter ISO code (e.g. `USD`, `EUR`) and a converted **reference currency** value. The system locale sets the reference currency; the user locale sets the session currency.
- Lists/reports show the session currency in the user's locale format; import/export use session currency and user locale.
- Raw API value format for currency is typically `"USD;123.45"`-style or the reference amount depending on API (general platform knowledge — verify on instance).
- `price` = currency with extra control over conversion/display; `currency2` = FX Currency.

## Choice fields

- A choice field restricts input to a defined list; only one choice can be selected (no one-to-many).
- The row stores the choice **value**; labels and per-language labels are in `sys_choice` (`name`=table (column name: general platform knowledge — verify on instance), `element`=column, `value`, `label`, `language`, `sequence`).
- Values may be integers that do not resemble labels (e.g. problem `state` 1=Open … 4=Closed/Resolved; CI `install_status=1` = Installed).
- `-- None --` usually has no `sys_choice` row; it evaluates to `""` client-side and `"0"` server-side.

## Reference, glide_list, document_id

- `reference`: stores the sys_id (VARCHAR(32)) of one record on the table named in `sys_dictionary.reference`. A `reference_key` can make it store another unique field instead (rare).
- `glide_list`: stores a comma-separated list of sys_ids of the referenced table (e.g. `watch_list` → `sys_user`). Free-text entries such as e-mail addresses can also appear (general platform knowledge — verify on instance). Split on `,` before joining.
- `document_id`: stores a sys_id of a record on **any** table; the table name is held in a separate field named by the dictionary `dependent` value (e.g. `table_name` + `document`/`documentkey`). Resolve by reading both fields.
- Details: reference-fields.md.

## Journal fields

| Type | Accepts input | Shows history |
|---|---|---|
| `journal` | yes | yes, in activity stream |
| `journal_input` | yes | no (only on the record) |
| `journal_list` | no | displays merged entries of the journal fields it depends on |

- Entries are stored as separate rows in `sys_journal_field` (`element` = field name, e.g. `work_notes`/`comments`; `element_id` = record sys_id; `name` = table; `value`; `sys_created_on`; `sys_created_by`) (general platform knowledge — verify on instance; the cited doc describes behavior, not the table).
- `getJournalEntry(-1)` returns all entries joined by blank lines.

## IP address (`ip_addr`)

- VARCHAR(40); accepts only valid IPv4/IPv6.
- Stored in canonical notation by default (IPv6 compressed per RFC 5952), regardless of input notation.
- `ip_data_control` attribute: `canonicalize_when_possible` (default; invalid kept as-is), `canonical` (reject invalid), `expanded` (zero-padded, good for range queries, e.g. `010.001.010.210`), `none` (plain string).
- Query IPs using the stored notation for the column's `ip_data_control` setting.

## sys_class_name and other system fields

- `sys_class_name` (System Class Name) exists on extensible tables and holds the table name of the class each row belongs to. Use it to filter a parent table to one class (see table-inheritance-and-storage.md).
- Every table gets `sys_id`, `sys_created_on`, `sys_created_by`, `sys_updated_on`, `sys_updated_by`, `sys_mod_count`. Note `sys_created_by`/`sys_updated_by` are **strings (user_name)**, not references.

## Condition fields

- `condition_string`: plain JavaScript condition text.
- `conditions`: condition-builder field; stores an encoded query string; depends on a table-name field.

## Changing a field's type (why types can look inconsistent)

- Empty column: any change allowed.
- Column with data: only between logical types mapping to the same physical type (e.g. `glide_duration` ↔ `glide_date_time`, both DATETIME; `choice` ↔ `string`).
- String → GUID only if all values already are sys_ids; GUID → string always allowed.

## Sources

- Field types reference — https://www.servicenow.com/docs/r/platform-administration/r_FieldTypes.html
- Database field type — https://www.servicenow.com/docs/r/platform-administration/r_DatabaseFieldTypes.html
- Journal field type — https://www.servicenow.com/docs/r/platform-administration/c_JournalFields.html
- Currency administration — https://www.servicenow.com/docs/r/platform-administration/currency-administration/currency.html
- Standard currency fields — https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
- IP address field type — https://www.servicenow.com/docs/r/platform-administration/r-IPAddressFieldType.html
- Condition field types — https://www.servicenow.com/docs/r/platform-administration/condition-field-types.html
- Document ID field — https://www.servicenow.com/docs/r/platform-administration/t_CreatingADocumentIDField.html
- Dictionary entry data types — https://www.servicenow.com/docs/r/platform-administration/r_ValidDataTypeChanges.html
- Choice list field type — https://www.servicenow.com/docs/r/platform-administration/c_ChoiceLists.html
- Integer values for default choice lists — https://www.servicenow.com/docs/r/platform-administration/c_IntValsForDfltChoiceList.html
- Values to associate with choice labels for scripting — https://www.servicenow.com/docs/r/platform-administration/c_DetermValsAssocWChoicesScripting.html
- Global default fields — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_GlobalDefaultFields.html
- Dictionary entry form — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/r_DictionaryEntryForm.html
- Dictionary attributes — https://www.servicenow.com/docs/r/platform-administration/table-administration-and-data-management/c_DictionaryAttributes.html
