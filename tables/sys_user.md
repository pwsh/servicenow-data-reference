---
table: sys_user
label: "User"
extends: null
ancestors: []
group: people
display_field: name
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/platform-administration/user-administration/user.html
---

# User [`sys_user`]

**TL;DR:** One row per person or service account that can sign in to or be referenced on the instance. Nearly every assigned-to, caller, opened-by or manager field in the platform points here.

- Table name: `sys_user`  |  Label: User  |  Release: Brazil
- Class chain: `sys_user`
- Display field: `name` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sys_user`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `user_name` | User ID | string |  | crosscheck | Unique login identifier; not the display name. |
| `first_name` | First name | string |  | crosscheck | Given name. |
| `middle_name` | Middle name | string |  | crosscheck | Middle name. |
| `last_name` | Last name | string |  | crosscheck | Family name. |
| `name` | Name | string |  | crosscheck | Full display name; the record display value. |
| `email` | Email | email |  | crosscheck | Primary email address, used for notifications. |
| `employee_number` | Employee ID | string |  | crosscheck | Organisation-assigned employee identifier; good key for HR matching. |
| `title` | Title | string |  | crosscheck | Job title. |
| `manager` | Manager | reference | `sys_user` | crosscheck | Person this user reports to. |
| `department` | Department | reference | `cmn_department` | crosscheck | Department the user belongs to. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | crosscheck | Cost center charged for this user. |
| `company` | Company | reference | `core_company` | crosscheck | Company the user works for. |
| `location` | Location | reference | `cmn_location` | crosscheck | Primary location of the user. |
| `building` | Building | reference | `cmn_building` | crosscheck | Building the user sits in. |
| `active` | Active | boolean |  | crosscheck | False means the account is deactivated and normally cannot sign in. |
| `locked_out` | Locked out | boolean |  | documented | True when the account is locked, for example after repeated failed logins. |
| `failed_attempts` | Failed login attempts | integer |  | documented | Counter of failed sign-ins. |
| `last_login` | Last login | glide_date |  | documented | Date of the latest sign-in. |
| `last_login_time` | Last login time | glide_date_time |  | documented | Timestamp of the latest sign-in. |
| `phone` | Business phone | phone_number_e164 |  | crosscheck | Business phone number. |
| `mobile_phone` | Mobile phone | phone_number_e164 |  | crosscheck | Mobile phone number. |
| `home_phone` | Home phone | phone_number_e164 |  | crosscheck | Private phone number. |
| `vip` | VIP | boolean |  | crosscheck | Flags a user whose records get priority handling. |
| `source` | Source | string |  | crosscheck | Free-form origin marker, for example the directory or import the account came from. |
| `ldap_server` | LDAP server | reference | `ldap_server_config` | crosscheck | LDAP server the account was synchronised from, if any. Target table name is inferred. |
| `sso_source` | SSO source | string |  | crosscheck | Single sign-on source marker. |
| `time_zone` | Time zone | string |  | documented | Time zone used to render the user date/time values. |
| `date_format` | Date format | string |  | documented | Preferred date display format. |
| `time_format` | Time format | string |  | documented | Preferred time display format. |
| `preferred_language` | Language | string |  | crosscheck | Language code for the UI and translated content. Relevant for localization. |
| `country` | Country | string |  | crosscheck | Country of the address. |
| `city` | City | string |  | crosscheck | City. |
| `state` | State / Province | string |  | crosscheck | State or province. |
| `street` | Street | string |  | crosscheck | Street address. |
| `zip` | Zip / Postal code | string |  | crosscheck | Postal code. |
| `gender` | Gender | string (choice) |  | crosscheck | Gender value when captured. |
| `schedule` | Schedule | reference | `cmn_schedule` | crosscheck | Working schedule of the user. |
| `roles` | Roles | string |  | crosscheck | Denormalised comma-separated cache of role names; use sys_user_has_role for real queries. |
| `password_needs_reset` | Password needs reset | boolean |  | crosscheck | Forces a password change at next login. |
| `web_service_access_only` | Web service access only | boolean |  | crosscheck | Account may call APIs but not use the UI. |
| `internal_integration_user` | Internal Integration User | boolean |  | crosscheck | Marks a non-person integration account. |
| `user_password` | Password | password |  | crosscheck | Stored credential for local accounts; not readable. |
| `calendar_integration` | Calendar integration | integer (choice) |  | crosscheck | Choice-based calendar integration setting; values not sourced. |
| `notification` | Notification | integer (choice) |  | crosscheck | Choice-based notification setting; values not sourced. |
| `introduction` | Introduction | string |  | crosscheck | Free-text introduction. |
| `photo` | Photo | user_image |  | crosscheck | Profile picture. |

## Inherited columns available on `sys_user`

These come from parent classes (or are platform system fields) and can be queried directly on `sys_user`.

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

## Outgoing references from `sys_user` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `manager` | `sys_user` | `manager.name` |
| `department` | `cmn_department` | `department.name` |
| `cost_center` | `cmn_cost_center` | `cost_center.name` |
| `company` | `core_company` | `company.name` |
| `location` | `cmn_location` | `location.name` |
| `building` | `cmn_building` | `building.?` |
| `ldap_server` | `ldap_server_config` | `ldap_server.?` |
| `schedule` | `cmn_schedule` | `schedule.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_user` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `assigned_to` | `sys_user` |
| `alm_asset` | `managed_by` | `sys_user` |
| `alm_asset` | `owned_by` | `sys_user` |
| `alm_asset` | `reserved_for` | `sys_user` |
| `alm_asset` | `supported_by` | `sys_user` |
| `business_unit` | `bu_head` | `sys_user` |
| `change_request` | `requested_by` | `sys_user` |
| `cmdb_ci` | `assigned_to` | `sys_user` |
| `cmdb_ci` | `managed_by` | `sys_user` |
| `cmdb_ci` | `owned_by` | `sys_user` |
| `cmdb_ci` | `supported_by` | `sys_user` |
| `cmdb_model` | `owner` | `sys_user` |
| `cmn_cost_center` | `manager` | `sys_user` |
| `cmn_department` | `dept_head` | `sys_user` |
| `cmn_department` | `primary_contact` | `sys_user` |
| `cmn_location` | `contact` | `sys_user` |
| `core_company` | `contact` | `sys_user` |
| `incident` | `caller_id` | `sys_user` |
| `incident` | `reopened_by` | `sys_user` |
| `incident` | `resolved_by` | `sys_user` |
| `problem` | `confirmed_by` | `sys_user` |
| `problem` | `fix_by` | `sys_user` |
| `problem` | `fix_communicated_by` | `sys_user` |
| `problem` | `resolved_by` | `sys_user` |
| `problem` | `workaround_communicated_by` | `sys_user` |
| `problem_task` | `completed_by` | `sys_user` |
| `sc_cat_item` | `owner` | `sys_user` |
| `sc_req_item` | `requested_for` | `sys_user` |
| `sc_request` | `requested_for` | `sys_user` |
| `sys_user` | `manager` | `sys_user` |
| `sys_user_grmember` | `user` | `sys_user` |
| `sys_user_group` | `default_assignee` | `sys_user` |
| `sys_user_group` | `manager` | `sys_user` |
| `sys_user_has_role` | `granted_by` | `sys_user` |
| `sys_user_has_role` | `user` | `sys_user` |
| `sysapproval_approver` | `approver` | `sys_user` |
| `task` | `additional_assignee_list` | `sys_user` |
| `task` | `assigned_to` | `sys_user` |
| `task` | `closed_by` | `sys_user` |
| `task` | `opened_by` | `sys_user` |
| `task` | `watch_list` | `sys_user` |
| `task` | `work_notes_list` | `sys_user` |

## Related tables and join paths

- `sys_user_grmember` — via sys_user_grmember.user -> this. Groups the user belongs to
- `sys_user_has_role` — via sys_user_has_role.user -> this. Effective roles
- `sys_user` — via this.manager -> sys_user. Management hierarchy
- `cmn_department` — via this.department -> cmn_department. Department
- `cmn_cost_center` — via this.cost_center -> cmn_cost_center. Cost center
- `cmn_location` — via this.location -> cmn_location. Location
- `core_company` — via this.company -> core_company. Company
- `alm_asset` — via alm_asset.assigned_to / owned_by / managed_by -> this. Assets tied to the user

## Notes for models

- name is the display field and holds the full name (derived from first/middle/last); user_name is the unique login ID. Match people by user_name or employee_number rather than name.
- Group membership is NOT a field on the user. It lives in sys_user_grmember (user, group). Effective roles are rows in sys_user_has_role, including roles inherited through groups. The roles string on the user is only a denormalised cache.
- Management chain: follow manager (reference to sys_user) repeatedly. There is no stored level or path column.
- department, cost_center, company and location are separate references (cmn_department, cmn_cost_center, core_company, cmn_location). A user cost_center need not equal the department cost_center; see cmn_cost_center notes.
- preferred_language drives UI localization and translated content for the user; time_zone, date_format and time_format control display formatting. From the Brazil release date/time format can also be set under Language & Region preferences while time zone remains on the user record. Stored values are codes, not labels.
- The table also contains system, guest and service accounts. Filter on active and internal_integration_user/source when counting real people. Login fields (last_login, last_login_time, failed_attempts, locked_out) are updated by the system or guest user, not the person.
- user_password is not readable. Third-party listings suggest sys_user extends sys_person; that parent is outside this reference, so its columns are listed here as own columns.

## Confidence legend

documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. Column lists are docs-derived: verify against `sys_dictionary` on your instance.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/user.html
