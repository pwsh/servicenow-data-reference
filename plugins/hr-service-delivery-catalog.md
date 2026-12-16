---
plugin: hr-service-delivery
title: "HR Service Delivery"
plugin_id: "com.sn_hr_core"
kind: plugin
labels: ["Human Resources: Core", "Human Resources: Integrations", "Human Resources: Employee Relations", "Human Resources: Lifecycle Events", "HRSD Licensing", "HR Service Delivery for mobile", "Enterprise Service Management Integrations Framework", "Evidence Management", "E-Signature"]
export: instance-hr
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# HR Service Delivery: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [hr-service-delivery.md](hr-service-delivery.md).

## E-Signature

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_esign_acknowledgement` | E-signature History |  | 15 | `document_revision`→`dms_document_revision`, `kb_article`→[`kb_knowledge`](../tables/kb_knowledge.md), `signature`→`signature_image`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_esign_configuration` | E-signature Template |  | 14 | `kb_article`→[`kb_knowledge`](../tables/kb_knowledge.md), `managed_document`→`dms_document` |  |

## Enterprise Service Management Integrations Framework

15 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_hr_integr_fw_department_staging` | Department Staging | `sn_hr_integr_fw_staging` | 5 |  |  |
| `sn_hr_integr_fw_ext_interface` | External Interface |  | 14 | `service`→`sn_hr_integr_fw_service` |  |
| `sn_hr_integr_fw_field_value_map` | Field Value Map |  | 13 |  |  |
| `sn_hr_integr_fw_hr_profile_staging` | HR Profile Staging | `sn_hr_integr_fw_staging` | 37 |  |  |
| `sn_hr_integr_fw_job_profile_staging` | Job Profile Staging | `sn_hr_integr_fw_staging` | 3 |  |  |
| `sn_hr_integr_fw_job_staging` | Job Staging | `sn_hr_integr_fw_staging` | 19 |  |  |
| `sn_hr_integr_fw_job_tracker` | Integration Job Tracker |  | 12 | `source`→`sn_hr_integr_fw_source` |  |
| `sn_hr_integr_fw_location_staging` | Location Staging | `sn_hr_integr_fw_staging` | 11 |  |  |
| `sn_hr_integr_fw_position_staging` | Position Staging | `sn_hr_integr_fw_staging` | 2 |  |  |
| `sn_hr_integr_fw_service` | Integration Service | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `flow`→`sys_hub_flow`, `hr_source`→`sn_hr_integr_fw_source`, `retry_policy`→`sys_retry_policy` |  |
| `sn_hr_integr_fw_service_job_tracker` | Integration Service Job Tracker |  | 21 | `hr_integration_service`→`sn_hr_integr_fw_service`, `hr_integrations_job_tracker`→`sn_hr_integr_fw_job_tracker`, `sets`→`sys_import_set` |  |
| `sn_hr_integr_fw_source` | Integration Source | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_hr_integr_fw_staging` | Integration Staging | `sys_import_set_row` | 9 | `source`→`sn_hr_integr_fw_source` |  |
| `sn_hr_integr_fw_todo_inbound` | Pulled Integration To-do |  | 19 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `extn_system`→`sn_hr_integr_fw_source` |  |
| `sn_hr_integr_fw_todo_inbound_staging` | Pulled To-do Integration Staging | `sn_hr_integr_fw_staging` | 7 |  |  |

## Evidence Management

2 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_em_evidence` | Evidence |  | 18 | `evidence_type`→`sn_em_evidence_type`, `interview`→`sn_hr_er_interview`, `subjects_of_allegation`→[`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md), `submitted_by_involved_party`→[`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md) |  |
| `sn_em_evidence_type` | Evidence Type | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |

## HRSD Licensing

1 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_hr_lm_licensed_user` | Licensed User |  | 10 | `employee_profile`→`sn_employee_profile`, `hr_profile`→[`sn_hr_core_profile`](../tables/sn_hr_core_profile.md), `user`→[`sys_user`](../tables/sys_user.md) | Users counted for HR licensing. |

## Human Resources: Core

109 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_hr_core_ai_configuration` | HR AI Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `solution_capability_definition`→`ml_capability_definition_base` |  |
| `sn_hr_core_background_check_search_details` | Background Check Search Details |  | 12 | `hr_case`→`sn_hr_core_case_talent_management` |  |
| `sn_hr_core_badge` | Badge | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_hr_core_beneficiary` | HR Beneficiary |  | 19 | `benefit_type`→`sn_hr_core_benefit_type`, `contact`→`sn_hr_core_contact`, `employee`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_benefit` | HR Benefit |  | 17 | `employee`→[`sys_user`](../tables/sys_user.md), `plan`→`sn_hr_core_benefit_provider` | Benefits of a person. |
| `sn_hr_core_benefit_provider` | HR Benefit Plan |  | 13 | `administrator`→[`sys_user`](../tables/sys_user.md), `benefit_type`→`sn_hr_core_benefit_type`, `provider`→[`core_company`](../tables/core_company.md) |  |
| `sn_hr_core_benefit_type` | HR Benefit Type | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |
| `sn_hr_core_bonus` | Compensation Bonus | `sn_hr_core_compensation` | 3 | `manager`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_bulk_case_creation_data` | Bulk Case Creation Data |  | 11 | `bulk_case_creation_run`→`sn_hr_core_bulk_case_creation_run`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_bulk_case_creation_run` | Bulk Case Creation Run |  | 10 |  |  |
| `sn_hr_core_bulk_case_request` | Bulk Case Request |  | 24 | `hr_service`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md), `opened_by`→[`sys_user`](../tables/sys_user.md), `opened_for`→[`sys_user`](../tables/sys_user.md), `parent_case_number`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md) |  |
| `sn_hr_core_bulk_case_user_segment` | Bulk Case User Segment |  | 11 | `user`→[`sys_user`](../tables/sys_user.md), `user_segment_group`→`sn_hr_core_bulk_case_user_segment_group`, `user_segment_group_revision`→`sn_hr_core_bulk_case_user_segment_group` |  |
| `sn_hr_core_bulk_case_user_segment_group` | Bulk Case User Segment Group |  | 17 | `bulk_case_request`→`sn_hr_core_bulk_case_request` |  |
| [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | HR Case | [`task`](../tables/task.md) | 63 | `bulk_case_request`→`sn_hr_core_bulk_case_request`, `case_support_team`→[`sys_user`](../tables/sys_user.md), `collaborators`→[`sys_user`](../tables/sys_user.md), `department`→[`cmn_department`](../tables/cmn_department.md), `document_template`→`sn_doc_template`, `document_template_category`→`sn_doc_template_category`, `generated_document`→[`sys_attachment`](../tables/sys_attachment.md), `hr_profile`→[`sn_hr_core_profile`](../tables/sn_hr_core_profile.md), `hr_service`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md), `initiated_from`→[`task`](../tables/task.md), `opened_for`→[`sys_user`](../tables/sys_user.md), `predicted_hr_service`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md), `rtbi_report_template`→`sn_rtbi_report_template`, `running_activity_set`→`sn_hr_le_activity_set`, `running_set`→`sn_hr_le_activity_set`, `sn_hr_integr_fw_source`→`sn_hr_integr_fw_source`, `source`→`sn_hr_integrations_source`, `stage`→`sn_hr_le_activity_set`, `subject_person`→[`sys_user`](../tables/sys_user.md), `subject_person_hr_profile`→[`sn_hr_core_profile`](../tables/sn_hr_core_profile.md), `subject_person_job`→[`sn_hr_core_job`](../tables/sn_hr_core_job.md), `template`→`sn_hr_core_template`, `topic_category`→[`sn_hr_core_topic_category`](../tables/sn_hr_core_topic_category.md), `topic_detail`→[`sn_hr_core_topic_detail`](../tables/sn_hr_core_topic_detail.md), `transferred_from`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md), `transferred_to`→[`task`](../tables/task.md), `workflow`→`wf_workflow` | A request or question from an employee to HR, such as a payroll question, a benefits change or a letter. |
| `sn_hr_core_case_benefits` | HR Benefits Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 0 |  |  |
| `sn_hr_core_case_compensation` | HR Compensation Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 0 |  |  |
| `sn_hr_core_case_corporate_communication` | HR Corporate Communications Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 0 |  |  |
| `sn_hr_core_case_flow_context` | Case Flow Context |  | 10 | `activity_set`→`sn_hr_le_activity_set`, `hr_case`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md), `sys_flow_context`→`sys_flow_context` |  |
| `sn_hr_core_case_global_mobility` | HR Global Mobility Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 0 |  |  |
| `sn_hr_core_case_operations` | HRIT Operations Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 6 | `hr_system`→`sn_hr_core_op_system`, `report_frequency`→`sn_hr_core_op_report_frequency`, `report_type`→`sn_hr_core_op_report_type` | HR IT cases, such as HR accounts and reports. |
| `sn_hr_core_case_payroll` | HR Payroll Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 10 | `direct_deposit`→`sn_hr_core_direct_deposit` | Payroll cases. |
| `sn_hr_core_case_talent_management` | HR Talent Management Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 19 | `background_check_package`→`sn_hr_integrations_background_check_package`, `country_travelling_to`→`core_country`, `visa_category`→`sn_hr_core_visa_category` | Talent management cases. |
| `sn_hr_core_case_total_rewards` | HR Total Rewards Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 13 | `benefit_provider`→`sn_hr_core_benefit_provider`, `leave_of_absence`→`sn_hr_core_leave_of_absence`, `leave_type`→`sn_hr_integrations_leave_type` | Cases about benefits, leave and similar. |
| `sn_hr_core_case_workforce_admin` | HR Workforce Administration Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 11 | `office_location`→[`cmn_location`](../tables/cmn_location.md), `relocation_country`→`core_country` | Cases such as employment letters and general inquiries. |
| `sn_hr_core_certification_and_license` | Certification And License |  | 12 |  |  |
| `sn_hr_core_client_role_rule` | Client Role Rule | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `condition`→`sn_hr_core_condition`, `role`→[`sys_user_role`](../tables/sys_user_role.md) |  |
| `sn_hr_core_coe` | COE | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  | List of centers of excellence, each with its case table. |
| `sn_hr_core_coe_config_matching` | COE Configuration Matching | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `coe`→`sn_hr_core_coe` |  |
| `sn_hr_core_coe_security_policy` | COE Security Policy | [`sys_metadata`](../tables/sys_metadata.md) | 10 | `services`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md) |  |
| `sn_hr_core_college_savings_plan` | College Savings Plan |  | 13 |  |  |
| `sn_hr_core_college_savings_plan_enrollment` | College Savings Plan Enrollment |  | 11 | `employee`→[`sys_user`](../tables/sys_user.md), `plan_type`→`sn_hr_core_college_savings_plan` |  |
| `sn_hr_core_compensation` | Compensation |  | 10 | `employee`→[`sys_user`](../tables/sys_user.md) | Parent of salary, bonus and stock records. |
| `sn_hr_core_condition` | HR Condition | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `employee_form`→`sn_hr_core_employee_form` |  |
| `sn_hr_core_config_case` | HR Service Based Case Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 42 |  |  |
| `sn_hr_core_config_case_creation` | Case Creation Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 27 | `links`→`link_generator_mapping` |  |
| `sn_hr_core_config_case_creation_service` | Case Creation Service Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |
| `sn_hr_core_contact` | HR Contact |  | 22 | `relation_to_employee`→`sn_hr_core_relationship`, `user`→[`sys_user`](../tables/sys_user.md) | A person's contacts, such as emergency contacts. |
| `sn_hr_core_cost_center` | Cost Center |  | 8 |  |  |
| `sn_hr_core_criteria` | HR Criteria | [`sys_metadata`](../tables/sys_metadata.md) | 7 | `related_user_criteria`→`user_criteria` |  |
| `sn_hr_core_direct_deposit` | Direct Deposit |  | 13 | `bank_account`→`sn_hr_core_profile_bank_account`, `employee`→[`sys_user`](../tables/sys_user.md) | Bank details for salary payment. Sensitive. |
| `sn_hr_core_disability_benefit` | HR Disability Benefit | `sn_hr_core_benefit` | 0 |  |  |
| `sn_hr_core_document_acknowledgement` | HR Document Acknowledgement |  | 14 | `document_revision`→`dms_document_revision`, `signature`→`signature_image`, `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_email_content` | Email Content | [`sys_metadata`](../tables/sys_metadata.md) | 6 |  |  |
| `sn_hr_core_emp_time_off` | Employee time off |  | 11 | `hr_profile`→[`sn_hr_core_profile`](../tables/sn_hr_core_profile.md), `type`→`sn_hr_core_emp_time_off_type` |  |
| `sn_hr_core_emp_time_off_balance` | Employee time off balance |  | 9 | `hr_profile`→[`sn_hr_core_profile`](../tables/sn_hr_core_profile.md), `type`→`sn_hr_core_emp_time_off_type` |  |
| `sn_hr_core_emp_time_off_type` | Employee time off type |  | 8 |  |  |
| `sn_hr_core_employee_certification` | Employee Certification |  | 10 |  |  |
| `sn_hr_core_employee_certification_and_license` | Employee Certification And License |  | 12 | `certification_or_license`→`sn_hr_core_certification_and_license`, `employee`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_employee_form` | Employee Form | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `form_definition`→[`asmt_metric_type`](../tables/asmt_metric_type.md) |  |
| `sn_hr_core_employee_form_error` | Employee Form Error |  | 10 | `case`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md), `task`→[`sn_hr_core_task`](../tables/sn_hr_core_task.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_employee_form_field_mapping` | Employee Form Field Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `employee_form`→`sn_hr_core_employee_form`, `question`→[`asmt_metric`](../tables/asmt_metric.md) |  |
| `sn_hr_core_employee_garnishment` | Employee Garnishment |  | 13 | `employee`→[`sys_user`](../tables/sys_user.md), `garnishment_type`→`sn_hr_core_garnishment` |  |
| `sn_hr_core_employee_matched_gift` | Employee Matched Gift |  | 15 | `employee`→[`sys_user`](../tables/sys_user.md), `employee_receipt`→[`sys_attachment`](../tables/sys_attachment.md), `hr_case`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md), `organization`→`sn_hr_core_gift_matching_organization` |  |
| `sn_hr_core_employee_union_membership` | Employee Union Membership |  | 14 | `employee`→[`sn_hr_core_profile`](../tables/sn_hr_core_profile.md), `labor_union`→`sn_hr_core_labor_union`, `local_union_chapter`→`sn_hr_core_local_union_chapter` |  |
| `sn_hr_core_employee_visa` | Employee Visa |  | 12 | `employee`→[`sys_user`](../tables/sys_user.md), `visa_type`→`sn_hr_core_visa` |  |
| `sn_hr_core_employment_history` | Employment History |  | 10 |  |  |
| `sn_hr_core_equity_plan` | Equity Plan |  | 15 |  |  |
| `sn_hr_core_fulfillment_instructions` | HR Fulfillment Instructions |  | 13 | `kb_articles`→[`kb_knowledge`](../tables/kb_knowledge.md) |  |
| `sn_hr_core_garnishment` | Garnishment |  | 12 |  |  |
| `sn_hr_core_generic_look_up` | Generic Look Up |  | 6 |  |  |
| `sn_hr_core_gift_matching_organization` | Gift Matching Organization |  | 13 |  |  |
| `sn_hr_core_health_benefit` | HR Health Benefit | `sn_hr_core_benefit` | 2 | `enrollment_form`→`dms_document`, `who_is_covered`→`sn_hr_core_who_is_covered` |  |
| `sn_hr_core_hr_account` | HR Account |  | 13 | `application_group_administrator`→[`sys_user_group`](../tables/sys_user_group.md), `application_user_administrator`→[`sys_user`](../tables/sys_user.md), `roles`→`sn_hr_core_hr_account_role` |  |
| `sn_hr_core_hr_account_access` | HR Account Access |  | 11 | `application`→`sn_hr_core_hr_account`, `employee`→[`sys_user`](../tables/sys_user.md), `role`→`sn_hr_core_hr_account_role` |  |
| `sn_hr_core_hr_account_role` | HR Account Role |  | 9 | `application`→`sn_hr_core_hr_account` |  |
| `sn_hr_core_insurance_benefit` | HR Insurance Benefit | `sn_hr_core_benefit` | 3 | `beneficiaries`→`sn_hr_core_beneficiary`, `who_is_covered`→`sn_hr_core_who_is_covered` |  |
| `sn_hr_core_integration_staging` | Integration Staging |  | 6 |  |  |
| [`sn_hr_core_job`](../tables/sn_hr_core_job.md) | Job |  | 31 | `department`→[`cmn_department`](../tables/cmn_department.md), `hr_profile`→[`sn_hr_core_profile`](../tables/sn_hr_core_profile.md), `location`→[`cmn_location`](../tables/cmn_location.md), `manager`→[`sys_user`](../tables/sys_user.md), `position`→[`sn_hr_core_position`](../tables/sn_hr_core_position.md), `sn_hr_integr_fw_source`→`sn_hr_integr_fw_source`, `source`→`sn_hr_integrations_source`, `user`→[`sys_user`](../tables/sys_user.md) | A job a person holds or held. |
| `sn_hr_core_job_profile` | Job Profile |  | 13 | `sn_hr_integr_fw_source`→`sn_hr_integr_fw_source`, `source`→`sn_hr_integrations_source` |  |
| `sn_hr_core_labor_union` | Labor Union |  | 11 |  |  |
| `sn_hr_core_labor_union_contact` | Labor Union Contact |  | 13 | `labor_union`→`sn_hr_core_labor_union`, `local_union_chapter`→`sn_hr_core_local_union_chapter` |  |
| `sn_hr_core_language` | Language |  | 8 |  |  |
| `sn_hr_core_leave_of_absence` | Leave of Absence |  | 15 | `campaign`→`sn_ca_campaign`, `employee`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_local_union_chapter` | Local Union Chapter |  | 11 | `labor_union`→`sn_hr_core_labor_union` |  |
| `sn_hr_core_m2m_condition_criteria` | HR Conditions for Criteria | [`sys_metadata`](../tables/sys_metadata.md) | 3 | `hr_condition`→`sn_hr_core_condition`, `hr_criteria`→`sn_hr_core_criteria` |  |
| `sn_hr_core_m2m_security_policy_group` | Group for Security Policy |  | 8 | `group`→[`sys_user_group`](../tables/sys_user_group.md), `security_policy`→`sn_hr_core_coe_security_policy` |  |
| `sn_hr_core_op_report` | HR Operations Report |  | 16 | `contact`→[`sys_user`](../tables/sys_user.md), `report_frequency`→`sn_hr_core_op_report_frequency`, `report_type`→`sn_hr_core_op_report_type`, `requester`→[`sys_user`](../tables/sys_user.md), `system`→`sn_hr_core_op_system` |  |
| `sn_hr_core_op_report_frequency` | HR Operations Report Frequency | [`sys_metadata`](../tables/sys_metadata.md) | 2 |  |  |
| `sn_hr_core_op_report_type` | HR Operations Report Type | [`sys_metadata`](../tables/sys_metadata.md) | 2 |  |  |
| `sn_hr_core_op_system` | HR Operations System |  | 11 | `contact`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_op_system_to_report_type` | HR Operations System to Report Type |  | 8 | `report_type`→`sn_hr_core_op_report_type`, `system`→`sn_hr_core_op_system` |  |
| [`sn_hr_core_position`](../tables/sn_hr_core_position.md) | Position |  | 10 | `department`→[`cmn_department`](../tables/cmn_department.md) | A position in the organisation, such as Payroll Specialist. |
| `sn_hr_core_private_note` | Private note |  | 8 | `hr_case`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| [`sn_hr_core_profile`](../tables/sn_hr_core_profile.md) | HR Profile |  | 61 | `country`→`core_country`, `country_of_birth`→`core_country`, `location`→[`cmn_location`](../tables/cmn_location.md), `position`→[`sn_hr_core_position`](../tables/sn_hr_core_position.md), `primary_job`→[`sn_hr_core_job`](../tables/sn_hr_core_job.md), `sn_hr_integr_fw_source`→`sn_hr_integr_fw_source`, `source`→`sn_hr_integrations_source`, `user`→[`sys_user`](../tables/sys_user.md) | Confidential employment record of a person: contract, position, personal contact data and end of employment. |
| `sn_hr_core_profile_bank_account` | Bank Account |  | 14 | `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_relationship` | Relationship | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_hr_core_reminder` | Reminder |  | 12 | `task`→[`task`](../tables/task.md), `user`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_retirement_benefit` | HR Retirement Benefit | `sn_hr_core_benefit` | 4 |  |  |
| `sn_hr_core_salary` | Compensation Salary | `sn_hr_core_compensation` | 2 |  |  |
| [`sn_hr_core_service`](../tables/sn_hr_core_service.md) | HR Service | [`sys_metadata`](../tables/sys_metadata.md) | 27 | `approval_options`→`sn_hr_core_service_approval_option`, `badge`→`sn_hr_core_badge`, `case_creation_service_config`→`sn_hr_core_config_case_creation_service`, `case_options`→`sn_hr_core_service_option`, `flow`→`sys_hub_flow`, `header_config_opened_for`→`sn_hr_core_config_case`, `header_config_subject_person`→`sn_hr_core_config_case`, `hr_criteria`→`sn_hr_core_criteria`, `le_type`→`sn_hr_le_type`, `producer`→[`sc_cat_item_producer`](../tables/sc_cat_item_producer.md), `subject_person_related_lists`→`sys_relationship`, `template`→`sn_hr_core_template`, `topic_detail`→[`sn_hr_core_topic_detail`](../tables/sn_hr_core_topic_detail.md) | A service HR offers, such as direct deposit setup or an employment letter. |
| `sn_hr_core_service_activity` | Service Activity | [`sys_metadata`](../tables/sys_metadata.md) | 14 | `approval_options`→`sn_hr_core_service_approval_option`, `approver_groups`→[`sys_user_group`](../tables/sys_user_group.md), `approver_users`→[`sys_user`](../tables/sys_user.md), `child_hr_service`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md), `child_template`→`sn_hr_core_template`, `parent_service`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md) |  |
| `sn_hr_core_service_approval_option` | User Fields On Case | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `sn_hr_core_service_option` | HR Service Option | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| `sn_hr_core_stocks` | Compensation Stocks | `sn_hr_core_compensation` | 4 |  |  |
| `sn_hr_core_substitute_approver` | Substitute Approver |  | 10 | `approver`→[`sys_user`](../tables/sys_user.md), `hr_case`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md) |  |
| [`sn_hr_core_task`](../tables/sn_hr_core_task.md) | HR Task | [`task`](../tables/task.md) | 44 | `attendees`→[`sys_user`](../tables/sys_user.md), `awa_queue`→`awa_queue`, `cloned_from`→[`sn_hr_core_task`](../tables/sn_hr_core_task.md), `depends_on`→[`task`](../tables/task.md), `email_template`→`sn_hr_core_email_content`, `employee_form`→`sn_hr_core_employee_form`, `groups`→[`sys_user_group`](../tables/sys_user_group.md), `hr_service`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md), `hr_task_document`→`dms_document`, `order_guide`→[`sc_cat_item_guide`](../tables/sc_cat_item_guide.md), `parent_case_users`→`sn_hr_core_service_approval_option`, `sc_cat_item`→[`sc_cat_item`](../tables/sc_cat_item.md), `stage`→`sn_hr_le_activity_set`, `survey`→[`asmt_metric_type`](../tables/asmt_metric_type.md), `survey_instance`→[`asmt_assessment_instance`](../tables/asmt_assessment_instance.md), `template`→`sn_hr_core_template` | A piece of work inside an HR case, done by HR or by the employee, for example signing a document or uploading a file. |
| `sn_hr_core_template` | HR Template | `sys_template` | 15 | `owning_group`→[`sys_user_group`](../tables/sys_user_group.md), `template_reference`→`sn_hr_core_template` | Templates that fill HR cases and tasks. |
| `sn_hr_core_tier_definition` | HR Tier Escalation |  | 8 | `escalate_from`→[`sys_user_group`](../tables/sys_user_group.md), `escalate_to`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| [`sn_hr_core_topic_category`](../tables/sn_hr_core_topic_category.md) | Topic Category | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  | First level of the HR categorisation below a center of excellence (COE). |
| [`sn_hr_core_topic_detail`](../tables/sn_hr_core_topic_detail.md) | Topic Detail | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `topic_category`→[`sn_hr_core_topic_category`](../tables/sn_hr_core_topic_category.md) | Second level of the HR categorisation. |
| `sn_hr_core_training_history` | Training History |  | 9 |  |  |
| `sn_hr_core_transfer_case_config` | HR Transfer Case Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `hr_criteria`→`sn_hr_core_criteria` |  |
| `sn_hr_core_transfer_history` | Transfer History |  | 10 | `previous_manager`→[`sys_user`](../tables/sys_user.md), `role_transferred_from`→[`sn_hr_core_position`](../tables/sn_hr_core_position.md), `role_transferred_to`→[`sn_hr_core_position`](../tables/sn_hr_core_position.md) |  |
| `sn_hr_core_transportation_plan` | Transportation Plan |  | 13 |  |  |
| `sn_hr_core_transportation_plan_enrollment` | Transportation Plan Enrollment |  | 11 | `employee`→[`sys_user`](../tables/sys_user.md), `plan_type`→`sn_hr_core_transportation_plan` |  |
| `sn_hr_core_tuition_reimbursement` | Tuition Reimbursement |  | 15 | `employee`→[`sys_user`](../tables/sys_user.md) |  |
| `sn_hr_core_visa` | Visas |  | 13 | `issuing_country`→`core_country` |  |
| `sn_hr_core_visa_category` | HR Visa Category | [`sys_metadata`](../tables/sys_metadata.md) | 2 |  |  |
| `sn_hr_core_who_is_covered` | Who is covered |  | 9 | `contact`→`sn_hr_core_contact` |  |

## Human Resources: Employee Relations

11 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_hr_er_accommodation` | Accommodation |  | 14 | `accommodation_type`→`sn_hr_er_accommodation_type`, `employee`→[`sn_hr_core_profile`](../tables/sn_hr_core_profile.md), `hr_case_number`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md) | Workplace adjustments requested by an employee. |
| `sn_hr_er_accommodation_type` | Accommodation Type | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  |  |
| [`sn_hr_er_allegation`](../tables/sn_hr_er_allegation.md) | Allegation |  | 11 | `allegation_subtype`→`sn_hr_er_allegation_subtype`, `allegation_type`→`sn_hr_er_allegation_type`, `hr_case`→[`sn_hr_er_case`](../tables/sn_hr_er_case.md) | One allegation in an employee relations case. |
| `sn_hr_er_allegation_subtype` | Allegation Subtype | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `allegation_type`→`sn_hr_er_allegation_type` | More exact kinds of allegation. |
| `sn_hr_er_allegation_type` | Allegation Type | [`sys_metadata`](../tables/sys_metadata.md) | 3 |  | General kinds of allegation. |
| [`sn_hr_er_case`](../tables/sn_hr_er_case.md) | Employee Relations Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 13 | `summary_report_id`→[`sys_attachment`](../tables/sys_attachment.md) | An employee relations case: a complaint, misconduct or performance issue that HR investigates. |
| `sn_hr_er_case_restriction` | Case Restriction Configuration | `sn_hr_core_coe_security_policy` | 2 |  |  |
| [`sn_hr_er_corrective_action`](../tables/sn_hr_er_corrective_action.md) | Corrective Action |  | 17 | `allegation`→[`sn_hr_er_allegation`](../tables/sn_hr_er_allegation.md), `also_present`→[`sys_user`](../tables/sys_user.md), `discussion_held_by`→[`sys_user`](../tables/sys_user.md), `hr_case`→[`sn_hr_er_case`](../tables/sn_hr_er_case.md), `involved_party`→[`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md) | A measure taken after an allegation, from a verbal warning to termination. |
| `sn_hr_er_interview` | Interview |  | 19 | `additional_parties`→[`sys_user`](../tables/sys_user.md), `hr_case`→[`sn_hr_er_case`](../tables/sn_hr_er_case.md), `interviewee`→[`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md), `interviewers`→[`sys_user`](../tables/sys_user.md) | Interviews held in a case. |
| [`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md) | Involved Party |  | 13 | `hr_case`→[`sn_hr_er_case`](../tables/sn_hr_er_case.md), `user`→[`sys_user`](../tables/sys_user.md) | A person in an employee relations case: complainant, subject of the allegation, witness or other. |
| `sn_hr_er_m2m_allegation_party` | Associated Allegation |  | 9 | `allegation`→[`sn_hr_er_allegation`](../tables/sn_hr_er_allegation.md), `involved_party`→[`sn_hr_er_involved_party`](../tables/sn_hr_er_involved_party.md) | Connects allegations with the people they are about. |

## Human Resources: Integrations

27 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_hr_integrations_additional_inputs` | HR Integrations Additional Inputs | [`sys_metadata`](../tables/sys_metadata.md) | 5 | `source`→`sn_hr_integrations_source` |  |
| `sn_hr_integrations_background_check_package` | Background Check Package |  | 10 | `source`→`sn_hr_integrations_source` |  |
| `sn_hr_integrations_background_check_search_details_staging` | HR Integrations Background Check Search Details Staging | `sn_hr_integrations_staging` | 6 |  |  |
| `sn_hr_integrations_background_check_staging` | HR Integrations Background Check Staging | `sn_hr_integrations_staging` | 19 |  |  |
| `sn_hr_integrations_dept_staging` | HR Integrations Department Staging | `sn_hr_integrations_staging` | 7 |  |  |
| `sn_hr_integrations_external_interface` | HR Integrations External Interface |  | 19 | `hr_integration_service_mapping`→`sn_hr_integrations_service_mapping`, `processed_by`→`sn_hr_integrations_job_tracker`, `sn_hr_core_hr_service`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md) |  |
| `sn_hr_integrations_job_profile` | HR Integrations Job Profile | `sn_hr_integrations_staging` | 3 |  |  |
| `sn_hr_integrations_job_tracker` | HR Integrations Job Tracker |  | 19 | `source`→`sn_hr_integrations_source`, `source_version`→`sn_hr_integrations_source_version` |  |
| `sn_hr_integrations_leave_type` | Leave Types |  | 9 |  |  |
| `sn_hr_integrations_loc_staging` | HR Integrations Location Staging | `sn_hr_integrations_staging` | 17 |  |  |
| `sn_hr_integrations_outbound_schema_mapping` | HR Integrations Outbound Schema Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `service_mapping`→`sn_hr_integrations_service_mapping` |  |
| `sn_hr_integrations_outbound_service` | HR Integrations Outbound Service | [`sys_metadata`](../tables/sys_metadata.md) | 4 |  |  |
| `sn_hr_integrations_outbound_service_trigger` | HR Integrations Outbound Service Trigger | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `hr_integrations_outbound_service`→`sn_hr_integrations_outbound_service` |  |
| `sn_hr_integrations_schema_mapping` | HR Integrations Schema Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 13 | `service_mapping`→`sn_hr_integrations_service_mapping`, `source`→`sn_hr_integrations_source`, `source_version`→`sn_hr_integrations_source_version` |  |
| `sn_hr_integrations_service` | HR Integrations Service | [`sys_metadata`](../tables/sys_metadata.md) | 5 |  |  |
| `sn_hr_integrations_service_job_tracker` | HR Integrations Service Job Tracker |  | 24 | `hr_external_source`→`sn_hr_integrations_source`, `hr_integration_service`→`sn_hr_integrations_service`, `hr_integrations_job_tracker`→`sn_hr_integrations_job_tracker`, `set`→`sys_import_set` |  |
| `sn_hr_integrations_service_mapping` | HR Integrations Service Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 21 | `hr_external_source`→`sn_hr_integrations_source`, `hr_integration_outbound_service`→`sn_hr_integrations_outbound_service`, `hr_integration_service`→`sn_hr_integrations_service`, `hr_service`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md), `outbound_service`→`sys_soap_message`, `outbound_service_function`→`sys_soap_message_function`, `outbound_service_function_all`→`sys_soap_message_function`, `rest_outbound_service`→`sys_rest_message`, `rest_outbound_service_function`→`sys_rest_message_fn`, `rest_outbound_service_function_all`→`sys_rest_message_fn` |  |
| `sn_hr_integrations_source` | HR Integrations Source | [`sys_metadata`](../tables/sys_metadata.md) | 15 | `basic_auth_profile_list`→`sys_auth_profile_basic`, `oauth_entity_profile_list`→`oauth_entity_profile` | An outside HR system that supplies data. |
| `sn_hr_integrations_source_properties` | HR Integrations Source Property | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `source`→`sn_hr_integrations_source` |  |
| `sn_hr_integrations_source_version` | HR Integrations Source Version | [`sys_metadata`](../tables/sys_metadata.md) | 4 | `source`→`sn_hr_integrations_source` |  |
| `sn_hr_integrations_staging` | HR Integrations Staging | `sys_import_set_row` | 10 | `external_int_id`→`sn_hr_integrations_external_interface`, `source`→`sn_hr_integrations_source` |  |
| `sn_hr_integrations_todo_inbound` | Pulled To-do |  | 13 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `extn_system`→`sn_hr_integrations_source` |  |
| `sn_hr_integrations_todo_inbound_staging` | Pulled To-do Staging | `sn_hr_integrations_staging` | 6 |  |  |
| `sn_hr_integrations_todo_outbound` | To-do Mapping |  | 11 | `extn_system`→`sn_hr_integrations_source` |  |
| `sn_hr_integrations_todo_outbound_staging` | To-do Mapping Staging | `sn_hr_integrations_staging` | 5 |  |  |
| `sn_hr_integrations_user_form_status` | Form Filling Status |  | 8 | `profile`→[`sn_hr_core_profile`](../tables/sn_hr_core_profile.md) |  |
| `sn_hr_integrations_worker_profile` | HR Integrations Worker Profile | `sn_hr_integrations_staging` | 54 |  |  |

## Human Resources: Lifecycle Events

15 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_hr_le_activity` | Activity | `sn_hr_le_activity_base` | 30 | `activity_set`→`sn_hr_le_activity_set`, `activity_to_rescind`→`sn_hr_le_activity`, `approver_groups`→[`sys_user_group`](../tables/sys_user_group.md), `approver_users`→[`sys_user`](../tables/sys_user.md), `approvers`→`sn_hr_core_service_approval_option`, `badge`→`sn_hr_core_badge`, `cmdb_model`→`cmdb_serviceorder_product_model`, `email_template`→`sn_hr_core_email_content`, `flow`→`sys_hub_flow`, `hr_criteria`→`sn_hr_core_criteria`, `hr_template`→`sn_hr_core_template`, `member_of`→`sn_hr_le_activity`, `owning_group`→[`sys_user_group`](../tables/sys_user_group.md), `recipient_groups`→[`sys_user_group`](../tables/sys_user_group.md), `recipient_users`→[`sys_user`](../tables/sys_user.md), `system_template`→`sys_template` | One activity in a stage. |
| `sn_hr_le_activity_base` | Activity Base | [`sys_metadata`](../tables/sys_metadata.md) | 9 | `audience`→`sn_cd_audience`, `fulfiller_activity`→`sn_hr_le_fulfiller_activity_config`, `hr_service`→[`sn_hr_core_service`](../tables/sn_hr_core_service.md) |  |
| `sn_hr_le_activity_field_mapping` | Activity Field Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 13 | `activity`→`sn_hr_le_activity_base`, `map_to_flow_input`→`sys_hub_flow_input`, `map_to_variable`→`item_option_new` |  |
| `sn_hr_le_activity_set` | Activity Set | [`sys_metadata`](../tables/sys_metadata.md) | 23 | `activity_set_dependencies`→`sn_hr_le_activity_set`, `audience`→`sn_cd_audience`, `le_type`→`sn_hr_le_type` | A stage of a lifecycle event. |
| `sn_hr_le_activity_set_context` | Activity Set Context |  | 10 | `activity_set`→`sn_hr_le_activity_set`, `flow_context`→`sys_flow_context`, `hr_case`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md) | Progress of a stage in one case. |
| `sn_hr_le_activity_status` | Activity Status |  | 15 | `activity`→`sn_hr_le_activity_base`, `activity_set_context`→`sn_hr_le_activity_set_context` | Progress of an activity in one case. |
| `sn_hr_le_builder_ui_configuration` | LE UI Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 15 |  |  |
| [`sn_hr_le_case`](../tables/sn_hr_le_case.md) | HR Lifecycle Events Case | [`sn_hr_core_case`](../tables/sn_hr_core_case.md) | 4 |  | A lifecycle event case: a larger process around an employee, such as onboarding, a move or leaving the company. |
| `sn_hr_le_case_log` | HR Lifecycle Events Case Log |  | 13 | `activity`→`sn_hr_le_activity`, `activity_set_context`→`sn_hr_le_activity_set_context`, `activity_status`→`sn_hr_le_activity_status`, `hr_case`→[`sn_hr_core_case`](../tables/sn_hr_core_case.md) |  |
| `sn_hr_le_employee_request` | Employee Request | `sn_hr_le_activity_base` | 4 | `activity_sets`→`sn_hr_le_activity_set`, `le_type`→`sn_hr_le_type`, `requester`→`sn_hr_core_service_approval_option` |  |
| `sn_hr_le_fulfiller_activity_config` | Fulfiller Activity Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 14 | `application`→`sm_config`, `badge`→`sn_hr_core_badge`, `catalog`→`sc_catalog`, `flow`→`sys_hub_flow` |  |
| `sn_hr_le_fulfiller_activity_config_mapping` | Fulfiller Activity Configuration Mapping | [`sys_metadata`](../tables/sys_metadata.md) | 6 | `activity_type_config`→`sn_hr_le_fulfiller_activity_config` |  |
| `sn_hr_le_future_todo` | Future To-dos |  | 14 | `activity_set_context`→`sn_hr_le_activity_set_context`, `assigned_to`→[`sys_user`](../tables/sys_user.md), `le_activity`→`sn_hr_le_activity` |  |
| `sn_hr_le_playbook_card_config` | HR Playbook Card Configuration | [`sys_metadata`](../tables/sys_metadata.md) | 8 | `activity_type`→`sys_pd_activity_type`, `type_vals`→`sys_pd_activity_type_prop` |  |
| `sn_hr_le_type` | Lifecycle Event Type | [`sys_metadata`](../tables/sys_metadata.md) | 8 |  | A kind of lifecycle event. |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
