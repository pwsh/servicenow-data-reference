---
table: sys_metadata
label: "Application File"
extends: null
ancestors: []
group: platform
display_field: null
release: brazil
kind: table
sources:
---

# Application File [`sys_metadata`]

**TL;DR:** Parent class found on the instance export (no docs page curated). It sits between the classes in this reference; its columns are inherited by every subclass.

- Table name: `sys_metadata`  |  Label: Application File  |  Release: Brazil
- Class chain: `sys_metadata`
- Display field: `None` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `asmt_metric`, `asmt_metric_type`, `change_risk_asmt`, `business_calendar`, `cmn_schedule`, `cmdb_model_category`, `cmdb_rel_type`, `cmn_skill`, `contract_sla`, `pa_aggregates`, `pa_breakdowns`, `pa_cubes`, `pa_dimensions`, `pa_indicator_breakdowns`, `pa_indicators_definition`, `pa_indicators`, `pa_target_values`, `pa_targets`, `sc_cat_item`, `sc_cat_item_guide`, `sc_cat_item_producer`, `std_change_record_producer`, `sn_bcm_recovery_tier`, `sn_bcm_timeframe`, `sn_bia_template`, `sn_hr_core_service`, `sn_hr_core_topic_category`, `sn_hr_core_topic_detail`, `sys_db_object`, `sys_dictionary`, `sys_documentation`, `sys_user_role`, `sysrule`, `sysrule_assignment`

## Columns defined on `sys_metadata`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `sys_name` | Display name | string |  | instance |  |
| `sys_package` | Package | reference | `sys_package` | instance |  |
| `sys_policy` | Protection policy | string (choice) |  | instance |  |
| `sys_scope` | Application | reference | `sys_scope` | instance |  |
| `sys_update_name` | Update name | string |  | instance |  |

## Inherited columns available on `sys_metadata`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_metadata`.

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

### Choice values for `sys_metadata.sys_policy`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `read` | Read-only |
| `protected` | Protected |

## Outgoing references from `sys_metadata` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

