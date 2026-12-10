---
title: REST Table API and Aggregate API for reading data
kind: concept
release: brazil
tags: [rest, table-api, /api/now/table, sysparm_query, sysparm_fields, sysparm_display_value, sysparm_exclude_reference_link, sysparm_limit, sysparm_offset, pagination, X-Total-Count, sysparm_view, aggregate-api, /api/now/stats, group-by, count]
sources:
  - https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html
  - https://www.servicenow.com/docs/r/api-reference/rest-apis/c_AggregateAPI.html
updated: September 10, 2026
---

# REST Table API (read) and Aggregate API

**TL;DR for models:** Read records with `GET /api/now/table/{table}?sysparm_query=...&sysparm_fields=...&sysparm_limit=...&sysparm_offset=...`. Default output is raw values (sys_ids, choice values, UTC dates); add `sysparm_display_value=all&sysparm_exclude_reference_link=true` to get both value and display value. Page with `sysparm_offset += sysparm_limit` and read `X-Total-Count`. Use `GET /api/now/stats/{table}?sysparm_count=true&sysparm_group_by=...` for counts and group-by.

## Endpoints (read)

| Method / URL | Returns |
|---|---|
| `GET /api/now/table/{tableName}` | `{"result": [ {...}, ... ]}` — many records |
| `GET /api/now/table/{tableName}/{sys_id}` | `{"result": {...}}` — one record; 404 if not found |
| `GET /api/now/{api_version}/table/...` | versioned form (`v1`, `v2`) |
| `GET /api/now/stats/{tableName}` | aggregates |

- Caller needs roles/ACLs to read the table; ACLs filter rows and fields silently.
- `Accept: application/json` (default) or `application/xml`.
- A valid query with no matches returns 200 with an empty `result` array.

## Query parameters (GET collection)

| Parameter | Meaning / default |
|---|---|
| `sysparm_query` | encoded query, e.g. `active=true^ORDERBYname` (see query-syntax.md). Case-sensitive; invalid parts ignored unless `glide.invalid_query.returns_no_rows=true` |
| name-value pairs | `&active=true&assigned_to=john.smith` — alternative to `sysparm_query` (mutually exclusive); accepts display values for choice/reference |
| `sysparm_fields` | comma-separated columns to return; invalid names ignored; default all. Dot-walked fields like `assigned_to.name` are allowed and come back as keys `"assigned_to.name"` (general platform knowledge — verify on instance) |
| `sysparm_display_value` | `false` (default) raw values, `true` display values, `all` both |
| `sysparm_exclude_reference_link` | `true` removes the `link` URL from reference fields (default `false`) |
| `sysparm_limit` | max rows per page; default 10000; applied **before** ACL evaluation |
| `sysparm_offset` | start index, default 0 |
| `sysparm_no_count` | `true` skips the `select count(*)` |
| `sysparm_view` | `desktop`, `mobile`, `both` — return the fields of that UI view; `sysparm_fields` wins |
| `sysparm_suppress_pagination_header` | `true` drops the `Link` header |
| `sysparm_query_no_domain` | `true` includes records from domains the user is not configured for (if allowed) |
| `sysparm_query_category` | query category name |

## Response shapes by `sysparm_display_value`

Reference field `assigned_to`, choice field `install_status`, date `sys_updated_on`:

```jsonc
// sysparm_display_value=false (default)
"assigned_to":   {"link": "https://<inst>/api/now/table/sys_user/46b8...7547", "value": "46b8...7547"},
"install_status": "1",
"sys_updated_on": "2026-09-10 12:00:00"          // UTC

// false + sysparm_exclude_reference_link=true
"assigned_to": "46b8...7547"

// sysparm_display_value=true
"assigned_to":   {"link": "...", "display_value": "Charlie Whitherspoon"},
"install_status": "Installed",
"sys_updated_on": "09/10/2026 14:00:00"          // user TZ + format

// sysparm_display_value=all (+ exclude_reference_link=true)
"assigned_to":   {"display_value": "Charlie Whitherspoon", "value": "46b8...7547"},
"install_status": {"display_value": "Installed", "value": "1"},
"sys_updated_on": {"display_value": "09/10/2026 14:00:00", "value": "2026-09-10 12:00:00"}
```

- The docs confirm the meaning of false/true/all and that reference DB values are sys_ids, choice DB values may be numbers, dates are UTC in DB and user time zone when displayed. The exact JSON keys for `true`/`all` are general platform knowledge — verify on instance.
- Display values add processing cost; they are localized to the API user's language (see localization-notes.md).
- All values come back as **strings** in JSON (`"true"`, `"4"`).
- Empty reference: `""` (no object).

## Pagination

- Loop: `offset = 0; repeat GET ...&sysparm_limit=N&sysparm_offset=offset; offset += N` until a page returns fewer than N rows.
- `X-Total-Count` response header = total matching rows (unless `sysparm_no_count=true`).
- `Link` header provides `first`, `prev`, `next`, `last` URLs.
- Always add a stable `ORDERBY` (e.g. `^ORDERBYsys_id` or `^ORDERBYsys_created_on`) so pages do not shift.
- Because `sysparm_limit` is applied before ACLs, a page may contain fewer rows than N even when more exist; continue until offset ≥ `X-Total-Count`.
- Negative offsets are not allowed.

## Examples

```
# CIs of a class with owner name and support group name
GET /api/now/table/cmdb_ci_linux_server
    ?sysparm_query=install_status=1^ORDERBYname
    &sysparm_fields=sys_id,name,ip_address,assigned_to,assigned_to.name,support_group.name,cost_center.name
    &sysparm_display_value=false&sysparm_exclude_reference_link=true&sysparm_limit=500&sysparm_offset=0

# One user with both values and labels
GET /api/now/table/sys_user/<sys_id>?sysparm_display_value=all&sysparm_exclude_reference_link=true
    &sysparm_fields=user_name,name,email,department,cost_center,manager,location,active

# Members of a group
GET /api/now/table/sys_user_grmember?sysparm_query=group=<group_sys_id>&sysparm_fields=user,user.name,user.email
```

## Aggregate API — `GET /api/now/stats/{tableName}`

| Parameter | Meaning |
|---|---|
| `sysparm_query` | encoded filter |
| `sysparm_count` | `true` → return record count |
| `sysparm_avg_fields`, `sysparm_min_fields`, `sysparm_max_fields`, `sysparm_sum_fields` | comma-separated fields per aggregate |
| `sysparm_group_by` | comma-separated group fields, e.g. `sys_class_name,install_status` |
| `sysparm_having` | `aggregate^field^operator^value`, e.g. `count^priority^>^3`; several separated by commas |
| `sysparm_order_by` | field or aggregate, e.g. `AVG^state`, `COUNT`; `^DESC` for descending |
| `sysparm_display_value` | `false`/`true`/`all` for group-by values of reference/choice fields |
| name-value pairs | alternative filter |

- At least one of `sysparm_count` or `sysparm_<agg>_fields` is required or nothing is computed.
- Uses GlideAggregate; honors table read access.

```
GET /api/now/stats/cmdb_ci?sysparm_count=true&sysparm_group_by=sys_class_name&sysparm_order_by=COUNT^DESC
```

Response shape:

```json
{"result": [
  {"stats": {"count": "412"},
   "groupby_fields": [{"field": "sys_class_name", "value": "cmdb_ci_linux_server"}]}
]}
```

- Avg values are returned as strings with four decimals (e.g. `"1.5000"`).
- Empty group-by value (`""`) represents records with no value.
- With `sysparm_display_value=all`, `groupby_fields` entries include `display_value` (general platform knowledge — verify on instance).

## Pitfalls

- Column names are case-sensitive; misspelled fields in `sysparm_query` are ignored → too many rows.
- `sysparm_fields` with an invalid field silently omits it.
- Child-only columns are only returned when querying the child table (see table-inheritance-and-storage.md).
- Journal fields (`work_notes`, `comments`) may return empty/concatenated text; read `sys_journal_field` for entries (general platform knowledge — verify on instance).
- Do not use the name-value shorthand with display values for production queries; use `sysparm_query` with values.

## Sources

- Table API — https://www.servicenow.com/docs/r/api-reference/rest-apis/c_TableAPI.html
- Aggregate API — https://www.servicenow.com/docs/r/api-reference/rest-apis/c_AggregateAPI.html
