---
table: ast_contract
label: "Contract"
extends: null
ancestors: []
group: asset
display_field: vendor_contract
release: brazil
kind: table
availability: plugin (Contract Management)
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/contract-fields-eam.html
  - https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-cml-feature-compare.html
  - https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-linking-parent-child.html
  - https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
---

# Contract [`ast_contract`]

> **Plugin table:** created by the **[Contract Management](../plugins/features-active-by-default.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One contract with a vendor or customer: term, renewal, owners and cost. Use it for expiring contracts and contract value.

- Table name: `ast_contract`  |  Label: Contract  |  Release: Brazil
- Class chain: `ast_contract`
- Display field: `vendor_contract` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `ast_contract`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `account` | Account | reference | `customer_account` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Customer account the contract is with, for contracts with customers. |
| `active` | Active | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Whether the contract is in use. New drafts are also true by default, so filter on state too. |
| `affiliates_included` | Includes affiliates | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | True when affiliated companies are covered as well. |
| `applicable_taxes` | Applicable taxes | string (choice) |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Whether sales tax applies or the contract is exempt. |
| `application_model` | Application model | reference | `cmdb_application_product_model` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Application product that the contract supports. |
| `approval_history` | Approval History | journal |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Log of approval comments. Not useful for counts. |
| `approver` | Approver | reference | `sys_user` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Person who reviews and approves the contract. |
| `average_lead_time` | Average lead time | integer |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Usual lead time in days. |
| `business_owner` | Business owner | reference | `sys_user` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Internal person responsible for the goods or services under contract. |
| `commitment` | Commitment | currency |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Spend we promised the vendor over the term. It is a promise, not actual spend. |
| `consumer` | Consumer | reference | `csm_consumer` | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Private customer the contract is with. |
| `contract_administrator` | Contract administrator | reference | `sys_user` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Internal person who looks after the contract. Usually the right person for renewal reports. |
| `contract_composite` | Contract | composite_field |  | instance, plugin: [CRM Base Entities](../plugins/customer-service-management.md) | Technical display field built from other columns. Do not filter on it. |
| `contract_duration` | Contract duration | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Length of the contract in years, stored as text. Use starts and ends for calculations. |
| `contract_model` | Contract model | reference | `cmdb_model` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Kind of contract, such as a service contract or purchase agreement. Use it to group contracts by type. |
| `contract_notification_participants` | Contract notification participants | glide_list | `sys_user` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Users who get notifications about this contract. |
| `cost_adjustment` | Cost adjustment amount | decimal |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Amount by which the cost was changed. A plain number without a currency. |
| `cost_adjustment_percentage` | Cost adjustment percentage | decimal |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Percentage by which the cost was changed. |
| `cost_adjustment_reason` | Cost adjustment reason | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Why the cost was changed. |
| `cost_adjustment_type` | Cost adjustment type | string (choice) |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | How the cost change is set: fixed, manual or by a consumer price index. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Cost center that pays for the contract. Covered assets can have other cost centers. |
| `cost_per_unit` | Cost per unit | currency |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Cost of one unit covered by the contract. |
| `covers` | Covers | string |  | instance, plugin: [Contract Management - Form Layouts and Behavior](../plugins/features-active-by-default.md) | Free text saying what is covered. Do not join on it. |
| `customer` | Customer | reference | `core_company` | instance, plugin: [Contract Management - Form Layouts and Behavior](../plugins/features-active-by-default.md) | Company that is the customer in this contract. |
| `description` | Description | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Longer text about the contract. |
| `discount` | Discount | decimal |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Discount the vendor gives on covered products. |
| `ends` | End date | glide_date |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Last day of the contract. The main column for expiry reports. |
| `expiration` | Expiration | reference | `clm_condition_checker` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Condition that shows which contract limit, if any, has been crossed. |
| `governing_law` | Governing law | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Law that applies to the contract, as text. |
| `has_auto_renewal_clause` | Auto renewal clause available | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | True when the contract text contains an automatic renewal clause. Compare with renewable. |
| `invoice_payment_terms` | Invoice payment terms | string (choice) |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | How soon invoices must be paid. |
| `is_force_majeure_applicable` | Force majeure applicable | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | True when a force majeure clause applies. |
| `is_publicity_restricted` | Publicity restriction applicable | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | True when the contract limits publicity about the deal. |
| `is_recipients_assigned` | Recipients assigned | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Marker that recipients have been set. |
| `late_payment_fees` | Late payment fees | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Charge for late payment, as text holding a number or a percentage. |
| `liability_cap` | Liability limit | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Upper limit of liability, as text holding a number or a percentage. |
| `license_quantity_entitled` | License quantity entitled | integer |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | License rights written in the contract. Use alm_license for the rights recorded as entitlements. |
| `license_type` | Agreement type | string (choice) |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Kind of license agreement, such as enterprise or subscription. |
| `life_cycle_stage` | Life Cycle Stage | reference | `life_cycle_stage` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Broad CSDM life cycle stage of the contract. |
| `life_cycle_stage_status` | Life Cycle Stage Status | reference | `life_cycle_stage_status` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Detailed CSDM status within the stage. |
| `lifetime_cost` | Lifetime cost | currency |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Cost over the whole term. Do not add it to monthly or yearly cost. |
| `location` | Location | reference | `cmn_location` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Location that the contract covers. |
| `monthly_cost` | Monthly cost | currency |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Cost per month. An alternative view of the same money as yearly_cost. |
| `most_favorite_nation_applicable` | Most Favored Nation available | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | True when a most favored nation clause applies, which promises terms as good as other customers get. |
| `notice_date` | Notice date | glide_date |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Date connected with giving notice. Check that it is filled before you rely on it. |
| `number` | Number | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Internal contract number. The vendor's number is in vendor_contract. |
| `ongoing_contract_event` | Ongoing contract event | string (choice) |  | instance, plugin: [Contracts Core](../plugins/contracts-core.md) | Amendment or renewal now in progress, added by Contracts Core. Empty when none is open. |
| `parent_contract` | Parent contract | reference | `ast_contract` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Master agreement above this contract. Costs may be recorded at both levels. |
| `payment_amount` | Payment amount | currency |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Amount of one payment per the docs, but amount paid to date per its help text. Verify first. |
| `payment_schedule` | Payment schedule | string (choice) |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | How often payments are due. New contracts start as monthly. |
| `po_number` | PO Number | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Order number as plain text. Orders link to contracts through proc_po.contract. |
| `process` | Process | string (choice) |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Whether an extension or a renewal is being worked on. |
| `process_non_contractual_slas` | Process non-contractual SLAs | boolean |  | instance, plugin: [Service Level Management - Contract Management Integration](../plugins/features-active-by-default.md) | When true, tasks can also get SLAs that are not tied to this contract. |
| `ratecard` | Has rate card | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | True when costs are controlled by rate cards. |
| `renewable` | Automatically renew | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Marked to renew automatically. New contracts start as true, so it may not be a real decision. |
| `renewal_cap` | Renewal limit | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Upper limit for a renewal, as text holding a number or a percentage. |
| `renewal_contact` | Renewal/Extension contact | reference | `sys_user` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Vendor contact for a renewal or extension. |
| `renewal_date` | Renewal start date | glide_date |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | First day of the renewed term, not the deadline for deciding. |
| `renewal_end_date` | Renewal end date | glide_date |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Last day of the renewed term. |
| `renewal_notice_period` | Renewal notice period | integer |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Days of notice needed for a renewal. |
| `renewal_options` | Options | string (choice) |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Length of the renewal, in years. |
| `sales_tax` | Sales tax | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | True when sales tax is added to the cost. |
| `short_description` | Name | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Name of the contract. Show this in reports, since the display column is a number. |
| `starts` | Start date | glide_date |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | First day of the contract. |
| `state` | State | string (choice) |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Main status of the contract. Filter on active for running contracts. |
| `sub_total_cost` | Sub total cost | currency |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Cost before tax (inferred from the name). |
| `substate` | Substate | string (choice) |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Step within the state, mostly about review, renewal or extension. Allowed values depend on state. |
| `tax_cost` | Tax cost | currency |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Tax part of the cost. |
| `tax_exempt` | Tax exempt | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | True when no tax is due. |
| `tax_rate` | Effective tax rate | decimal |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Tax rate for the contract. New contracts get a preset rate, so check it. |
| `termination_fees` | Termination fees | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Charge for ending early, as text holding a number or a percentage. |
| `termination_for_cause` | Termination for cause | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Text on ending the contract for cause, such as a breach. |
| `termination_for_convience_rights` | Termination for convenience rights available | boolean |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | True when the contract can be ended without a reason. The column name is misspelled. |
| `termination_notice_days` | Termination notice period | integer |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Days of notice needed to end the contract. |
| `termination_notice_period` | Renewal termination notice period | integer |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Days of notice needed to stop a renewal. Differs from termination_notice_days. |
| `terms_and_conditions` | Terms and conditions | translated_html |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Full legal text as HTML. Leave it out of exports. |
| `total_cost` | Total cost | currency |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Value of the contract after adjustments. The usual column for contract value. |
| `vendor` | Vendor | reference | `core_company` | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Company on the other side of the contract. Use it to group contracts by vendor. |
| `vendor_account` | Vendor account | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Our account at the vendor, as text. |
| `vendor_contract` | Contract number | string |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Contract number given by the vendor, as text. Also the display value of the record. |
| `yearly_cost` | Yearly cost | currency |  | instance, plugin: [Contract Management](../plugins/features-active-by-default.md) | Cost per year. The best column for comparing contracts of different length. |

## Inherited columns available on `ast_contract`

These come from parent classes (or are platform system fields) and can be queried directly on `ast_contract`.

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

### Choice values for `ast_contract.applicable_taxes`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `exempt` | Exempt |
| `sales` | Sales |

### Choice values for `ast_contract.cost_adjustment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `fixed` | Fixed |
| `manual` | Manual |
| `cpi` | CPI |

### Choice values for `ast_contract.invoice_payment_terms`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `net_monthly_account` | Net Monthly Account |
| `pia` | PIA |
| `net_7` | Net 7 |
| `net_10` | Net 10 |
| `net_30` | Net 30 |
| `net_45` | Net 45 |
| `net_60` | Net 60 |
| `net_90` | Net 90 |
| `eom` | EOM |

### Choice values for `ast_contract.license_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `enterprise` | Enterprise |
| `subscription` | Subscription |
| `saas` | SaaS |

### Choice values for `ast_contract.ongoing_contract_event`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `amendment_in_progress` | Amendment In Progress |
| `renewal_in_progress` | Renewal In Progress |

### Choice values for `ast_contract.payment_schedule`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `daily` | Daily |
| `weekly` | Weekly |
| `weekly2` | Every 2 Weeks |
| `Monthly` | Monthly |
| `monthly2` | Every 2 Months |
| `Quarterly` | Quarterly |
| `semiannual` | Semi-Annually |
| `Annual` | Annually |

### Choice values for `ast_contract.process`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `renewal` | Renewal |
| `extension` | Extension |

### Choice values for `ast_contract.renewal_options`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1 year` | 1 Year |
| `2 years` | 2 Years |
| `3 years` | 3 Years |

### Choice values for `ast_contract.state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `draft` | Draft |
| `active` | Active |
| `expired` | Expired |
| `cancelled` | Cancelled |

### Choice values for `ast_contract.substate`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `extension_active` | Extension Active |
| `renewal_active` | Renewal Active |

## Outgoing references from `ast_contract` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `account` | `customer_account` | `account.?` |
| `application_model` | `cmdb_application_product_model` | `application_model.display_name` |
| `approver` | `sys_user` | `approver.name` |
| `business_owner` | `sys_user` | `business_owner.name` |
| `consumer` | `csm_consumer` | `consumer.?` |
| `contract_administrator` | `sys_user` | `contract_administrator.name` |
| `contract_model` | `cmdb_model` | `contract_model.display_name` |
| `contract_notification_participants` | `sys_user` | comma-separated sys_ids; split then join |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `customer` | `core_company` | `customer.name` |
| `expiration` | `clm_condition_checker` | `expiration.?` |
| `life_cycle_stage` | `life_cycle_stage` | `life_cycle_stage.?` |
| `life_cycle_stage_status` | `life_cycle_stage_status` | `life_cycle_stage_status.?` |
| `location` | `cmn_location` | `location.name` |
| `parent_contract` | `ast_contract` | `parent_contract.vendor_contract` |
| `renewal_contact` | `sys_user` | `renewal_contact.name` |
| `vendor` | `core_company` | `vendor.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `ast_contract` or its parents)

| From table | Column | Points at |
|---|---|---|
| `ast_contract` | `parent_contract` | `ast_contract` |
| `clm_m2m_contract_asset` | `cmn_lease_extension_contract` | `ast_contract` |
| `clm_m2m_contract_asset` | `contract` | `ast_contract` |
| `contract_rel_ci` | `contract` | `ast_contract` |
| `fm_expense_line` | `contract` | `ast_contract` |
| `proc_po` | `contract` | `ast_contract` |
| `service_offering` | `contract` | `ast_contract` |
| `sn_cm_core_contract_request` | `parent_contract` | `ast_contract` |
| `sn_cm_core_contract_request` | `previous_contract` | `ast_contract` |
| `sn_grc_profile` | `ast_contract` | `ast_contract` |
| `sn_risk_risk` | `insurance_contract` | `ast_contract` |
| `task` | `contract` | `ast_contract` |

## Related tables and join paths

- `core_company` — via ast_contract.vendor -> core_company. Other party
- `cmn_cost_center` — via ast_contract.cost_center -> cmn_cost_center. Who pays
- `clm_m2m_contract_asset` — via clm_m2m_contract_asset.contract -> ast_contract. Assets covered
- `contract_rel_ci` — via contract_rel_ci.contract -> ast_contract. CIs covered
- `fm_expense_line` — via fm_expense_line.contract -> ast_contract. Costs booked for the contract
- `proc_po` — via proc_po.contract -> ast_contract. Orders under the contract
- `sys_user` — via ast_contract.contract_administrator -> sys_user. Person to ask about renewal
- `ast_contract` — via ast_contract.parent_contract -> ast_contract. Master agreement
- `sn_cm_core_contract_request` — via sn_cm_core_contract_request.previous_contract -> ast_contract. Requests that follow an existing contract

## Notes for models

- For contracts that end soon, filter state = active and ends in the period. Do not use the active column alone, because new drafts also have active = true.
- To find the deadline to act, count back from ends by renewal_notice_period, or by termination_notice_period to stop a renewal (inferred). renewal_date is the start of the renewed term.
- renewable is true by default. has_auto_renewal_clause is separate and describes the contract text, so show the two side by side.
- total_cost, lifetime_cost, yearly_cost and monthly_cost describe the same money in different ways. Pick one and never add them together.
- Docs and column help disagree on payment_amount: one says it is a single payment, the other the amount paid to date. Check with your own data.
- Parent and child contracts can both carry a value. Decide whether to count the parent or its children.
- Linked assets are in clm_m2m_contract_asset (contract, asset, added, removed) and users in clm_m2m_contract_user. A filled removed date means no longer covered (inferred).
- Linked CIs are in contract_rel_ci. The table ast_contract_instance also links contracts and CIs and has 14 rows here. Otherwise go from contract to asset and then use alm_asset.ci.
- A join to assets, CIs or orders repeats the contract. Total the value before the join.
- state can lag behind the dates. Compare it with ends before you report a contract as running (inferred).
- Money columns are standard currency fields. Each stores the amount as entered, its currency code and a converted value in the system's reference currency. Reports and exports normally show the session currency of the user, so run them as one user and state the currency. The conversion is made when the value is saved, so old values keep their old rate (inferred). cost_adjustment is a plain decimal with no currency.
- The checked instance has 122 contracts. Its child tables ast_lease, ast_warranty and ast_service are empty.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/enterprise-asset-management/contract-fields-eam.html
- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-cml-feature-compare.html
- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-linking-parent-child.html
- https://www.servicenow.com/docs/r/platform-administration/currency-administration/configure-and-use-default-currency-fields.html
