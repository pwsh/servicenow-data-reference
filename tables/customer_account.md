---
table: customer_account
label: "Account"
extends: core_company
ancestors: [core_company]
group: org
display_field: null
release: brazil
kind: table
availability: plugin (CRM Base Entities)
sources:
  - https://www.servicenow.com/docs/r/customer-service-management/customer-data-model.html
---

# Account [`customer_account`]

> **Plugin table:** created by the **[CRM Base Entities](../plugins/customer-service-management.md)** plugin; not on a base instance.

**TL;DR:** A customer organisation. It extends core_company, so suppliers, manufacturers and customers share one parent table.

- Table name: `customer_account`  |  Label: Account  |  Release: Brazil
- Class chain: `customer_account` → `core_company`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `customer_account`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `account_code` | Account Code | string |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Internal code of the account in the hierarchy. |
| `account_health` | Account Health | float |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Health score of the account. |
| `account_parent` | Parent Account | reference | `customer_account` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Parent account. |
| `account_path` | Account Path | string |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Path of codes from the top account down, for hierarchy queries. |
| `account_stage` | Account stage | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Stage in the customer life cycle. |
| `account_status` | Account status | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Status within the stage. |
| `active` | Active | boolean |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | True while the account is in use. |
| `active_escalation` | Active escalation | reference | `sn_customerservice_escalation` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Open escalation on the account. |
| `assumed_name` | Assumed name | string |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Trading name. |
| `business_structure` | Business structure | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Legal form of the business. |
| `customer_since` | Customer since | glide_date |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Date the account became a customer. |
| `email` | Email | email |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Email address of the account. |
| `external_id` | External ID | string |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Identifier in an outside system, for matching. |
| `identification_number` | Identification number | string |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Identification number of the company. |
| `incorporated_on` | Date of Incorporation | glide_date |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Date the company was founded. |
| `industry` | Industry | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Industry sector. |
| `legal_entity_name` | Legal entity name | string |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Registered legal name. |
| `market_segment` | Market segment | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Segment by size or type. |
| `minority_ownership_status` | Minority ownership status | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Whether the company is minority-owned. |
| `number` | Number | string |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Account number. |
| `partner` | Partner | boolean |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | True if the account is a partner. |
| `primary_contact` | Primary Contact | reference | `customer_contact` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Main contact person. |
| `registration_code` | Registration Code | string |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Code used when contacts register. |
| `relationship_tier` | Relationship tier | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Importance of the relationship. |
| `rural_based_status` | Rural based status | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Whether the company is based in a rural area. |
| `tax_id` | Tax ID | string |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Tax number. |
| `total_acv` | Total ACV | currency |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Yearly contract value. |
| `trademark` | Trademark | user_image |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Logo image. |
| `tribal_affiliation_status` | Tribal affiliation status | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Whether the company has a tribal affiliation. |
| `women_ownership_status` | Women ownership status | string (choice) |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Whether the company is women-owned. |

## Inherited columns available on `customer_account`

These come from parent classes (or are platform system fields) and can be queried directly on `customer_account`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `name` | string |  | `core_company` |
| `parent` | reference | `core_company` | `core_company` |
| `vendor` | boolean |  | `core_company` |
| `manufacturer` | boolean |  | `core_company` |
| `customer` | boolean |  | `core_company` |
| `stock_symbol` | string |  | `core_company` |
| `stock_price` | string |  | `core_company` |
| `phone` | ph_number |  | `core_company` |
| `fax_phone` | ph_number |  | `core_company` |
| `street` | multi_two_lines |  | `core_company` |
| `city` | string |  | `core_company` |
| `state` | string |  | `core_company` |
| `zip` | string |  | `core_company` |
| `country` | string |  | `core_company` |
| `notes` | string |  | `core_company` |
| `latitude` | float |  | `core_company` |
| `longitude` | float |  | `core_company` |
| `website` | url |  | `core_company` |
| `contact` | reference | `sys_user` | `core_company` |
| `publicly_traded` | boolean |  | `core_company` |
| `num_employees` | integer |  | `core_company` |
| `apple_icon` | user_image |  | `core_company` |
| `banner_image` | user_image |  | `core_company` |
| `banner_image_light` | user_image |  | `core_company` |
| `banner_text` | string |  | `core_company` |
| `coordinates_retrieved_on` | glide_date_time |  | `core_company` |
| `discount` | decimal |  | `core_company` |
| `fiscal_year` | glide_date |  | `core_company` |
| `lat_long_error` | string |  | `core_company` |
| `market_cap` | currency |  | `core_company` |
| `primary` | boolean |  | `core_company` |
| `profits` | currency |  | `core_company` |
| `rank_tier` | string |  | `core_company` |
| `revenue_per_year` | currency |  | `core_company` |
| `theme` | reference | `sys_ui_theme` | `core_company` |
| `vendor_manager` | glide_list | `sys_user` | `core_company` |
| `vendor_type` | glide_list | `vendor_type` | `core_company` |
| `canonical` | boolean |  | `core_company` |
| `hash` | string |  | `core_company` |
| `asessment_risk_rating` | reference | `sn_grc_choice` | `core_company` |
| `business_owners` | glide_list | `sys_user` | `core_company` |
| `child_vendor_risk_rating` | reference | `sn_grc_choice` | `core_company` |
| `computed_risk_rating` | reference | `sn_grc_choice` | `core_company` |
| `duns_number` | string |  | `core_company` |
| `engagement_risk_rating` | reference | `sn_grc_choice` | `core_company` |
| `external_risk_rating` | reference | `sn_grc_choice` | `core_company` |
| `justification` | string |  | `core_company` |
| `overridden_on` | glide_date_time |  | `core_company` |
| `overridden_risk_rating` | reference | `sn_grc_choice` | `core_company` |
| `override_risk_rating` | boolean |  | `core_company` |
| `risk_rating` | reference | `sn_grc_choice` | `core_company` |
| `risk_tier` | reference | `sn_grc_choice` | `core_company` |
| `scoring_rule` | string |  | `core_company` |
| `scoring_rule_ref` | reference | `sn_vdr_risk_asmt_vendor_risk_scoring_rule` | `core_company` |
| `sn_tprm_annual_spend` | currency |  | `core_company` |
| `sn_vrm_vendor_fourth_party` | boolean |  | `core_company` |
| `sn_vrm_vendor_third_party` | boolean |  | `core_company` |
| `status` | string |  | `core_company` |
| `tprm_industry` | reference | `sn_grc_choice` | `core_company` |
| `ua_assessed` | boolean |  | `core_company` |
| `ua_last_assessment_date` | glide_date_time |  | `core_company` |
| `ua_last_managed_date` | glide_date_time |  | `core_company` |
| `vendor_tier` | reference | `sn_grc_choice` | `core_company` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `customer_account.account_stage`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `suspect` | Suspect |
| `prospect` | Prospect |
| `customer` | Customer |
| `former_customer` | Former customer |

### Choice values for `customer_account.business_structure`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `sole_proprietorships` | Sole Proprietorships |
| `partnerships` | Partnerships |
| `corporation_c_corp` | Corporation - C corp |
| `corporation_s_corp` | Corporation - S corp |
| `corporation_d_corp` | Corporation - D corp |
| `corporation_b_corp` | Corporation - B corp |
| `corporation_nonprofit` | Corporation – Nonprofit |
| `llc` | Limited Liability Company (LLC) |

### Choice values for `customer_account.industry`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `manufacturing` | Manufacturing |
| `healthcare` | Healthcare |
| `technology_services` | Technology Services |
| `banking` | Banking |
| `bio_technology` | Bio-Technology |

### Choice values for `customer_account.market_segment`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `small_business` | Small business |
| `mid_market` | Mid market |
| `commercial` | Commercial |
| `enterprise` | Enterprise |

### Choice values for `customer_account.minority_ownership_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `customer_account.relationship_tier`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `standard` | Standard |
| `preferred` | Preferred |
| `premium` | Premium |
| `gold` | Gold |
| `platinum` | Platinum |
| `elite` | Elite |
| `strategic` | Strategic |

### Choice values for `customer_account.rural_based_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `customer_account.tribal_affiliation_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `customer_account.women_ownership_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

## Outgoing references from `customer_account` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `account_parent` | `customer_account` | `account_parent.?` |
| `active_escalation` | `sn_customerservice_escalation` | `active_escalation.number` |
| `primary_contact` | `customer_contact` | `primary_contact.?` |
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

## Incoming references (tables that point at `customer_account` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `account` | `customer_account` |
| `ast_contract` | `account` | `customer_account` |
| `customer_account` | `account_parent` | `customer_account` |
| `customer_contact` | `account` | `customer_account` |
| `interaction` | `account` | `customer_account` |
| `sn_customerservice_case` | `account` | `customer_account` |
| `sn_customerservice_case` | `partner` | `customer_account` |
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

- `customer_contact` — via customer_contact.account -> customer_account. Contacts
- `sn_customerservice_case` — via sn_customerservice_case.account -> customer_account. Cases
- `core_company` — via extends core_company. Name, address, parent company

## Notes for models

- Instance check: plugin: Not on a base instance; created by the CRM Base Entities plugin.
- Every account is also a core_company row with the same sys_id. Use this table to get customers only.
- Name, address and phone are on core_company.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/customer-service-management/customer-data-model.html
