---
table: sn_hr_core_topic_detail
label: "Topic Detail"
extends: sys_metadata
ancestors: [sys_metadata]
group: hr
display_field: name
release: brazil
kind: table
availability: plugin (Human Resources: Core)
sources:
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-centers-of-excellence-coes.html
---

# Topic Detail [`sn_hr_core_topic_detail`]

> **Plugin table:** created by the **[Human Resources: Core](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** Second level of the HR categorisation. Each topic detail belongs to a topic category and groups HR services.

- Table name: `sn_hr_core_topic_detail`  |  Label: Topic Detail  |  Release: Brazil
- Class chain: `sn_hr_core_topic_detail` → `sys_metadata`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_core_topic_detail`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if it can be used. |
| `name` | Name | translated_text |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Name of the topic detail. |
| `topic_category` | Topic category | reference | `sn_hr_core_topic_category` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Topic category above it. |

## Inherited columns available on `sn_hr_core_topic_detail`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_core_topic_detail`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_name` | string |  | `sys_metadata` |
| `sys_package` | reference | `sys_package` | `sys_metadata` |
| `sys_policy` | string |  | `sys_metadata` |
| `sys_scope` | reference | `sys_scope` | `sys_metadata` |
| `sys_update_name` | string |  | `sys_metadata` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `sn_hr_core_topic_detail` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `topic_category` | `sn_hr_core_topic_category` | `topic_category.name` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_hr_core_topic_detail` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_core_case` | `topic_detail` | `sn_hr_core_topic_detail` |
| `sn_hr_core_service` | `topic_detail` | `sn_hr_core_topic_detail` |

## Related tables and join paths

- `sn_hr_core_topic_category` — via sn_hr_core_topic_detail.topic_category -> sn_hr_core_topic_category. Level above
- `sn_hr_core_service` — via sn_hr_core_service.topic_detail -> sn_hr_core_topic_detail. Services below

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Core plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-centers-of-excellence-coes.html
