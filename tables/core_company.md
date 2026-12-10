---
table: core_company
label: "Company"
extends: null
ancestors: []
group: org
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddANewCompany.html
---

# Company [`core_company`]

**TL;DR:** An organisation record: your own company, customers, vendors and manufacturers; used to categorise users, groups and assets.

- Table name: `core_company`  |  Label: Company  |  Release: Brazil
- Class chain: `core_company`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `core_company`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | documented | Company name; display value. |
| `parent` | Parent | reference | `core_company` | crosscheck | Parent company. |
| `vendor` | Vendor | boolean |  | documented | True if the company is a vendor. |
| `manufacturer` | Manufacturer | boolean |  | documented | True if the company is a manufacturer. |
| `customer` | Customer | boolean |  | crosscheck | True if the company is a customer. |
| `stock_symbol` | Stock symbol | string |  | documented | Ticker symbol. |
| `stock_price` | Stock price | string |  | documented | Current stock price. |
| `phone` | Phone | phone_number_e164 |  | documented | Company phone. |
| `fax_phone` | Fax phone | phone_number_e164 |  | documented | Company fax. |
| `street` | Street | string |  | documented | Street address. |
| `city` | City | string |  | documented | City. |
| `state` | State / Province | string |  | documented | State or province. |
| `zip` | Zip / Postal code | string |  | documented | Postal code. |
| `country` | Country | string |  | crosscheck | Country. |
| `notes` | Notes | string |  | documented | Free-text notes. |
| `latitude` | Latitude | float |  | documented | Latitude (optional field, filled by a geocoding rule). |
| `longitude` | Longitude | float |  | documented | Longitude (optional field). |
| `website` | Website | url |  | crosscheck | Web site. |
| `contact` | Contact | reference | `sys_user` | crosscheck | Primary contact person. |
| `publicly_traded` | Publicly traded | boolean |  | crosscheck | Whether the company is listed. |
| `num_employees` | Number of employees | integer |  | crosscheck | Employee count. |

## Inherited columns available on `core_company`

These come from parent classes (or are platform system fields) and can be queried directly on `core_company`.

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

## Outgoing references from `core_company` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `parent` | `core_company` | `parent.name` |
| `contact` | `sys_user` | `contact.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `core_company` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `company` | `core_company` |
| `alm_asset` | `vendor` | `core_company` |
| `business_unit` | `company` | `core_company` |
| `cmdb_ci` | `company` | `core_company` |
| `cmdb_ci` | `manufacturer` | `core_company` |
| `cmdb_ci` | `vendor` | `core_company` |
| `cmdb_ci_business_app` | `support_vendor` | `core_company` |
| `cmdb_ci_business_app` | `vendor` | `core_company` |
| `cmdb_ci_computer` | `cpu_manufacturer` | `core_company` |
| `cmdb_model` | `manufacturer` | `core_company` |
| `cmn_department` | `company` | `core_company` |
| `cmn_location` | `company` | `core_company` |
| `core_company` | `parent` | `core_company` |
| `sc_cat_item` | `vendor` | `core_company` |
| `sys_user` | `company` | `core_company` |
| `task` | `company` | `core_company` |

## Related tables and join paths

- `cmdb_model` — via cmdb_model.manufacturer -> this. Models by manufacturer
- `alm_asset` — via alm_asset.vendor / company -> this. Assets
- `sys_user` — via sys_user.company -> this. People

## Notes for models

- Vendors and manufacturers live in this same table; filter on the vendor or manufacturer flags. cmdb_model.manufacturer and alm_asset.vendor point here.
- Normalization Data Services keeps normalized company names separately; names here may not be normalized.
- parent allows corporate hierarchies.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddANewCompany.html
