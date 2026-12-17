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
- Primary key: `sys_id` (32-char GUID). Rows of subclasses also appear when querying this table; filter with `sys_class_name` to restrict.

- Subclasses (in this reference): `customer_contact`, `vm_vdr_contact`

## Columns defined on `sys_user`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `user_name` | User ID | string |  | instance | Unique login identifier; not the display name. |
| `first_name` | First name | string |  | instance | Given name. |
| `middle_name` | Middle name | string |  | instance | Middle name. |
| `last_name` | Last name | string |  | instance | Family name. |
| `name` | Name | string |  | instance | Full display name; the record display value. |
| `email` | Email | email |  | instance | Primary email address, used for notifications. |
| `employee_number` | Employee number | string |  | instance | Organisation-assigned employee identifier; good key for HR matching. |
| `title` | Title | string (choice) |  | instance | Job title. |
| `manager` | Manager | reference | `sys_user` | instance | Person this user reports to. |
| `department` | Department | reference | `cmn_department` | instance | Department the user belongs to. |
| `cost_center` | Cost center | reference | `cmn_cost_center` | instance | Cost center charged for this user. |
| `company` | Company | reference | `core_company` | instance | Company the user works for. |
| `location` | Location | reference | `cmn_location` | instance | Primary location of the user. |
| `building` | Building | reference | `cmn_building` | instance | Building the user sits in. |
| `active` | Active | boolean |  | instance | False means the account is deactivated and normally cannot sign in. |
| `locked_out` | Locked out | boolean |  | instance | True when the account is locked, for example after repeated failed logins. |
| `failed_attempts` | Failed login attempts | integer |  | instance | Counter of failed sign-ins. |
| `last_login` | Last login | glide_date |  | instance | Date of the latest sign-in. |
| `last_login_time` | Last login time | glide_date_time |  | instance | Timestamp of the latest sign-in. |
| `phone` | Business phone | ph_number |  | instance | Business phone number. |
| `mobile_phone` | Mobile phone | ph_number |  | instance | Mobile phone number. |
| `home_phone` | Home phone | ph_number |  | instance | Private phone number. |
| `vip` | VIP | boolean |  | instance | Flags a user whose records get priority handling. |
| `source` | Source | string |  | instance | Free-form origin marker, for example the directory or import the account came from. |
| `ldap_server` | LDAP server | reference | `ldap_server_config` | instance | LDAP server the account was synchronised from, if any. Target table name is inferred. |
| `sso_source` | SSO source | string |  | crosscheck, NOT on base instance | Single sign-on source marker. |
| `time_zone` | Time zone | string (choice) |  | instance | Time zone used to render the user date/time values. |
| `date_format` | Date format | string (choice) |  | instance | Preferred date display format. |
| `time_format` | Time format | string (choice) |  | instance | Preferred time display format. |
| `preferred_language` | Language | string (choice) |  | instance | Language code for the UI and translated content. Relevant for localization. |
| `country` | Country code | string (choice) |  | instance | Country of the address. |
| `city` | City | string |  | instance | City. |
| `state` | State / Province | string |  | instance | State or province. |
| `street` | Street | multi_two_lines |  | instance | Street address. |
| `zip` | Zip / Postal code | string |  | instance | Postal code. |
| `gender` | Gender | string (choice) |  | instance | Gender value when captured. |
| `schedule` | Schedule | reference | `cmn_schedule` | instance | Working schedule of the user. |
| `roles` | Roles | user_roles |  | instance | Denormalised comma-separated cache of role names; use sys_user_has_role for real queries. |
| `password_needs_reset` | Password needs reset | boolean |  | instance | Forces a password change at next login. |
| `web_service_access_only` | Web service access only | boolean |  | instance | Account may call APIs but not use the UI. |
| `internal_integration_user` | Internal Integration User | boolean |  | instance | Marks a non-person integration account. |
| `user_password` | Password | password |  | instance | Stored credential for local accounts; not readable. |
| `calendar_integration` | Calendar integration | integer (choice) |  | instance | Choice-based calendar integration setting; values not sourced. |
| `notification` | Notification | integer (choice) |  | instance | Choice-based notification setting; values not sourced. |
| `introduction` | Prefix | string (choice) |  | instance | Free-text introduction. |
| `photo` | Photo | user_image |  | instance | Profile picture. |
| `accumulated_roles` | Accumulated roles | string |  | instance | Technical text with collected roles. Use sys_user_has_role for role reports. |
| `avatar` | Avatar | user_image |  | instance | Profile picture. Computed, no report value. |
| `default_perspective` | Default perspective | reference | `sys_perspective` | instance | Technical start perspective of the old interface (inferred). |
| `enable_multifactor_authn` | Enable Multifactor Authentication | boolean |  | instance | Whether a second login factor is switched on for this account. |
| `fax` | Fax | phone_number_e164 |  | instance | Fax number. |
| `federated_id` | Federated ID | string |  | instance | Account ID used by single sign-on (inferred). |
| `hashed_user_id` | Hashed User ID | string |  | instance | Technical hash of the user ID. |
| `identity_type` | Identity type | string (choice) |  | instance | Whether the account is a person, a machine or an AI agent. Unclassified shows a dash. |
| `manager_hp1` | Manager HP1 | record_hierarchy_path |  | instance | Technical path of the manager chain. Follow manager when in doubt. |
| `agent_status` | Work agent status | string (choice) |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | Live work status of a field or service agent: on shift, off shift, on break, on route, on site, work paused or off work. The agent or the work-order actions (start travel, start work, pause) move it, and dispatchers read it to see who can take the next task. Empty for ordinary desk users. Added by Service Management Core. |
| `geolocation_tracked` | Geolocation tracked | boolean |  | instance, plugin: [Geolocation](../plugins/security-incident-response-dependencies.md) | Switch that says this user's position is recorded. When it is true, the client script on task forms (and the mobile app) writes the user's GPS coordinates to latitude and longitude. Set by an administrator or through the mobile location-tracking setup; leave it false for users who must not be tracked. Added by the Geolocation plugin (com.snc.geolocation). |
| `last_position_update` | Last position update | glide_date_time |  | instance, plugin: [Geolocation](../plugins/security-incident-response-dependencies.md) | Timestamp of the most recent position write for this user. Compare it with the current time to judge whether latitude and longitude are still fresh before using them for routing or dispatch. Role and exact writer inferred: it is filled by the same tracking code that sets latitude and longitude. Added by the Geolocation plugin. |
| `latitude` | Latitude | float |  | instance, plugin: [Geolocation](../plugins/security-incident-response-dependencies.md) | Last recorded latitude of the user in decimal degrees. Written by the Geolocation features when geolocation_tracked is true (task forms, mobile app); each change also adds a row to the geolocation history table. Empty when tracking is off. Added by the Geolocation plugin. |
| `longitude` | Longitude | float |  | instance, plugin: [Geolocation](../plugins/security-incident-response-dependencies.md) | Last recorded longitude of the user in decimal degrees. Written together with latitude by the Geolocation features while tracking is on, and mirrored into the geolocation history table. Empty when tracking is off. Added by the Geolocation plugin. |
| `on_schedule` | On schedule | string (choice) |  | instance, plugin: [Service Management Core](../plugins/security-incident-response-dependencies.md) | How the agent says their day is going against the plan: on time, ahead, or behind by under 30 minutes, 30 to 60 minutes, or over an hour. The agent sets it from the Profile page or the mobile Schedule Status screen, and the dispatcher sees it in Dispatcher Workspace. Use it as a hint for re-planning, not as a measured value. Added by Service Management Core. |
| `business_criticality` | Business impact | integer (choice) |  | instance, plugin: [Security Support Common](../plugins/vulnerability-response.md) | How critical the user is to the business, as a choice value; Security Operations apps use it (use in risk scoring inferred). |
| `average_daily_fte` | Average Daily FTE Hours/Hours Per Person Day | decimal |  | instance, plugin: [Resource Management](../plugins/project-and-financial-management.md) | Working hours per day, used to convert full-time equivalents to hours in resource planning. |
| `time_sheet_policy` | Time sheet policy | reference | `time_sheet_policy` | instance, plugin: [Time Card Management](../plugins/project-and-financial-management.md) | Time sheet policy of the user; the default applies when empty. |
| `correlation_id` | Correlation ID | string |  | instance, plugin: [Human Resources: Integrations](../plugins/hr-service-delivery.md) | Key of the person in the outside HR system they were imported from. |
| `hr_integration_source` | HR Integration source | reference | `sn_hr_integrations_source` | instance, plugin: [Human Resources: Integrations](../plugins/hr-service-delivery.md) | HR integration that supplied the user. |
| `transaction_log` | Transaction log | string |  | instance, plugin: [Human Resources: Integrations](../plugins/hr-service-delivery.md) | Technical log text of the HR integration. Not useful for reporting. |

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

### Choice values for `sys_user.title`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Administrative Assistant` | Administrative Assistant |
| `Chief Executive Officer` | Chief Executive Officer |
| `Chief Financial Officer` | Chief Financial Officer |
| `Chief Technology Officer` | Chief Technology Officer |
| `Director` | Director |
| `IT Technician` | IT Technician |
| `Junior Developer` | Junior Developer |
| `Sales Executive` | Sales Executive |
| `Senior Developer` | Senior Developer |
| `Solution Consultant` | Solution Consultant |
| `System Administrator` | System Administrator |
| `Vice President` | Vice President |

### Choice values for `sys_user.time_zone`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NULL_OVERRIDE` | javascript:gs.getMessage('System ({0})', gs.getSysTimeZone()) |
| `Canada/Atlantic` | Canada/Atlantic |
| `Canada/Central` | Canada/Central |
| `Canada/Eastern` | Canada/Eastern |
| `Canada/Mountain` | Canada/Mountain |
| `Canada/Pacific` | Canada/Pacific |
| `Europe/Amsterdam` | Europe/Amsterdam |
| `Europe/Berlin` | Europe/Berlin |
| `Europe/Brussels` | Europe/Brussels |
| `Europe/Copenhagen` | Europe/Copenhagen |
| `Europe/Dublin` | Europe/Dublin |
| `Europe/London` | Europe/London |
| `Europe/Madrid` | Europe/Madrid |
| `Europe/Paris` | Europe/Paris |
| `Europe/Rome` | Europe/Rome |
| `Europe/Stockholm` | Europe/Stockholm |
| `Europe/Zurich` | Europe/Zurich |
| `GMT` | GMT |
| `Hongkong` | Hongkong |
| `US/Arizona` | US/Arizona |
| `US/Central` | US/Central |
| `US/Eastern` | US/Eastern |
| `US/Hawaii` | US/Hawaii |
| `US/Mountain` | US/Mountain |
| `US/Pacific` | US/Pacific |

### Choice values for `sys_user.date_format`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `NULL_OVERRIDE` | javascript:gs.getMessage('System ({0})', gs.getSession().getUser().getDateFormat()) |
| `MM/dd/yy` | MM/dd/yy |
| `dd/MM/yy` | dd/MM/yy |
| `MM-dd-yyyy` | MM-dd-yyyy |
| `MM/dd/yyyy` | MM/dd/yyyy |
| `dd-MM-yyyy` | dd-MM-yyyy |
| `dd/MM/yyyy` | dd/MM/yyyy |
| `dd.MM.yyyy` | dd.MM.yyyy |
| `yyyy/MM/dd` | yyyy/MM/dd |
| `yyyy.MM.dd` | yyyy.MM.dd |
| `yyyy-MM-dd` | yyyy-MM-dd |

### Choice values for `sys_user.time_format`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `HH:mm:ss` | hh:mm:ss (24 hour) |
| `HH.mm.ss` | hh.mm.ss (24 hour) |
| `hh:mm:ss a` | hh:mm:ss (12 hour) |
| `hh.mm.ss a` | hh.mm.ss (12 hour) |
| `NULL_OVERRIDE` | javascript:gs.getMessage('System ({0})', gs.getSession().getUser().getTimeFormat()) |
| `HH:mm` | HH:mm (24 hour) |
| `HH.mm` | HH.mm (24 hour) |
| `hh:mm a` | hh:mm (12 hour) |
| `hh.mm a` | hh.mm (12 hour) |

### Choice values for `sys_user.preferred_language`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `en` | English |

### Choice values for `sys_user.country`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `BR` | Brazil |
| `CN` | China |
| `DE` | Germany |
| `ES` | Spain |
| `FR` | France |
| `GB` | United Kingdom |
| `IT` | Italy |
| `JP` | Japan |
| `NULL_OVERRIDE` | javascript:gs.getMessage('System ({0})', GlideLocale.get().getCurrent().getCountry()) |
| `US` | United States |

### Choice values for `sys_user.gender`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Female` | Female |
| `Male` | Male |
| `Not Specified` | Not Specified |

### Choice values for `sys_user.calendar_integration`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Outlook |

### Choice values for `sys_user.notification`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | Disable |
| `2` | Enable |

### Choice values for `sys_user.introduction`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `Dr.` | Dr. |
| `Mr.` | Mr. |
| `Mrs.` | Mrs. |
| `Ms.` | Ms. |

### Choice values for `sys_user.identity_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `human` | Human |
| `machine` | Machine |
| `ai_agent` | AI |
| `unclassified` | - |

### Choice values for `sys_user.agent_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `on_route` | On route |
| `on_site` | On site |
| `on_break` | On break |
| `off_work` | Off work |
| `work_paused` | Work paused |
| `on_shift` | On shift |
| `off_shift` | Off shift |

### Choice values for `sys_user.on_schedule`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `on_time` | On time |
| `behind_less30` | Behind schedule, less than 30 minutes |
| `behind_30to60` | Behind schedule, between 30 to 60 minutes |
| `behind_more60` | Behind schedule, more than an hour |
| `ahead` | Ahead of schedule |

### Choice values for `sys_user.business_criticality`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Non-critical |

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
| `schedule` | `cmn_schedule` | `schedule.name` |
| `default_perspective` | `sys_perspective` | `default_perspective.?` |
| `time_sheet_policy` | `time_sheet_policy` | `time_sheet_policy.?` |
| `hr_integration_source` | `sn_hr_integrations_source` | `hr_integration_source.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sys_user` or its parents)

| From table | Column | Points at |
|---|---|---|
| `alm_asset` | `assigned_to` | `sys_user` |
| `alm_asset` | `managed_by` | `sys_user` |
| `alm_asset` | `owned_by` | `sys_user` |
| `alm_asset` | `reserved_for` | `sys_user` |
| `alm_asset` | `supported_by` | `sys_user` |
| `alm_entitlement` | `assigned_to` | `sys_user` |
| `asmt_assessment_instance` | `user` | `sys_user` |
| `asmt_metric_result` | `user` | `sys_user` |
| `asmt_metric_type` | `overdue_notify_user` | `sys_user` |
| `asmt_metric_type` | `survey_owners` | `sys_user` |
| `asset_task` | `requested_for` | `sys_user` |
| `ast_contract` | `approver` | `sys_user` |
| `ast_contract` | `business_owner` | `sys_user` |
| `ast_contract` | `contract_administrator` | `sys_user` |
| `ast_contract` | `contract_notification_participants` | `sys_user` |
| `ast_contract` | `renewal_contact` | `sys_user` |
| `business_unit` | `bu_head` | `sys_user` |
| `change_request` | `cab_delegate` | `sys_user` |
| `change_request` | `change_manager` | `sys_user` |
| `change_request` | `requested_by` | `sys_user` |
| `cmdb_ci` | `assigned_to` | `sys_user` |
| `cmdb_ci` | `attested_by` | `sys_user` |
| `cmdb_ci` | `managed_by` | `sys_user` |
| `cmdb_ci` | `owned_by` | `sys_user` |
| `cmdb_ci` | `supported_by` | `sys_user` |
| `cmdb_ci_business_app` | `application_manager` | `sys_user` |
| `cmdb_ci_business_app` | `it_application_owner` | `sys_user` |
| `cmdb_ci_firewall_sec_policy` | `last_audited_by` | `sys_user` |
| `cmdb_ci_hardware` | `most_frequent_user` | `sys_user` |
| `cmdb_ci_service` | `business_contact` | `sys_user` |
| `cmdb_ci_service` | `business_relation_manager` | `sys_user` |
| `cmdb_ci_service` | `delivery_manager` | `sys_user` |
| `cmdb_ci_service` | `service_owner_delegate` | `sys_user` |
| `cmdb_ci_service` | `stakeholders` | `sys_user` |
| `cmdb_model` | `owner` | `sys_user` |
| `cmdb_sam_sw_install` | `assigned_to` | `sys_user` |
| `cmn_cost_center` | `manager` | `sys_user` |
| `cmn_department` | `dept_head` | `sys_user` |
| `cmn_department` | `primary_contact` | `sys_user` |
| `cmn_location` | `contact` | `sys_user` |
| `cmn_rota` | `catch_all_member` | `sys_user` |
| `cmn_rota_esc_step_def` | `sys_users` | `sys_user` |
| `cmn_rota_member` | `member` | `sys_user` |
| `cmn_schedule_span` | `user` | `sys_user` |
| `comm_plan` | `assigned_to` | `sys_user` |
| `comm_plan` | `closed_by` | `sys_user` |
| `comm_plan` | `opened_by` | `sys_user` |
| `core_company` | `business_owners` | `sys_user` |
| `core_company` | `contact` | `sys_user` |
| `core_company` | `vendor_manager` | `sys_user` |
| `dmn_demand` | `collaborators` | `sys_user` |
| `dmn_demand` | `demand_manager` | `sys_user` |
| `dmn_demand` | `project_manager` | `sys_user` |
| `dmn_demand` | `submitter` | `sys_user` |
| `fm_expense_line` | `user` | `sys_user` |
| `incident` | `caller_id` | `sys_user` |
| `incident` | `promoted_by` | `sys_user` |
| `incident` | `proposed_by` | `sys_user` |
| `incident` | `reopened_by` | `sys_user` |
| `incident` | `resolved_by` | `sys_user` |
| … | 143 more in graph/references.json | |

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

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/platform-administration/user-administration/user.html
