---
table: alm_entitlement
label: "License Entitlement"
extends: null
ancestors: []
group: asset
display_field: display_name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/software-entitlement-fields.html
---

# License Entitlement [`alm_entitlement`]

**TL;DR:** License rights given to one person or one device, taken from a software entitlement in alm_license. Use it to see who holds licenses, not how many were bought.

- Table name: `alm_entitlement`  |  Label: License Entitlement  |  Release: Brazil
- Class chain: `alm_entitlement`
- Display field: `display_name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `alm_entitlement`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `allocated_to` | Allocated to | reference | `cmdb_ci` | instance | Device that holds these rights. Filled on device allocations. |
| `assigned_to` | Assigned to | reference | `sys_user` | instance | Person who holds these rights. Filled on user allocations. |
| `cached` | Cached | boolean |  | instance | Technical marker used by license counting. Ignore it in reports. |
| `display_name` | Display name | string |  | instance | Name of the allocation as shown in lists. |
| `license_key` | License key | reference | `samp_sw_license_key` | instance | License key given to this person or device. |
| `licensed_by` | Entitlement | reference | `alm_license` | instance | Software entitlement that supplies the rights. Join to alm_license for model, cost and dates. |
| `quantity` | Quantity | integer |  | instance | Rights given to this person or device. Sum this instead of counting rows. |

## Inherited columns available on `alm_entitlement`

These come from parent classes (or are platform system fields) and can be queried directly on `alm_entitlement`.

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

## Outgoing references from `alm_entitlement` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `allocated_to` | `cmdb_ci` | `allocated_to.name` |
| `assigned_to` | `sys_user` | `assigned_to.name` |
| `license_key` | `samp_sw_license_key` | `license_key.?` |
| `licensed_by` | `alm_license` | `licensed_by.display_name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `alm_entitlement` or its parents)

| From table | Column | Points at |
|---|---|---|
| `cmdb_sam_sw_install` | `entitlement` | `alm_entitlement` |

## Related tables and join paths

- `alm_license` — via alm_entitlement.licensed_by -> alm_license. Purchased rights, cost and dates
- `sys_user` — via alm_entitlement.assigned_to -> sys_user. Person with the right
- `cmdb_ci` — via alm_entitlement.allocated_to -> cmdb_ci. Device with the right
- `cmdb_sam_sw_install` — via cmdb_sam_sw_install.entitlement -> alm_entitlement. Old link, empty according to the docs

## Notes for models

- The names are confusing: this table (License Entitlement) holds allocations. Purchased rights are in alm_license (Software Entitlement).
- Child tables: alm_entitlement_user for people (433 rows here) and alm_entitlement_asset for devices (202 rows here). Together they make up the 635 rows of this table.
- Licenses owned against installed: sum alm_license.rights per software_model, and count cmdb_sam_sw_install rows with active = true for the same software_model.
- That comparison is only a first look. It ignores the license metric (core, processor, user), suites, upgrade and downgrade rights, unlimited agreements and cloud licenses.
- For a compliance answer use the reconciliation result in alm_license.license_metric_result.
- Purchased rights can exist without any allocation, so a missing row here does not mean that the license is unused.
- An allocation does not prove use. Compare with last_used on the installation.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-asset-management/software-asset-management/software-entitlement-fields.html
