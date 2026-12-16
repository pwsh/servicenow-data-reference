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
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `customer_account`

## Columns defined on `core_company`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `name` | Name | string |  | instance | Company name; display value. |
| `parent` | Parent | reference | `core_company` | instance | Parent company. |
| `vendor` | Vendor | boolean |  | instance | True if the company is a vendor. |
| `manufacturer` | Manufacturer | boolean |  | instance | True if the company is a manufacturer. |
| `customer` | Customer | boolean |  | instance | True if the company is a customer. |
| `stock_symbol` | Stock symbol | string |  | instance | Ticker symbol. |
| `stock_price` | Stock price | string |  | instance | Current stock price. |
| `phone` | Phone | ph_number |  | instance | Company phone. |
| `fax_phone` | Fax phone | ph_number |  | instance | Company fax. |
| `street` | Street | multi_two_lines |  | instance | Street address. |
| `city` | City | string |  | instance | City. |
| `state` | State / Province | string |  | instance | State or province. |
| `zip` | Zip / Postal code | string |  | instance | Postal code. |
| `country` | Country | string |  | instance | Country. |
| `notes` | Notes | string |  | instance | Free-text notes. |
| `latitude` | Latitude | float |  | instance | Latitude (optional field, filled by a geocoding rule). |
| `longitude` | Longitude | float |  | instance | Longitude (optional field). |
| `website` | Website | url |  | instance | Web site. |
| `contact` | Contact | reference | `sys_user` | instance | Primary contact person. |
| `publicly_traded` | Publicly traded | boolean |  | instance | Whether the company is listed. |
| `num_employees` | Number of employees | integer |  | instance | Employee count. |
| `apple_icon` | Apple icon | user_image |  | instance |  |
| `banner_image` | Banner image | user_image |  | instance |  |
| `banner_image_light` | UI16 Banner Image | user_image |  | instance |  |
| `banner_text` | Banner text | string |  | instance |  |
| `coordinates_retrieved_on` | Coordinates retrieved on | glide_date_time |  | instance |  |
| `discount` | Discount | decimal |  | instance |  |
| `fiscal_year` | Fiscal year | glide_date |  | instance |  |
| `lat_long_error` | Lat long error | string |  | instance |  |
| `market_cap` | Market cap | currency |  | instance |  |
| `primary` | Primary | boolean |  | instance |  |
| `profits` | Profits | currency |  | instance |  |
| `rank_tier` | Rank tier | string (choice) |  | instance |  |
| `revenue_per_year` | Revenue per year | currency |  | instance |  |
| `theme` | Theme | reference | `sys_ui_theme` | instance |  |
| `vendor_manager` | Vendor manager | glide_list | `sys_user` | instance |  |
| `vendor_type` | Vendor type | glide_list | `vendor_type` | instance |  |
| `canonical` | Normalized | boolean |  | instance, plugin: [Normalization Data Services Client](../plugins/discovery.md) | True when the company name was normalized against the Normalization Data Services library. Written by the normalization service; normalized companies can be shared as one canonical publisher/manufacturer. |
| `hash` | Hash | string |  | instance, plugin: [Normalization Data Services Client](../plugins/discovery.md) | Hash of the company's normalized name, used by normalization to detect duplicates and changes. Set by the system; do not edit. |
| `asessment_risk_rating` | Assessment risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating from assessments of the third party. The column name really is spelled this way. |
| `business_owners` | Business owner | glide_list | `sys_user` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Employees responsible for the relationship with the third party. |
| `child_vendor_risk_rating` | Subsidiary risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating taken from subsidiaries. |
| `computed_risk_rating` | Computed risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating calculated by the application. |
| `duns_number` | DUNS number | string |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | DUNS company number. |
| `engagement_risk_rating` | Engagement risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating taken from the engagements with the third party. |
| `external_risk_rating` | Risk intelligence rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating from outside risk intelligence. |
| `justification` | Justification | string |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Reason entered for an overridden rating. |
| `overridden_on` | Overridden on | glide_date_time |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | When the overridden rating or its reason was last changed. |
| `overridden_risk_rating` | Overridden risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Rating set by hand. |
| `override_risk_rating` | Override risk rating | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | True if the rating was set by hand. |
| `risk_rating` | Risk rating | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Risk rating of the third party. |
| `risk_tier` | Risk tier | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Risk tier of the third party. |
| `scoring_rule` | Scoring rule (DEPRECATED) | string |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Deprecated; do not use. |
| `scoring_rule_ref` | Scoring rule ref (DEPRECATED) | reference | `sn_vdr_risk_asmt_vendor_risk_scoring_rule` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Deprecated; do not use. |
| `sn_tprm_annual_spend` | Total annual spend | currency |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Yearly spend with the third party. |
| `sn_vrm_vendor_fourth_party` | Fourth party | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | True if the company is a fourth party (a supplier of a supplier). |
| `sn_vrm_vendor_third_party` | Third party | boolean |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | True if the company is managed as a third party. |
| `status` | Third-party state | string (choice) |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Stage of the third-party relationship. |
| `tprm_industry` | Industry | reference | `sn_grc_choice` | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | Industry of the third party. |
| `ua_assessed` | Assessed (usage analytics) | boolean |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Internal usage tracking. |
| `ua_last_assessment_date` | Last assessment date (usage analytics) | glide_date_time |  | instance, plugin: [Vendor Core](../plugins/third-party-risk-management.md) | Internal usage tracking. |
| `ua_last_managed_date` | Last managed date | glide_date_time |  | instance, plugin: [Third-party Risk Management](../plugins/third-party-risk-management.md) | When the third party was last managed; usage tracking. |
| `vendor_tier` | Third-party tier | reference (choice) | `sn_grc_choice` | instance, plugin: [GRC: Profiles](../plugins/grc-policy-and-compliance.md) | Tier of the third party. |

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

### Choice values for `core_company.rank_tier`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `strategic` | Strategic Partner |
| `valued` | Valued Partner |
| `tactical` | Tactical Supplier |
| `blacklist` | Excluded Supplier |
| `other` | Other |

### Choice values for `core_company.status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `prospect` | In Evaluation |
| `not_selected` | Not Selected |
| `selected` | Selected |
| `onboarding` | Onboarding |
| `active` | Active |
| `active_unauthorized` | Active unauthorized |
| `retired` | Terminated |
| `onboarding_rejected` | Onboarding rejected |

## Outgoing references from `core_company` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `parent` | `core_company` | `parent.name` |
| `contact` | `sys_user` | `contact.name` |
| `theme` | `sys_ui_theme` | `theme.?` |
| `vendor_manager` | `sys_user` | comma-separated sys_ids; split then join |
| `vendor_type` | `vendor_type` | comma-separated sys_ids; split then join |
| `asessment_risk_rating` | `sn_grc_choice` | `asessment_risk_rating.?` |
| `business_owners` | `sys_user` | comma-separated sys_ids; split then join |
| `child_vendor_risk_rating` | `sn_grc_choice` | `child_vendor_risk_rating.?` |
| `computed_risk_rating` | `sn_grc_choice` | `computed_risk_rating.?` |
| `engagement_risk_rating` | `sn_grc_choice` | `engagement_risk_rating.?` |
| `external_risk_rating` | `sn_grc_choice` | `external_risk_rating.?` |
| `overridden_risk_rating` | `sn_grc_choice` | `overridden_risk_rating.?` |
| `risk_rating` | `sn_grc_choice` | `risk_rating.?` |
| `risk_tier` | `sn_grc_choice` | `risk_tier.?` |
| `scoring_rule_ref` | `sn_vdr_risk_asmt_vendor_risk_scoring_rule` | `scoring_rule_ref.?` |
| `tprm_industry` | `sn_grc_choice` | `tprm_industry.?` |
| `vendor_tier` | `sn_grc_choice` | `vendor_tier.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `core_company` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `beneficiary` | `core_company` |
| `alm_asset` | `company` | `core_company` |
| `alm_asset` | `vendor` | `core_company` |
| `ast_contract` | `customer` | `core_company` |
| `ast_contract` | `vendor` | `core_company` |
| `business_unit` | `company` | `core_company` |
| `cmdb_ci` | `company` | `core_company` |
| `cmdb_ci` | `manufacturer` | `core_company` |
| `cmdb_ci` | `vendor` | `core_company` |
| `cmdb_ci_business_app` | `support_vendor` | `core_company` |
| `cmdb_ci_business_app` | `vendor` | `core_company` |
| `cmdb_ci_computer` | `cpu_manufacturer` | `core_company` |
| `cmdb_ci_netgear` | `cpu_manufacturer` | `core_company` |
| `cmdb_ci_netgear` | `firmware_manufacturer` | `core_company` |
| `cmdb_ci_network_adapter` | `mac_manufacturer` | `core_company` |
| `cmdb_model` | `company` | `core_company` |
| `cmdb_model` | `manufacturer` | `core_company` |
| `cmdb_sam_sw_install` | `norm_publisher` | `core_company` |
| `cmn_department` | `company` | `core_company` |
| `cmn_location` | `company` | `core_company` |
| `contract_sla` | `vendor` | `core_company` |
| `core_company` | `parent` | `core_company` |
| `interaction` | `company` | `core_company` |
| `problem_task` | `vendor` | `core_company` |
| `proc_po` | `vendor` | `core_company` |
| `proc_po_item` | `vendor` | `core_company` |
| `sc_cat_item` | `vendor` | `core_company` |
| `sm_order` | `assigned_vendor` | `core_company` |
| `sm_task` | `assigned_vendor` | `core_company` |
| `sn_grc_profile` | `core_company` | `core_company` |
| `sn_risk_risk` | `vendor` | `core_company` |
| `sn_vdr_risk_asmt_assessment` | `vendor` | `core_company` |
| `sn_vdr_risk_asmt_vdr_tiering_assessment` | `vendor` | `core_company` |
| `sys_user` | `company` | `core_company` |
| `sys_user_group` | `vendors` | `core_company` |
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

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/t_AddANewCompany.html
