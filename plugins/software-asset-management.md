---
plugin: software-asset-management
title: "Software Asset Management"
plugin_id: "com.sn_samp_master"
kind: plugin
labels: ["Software Asset Management Foundation", "Software Asset Management Professional Core", "Software Asset Management Professional", "Software Asset Management Core", "Software Asset Management", "Asset Management Common"]
export: instance-discovery
release: brazil
doc_type: plugin
---

# Software Asset Management

Software Asset Management compares the software discovery finds installed with the licenses you own and reports compliance, optimization and removal candidates. It adds software models, entitlements, license metrics, reconciliation results, lifecycles and reclamation. It is used by software asset managers and by the finance and procurement teams that act on license position.

## What it adds

- Software models (cmdb_software_product_model) tie discovered installs to purchasable products, with condition columns, rank and suite/downgrade handling.
- Entitlements on alm_license: metric, rights, term, cost, maintenance and upgrade/downgrade links.
- Normalization of discovered publisher/product/version against a content library, and generation of software component models.
- Reconciliation (weekly or on demand) producing license metric results and compliance positions.
- Reclamation and end-of-life: reclamation rules, removal candidates, end-of-life requests and tasks.
- Asset Management Common adds attestation and loaner-order structures and some inactive task columns on asset tasks.
- Normalization of core_company is covered in the discovery plugin file.

## Install and dependencies

- Name: Software Asset Management Professional (`com.sn_samp_master`)
- Kind: plugin
- Checked in export `instance-discovery`. The installer recorded: Discovery (com.snc.discovery).
- Installed with it: Software Asset Management Foundation (com.snc.sams); Software Asset Management (store app com.sn_itam_samp); Asset Management Common
- Packages (`sys_package` names used in `plugin` tags): Software Asset Management Foundation, Software Asset Management Professional Core, Software Asset Management Professional, Software Asset Management Core, Software Asset Management, Asset Management Common
- Requires:
  - Software Asset Management Professional (com.sn_samp_master) and Software Asset Management Foundation (com.snc.sams) both activate the Software Asset Management store application (com.sn_itam_samp).
  - Needs software installation data from Discovery or an SCCM integration to be useful.

## License

Foundation and Professional are separate subscriptions in production; publisher packs and SaaS license management are paid add-ons. Free on a PDI.

## On the developer instance (PDI)

- The user reports Software Asset Management Professional is installed. Its items first appear in the instance-discovery export, so the install was taken to have happened around the time Discovery was installed; the exact order is not known.
- Because the baseline predates sys_package, some SAM structure may have existed before; confirm with a --catalog export.

> **Inventory caveat for `instance-discovery`:** Compared with the base export, which predates sys_package in the export and covered fewer curated tables. Some classes listed here (for example Configuration Management (CMDB) subclasses of tables first curated later) may be base classes that only came into scope. Software Asset Management items first appear here too. Confirm with a --catalog export.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`alm_license`](../tables/alm_license.md) | A software entitlement: rights purchased for a software model. | Users (workspace or form), entitlement import, SAM jobs for upgrade/downgrade copies. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | A software model: the licensable product definition that installs are matched to. | Users, guided setup, entitlement import, and automatic creation from discovery models (property controlled). |
| [`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md) | A discovered software installation on a device (referenced by cmdb_ci_appl.software_install). | Discovery or SCCM integration, then normalized by SAM jobs. |
| `samp_sw_reclamation_candidate` | An install flagged as a removal candidate. | Reclamation rules and reconciliation. |
| `samp_asset_reclaim_task` | Task to reclaim software from a user or device. | Reclamation rules; users close the task. |
| `samp_sw_eol_request` | Request raised for software reaching end of life. | SAM lifecycle processes and users. |
| `samp_sw_eol_task` | Task that works an end-of-life request. | SAM lifecycle processes. |
| `sn_itam_common_loaner_asset_order` | Order for a loaner asset. | Users in the asset workspace. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md) | Software Installation |  | yes | One piece of software found on one device by Discovery or another tool. |
| `samp_asset_reclaim_task` | Software Asset Reclamation Task | [`task`](../tables/task.md) | no | Task to reclaim software from a user or device; created from reclamation rules. |
| `samp_sw_eol_request` | Software EOL Request | [`task`](../tables/task.md) | no | Request raised for software reaching end of life; created by SAM lifecycle processes. |
| `samp_sw_eol_task` | Software EOL Task | [`task`](../tables/task.md) | no | Task that works an end-of-life request; created by SAM lifecycle processes. |
| `samp_sw_reclamation_candidate` | Removal Candidate | [`task`](../tables/task.md) | no | Removal candidate: an install flagged for removal or reclamation; created by SAM reclamation or reconciliation. |
| `sn_itam_common_loaner_asset_order` | Loaner Asset Order | [`task`](../tables/task.md) | no | Order for a loaner asset; created by users in the asset workspace. |
| `success_activity` | Success Activity | [`task`](../tables/task.md) | no | Success activity task used by guided asset/success processes; created by the platform. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [software-asset-management-catalog.md](software-asset-management-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Asset Management Common | 19 | 304 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`alm_asset`](../tables/alm_asset.md) | `attestation_number` | Attestation number | reference | `sn_itam_common_asset_attestation` | Attestation number (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `attested_by` | Attested by | reference | [`sys_user`](../tables/sys_user.md) | Attested by (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `cmn_lease_contract` | Lease contract | reference | [`ast_contract`](../tables/ast_contract.md) | Lease contract (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `cmn_lease_expiration_date` | Lease expiration date | glide_date |  | Lease expiration date (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `cmn_lease_term_months` | Lease term (months) | integer |  | Lease term (months) (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `cmn_monthly_lease_payment` | Monthly lease payment | currency |  | Monthly lease payment (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `last_attestation_date` | Last attestation date | glide_date |  | Last attestation date (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `last_attestation_state` | Last attestation state | string |  | Last attestation state (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_audit_number` | Audit number | reference | `sn_itam_common_asset_audit` | Audit number (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_audit_type` | Audit type | string |  | Audit type (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_audited_by` | Audited by | reference | [`sys_user`](../tables/sys_user.md) | Audited by (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_disposal_date` | Disposal date | glide_date |  | Disposal date (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_disposal_order_number` | Disposal order number | reference | `sn_itam_common_disposal_order` | Disposal order number (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_disposal_vendor` | Disposal vendor | reference | [`core_company`](../tables/core_company.md) | Disposal vendor (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_last_audit_date` | Last audit date | glide_date |  | Last audit date (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_last_audit_state` | Last audit state | string |  | Last audit state (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_process_id` | Process ID | document_id |  | Process ID (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_process_table` | Process table | table_name |  | Process table (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_refresh_line` | refresh line | reference | `sn_itam_common_refresh_line` | refresh line (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_refresh_request_line` | refresh request line | reference | [`sc_req_item`](../tables/sc_req_item.md) | refresh request line (inactive) |
| [`alm_asset`](../tables/alm_asset.md) | `sn_itam_common_vendor_disposal_order_id` | Vendor disposal order ID | string |  | Vendor disposal order ID (inactive) |
| [`alm_license`](../tables/alm_license.md) | `agreement_type` | Agreement type | string |  | Contract program the license was bought under (for example a volume licensing programme). Pick it when entering the entitlement; it distinguishes how rights are counted for some publishers. |
| [`alm_license`](../tables/alm_license.md) | `allocations_available` | Allocations available | integer |  | Count of rights not yet assigned to a device or user. Recalculated by SAM; read it to see headroom, do not edit it by hand. |
| [`alm_license`](../tables/alm_license.md) | `data_source` | Data source | string |  | How the entitlement record was created: manually by a person or by a custom import/integration. Use it to filter out imported data. |
| [`alm_license`](../tables/alm_license.md) | `end_date` | End date | glide_date |  | Last day the license term is valid. Used with the start date for term and subscription licenses; reconciliation ignores expired terms. |
| [`alm_license`](../tables/alm_license.md) | `license_duration` | License duration | string |  | Length of the license term, as a number of years (choice). Combine with the start date to derive the end date for fixed-term licenses. |
| [`alm_license`](../tables/alm_license.md) | `license_metric` | License metric | reference | `samp_sw_license_metric` | The counting rule for this entitlement (per device, per user, per core, per processor and so on). Reconciliation uses it to decide how many rights each install consumes. |
| [`alm_license`](../tables/alm_license.md) | `license_metric_result` | License metric result | reference | `samp_license_metric_result` | Link to the latest reconciliation result for this entitlement's metric: how many licenses were required versus owned. Written by reconciliation. |
| [`alm_license`](../tables/alm_license.md) | `license_yearly_cost` | Yearly cost | currency |  | Annual cost of the license. Used in compliance and true-up cost reporting; maintained by the user or import. |
| [`alm_license`](../tables/alm_license.md) | `maintenance` | Active maintenance | boolean |  | True when a support or maintenance contract is currently active for this license. Filter on it to find licenses whose maintenance has lapsed. |
| [`alm_license`](../tables/alm_license.md) | `maintenance_expiration_date` | Maintenance expiration date | glide_date |  | Date the maintenance or support coverage ends. Drives renewal reminders and maintenance reports. |
| [`alm_license`](../tables/alm_license.md) | `metric_group` | Metric group | reference | `samp_sw_metric_group` | Group of metrics (usually per publisher) that the chosen license metric belongs to. The available license metrics depend on this group. |
| [`alm_license`](../tables/alm_license.md) | `number_of_packs` | Number of packs | integer |  | How many license packs were bought. Purchased rights are normally packs multiplied by rights per pack. |
| [`alm_license`](../tables/alm_license.md) | `product_type` | License type | string |  | Kind of license purchased: full, subscription, upgrade, maintenance, software assurance and similar. Determines how SAM treats the rights (for example, upgrades and step-ups rely on a base license). |
| [`alm_license`](../tables/alm_license.md) | `publisher_part_number` | Publisher part number | reference | `samp_sw_product_definition` | Publisher part number (SKU) of the purchased product. On entitlement import it is matched against the content library to find or create the software model. |
| [`alm_license`](../tables/alm_license.md) | `purchased_rights` | Purchased rights | integer |  | Total rights granted by the purchase (installs, users, cores or similar, according to the metric). Reconciliation compares installs against this number. |
| [`alm_license`](../tables/alm_license.md) | `reservation_number` | Reservation number | string |  | Publisher reference for a reserved or pre-purchased entitlement; free text kept for audits. |
| [`alm_license`](../tables/alm_license.md) | `reserve_entitlement` | Reserve entitlement | boolean |  | When true, the entitlement is held back for specific needs and not used for automatic allocation. |
| [`alm_license`](../tables/alm_license.md) | `rights_per_license_pack` | Rights per license pack | integer |  | Number of rights one pack delivers. Multiplied by the number of packs to get purchased rights. |
| [`alm_license`](../tables/alm_license.md) | `software_model` | Software model | reference | [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | The software model this entitlement licenses. This is the main link between what you own and what discovery found installed. |
| [`alm_license`](../tables/alm_license.md) | `source_entitlement` | Source entitlement | reference | [`alm_license`](../tables/alm_license.md) | The entitlement this one was derived from, for example the base license that an upgrade, downgrade or step-up builds on. |
| [`alm_license`](../tables/alm_license.md) | `specific_version_updated` | Updated to specific version | boolean |  | True when the entitlement was moved to a specific product version, typically by the downgrade/upgrade job. |
| [`alm_license`](../tables/alm_license.md) | `start_date` | Start date | glide_date |  | First day the license term is valid; set with the end date for term and subscription licenses. |
| [`alm_license`](../tables/alm_license.md) | `subscription_period` | Subscription period | string |  | Billing cadence of a subscription (monthly, quarterly, annually, or the whole term). Used to compute the cost of subscription consumption. |
| [`alm_license`](../tables/alm_license.md) | `unit_cost` | Unit cost | currency |  | Price paid per license unit. Combined with rights to estimate spend and true-up cost. |
| [`alm_license`](../tables/alm_license.md) | `unlimited_license` | Unlimited license | boolean |  | True for enterprise-wide or unlimited rights. Reconciliation then treats the product as always licensed. |
| [`alm_license`](../tables/alm_license.md) | `unrestricted_consumption` | Unrestricted consumption | boolean |  | True when any install may use the entitlement regardless of consumption rules (company, department, country and so on). |
| [`alm_license`](../tables/alm_license.md) | `upgrade_entitlement` | Upgraded Entitlements | reference | `samp_upgraded_entitlement` | Link to the record describing the upgraded entitlement chain that this license participates in. Maintained by SAM jobs. |
| `alm_transfer_order_line_task` | `substate` | Substate | integer |  | Numeric sub-state of the task; added by Asset Management Common but the column is inactive. (inactive) |
| [`asset_task`](../tables/asset_task.md) | `asset_order` | Asset order | document_id |  | Order record the task belongs to (document id; table is in asset_order_table); inactive. (inactive) |
| [`asset_task`](../tables/asset_task.md) | `asset_order_table` | Asset order table | table_name |  | Table that asset_order points into; inactive. (inactive) |
| [`asset_task`](../tables/asset_task.md) | `asset_orderline` | Asset order line | document_id |  | Order line record the task belongs to (document id); inactive. (inactive) |
| [`asset_task`](../tables/asset_task.md) | `asset_orderline_table` | Asset order line table | table_name |  | Table that asset_orderline points into; inactive. (inactive) |
| [`asset_task`](../tables/asset_task.md) | `failure_code` | Failure code | reference | `sn_ent_asset_service_code` | Reference to a failure service code describing why work failed; inactive. (inactive) |
| [`asset_task`](../tables/asset_task.md) | `multi_asset` | Is multi asset | boolean |  | True when one task covers several assets; inactive. (inactive) |
| [`asset_task`](../tables/asset_task.md) | `resolution_code` | Resolution code | reference | `sn_ent_asset_service_code` | Reference to a service code describing how the task was resolved; inactive. (inactive) |
| [`asset_task`](../tables/asset_task.md) | `substate` | Substate | integer |  | Numeric sub-state of the task; inactive. (inactive) |
| [`asset_task`](../tables/asset_task.md) | `task_source` | Source of task | choice |  | Choice for where the task originated; inactive. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_buyout_amount` | Buyout amount | currency |  | Price for buying the leased asset. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_buyout_confirmation` | Buyout confirmation | string |  | Reference for the confirmed buyout, as text. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_buyout_date` | Buyout date | glide_date |  | Day the leased asset was bought. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_extension_confirmation` | Extension confirmation | string |  | Reference for the confirmed lease extension, as text. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_extension_cost` | Extension cost | currency |  | Cost of extending the lease for this asset. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_extension_end_date` | Extension end date | glide_date |  | Last day of the lease extension. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_extension_start_date` | Extension start date | glide_date |  | First day of the lease extension. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_flow_context` | Flow context | reference | `sys_flow_context` | Technical link to the automation that handles the row. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_lease_action` | Lease action | string |  | What is done with the asset when the lease ends. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_lease_extension_contract` | Extension contract | reference | [`ast_contract`](../tables/ast_contract.md) | Contract that covers the extension. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_lease_settlement` | Settlement | string |  | How the lease was settled. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_lease_settlement_amount` | Settlement amount | currency |  | Amount paid to settle the lease. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_like_kind_returned_asset` | Like-kind returned asset | reference | [`alm_asset`](../tables/alm_asset.md) | Similar asset returned in place of this one (inferred from the label). (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `cmn_return_confirmation` | Return confirmation | string |  | Reference for the confirmed return, as text. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `current_task` | Current task | reference | [`asset_task`](../tables/asset_task.md) | Asset task now open for this link. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `renewal_cost` | Renewal cost | currency |  | Cost of renewing the contract for this asset. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `return_confirmation_number` | Return confirmation number | string |  | Number that confirms the return. (inactive) |
| [`clm_m2m_contract_asset`](../tables/clm_m2m_contract_asset.md) | `stage` | Stage | workflow |  | Technical step in the process for this asset. (inactive) |
| [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md) | `software_install` | Software Install | reference | [`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md) | The software installation record (cmdb_sam_sw_install) this application CI corresponds to. Set by SAM, linking an application CI to its installed software. |
| [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md) | `processor_name` | Processor name | reference | `samp_processor_definition` | Normalized processor definition for the hardware, used by SAM for per-processor and per-core license metrics. Set by SAM normalization of discovered CPU data. |
| [`cmdb_model_category`](../tables/cmdb_model_category.md) | `license_resource_category` | License resource category | reference | `sn_itam_common_resource_cat` | License resource category (inactive) |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `allow_content_updates` | Allow automated content update | boolean |  | When true, the SAM content service may update this software model's data (such as downgrade rights and lifecycle) automatically. Clear it to protect manual changes. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `apply_to_subscriptions` | Apply to subscriptions | boolean |  | True when the model's rules also apply to subscription entitlements, not only perpetual licenses. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `auto_generate_client_access_for_allocations` | Auto-generate client access for allocations | boolean |  | When true, client-access records are created automatically alongside allocations (for example for client access licenses). |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `blacklisted` | Restricted software | boolean |  | Marks software as restricted or prohibited. Installs of a restricted model are flagged for removal in compliance reporting. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `condition_name` | Condition name | string |  | Text name of the install condition on this model (shown with the condition filter). Informational. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `consumption_summary` | Consumption summary | reference | `sam_saas_consumption_summary` | Summary record of SaaS consumption for this model. Written by SaaS license management; not set by hand. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `created_source` | Created source | string |  | How the software model came to exist: system property, guided setup, entitlement import, suite generation, or downgrade rights. Useful for auditing automatic models. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `database_option` | Database option | reference | `samp_oracle_option_set` | Set of database options (for example Oracle options) that this model covers; used in Oracle licensing. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `database_option_condition` | Database option condition | conditions |  | Condition on database options that must be true for an install to match this model. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `discovery_map` | Discovery map | reference | `samp_sw_entitlement_definition` | The entitlement definition (discovery map) that ties this model to normalized discovery data from the content library. Drives which discovered installs belong to the model. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `downgrade_rank` | Downgrade rank | integer |  | Position of this version in the downgrade chain, so rights from a higher rank can cover lower ranks. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `edition_operator` | Edition condition | string |  | How the edition is compared when matching installs: starts with, is, is anything, or is empty. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `inference_number` | Inference number | integer |  | Threshold number used when inferring license consumption (see inference option). |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `inference_option` | Inference option | string |  | Whether the inference threshold is a plain number or a percentage. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `install_condition` | Software install condition | conditions |  | Filter on software installs: only installs matching the condition belong to this model. Lets one product be split into several models. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `install_count` | Install count | integer |  | Number of software installs matched to this model. Maintained by SAM matching jobs. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `language` | Language | reference | `samp_language` | Language the model is limited to, when the product is licensed by language. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `language_operator` | Language condition | string |  | How language is compared when matching installs: is or is anything. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `license_all_installs_accessed_by_clients` | License all installs | boolean |  | When true, every install reachable by clients needs a license, as in client-access licensing. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `license_under_management` | License under management | boolean |  | True when the model is under SAM license management, so reconciliation runs for it. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `lifecycles_generated` | Lifecycles generated | boolean |  | True once product lifecycle records have been generated for the model. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `missing_downgrade_rights` | Missing downgrade rights | boolean |  | Flag raised when the model has no downgrade rights although the content library has some; used in health checks. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `missing_entitlements` | Missing entitlements | boolean |  | Flag raised when installs exist but no entitlement covers the model. Written by reconciliation. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `named_user_type` | Named user type | reference | `samp_named_user_type` | Named-user class (for example full or limited user) the model represents, for products priced by user type. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `platform` | Platform | string |  | Platform the model applies to: anything, Windows, Mac or Unix. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `platform_operator` | Platform condition | string |  | How platform is compared when matching installs: is or is anything. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `product` | Product | reference | `samp_sw_product` | Software product definition in the content library that the model is based on. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `rank` | Rank | integer |  | Order used when several models match one install; lower rank is tried first. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `subscription_condition` | Subscription condition | conditions |  | Filter on subscription records that decides which subscriptions the model applies to. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `sw_product_type` | Product type | string |  | Classification of the product: licensable, not licensable, child, driver, patch or unknown. Only licensable products take part in reconciliation. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `unit_of_consumption` | Unit of consumption | string |  | Unit in which usage of the product is measured (for example users or devices) for SaaS consumption reporting. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `usage_summary` | Usage summary | reference | `samp_subscription_usage_summary` | Summary record of subscription usage for this model. Written by SaaS license management; not set by hand. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `version_operator` | Version condition | string |  | How version is compared when matching installs: starts with, is, is anything or is empty. |
| [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | `work_notes` | Work notes | journal_input |  | Journal for internal notes about the model; not shown to end users. |

## Choices added

### `alm_license.agreement_type`

| Value | Label |
|---|---|
| `cumulative` | Cumulative Licensing Program (CLP) |
| `customer` | IBM Customer Agreement (ICA) |
| `enterprise` | Enterprise License Agreement (ELA) |
| `enterprise_agreement` | Enterprise Agreement |
| `enterprise_enrollment` | Enterprise Enrollment |
| `enterprise_purchase` | Enterprise Purchasing Program (EPP) |
| `enterprise_subscription` | Enterprise Subscription Agreement |
| `enterprise_subscription_enrollment` | Enterprise Subscription Enrollment |
| `enterprise_term` | Enterprise Term License Agreement (ETLA) |
| `generic` | Generic |
| `independent_software_vendor` | Independent Software Vendor |
| `international` | International Program License Agreement (IPLA) |
| `monthly` | Month-to-Month |
| `ms_products_services` | Microsoft Products and Services Agreement |
| `open_license` | Open License |
| `open_value` | Open Value |
| `open_value_subscription` | Open Value Subscription |
| `select_enrollment` | Select Enrollment |
| `select_license` | Select License |
| `select_plus` | Select Plus |
| `server_cloud_enrollment` | Server and Cloud Enrollment (SCE) |
| `sw_license_agreement` | Software License Agreement |
| `transactional` | Transactional Licensing Program (TLP) |
| `unlimited` | Unlimited License Agreement (ULA) |
| `value_incentive` | Value Incentive Plan (VIP) |
| `volume_purchase` | Volume Purchasing Program (VPP) |

### `alm_license.data_source`

| Value | Label |
|---|---|
| `custom` | Standard Import Document |
| `manual` | Manual |

### `alm_license.license_duration`

| Value | Label |
|---|---|
| `1` | Perpetual |
| `2` | Subscription |
| `3` | Contractual |

### `alm_license.product_type`

| Value | Label |
|---|---|
| `add_on` | Add-on |
| `from_sa` | From SA |
| `full` | Perpetual |
| `maintenance` | Maintenance |
| `perpetual_maintenance` | Perpetual + Maintenance |
| `perpetual_software_assurance` | Perpetual + Software Assurance |
| `software_assurance` | Software Assurance |
| `step_up` | Step-up |
| `subscription` | Subscription |
| `subscription_step_up` | Subscription Step-up |
| `upgrade` | Upgrade |

### `alm_license.subscription_period`

| Value | Label |
|---|---|
| `annually` | Annually |
| `entire_subscription_period` | Entire Subscription Period |
| `monthly` | Monthly |
| `quarterly` | Quarterly |

### `cmdb_software_product_model.created_source`

| Value | Label |
|---|---|
| `downgrade_rights` | Downgrade Rights |
| `entitlement_import` | Entitlement Import |
| `guided_setup` | Guided setup |
| `software_model_suites` | Software Model Suites |
| `system_property` | System property |

### `cmdb_software_product_model.edition_operator`

| Value | Label |
|---|---|
| `is` | is |
| `is_anything` | is anything |
| `is_empty` | is empty |
| `starts_with` | starts with |

### `cmdb_software_product_model.inference_option`

| Value | Label |
|---|---|
| `number` | Number |
| `percent` | Percent |

### `cmdb_software_product_model.language_operator`

| Value | Label |
|---|---|
| `is` | is |
| `is_anything` | is anything |

### `cmdb_software_product_model.platform`

| Value | Label |
|---|---|
| `anything` | -- Anything -- |
| `mac` | Mac |
| `unix` | Unix |
| `windows` | Windows |

### `cmdb_software_product_model.platform_operator`

| Value | Label |
|---|---|
| `is` | is |
| `is_anything` | is anything |

### `cmdb_software_product_model.sw_product_type`

| Value | Label |
|---|---|
| `child` | Child |
| `driver` | Driver |
| `licensable` | Licensable |
| `not licensable` | Not Licensable |
| `patch` | Patch |
| `unknown` | Unknown |

### `cmdb_software_product_model.version_operator`

| Value | Label |
|---|---|
| `is` | is |
| `is_anything` | is anything |
| `is_empty` | is empty |
| `starts_with` | starts with |

### `samp_asset_reclaim_task.task_name`

| Value | Label |
|---|---|
| `receive_asset` | Receive, evaluate and update asset |
| `remove_installs` | Remove software installs |
| `revoke_citrix_access` | Revoke Citrix access |
| `revoke_device_allocations` | Revoke device license allocations |
| `revoke_sap_access` | Revoke SAP access |
| `revoke_sso_access` | Revoke SSO access |
| `revoke_user_allocations` | Revoke user license allocations |
| `revoke_user_subscriptions` | Revoke user subscriptions |

### `samp_asset_reclaim_task.type`

| Value | Label |
|---|---|
| `auto` | Auto reclamation |
| `manual` | Manual reclamation |

### `samp_sw_reclamation_candidate.applies_to`

| Value | Label |
|---|---|
| `installed_software` | Installed Software |
| `subscription_software` | Subscription Software |

### `samp_sw_reclamation_candidate.justification`

| Value | Label |
|---|---|
| `blacklisted` | Restricted Software |
| `consolidate_subscription` | Consolidate Subscriptions |
| `downgrade` | Downgrade |
| `dual_license` | Overlapping |
| `employee_separation` | Employee Separation |
| `invalid_configuration` | Invalid Configuration |
| `low_usage` | Low Usage |
| `optimize_vcpu` | Optimize vCPU |
| `unallocated` | Unallocated |
| `unlicensed` | Unlicensed |
| `unlicensed_cloud_install` | Unlicensed Cloud Install |
| `user_surrendered` | User Surrendered |

### `samp_sw_reclamation_candidate.state`

| Value | Label |
|---|---|
| `10` | Attention Required |
| `11` | Ready |
| `12` | Awaiting User |
| `13` | Awaiting Approval |
| `14` | Awaiting Revocation |
| `15` | Closed Complete |
| `16` | Closed Skipped |
| `17` | Closed Canceled |
| `18` | Error |

## Columns of the new tables

### [`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md) Software Installation

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active` | Active install | boolean |  | True for an installation that counts. Duplicates point to it through primary_install. The default is false. |
| `allocation_needed` | Allocation needed | boolean |  | True when this installation still needs an allocated right. |
| `assigned_to` | Assigned to | reference | [`sys_user`](../tables/sys_user.md) | User of the device. Join here for department and cost center. |
| `background` | Background | glide_duration |  | Time the software ran in the background. |
| `cloud_host_type` | Cloud host type | string |  | Whether the cloud host is shared or dedicated. |
| `cloud_license_type` | Cloud license type | string |  | Whether the license is brought by the customer (BYOL) or included in the cloud price. |
| `cloud_license_type_source` | Cloud license type source | string |  | Where the value in cloud_license_type came from. |
| `cloud_provider` | Cloud provider | string |  | Cloud provider that hosts the machine. Empty for other devices. |
| `cloud_service_type` | Cloud service type | string |  | Infrastructure or platform service in the cloud. |
| `created_by_application_pattern` | Created by application pattern | boolean |  | True when a Discovery application pattern created the row. |
| `deduplicated` | Deduplication processed | boolean |  | True when the row has been through duplicate processing. It does not mean duplicate. |
| `discovery_model` | Discovery model | reference | `cmdb_sam_sw_discovery_model` | Discovered product, version and edition. The main link to normalized names. |
| `discovery_source` | Discovery source | string |  | Tool that reported the installation. Two tools can report the same software. |
| `display_name` | Display name | string |  | Product name as discovered. Spelling varies, so group by norm_product instead. |
| `edition` | Edition override | string |  | Edition set by hand when discovery did not find it. |
| `entitlement` | Entitlement | reference | [`alm_entitlement`](../tables/alm_entitlement.md) | Old link to an allocation. The docs call it deprecated and empty, so do not join on it. |
| `foreground` | Foreground | glide_duration |  | Time the software was used in the foreground. |
| `inference_calculated` | Inference calculated | boolean |  | True when the system has checked whether the row belongs to a suite. |
| `inferred_suite` | Inferred suite | reference | [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Suite that this installation seems to belong to. One suite license can cover several rows. |
| `inferred_suite_level` | Inferred Suite Level | integer |  | Technical level number used when working out suites. |
| `inferred_suite_product` | Inferred suite product | reference | `samp_sw_product` | Normalized product of the suite found. |
| `install_date` | Install date | glide_date_time |  | When the software was installed, if the discovery tool reports it. |
| `install_location` | Install location | string |  | Folder where the software is installed. |
| `installed_on` | Installed on | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Device that has the software. Join here for the asset, owner and cost center. |
| `instance_key` | Instance key | string |  | Technical unique key of this installation. |
| `is_allocated` | Is allocated | boolean |  | True when a right has been allocated for this installation. |
| `is_classified` | Is classified | boolean |  | Technical marker that the row has been classified. |
| `is_reconciled` | Is Reconciled | boolean |  | True when license reconciliation has processed the row. It does not mean licensed. |
| `last_scanned` | Last scanned | glide_date |  | Last day the software was seen. An old date can mean it is gone. |
| `last_used` | Last used | glide_date |  | Last day the software was used. Empty often means usage is not measured. |
| `license_metric_result` | License metric result | reference | `samp_license_metric_result` | License calculation result that this row feeds into. |
| `lifecycle` | Installs associated to lifecycle (Deprecated) | reference | `sam_sw_product_lifecycle_report` | Deprecated link to a product life cycle report. |
| `norm_product` | Normalized Product | reference | `samp_sw_product` | Product after name cleanup. Best column for grouping by product. |
| `norm_publisher` | Normalized Publisher | reference | [`core_company`](../tables/core_company.md) | Publisher after name cleanup. Prefer it over the text column publisher. |
| `normalized_display_name` | Normalized display name | string |  | Cleaned-up product name as text. |
| `omit_from_suites` | Omit from suites | boolean |  | True when this row must not be counted as part of a suite. |
| `primary_install` | Primary install | reference | [`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md) | For a duplicate row, the installation that is counted instead. |
| `primary_key` | Primary key | string |  | Technical key used to match rows. |
| `prod_id` | Prod id | string |  | Product ID from the manufacturer. The docs call it deprecated and empty. |
| `product_result` | Product result | reference | `samp_product_result` | Reconciliation result for the product. |
| `publisher` | Publisher | string |  | Publisher name as discovered, as text. |
| `reconciliation_state` | Reconciliation state | integer |  | Technical number for the reconciliation status. The export has no labels for it. |
| `revision` | Revision | string |  | Software revision. The docs call it deprecated and empty. |
| `sccm_group_id` | Sccm group ID | string |  | Technical group ID from Microsoft SCCM. |
| `sccm_timestamp` | SCCM TimeStamp | glide_date_time |  | Time stamp delivered by Microsoft SCCM. |
| `serial_number` | ISO serial number | string |  | ISO number of the software. Not the serial number of the device. |
| `software_model` | Minimum viable software model | reference | [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Lowest software model that fits this installation. Can be matched with software_model on alm_license. |
| `software_model_result` | Software model result | reference | `samp_software_model_result` | Reconciliation result for the software model. |
| `software_model_source` | Software model source | string |  | How the software model was set: by the calculator or by automatic creation. |
| `uninstall_string` | Uninstall string | string |  | Technical command or key for uninstalling the software. |
| `unlicensed_install` | Unlicensed install | boolean |  | True when the installation is marked as having no license. Only as fresh as the last reconciliation. |
| `version` | Version | string |  | Version as discovered. |

### `samp_asset_reclaim_task` Software Asset Reclamation Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `asset_reclaim_line` | Software asset reclamation line | reference | `samp_asset_reclaim_line` | Software asset reclamation line |
| `task_name` | Task name | choice |  | Task name |
| `type` | Type | choice |  | Type |

### `samp_sw_eol_request` Software EOL Request

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `current_task` | Current task | reference | `samp_sw_eol_task` | Current task (inactive) |
| `edition` | Edition | string |  | Edition (inactive) |
| `flow_context` | Flow context | reference | `sys_flow_context` | Flow context (inactive) |
| `full_version` | Full version | string |  | Full version (inactive) |
| `product` | Product | reference | `samp_sw_product` | Product (inactive) |
| `seol_action_initiated` | Action initiated | integer |  | Action initiated (inactive) |
| `seol_justification` | Justification | string |  | Justification (inactive) |
| `stage` | Stage | workflow |  | Stage (inactive) |
| `version` | Version | string |  | Version (inactive) |
| `version_type` | Version type | string |  | Version type (inactive) |

### `samp_sw_eol_task` Software EOL Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `seol_action` | Action | integer |  | Action (inactive) |
| `seol_notes` | Notes | string |  | Notes (inactive) |
| `sw_eol_request` | Software EOL request | reference | `samp_sw_eol_request` | Software EOL request (inactive) |
| `task_name` | Name | string |  | Name (inactive) |

### `samp_sw_reclamation_candidate` Removal Candidate

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `applies_to` | Applies to | choice |  | Applies to |
| `bulk_reclamation` | Bulk reclamation | boolean |  | Bulk reclamation |
| `custom_properties` | Custom Properties | simple_name_values |  | Custom Properties |
| `days_before_reclamation` | Days before auto-reclamation | integer |  | Days before auto-reclamation |
| `justification` | Justification | choice |  | Justification |
| `name` | Name | string |  | Name |
| `notify_user` | Notify user | boolean |  | Notify user |
| `potential_savings` | Potential savings | currency |  | Potential savings |
| `product` | Product | reference | `samp_sw_product` | Product |
| `publisher` | Publisher | reference | [`core_company`](../tables/core_company.md) | Publisher |
| `reclamation_error` | Reclamation error | string |  | Reclamation error |
| `reclamation_rule` | Reclamation rule | reference | `samp_sw_reclamation_rule` | Reclamation rule |
| `reclamation_summary` | Reclamation summary | reference | `samp_sw_reclamation_summary` | Reclamation summary (inactive) |
| `software_install` | Software installation | reference | [`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md) | Software installation |
| `software_model` | Software model | reference | [`cmdb_software_product_model`](../tables/cmdb_software_product_model.md) | Software model |
| `sso_profile` | SSO profile | reference | `samp_sso_integration_profile` | SSO profile (inactive) |
| `subscription_profile` | Subscription profile | reference | `samp_sw_subscription_profile` | Subscription profile (inactive) |
| `subscription_to_retain` | Subscription to retain | reference | `samp_sw_subscription` | Subscription to retain |
| `user` | User | reference | [`sys_user`](../tables/sys_user.md) | User |
| `user_principal_name` | User principal name | string |  | User principal name |
| `user_subscription` | User subscription | reference | `samp_sw_subscription` | User subscription |

### `sn_itam_common_loaner_asset_order` Loaner Asset Order

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `asset` | Asset | reference | [`alm_asset`](../tables/alm_asset.md) | Asset (inactive) |
| `asset_prepared` | Asset Prepared | boolean |  | Asset Prepared (inactive) |
| `asset_returned` | Asset Returned | boolean |  | Asset Returned (inactive) |
| `asset_stockroom` | Asset stockroom | reference | `alm_stockroom` | Asset stockroom (inactive) |
| `flow_context` | Flow context | reference | `sys_flow_context` | Flow context (inactive) |
| `is_asset_functional` | Asset functional | string |  | Asset functional (inactive) |
| `is_waitlisted` | Waitlisted | boolean |  | Waitlisted (inactive) |
| `justification` | Justification | string |  | Justification (inactive) |
| `lead_time` | Lead Time | integer |  | Lead Time (inactive) |
| `loaner_order_status` | Loaner order status | string |  | Loaner order status (inactive) |
| `model` | Model | reference | [`cmdb_model`](../tables/cmdb_model.md) | Model (inactive) |
| `preparation_start_date` | Preparation start date | date |  | Preparation start date (inactive) |
| `request_type` | Request type | string |  | Request type (inactive) |
| `requested_for` | Requested for | reference | [`sys_user`](../tables/sys_user.md) | Requested for (inactive) |
| `return_date` | Return Date | date |  | Return Date (inactive) |
| `returned_on` | Returned on | date |  | Returned on (inactive) |
| `stage` | Stage | workflow |  | Stage (inactive) |
| `start_date` | Start Date | date |  | Start Date (inactive) |

### `success_activity` Success Activity

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `success_goal` | Success Goal | reference | `success_goal` | Success Goal (inactive) |

## Notes for models

- Entitlement is alm_license (licensing rights); the software model is cmdb_software_product_model. Reconciliation compares installs matched to a model with entitlements linked to the same model.
- Descriptions of curated SAM columns on alm_license and cmdb_software_product_model are in those table files. A few model columns (rank, inference number, unit of consumption) are described from their labels and general behaviour, not from a docs page naming them.
- Only SAM tables in the exported scope are visible; the full application has many more samp_* and sam_* tables that need a --prefix export.
- Several asset_task columns from Asset Management Common are inactive.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/c_SAMOverview.html
- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/software-models-and-entitlements.html
- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/c_SAMReconciliation.html
- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/c_SAMDiscovery.html
- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/sw-reclamation-rules.html
- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/downgrade-rights.html
- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/c_SAMLicenseMetrics.html
- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/software-suites.html
- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/consumption-rule-evaluation.html
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
