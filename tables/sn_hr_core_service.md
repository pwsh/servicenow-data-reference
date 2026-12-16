---
table: sn_hr_core_service
label: "HR Service"
extends: sys_metadata
ancestors: [sys_metadata]
group: hr
display_field: null
release: brazil
kind: table
availability: plugin (Human Resources: Core)
sources:
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-service-configuration.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-centers-of-excellence-coes.html
---

# HR Service [`sn_hr_core_service`]

> **Plugin table:** created by the **[Human Resources: Core](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** A service HR offers, such as direct deposit setup or an employment letter. It sets the case table, template and process for each request.

- Table name: `sn_hr_core_service`  |  Label: HR Service  |  Release: Brazil
- Class chain: `sn_hr_core_service` → `sys_metadata`
- Display field: `None` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_core_service`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active` | Active | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if the service can be used for new cases. |
| `approval_options` | Approvers | glide_list | `sn_hr_core_service_approval_option` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | User fields on the case whose people have to approve. |
| `auto_close_case` | Automatically close case | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if the case closes by itself. |
| `auto_close_offset` | Close offset | integer |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Delay before the case closes by itself. The unit was not checked. |
| `badge` | Badge | reference | `sn_hr_core_badge` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Label shown with the service. |
| `case_creation_service_config` | Case creation service config | reference | `sn_hr_core_config_case_creation_service` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Settings of the form for creating a case. |
| `case_options` | Case options | glide_list | `sn_hr_core_service_option` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Options switched on for cases of this service. |
| `close_when` | Close when | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Whether all to-dos or only the mandatory ones must be done before the case closes. |
| `description` | Description | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | What the service is for. |
| `flow` | Flow | reference | `sys_hub_flow` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Flow that handles the case, when fulfillment_type is flow. |
| `fulfillment_instructions` | Fulfillment instructions | translated_html |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Instructions copied to the case for the agent. |
| `fulfillment_type` | Fulfillment type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | How cases are handled: by hand, flow, workflow, service activities, lifecycle event or advanced. |
| `header_config_opened_for` | Opened for / Approver view | reference | `sn_hr_core_config_case` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Case view for the opened_for person and approvers. |
| `header_config_subject_person` | Subject person / Task assignee view | reference | `sn_hr_core_config_case` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Case view for the subject person and task assignees. |
| `hr_criteria` | HR criteria | glide_list | `sn_hr_core_criteria` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Who can use the service. |
| `le_type` | Lifecycle event type | reference | `sn_hr_le_type` | instance, plugin: [Human Resources: Lifecycle Events](../plugins/hr-service-delivery.md) | Lifecycle event started by this service. |
| `name` | HR service name | translated_text |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Name of the service. Use it as the label of a case type. |
| `producer` | Record producer | reference | `sc_cat_item_producer` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Catalog form employees use to request the service. |
| `service_table` | Service table | table_name |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Case table (COE) in which the case is created. |
| `service_table_fields` | Service table fields | field_list |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Columns of the case table shown for this service. |
| `subject_person_access` | Show case to subject person | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if the subject person can see the case. |
| `subject_person_related_lists` | Subject person related lists | glide_list | `sys_relationship` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Lists the subject person can see. |
| `template` | Template | reference | `sn_hr_core_template` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Case template applied to new cases. |
| `topic_detail` | Topic detail | reference | `sn_hr_core_topic_detail` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Topic detail the service belongs to. |
| `value` | Value | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Internal name of the service. It does not change with the language. |
| `workflow_detail` | Workflow | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Workflow that handles the case, when fulfillment_type is workflow. |

## Inherited columns available on `sn_hr_core_service`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_core_service`.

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

### Choice values for `sn_hr_core_service.close_when`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `all` | All to-dos are complete |
| `mandatory` | Mandatory to-dos are complete |

### Choice values for `sn_hr_core_service.fulfillment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `simple` | Manual |
| `service_activity` | Service Activity |
| `workflow` | Workflow |
| `lifecycle_event` | Lifecycle Event |
| `custom` | Advanced |
| `flow` | Flow |

## Outgoing references from `sn_hr_core_service` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `approval_options` | `sn_hr_core_service_approval_option` | comma-separated sys_ids; split then join |
| `badge` | `sn_hr_core_badge` | `badge.?` |
| `case_creation_service_config` | `sn_hr_core_config_case_creation_service` | `case_creation_service_config.?` |
| `case_options` | `sn_hr_core_service_option` | comma-separated sys_ids; split then join |
| `flow` | `sys_hub_flow` | `flow.?` |
| `header_config_opened_for` | `sn_hr_core_config_case` | `header_config_opened_for.?` |
| `header_config_subject_person` | `sn_hr_core_config_case` | `header_config_subject_person.?` |
| `hr_criteria` | `sn_hr_core_criteria` | comma-separated sys_ids; split then join |
| `le_type` | `sn_hr_le_type` | `le_type.?` |
| `producer` | `sc_cat_item_producer` | `producer.name` |
| `subject_person_related_lists` | `sys_relationship` | comma-separated sys_ids; split then join |
| `template` | `sn_hr_core_template` | `template.?` |
| `topic_detail` | `sn_hr_core_topic_detail` | `topic_detail.name` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_hr_core_service` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_core_case` | `hr_service` | `sn_hr_core_service` |
| `sn_hr_core_case` | `predicted_hr_service` | `sn_hr_core_service` |
| `sn_hr_core_task` | `hr_service` | `sn_hr_core_service` |

## Related tables and join paths

- `sn_hr_core_case` — via sn_hr_core_case.hr_service -> sn_hr_core_service. Cases of the service
- `sn_hr_core_topic_detail` — via sn_hr_core_service.topic_detail -> sn_hr_core_topic_detail. Categorisation
- `sc_cat_item_producer` — via sn_hr_core_service.producer -> sc_cat_item_producer. Form for employees

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Core plugin.
- This is configuration, not a CMDB service. It is unrelated to cmdb_ci_service.
- The catalog category that employees see is separate from topic_category and topic_detail.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-service-configuration.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-centers-of-excellence-coes.html
