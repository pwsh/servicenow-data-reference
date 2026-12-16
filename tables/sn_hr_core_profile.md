---
table: sn_hr_core_profile
label: "HR Profile"
extends: null
ancestors: []
group: hr
display_field: user
release: brazil
kind: table
availability: plugin (Human Resources: Core)
sources:
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/c_HRProfileRecords.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/c_HRProfileSecurity.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-profile-encrypted-fields.html
  - https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/t_GenHRProfile.html
---

# HR Profile [`sn_hr_core_profile`]

> **Plugin table:** created by the **[Human Resources: Core](../plugins/hr-service-delivery.md)** plugin; not on a base instance.

**TL;DR:** Confidential employment record of a person: contract, position, personal contact data and end of employment. There is normally one per user.

- Table name: `sn_hr_core_profile`  |  Label: HR Profile  |  Release: Brazil
- Class chain: `sn_hr_core_profile`
- Display field: `user` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_hr_core_profile`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `address` | Home address | multi_two_lines |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Home address. Personal data. |
| `city` | Home city | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Home city. Personal data. |
| `contingent` | Contingent | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True for a contingent worker. |
| `correlation_id` | Correlation ID | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Key of the person in the outside HR system. |
| `country` | Home country | reference | `core_country` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Home country, not the work location. |
| `country_of_birth` | Country of birth | reference | `core_country` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Country of birth. Sensitive. |
| `date_of_birth` | Date of birth | glide_date |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Date of birth. Sensitive. |
| `eligible_for_rehire` | Eligible for rehire | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Whether the person may be hired again. |
| `employee_number` | Employee number | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Employee number from HR. sys_user.employee_number exists as well. |
| `employment_end_date` | Employment end date | glide_date |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Last day of employment. Empty for current employees. |
| `employment_start_date` | Employment start date | glide_date |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | First day of employment. |
| `employment_type` | Employment type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Full time, part time, contractor, contingent or temporary. |
| `ethnicity` | Ethnicity | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Ethnicity. Sensitive. |
| `external` | External | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | False for a user of this instance, true for a user of another connected instance. |
| `home_phone` | Home phone | phone_number_e164 |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Private phone number. |
| `im_name` | IM name | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Name in the chat service. |
| `im_service` | IM service | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Chat service the name belongs to. |
| `integration_user_id` | Integration user ID | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | User ID in the integrated HR system. |
| `leave_status` | Leave status | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Whether the person is on leave. Can be sensitive. |
| `legal_first_name` | Legal first name | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | First name in official documents, which can differ from the name used at work. |
| `legal_hold` | Legal hold | boolean |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | True if records of this person must be kept for legal reasons. |
| `location` | Office location | reference | `cmn_location` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Office the person belongs to. |
| `location_type` | Location type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Office based, remote or hot desk. |
| `marital_status` | Marital status | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Marital status. Sensitive. |
| `mobile_phone` | Personal mobile phone | phone_number_e164 |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Private mobile number. |
| `national_tax_id_country` | National tax ID country | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Country that issued the tax ID. |
| `national_tax_id_encrypted` | National tax ID (encrypted) | password2 |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Encrypted tax ID. Never export it. |
| `national_tax_id_type` | National tax ID type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Kind of tax ID: ITIN, SSN or TIN. |
| `nationality` | Nationality | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Nationality. Sensitive. |
| `notice_period` | Notice period | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Notice period for leaving. |
| `number` | Number | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Number of the profile. |
| `offboard_type` | Offboard type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Why employment ended, such as retirement or voluntary termination. |
| `office_number` | Office number | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Office or room number. |
| `pay_through_date` | Pay through date | glide_date |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Last day the person is paid for. |
| `personal_email` | Personal email | email |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Private email address. |
| `place_of_birth` | Place of birth | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Place of birth. Sensitive. |
| `position` | Position | reference | `sn_hr_core_position` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Position the person holds. |
| `position_code` | Position code | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Code of the position. |
| `position_type` | Position type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Regular, temporary, contractor, trainee and so on. |
| `primary_job` | Primary job | reference | `sn_hr_core_job` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Main job, when a person has several. |
| `probation_end_date` | Probation end date | glide_date |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | End of the probation period. |
| `probation_period` | Probation period | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Length of the probation period. |
| `regrettable` | Regrettable | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Whether losing this person is seen as a loss. |
| `resignation_date` | Resignation date | glide_date |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Date the person resigned. |
| `sn_hr_integr_fw_source` | Integration framework source | reference | `sn_hr_integr_fw_source` | instance, plugin: [Enterprise Service Management Integrations Framework](../plugins/hr-service-delivery.md) | Outside system, when the profile came through the integration framework. |
| `source` | Source | reference | `sn_hr_integrations_source` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | HR integration that supplied the profile. |
| `state` | Home state / province | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Home state or province. Not a record status. |
| `termination_primary_reason` | Termination primary reason | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Main reason employment ended. |
| `termination_secondary_reason` | Termination secondary reason | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Second reason employment ended. |
| `time_type` | Time type | string (choice) |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Full time or part time. |
| `transaction_log` | Transaction log | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Technical log text of the HR integration. |
| `user` | User | reference | `sys_user` | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | The person's user record. Join on this column. |
| `work_mobile` | Work mobile phone | phone_number_e164 |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Work mobile number. |
| `work_phone` | Work phone | phone_number_e164 |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Work phone number. |
| `zip` | Home zip / postal code | string |  | instance, plugin: [Human Resources: Core](../plugins/hr-service-delivery.md) | Home postal code. |

## Inherited columns available on `sn_hr_core_profile`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_hr_core_profile`.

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

### Choice values for `sn_hr_core_profile.eligible_for_rehire`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `sn_hr_core_profile.employment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `full_time_employee` | Full Time Employee |
| `part_time_employee` | Part Time Employee |
| `temporary_employee` | Temporary Employee |
| `contingent` | Contingent |
| `contractor` | Contractor |

### Choice values for `sn_hr_core_profile.leave_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `not_on_leave` | Not on Leave |
| `requested` | Requested |
| `approved` | Approved |
| `on_leave` | On Leave |

### Choice values for `sn_hr_core_profile.location_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `hot_desk` | Hot desk |
| `office_based` | Office based |
| `remote` | Remote |

### Choice values for `sn_hr_core_profile.marital_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `single` | Single |
| `married` | Married |
| `divorced` | Divorced |
| `separated` | Separated |

### Choice values for `sn_hr_core_profile.national_tax_id_country`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Belgium` | Belgium |
| `Canada` | Canada |
| `France` | France |
| `Germany` | Germany |
| `Italy` | Italy |
| `Japan` | Japan |
| `Mexico` | Mexico |
| `USA` | USA |
| `United Kingdom` | United Kingdom |

### Choice values for `sn_hr_core_profile.national_tax_id_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `itin` | ITIN |
| `ssn` | SSN |
| `tin` | TIN |

### Choice values for `sn_hr_core_profile.offboard_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `voluntary_termination` | Voluntary termination |
| `involuntary_termination` | Involuntary termination |
| `immediate_involuntary_termination` | Immediate involuntary termination |
| `retirement` | Retirement |

### Choice values for `sn_hr_core_profile.position_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `casual` | Casual |
| `consultant` | Consultant |
| `contractor` | Contractor |
| `expatriate` | Expatriate |
| `fixed_term_contract_(fixed_term)` | Fixed Term Contract (Fixed Term) |
| `regular` | Regular |
| `seasonal` | Seasonal |
| `temporary` | Temporary |
| `trainee_(trainee)` | Trainee (Trainee) |
| `vendor` | Vendor |

### Choice values for `sn_hr_core_profile.regrettable`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

### Choice values for `sn_hr_core_profile.time_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `full_time` | Full time |
| `part_time` | Part time |
| `not_specified` | Not specified |

## Outgoing references from `sn_hr_core_profile` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `country` | `core_country` | `country.?` |
| `country_of_birth` | `core_country` | `country_of_birth.?` |
| `location` | `cmn_location` | `location.name` |
| `position` | `sn_hr_core_position` | `position.position` |
| `primary_job` | `sn_hr_core_job` | `primary_job.position` |
| `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source` | `sn_hr_integr_fw_source.?` |
| `source` | `sn_hr_integrations_source` | `source.?` |
| `user` | `sys_user` | `user.name` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_hr_core_profile` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_hr_core_case` | `hr_profile` | `sn_hr_core_profile` |
| `sn_hr_core_case` | `subject_person_hr_profile` | `sn_hr_core_profile` |
| `sn_hr_core_job` | `hr_profile` | `sn_hr_core_profile` |

## Related tables and join paths

- `sys_user` — via sn_hr_core_profile.user -> sys_user. The person
- `sn_hr_core_position` — via sn_hr_core_profile.position -> sn_hr_core_position. Position
- `sn_hr_core_job` — via sn_hr_core_profile.primary_job -> sn_hr_core_job. Main job
- `sn_hr_core_case` — via sn_hr_core_case.subject_person_hr_profile -> sn_hr_core_profile. HR cases

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Human Resources: Core plugin.
- Join to sys_user with user. Name, work email, department, manager and cost center are on sys_user, so most organisation reports do not need this table.
- state is the home state or province, not a record status. Tell current from former employees with employment_end_date, or with sys_user.active.
- Do not copy date of birth, tax ID, ethnicity, marital status, nationality, home address or private contact data into a reporting database without a clear need.
- One profile per user is usual, but the dictionary does not enforce it (inferred).
- HR data is confidential. According to the docs, even a system administrator without an HR role sees only part of it, so an export can lack rows or values. Check who may see a report before you build it.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/c_HRProfileRecords.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/c_HRProfileSecurity.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/hr-profile-encrypted-fields.html
- https://www.servicenow.com/docs/r/employee-service-management/hr-service-delivery/t_GenHRProfile.html
