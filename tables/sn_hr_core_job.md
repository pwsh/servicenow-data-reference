---
table: sn_hr_core_job
label: "Job"
extends: null
ancestors: []
group: hr
display_field: position
release: brazil
kind: table
availability: plugin (Human Resources: Core)
sources:
---

# Job [`sn_hr_core_job`]

> **Plugin table:** created by the **[Human Resources: Core](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** A job a person holds or held. It lets one person have several jobs, each with its own manager, department and dates.

- Table name: `sn_hr_core_job`  |  Label: Job  |  Release: Brazil
- Class chain: `sn_hr_core_job`
- Display field: `position` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_core_job`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `business_title` | Business title | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Job title used in the company. |
| `correlation_id` | Correlation ID | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Key of the job in the outside HR system. |
| `department` | Department | reference | `cmn_department` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Department of the job. |
| `employment_type` | Employment type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Full time, part time, contractor, contingent or temporary. |
| `hr_profile` | HR profile | reference | `sn_hr_core_profile` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | HR profile of the person. |
| `job_active` | Job active | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True while the person holds the job. |
| `job_code` | Job code | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Code of the job. |
| `job_end_date` | Job end date | glide_date |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Last day in the job. |
| `job_start_date` | Job start date | glide_date |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | First day in the job. |
| `location` | Location | reference | `cmn_location` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Work location. |
| `location_type` | Location type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Office based, remote or hot desk. |
| `manager` | Manager | reference | `sys_user` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Manager for this job. Can differ from sys_user.manager when a person has several jobs. |
| `notice_period` | Notice period | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Notice period for leaving. |
| `offboard_type` | Offboard type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Why the job ended. |
| `position` | Position | reference | `sn_hr_core_position` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Position that goes with the job. |
| `position_code` | Position code | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Code of the position. |
| `primary` | Primary | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True for the person's main job. |
| `probation_end_date` | Probation end date | glide_date |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | End of the probation period. |
| `probation_period` | Probation period | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Length of the probation period. |
| `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | instance, plugin: [Enterprise Service Management Integrations Framework](../plugins/hr-service-delivery.md) | Outside system, when the job came through the integration framework. |
| `source` | Source | reference | `sn_hr_integrations_source` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | HR integration that supplied the job. |
| `user` | User | reference | `sys_user` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | The person's user record. |
| `work_email` | Work email | email |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Work email address for this job. |
| `work_mobile` | Work mobile phone | phone_number_e164 |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Work mobile number for this job. |
| `work_phone` | Work phone | phone_number_e164 |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Work phone number for this job. |

## Inherited columns available on `sn_hr_core_job`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_core_job`.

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

### Choice values for `sn_hr_core_job.employment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `full_time_employee` | Full Time Employee |
| `part_time_employee` | Part Time Employee |
| `temporary_employee` | Temporary Employee |
| `contingent` | Contingent |
| `contractor` | Contractor |

### Choice values for `sn_hr_core_job.location_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `hot_desk` | Hot desk |
| `office_based` | Office based |
| `remote` | Remote |

### Choice values for `sn_hr_core_job.offboard_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `voluntary_termination` | Voluntary termination |
| `involuntary_termination` | Involuntary termination |
| `immediate_involuntary_termination` | Immediate involuntary termination |
| `retirement` | Retirement |

## Outgoing references from `sn_hr_core_job` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `department` | `cmn_department` | `department.name` |
| `hr_profile` | `sn_hr_core_profile` | `hr_profile.user` |
| `location` | `cmn_location` | `location.name` |
| `manager` | `sys_user` | `manager.name` |
| `position` | `sn_hr_core_position` | `position.position` |
| `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source.?` |
| `source` | `sn_hr_integrations_source` | `source.?` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_hr_core_job` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_core_case` | `subject_person_job` | `sn_hr_core_job` |
| `sn_hr_core_profile` | `primary_job` | `sn_hr_core_job` |

## Related tables and join paths

- `sn_hr_core_profile` — via sn_hr_core_job.hr_profile -> sn_hr_core_profile. The person's profile
- `sys_user` — via sn_hr_core_job.user -> sys_user. The person

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Core plugin.
- The checked instance has no rows. Some organisations may only fill sn_hr_core_profile, so check for data first.
- For the current job use job_active = true, and primary = true if a person has several.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

