---
table: cmdb_sam_sw_install
label: "Software Installation"
extends: null
ancestors: []
group: asset
display_field: display_name
release: brazil
kind: table
availability: plugin (Software Asset Management Core)
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/software-installation-fields.html
  - https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/software-entitlement-fields.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-computer.html
---

# Software Installation [`cmdb_sam_sw_install`]

> **Plugin table:** created by the **[Software Asset Management Core](../plugins/software-asset-management.md)** plugin; already active in the first full table list of the checked instance, so it is probably there by default.

**TL;DR:** One piece of software found on one device by Discovery or another tool. Use it to count installed software; a row does not show that a license was bought.

- Table name: `cmdb_sam_sw_install`  |  Label: Software Installation  |  Release: Brazil
- Class chain: `cmdb_sam_sw_install`
- Display field: `display_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `cmdb_sam_sw_install`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active install | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | True for an installation that counts. Duplicates point to it through primary_install. The default is false. |
| `allocation_needed` | Allocation needed | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | True when this installation still needs an allocated right. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | User of the device. Join here for department and cost center. |
| `background` | Background | glide_duration |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Time the software ran in the background. |
| `cloud_host_type` | Cloud host type | string (choice) |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Whether the cloud host is shared or dedicated. |
| `cloud_license_type` | Cloud license type | string (choice) |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Whether the license is brought by the customer (BYOL) or included in the cloud price. |
| `cloud_license_type_source` | Cloud license type source | string (choice) |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Where the value in cloud_license_type came from. |
| `cloud_provider` | Cloud provider | string (choice) |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Cloud provider that hosts the machine. Empty for other devices. |
| `cloud_service_type` | Cloud service type | string (choice) |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Infrastructure or platform service in the cloud. |
| `created_by_application_pattern` | Created by application pattern | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | True when a Discovery application pattern created the row. |
| `deduplicated` | Deduplication processed | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | True when the row has been through duplicate processing. It does not mean duplicate. |
| `discovery_model` | Discovery model | reference | `cmdb_sam_sw_discovery_model` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Discovered product, version and edition. The main link to normalized names. |
| `discovery_source` | Discovery source | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Tool that reported the installation. Two tools can report the same software. |
| `display_name` | Display name | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Product name as discovered. Spelling varies, so group by norm_product instead. |
| `edition` | Edition override | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Edition set by hand when discovery did not find it. |
| `entitlement` | Entitlement | reference | `alm_entitlement` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Old link to an allocation. The docs call it deprecated and empty, so do not join on it. |
| `foreground` | Foreground | glide_duration |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Time the software was used in the foreground. |
| `inference_calculated` | Inference calculated | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | True when the system has checked whether the row belongs to a suite. |
| `inferred_suite` | Inferred suite | reference | `cmdb_software_product_model` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Suite that this installation seems to belong to. One suite license can cover several rows. |
| `inferred_suite_level` | Inferred Suite Level | integer |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Technical level number used when working out suites. |
| `inferred_suite_product` | Inferred suite product | reference | `samp_sw_product` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Normalized product of the suite found. |
| `install_date` | Install date | glide_date_time |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | When the software was installed, if the discovery tool reports it. |
| `install_location` | Install location | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Folder where the software is installed. |
| `installed_on` | Installed on | reference | `cmdb_ci` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Device that has the software. Join here for the asset, owner and cost center. |
| `instance_key` | Instance key | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Technical unique key of this installation. |
| `is_allocated` | Is allocated | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | True when a right has been allocated for this installation. |
| `is_classified` | Is classified | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Technical marker that the row has been classified. |
| `is_reconciled` | Is Reconciled | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | True when license reconciliation has processed the row. It does not mean licensed. |
| `last_scanned` | Last scanned | glide_date |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Last day the software was seen. An old date can mean it is gone. |
| `last_used` | Last used | glide_date |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Last day the software was used. Empty often means usage is not measured. |
| `license_metric_result` | License metric result | reference | `samp_license_metric_result` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | License calculation result that this row feeds into. |
| `lifecycle` | Installs associated to lifecycle (Deprecated) | reference | `sam_sw_product_lifecycle_report` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Deprecated link to a product life cycle report. |
| `norm_product` | Normalized Product | reference | `samp_sw_product` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Product after name cleanup. Best column for grouping by product. |
| `norm_publisher` | Normalized Publisher | reference | `core_company` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Publisher after name cleanup. Prefer it over the text column publisher. |
| `normalized_display_name` | Normalized display name | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Cleaned-up product name as text. |
| `omit_from_suites` | Omit from suites | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | True when this row must not be counted as part of a suite. |
| `primary_install` | Primary install | reference | `cmdb_sam_sw_install` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | For a duplicate row, the installation that is counted instead. |
| `primary_key` | Primary key | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Technical key used to match rows. |
| `prod_id` | Prod id | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Product ID from the manufacturer. The docs call it deprecated and empty. |
| `product_result` | Product result | reference | `samp_product_result` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Reconciliation result for the product. |
| `publisher` | Publisher | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Publisher name as discovered, as text. |
| `reconciliation_state` | Reconciliation state | integer |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Technical number for the reconciliation status. The export has no labels for it. |
| `revision` | Revision | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Software revision. The docs call it deprecated and empty. |
| `sccm_group_id` | Sccm group ID | string |  | instance, plugin: [Service Graph Connector for Microsoft SCCM](../plugins/service-graph-connectors.md) | Technical group ID from Microsoft SCCM. |
| `sccm_timestamp` | SCCM TimeStamp | glide_date_time |  | instance, plugin: [Service Graph Connector for Microsoft SCCM](../plugins/service-graph-connectors.md) | Time stamp delivered by Microsoft SCCM. |
| `serial_number` | ISO serial number | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | ISO number of the software. Not the serial number of the device. |
| `software_model` | Minimum viable software model | reference | `cmdb_software_product_model` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Lowest software model that fits this installation. Can be matched with software_model on alm_license. |
| `software_model_result` | Software model result | reference | `samp_software_model_result` | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Reconciliation result for the software model. |
| `software_model_source` | Software model source | string (choice) |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | How the software model was set: by the calculator or by automatic creation. |
| `uninstall_string` | Uninstall string | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Technical command or key for uninstalling the software. |
| `unlicensed_install` | Unlicensed install | boolean |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | True when the installation is marked as having no license. Only as fresh as the last reconciliation. |
| `version` | Version | string |  | instance, plugin: [Software Asset Management Core](../plugins/software-asset-management.md) | Version as discovered. |

## Inherited columns available on `cmdb_sam_sw_install`

These come from parent classes (or are platform system fields) and can be queried directly on `cmdb_sam_sw_install`.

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

### Choice values for `cmdb_sam_sw_install.cloud_host_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `shared` | Shared |
| `dedicated` | Dedicated |

### Choice values for `cmdb_sam_sw_install.cloud_license_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `BYOL` | BYOL |
| `License Included` | License Included |

### Choice values for `cmdb_sam_sw_install.cloud_license_type_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `sn_discovery` | SN Discovery |
| `manual_tags` | Manual Tags |
| `cloud_insights` | Cloud Insights |
| `third_party_integration` | Third Party Integration |
| `defaulted_in_recon` | Defaulted In Recon |

### Choice values for `cmdb_sam_sw_install.cloud_provider`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `cmdb_ci_azure_datacenter` | Azure Datacenter |
| `cmdb_ci_aws_datacenter` | AWS Datacenter |
| `cmdb_ci_google_datacenter` | Google Datacenter |

### Choice values for `cmdb_sam_sw_install.cloud_service_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `iaas` | IaaS |
| `paas` | PaaS |

### Choice values for `cmdb_sam_sw_install.software_model_source`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `calculator` | Calculator |
| `automatic_smr_creation` | Automatic SMR creation |

## Outgoing references from `cmdb_sam_sw_install` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `discovery_model` | `cmdb_sam_sw_discovery_model` | `discovery_model.?` |
| `entitlement` | `alm_entitlement` | `entitlement.display_name` |
| `inferred_suite` | `cmdb_software_product_model` | `inferred_suite.display_name` |
| `inferred_suite_product` | `samp_sw_product` | `inferred_suite_product.?` |
| `installed_on` | `cmdb_ci` | `installed_on.name` |
| `license_metric_result` | `samp_license_metric_result` | `license_metric_result.?` |
| `lifecycle` | `sam_sw_product_lifecycle_report` | `lifecycle.?` |
| `norm_product` | `samp_sw_product` | `norm_product.?` |
| `norm_publisher` | `core_company` | `norm_publisher.name` |
| `primary_install` | `cmdb_sam_sw_install` | `primary_install.display_name` |
| `product_result` | `samp_product_result` | `product_result.?` |
| `software_model` | `cmdb_software_product_model` | `software_model.display_name` |
| `software_model_result` | `samp_software_model_result` | `software_model_result.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `cmdb_sam_sw_install` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_ci_appl` | `software_install` | `cmdb_sam_sw_install` |
| `cmdb_ci_hardware` | `os_install` | `cmdb_sam_sw_install` |
| `cmdb_sam_sw_install` | `primary_install` | `cmdb_sam_sw_install` |
| `sn_vul_vulnerable_item` | `installation` | `cmdb_sam_sw_install` |

## Related tables and join paths

- `cmdb_ci` — via cmdb_sam_sw_install.installed_on -> cmdb_ci. Device
- `cmdb_software_product_model` — via cmdb_sam_sw_install.software_model -> cmdb_software_product_model. Model shared with the entitlement
- `cmdb_sam_sw_discovery_model` — via cmdb_sam_sw_install.discovery_model -> cmdb_sam_sw_discovery_model. Normalized product data
- `sys_user` — via cmdb_sam_sw_install.assigned_to -> sys_user. User of the device
- `core_company` — via cmdb_sam_sw_install.norm_publisher -> core_company. Publisher
- `alm_license` — via alm_license.software_model -> cmdb_software_product_model. Licenses owned for the same model

## Notes for models

- Count active = true to leave out duplicates. The default is false, so first check that duplicate processing has run (deduplicated); if not, active may not be reliable (inferred).
- Group by norm_product and norm_publisher. The raw columns display_name and publisher can have many spellings.
- Filter on last_scanned as well. Rows can remain for software that is no longer there (inferred).
- Compare with licenses through software_model, which alm_license also has. Rows with no software_model drop out of that join, so report how many there are.
- Counting rows is right only for licenses per installation. For licenses per user, core or processor use license_metric_result.
- Several rows can belong to one suite (inferred_suite) and need only one license.
- unlicensed_install can disagree with the compliance status. The docs say that some enterprise agreements count as compliant even with unlicensed installations.
- When Software Asset Management is installed, software is stored here and not in cmdb_software_instance.
- Software used in a browser (SaaS) is not installed and may be missing here (inferred).
- The checked instance has 1345 rows.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/software-installation-fields.html
- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/software-entitlement-fields.html
- https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-computer.html
