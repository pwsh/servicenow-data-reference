---
title: References by target table
kind: graph
release: brazil
---

# Which columns point at which table

Use this to find join paths: e.g. every column that holds a `sys_user` sys_id. Columns are inherited by all subclasses of the defining table.

## → `alm_asset` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `parent` | reference | 2 |
| `asset_task` | `asset` | reference | 0 |
| `clm_m2m_contract_asset` | `asset` | reference | 0 |
| `clm_m2m_contract_asset` | `cmn_like_kind_returned_asset` | reference | 0 |
| `cmdb_ci` | `asset` | reference | 95 |
| `fm_expense_line` | `asset` | reference | 0 |
| `sm_order` | `asset` | reference | 2 |
| `sm_task` | `asset` | reference | 2 |
| `sn_customerservice_case` | `asset` | reference | 0 |
| `sn_grc_profile` | `alm_asset` | reference | 0 |

## → `alm_entitlement` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_sam_sw_install` | `entitlement` | reference | 0 |

## → `alm_fixed_assets` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `fm_expense_line` | `fixed_asset` | reference | 0 |

## → `alm_license` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_entitlement` | `licensed_by` | reference | 0 |
| `alm_license` | `merged_into` | reference | 0 |
| `alm_license` | `source_entitlement` | reference | 0 |
| `cmdb_ci_business_app` | `software_license` | reference | 0 |

## → `alm_stockroom` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `stockroom` | reference | 2 |
| `asset_task` | `stockroom` | reference | 0 |
| `proc_po` | `ship_to` | reference | 0 |
| `proc_rec_slip` | `stockroom` | reference | 0 |

## → `apm_application_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_app` | `application_category` | reference | 0 |

## → `apm_application_family` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_app` | `apm_application_family` | reference | 0 |

## → `apm_application_profile` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `apm_application_profile_indicator` | `apm_application_profile` | reference | 0 |
| `cmdb_ci_business_app` | `apm_application_profile` | reference | 0 |

## → `apm_application_profile_indicator` (display field `apm_metric`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `apm_app_indicator_score` | `apm_application_profile_indicator` | reference | 0 |

## → `apm_idea_action` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `dmn_demand` | `apm_idea_action` | reference | 0 |
| `pm_project` | `apm_idea_action` | reference | 1 |

## → `apm_metric` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `apm_application_profile_indicator` | `apm_metric` | reference | 0 |

## → `asmt_assessment` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `assessment_group` | reference | 0 |
| `asmt_metric_result` | `assessment_group` | reference | 0 |

## → `asmt_assessment_instance` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `sn_grc_parent` | reference | 0 |
| `asmt_metric_result` | `instance` | reference | 0 |
| `change_risk_details` | `asmt_assessment_instance` | reference | 0 |
| `sn_hr_core_task` | `survey_instance` | reference | 0 |

## → `asmt_assessment_instance_question` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric_result` | `instance_question` | reference | 0 |

## → `asmt_condition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `trigger_condition` | reference | 0 |

## → `asmt_custom_metric` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric` | `custom_metric` | reference | 0 |

## → `asmt_metric` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric` | `depends_on` | reference | 0 |
| `asmt_metric_result` | `metric` | reference | 0 |
| `asmt_metric_type` | `sample_metric` | reference | 1 |

## → `asmt_metric_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `apm_metric` | `asmt_metric_category` | reference | 0 |
| `asmt_metric` | `category` | reference | 0 |

## → `asmt_metric_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric` | `correct_answer_choice` | glide_list | 0 |
| `asmt_metric` | `displayed_when` | glide_list | 0 |
| `asmt_metric_result` | `metric_definition` | reference | 0 |

## → `asmt_metric_type` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `apm_metric` | `asmt_metric_type` | reference | 0 |
| `asmt_assessment_instance` | `metric_type` | reference | 0 |
| `asmt_metric` | `metric_type` | reference | 0 |
| `sn_grc_content` | `attestation` | reference | 3 |
| `sn_grc_item` | `attestation` | reference | 2 |
| `sn_hr_core_task` | `survey` | reference | 0 |

## → `asmt_signature` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `signature` | reference | 0 |
| `asmt_metric_type` | `signature` | reference | 1 |

## → `asmt_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric` | `template` | reference | 0 |

## → `asmt_template_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric` | `correct_answer_template` | glide_list | 0 |
| `asmt_metric` | `displayed_when_template` | glide_list | 0 |
| `asmt_metric_result` | `template_definition` | reference | 0 |

## → `asset_task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `clm_m2m_contract_asset` | `current_task` | reference | 0 |
| `proc_po_item` | `asset_task` | reference | 0 |

## → `ast_contract` (display field `vendor_contract`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `ast_contract` | `parent_contract` | reference | 0 |
| `clm_m2m_contract_asset` | `cmn_lease_extension_contract` | reference | 0 |
| `clm_m2m_contract_asset` | `contract` | reference | 0 |
| `contract_rel_ci` | `contract` | reference | 0 |
| `fm_expense_line` | `contract` | reference | 0 |
| `proc_po` | `contract` | reference | 0 |
| `service_offering` | `contract` | reference | 0 |
| `sn_cm_core_contract_request` | `parent_contract` | reference | 0 |
| `sn_cm_core_contract_request` | `previous_contract` | reference | 0 |
| `sn_grc_profile` | `ast_contract` | reference | 0 |
| `sn_risk_risk` | `insurance_contract` | reference | 0 |
| `task` | `contract` | reference | 41 |

## → `awa_queue` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_task` | `awa_queue` | reference | 0 |

## → `business_calendar` (display field `label`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `business_calendar` | `parent` | reference | 1 |
| `business_calendar_span` | `calendar` | reference | 3 |

## → `business_calendar_span_name` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `business_calendar_span` | `span_name` | reference | 3 |

## → `business_unit` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `business_unit` | `parent` | reference | 0 |
| `cmdb_ci` | `business_unit` | reference | 95 |
| `cmdb_ci_business_app` | `business_unit` | reference | 0 |
| `cmn_department` | `business_unit` | reference | 0 |
| `dmn_demand` | `business_unit` | reference | 0 |
| `dmn_demand` | `impacted_business_units` | glide_list | 0 |
| `pm_portfolio` | `business_unit` | reference | 0 |
| `pm_project` | `business_unit` | reference | 1 |
| `pm_project` | `impacted_business_units` | glide_list | 1 |
| `sn_bia_analysis` | `business_unit` | reference | 0 |

## → `certificate_domain` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_certificate` | `subject_alternative_name` | glide_list | 0 |

## → `change_request` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `copied_from` | reference | 0 |
| `change_risk_details` | `change_request` | reference | 0 |
| `change_task` | `change_request` | reference | 0 |
| `dmn_demand` | `change` | reference | 0 |
| `incident` | `caused_by` | reference | 0 |
| `incident` | `rfc` | reference | 0 |
| `problem` | `rfc` | reference | 0 |
| `sn_customerservice_case` | `caused_by` | reference | 0 |
| `sn_customerservice_case` | `change` | reference | 0 |
| `sn_devops_change_reference` | `change_request` | reference | 0 |
| `sn_devops_step_execution` | `change_request` | reference | 0 |
| `sn_si_incident` | `change_request` | reference | 0 |
| `sn_vulc_result_group` | `change_request` | reference | 0 |
| `std_change_proposal` | `change_requests` | glide_list | 0 |
| `std_change_proposal` | `created_from_change` | reference | 0 |

## → `change_risk_asmt` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_risk_details` | `change_risk_asmt` | reference | 0 |

## → `change_task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `on_hold_task` | glide_list | 0 |

## → `chg_model` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `chg_model` | reference | 0 |
| `sn_devops_step` | `change_model` | reference | 0 |

## → `chg_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `chg_model_template` | reference | 0 |

## → `clm_condition_checker` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `ast_contract` | `expiration` | reference | 0 |

## → `cmdb_application_product_model` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `ast_contract` | `application_model` | reference | 0 |
| `cmdb_software_product_model` | `application_model` | reference | 0 |

## → `cmdb_ci` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `ci` | reference | 2 |
| `alm_entitlement` | `allocated_to` | reference | 0 |
| `apm_app_indicator_score` | `cmdb_ci_business_app` | reference | 0 |
| `apm_app_score` | `cmdb_ci_business_app` | reference | 0 |
| `cmdb_ci` | `duplicate_of` | reference | 95 |
| `cmdb_ci_db_catalog` | `database_instance` | reference | 0 |
| `cmdb_ci_ip_address` | `owned_by_cmdb_ci` | reference | 0 |
| `cmdb_ci_lb_interface` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_pool` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_pool_member` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_service` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_vlan` | `load_balancer` | reference | 0 |
| `cmdb_ci_network_adapter` | `cmdb_ci` | reference | 0 |
| `cmdb_ci_outage` | `cmdb_ci` | reference | 0 |
| `cmdb_health_result` | `ci` | reference | 0 |
| `cmdb_key_value` | `configuration_item` | reference | 0 |
| `cmdb_outage_ci_mtom` | `ci_item` | reference | 0 |
| `cmdb_rel_ci` | `child` | reference | 0 |
| `cmdb_rel_ci` | `parent` | reference | 0 |
| `cmdb_sam_sw_install` | `installed_on` | reference | 0 |
| `cmdb_serial_number` | `cmdb_ci` | reference | 0 |
| `cmdb_software_instance` | `installed_on` | reference | 0 |
| `contract_rel_ci` | `ci_item` | reference | 0 |
| `fm_expense_line` | `ci` | reference | 0 |
| `incident_alert` | `source_ci` | reference | 0 |
| `kb_knowledge` | `cmdb_ci` | reference | 1 |
| `sc_req_item` | `configuration_item` | reference | 0 |
| `sn_apm_tpm_discovered_technology` | `installed_on` | reference | 0 |
| `sn_bia_dependency` | `configuration_item` | reference | 0 |
| `sn_devops_step` | `configuration_item` | reference | 0 |
| `sn_grc_profile` | `cmdb_ci` | reference | 0 |
| `sn_vul_app_vulnerable_item` | `cmdb_ci` | reference | 0 |
| `sn_vul_detection` | `cmdb_ci` | reference | 0 |
| `sn_vul_remediation_task` | `cmdb_ci` | reference | 0 |
| `sn_vul_vulnerable_item` | `cmdb_ci` | reference | 0 |
| `sn_vulc_result` | `cmdb_ci` | reference | 0 |
| `svc_ci_assoc` | `ci_id` | reference | 0 |
| `task` | `cmdb_ci` | reference | 41 |
| `task_ci` | `ci_item` | reference | 0 |
| `task_ci` | `swapped_ci` | reference | 0 |
| `task_cmdb_ci_service` | `cmdb_ci_service` | reference | 0 |

## → `cmdb_ci_app_server` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_disco_certmgmt_task` | `application_server` | glide_list | 0 |

## → `cmdb_ci_appl` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_disco_certmgmt_certificate_task` | `application` | reference | 0 |
| `sn_disco_certmgmt_task` | `application` | glide_list | 0 |
| `sn_disco_firewall_rule_task` | `application` | reference | 0 |

## → `cmdb_ci_avi_controller_cluster` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_avi_controller` | `avi_cluster` | reference | 0 |
| `cmdb_ci_avi_tenant` | `avi_cluster` | reference | 0 |

## → `cmdb_ci_avi_tenant` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_lb_service` | `avi_tenant` | reference | 0 |

## → `cmdb_ci_business_app` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_app` | `platform_host` | reference | 0 |
| `cmdb_ci_business_app` | `target_business_app` | reference | 0 |
| `dmn_demand` | `business_applications` | glide_list | 0 |
| `pm_project` | `business_applications` | glide_list | 1 |
| `sn_apm_tpm_business_application_risk` | `cmdb_ci_business_app` | reference | 0 |
| `sn_apm_tpm_discovered_technology` | `business_application` | reference | 0 |
| `sn_devops_app` | `business_app` | reference | 0 |
| `sn_vul_app_vulnerable_item` | `business_application` | reference | 0 |
| `sn_vul_entry` | `business_application` | reference | 2 |
| `sn_vul_entry` | `business_applications` | glide_list | 2 |
| `sn_vulc_test` | `business_application` | reference | 0 |
| `sn_vulc_test` | `business_applications` | glide_list | 0 |
| `task` | `cmdb_ci_business_app` | reference | 41 |
| `task_cmdb_ci_business_app` | `business_application` | reference | 0 |

## → `cmdb_ci_business_capability` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_capability` | `parent` | reference | 0 |
| `dmn_demand` | `business_capabilities` | glide_list | 0 |
| `pm_project` | `business_capabilities` | glide_list | 1 |

## → `cmdb_ci_business_process` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_app` | `apm_business_process` | reference | 0 |
| `cmdb_ci_business_process` | `parent` | reference | 0 |

## → `cmdb_ci_certificate` (display field `subject_common_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_certificate` | `issuer` | reference | 0 |
| `cmdb_ci_certificate` | `root_issuer` | reference | 0 |
| `sn_disco_certmgmt_certificate_task` | `root_issuer` | reference | 0 |
| `sn_disco_certmgmt_cmdb_installed_certificate` | `certificate` | reference | 0 |
| `sn_disco_certmgmt_task` | `certificate` | reference | 0 |

## → `cmdb_ci_cloud_service_account` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_cloud_service_account` | `accessor_account` | reference | 0 |
| `cmdb_ci_cloud_service_account` | `parent_account` | reference | 0 |
| `cmdb_ci_db_instance` | `cloud_service_account` | reference | 5 |
| `cmdb_ci_vm_object` | `cloud_service_account` | reference | 10 |

## → `cmdb_ci_computer` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_infra_service` | `provided_by` | reference | 2 |

## → `cmdb_ci_db_instance` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_db_catalog` | `instance` | reference | 0 |

## → `cmdb_ci_firewall_manager` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_firewall_device` | `firewall_manager` | reference | 0 |
| `cmdb_ci_firewall_sec_policy` | `firewall_manager` | reference | 0 |

## → `cmdb_ci_group` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_disco_certmgmt_certificate_task` | `installer_group` | reference | 0 |
| `sn_disco_certmgmt_certificate_task` | `maintenance_group` | reference | 0 |

## → `cmdb_ci_lb_bigip` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_lb_bigip` | `failover_peer` | reference | 0 |

## → `cmdb_ci_lb_pool` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_lb_pool_member` | `pool` | reference | 0 |
| `cmdb_ci_lb_service` | `pool` | reference | 0 |

## → `cmdb_ci_lb_service` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_lb_pool` | `service` | reference | 0 |

## → `cmdb_ci_logical_datacenter` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_db_instance` | `logical_datacenter` | reference | 5 |
| `cmdb_ci_vm_object` | `logical_datacenter` | reference | 10 |

## → `cmdb_ci_network_adapter` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_ip_address` | `nic` | reference | 0 |

## → `cmdb_ci_outage` (display field `short_description`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_outage_ci_mtom` | `outage` | reference | 0 |
| `task_outage` | `outage` | reference | 0 |

## → `cmdb_ci_query_based_service` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task_ci` | `added_from_dynamic_ci` | reference | 0 |

## → `cmdb_ci_rubrik_cluster` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_db_mssql_instance` | `cluster_name` | reference | 0 |
| `cmdb_ci_db_ora_instance` | `cluster_name` | reference | 0 |
| `cmdb_ci_rubrik_db_ora_rac` | `cluster_name` | reference | 0 |
| `cmdb_ci_rubrik_sla_domain` | `cluster_name` | reference | 0 |
| `cmdb_ci_server` | `cluster_name` | reference | 25 |
| `cmdb_ci_vmware_instance` | `cluster_name` | reference | 0 |

## → `cmdb_ci_rubrik_db_ora_rac` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_db_ora_instance` | `rac_name` | reference | 0 |

## → `cmdb_ci_rubrik_sla_domain` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_db_ora_instance` | `effective_sla_domain_name` | reference | 0 |
| `cmdb_ci_vmware_instance` | `effective_sla_domain_name` | reference | 0 |

## → `cmdb_ci_sdlc_component` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_app` | `sdlc_component` | reference | 0 |

## → `cmdb_ci_server` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_aix_server` | `mainframe` | reference | 0 |
| `cmdb_ci_db_mssql_instance` | `host` | reference | 0 |
| `cmdb_ci_db_ora_instance` | `host` | reference | 0 |
| `cmdb_ci_server` | `dr_backup` | reference | 25 |
| `cmdb_ci_vm_object` | `server` | reference | 10 |
| `sn_disco_certmgmt_cmdb_installed_certificate` | `server` | reference | 0 |

## → `cmdb_ci_service` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service` | `parent` | reference | 8 |
| `cmdb_ci_service` | `published_ref` | reference | 8 |
| `service_offering` | `parent` | reference | 0 |
| `sn_apm_tpm_discovered_technology` | `business_service` | reference | 0 |
| `sn_apm_tpm_service_software_model` | `business_service` | reference | 0 |
| `sn_devops_step` | `business_service` | reference | 0 |
| `sn_disco_firewall_rule_task` | `service` | glide_list | 0 |
| `sn_vul_entry` | `service` | reference | 2 |
| `sn_vul_entry` | `services` | glide_list | 2 |
| `sn_vulc_test` | `service` | reference | 0 |
| `sn_vulc_test` | `services` | glide_list | 0 |
| `svc_ci_assoc` | `service_id` | reference | 0 |
| `task` | `business_service` | reference | 41 |

## → `cmdb_ci_service_auto` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_disco_certmgmt_task` | `application_services` | glide_list | 0 |

## → `cmdb_ci_spkg` (display field `package_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_instance` | `software` | reference | 0 |

## → `cmdb_ci_vcenter` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_vcenter_server_obj` | `vcenter_ref` | reference | 1 |
| `cmdb_ci_vmware_instance` | `vcenter_ref` | reference | 0 |

## → `cmdb_ci_vm_object` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_hardware` | `cmdb_ci_vm_object` | reference | 32 |

## → `cmdb_data_classification` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_information_object` | `classification` | glide_list | 0 |

## → `cmdb_depreciation` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `depreciation` | reference | 2 |
| `cmdb_model` | `depreciation` | reference | 3 |

## → `cmdb_group` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_query_based_service` | `cmdb_group` | reference | 0 |

## → `cmdb_hardware_model_lifecycle` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_apm_tpm_technology_lifecycle` | `hardware_lifecycles` | glide_list | 0 |

## → `cmdb_health_metric` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_health_result` | `metric` | reference | 0 |

## → `cmdb_health_metric_status` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_health_result` | `metric_status` | reference | 0 |

## → `cmdb_m2m_model_component` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `model_component_id` | reference | 2 |
| `cmdb_model` | `main_component` | reference | 3 |

## → `cmdb_model` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `model` | reference | 2 |
| `asset_task` | `model` | reference | 0 |
| `ast_contract` | `contract_model` | reference | 0 |
| `cmdb_ci` | `model_id` | reference | 95 |
| `dmn_demand` | `model_id` | reference | 0 |
| `planned_task` | `model_id` | reference | 4 |
| `proc_po_item` | `model` | reference | 0 |
| `sc_cat_item` | `model` | reference | 3 |
| `sm_order` | `template` | reference | 2 |
| `sm_task` | `template` | reference | 2 |
| `sn_apm_tpm_discovered_technology` | `hardware_model` | reference | 0 |
| `sn_apm_tpm_technology_lifecycle` | `hardware_model` | reference | 0 |
| `sn_customerservice_case` | `product` | reference | 0 |
| `sn_vul_app_vulnerable_item` | `product_model` | reference | 0 |

## → `cmdb_model_category` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `model_category` | reference | 2 |
| `cmdb_model` | `cmdb_model_category` | glide_list | 3 |
| `cmdb_model_category` | `parent` | reference | 0 |
| `cmdb_model_category` | `parent_cateogry` | reference | 0 |

## → `cmdb_model_unit` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_model` | `asset_tracking_unit` | reference | 3 |

## → `cmdb_ot_entity` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci` | `cmdb_ot_entity` | reference | 95 |

## → `cmdb_rel_type` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_rel_ci` | `type` | reference | 0 |

## → `cmdb_running_process` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_appl` | `running_process` | reference | 20 |

## → `cmdb_sam_sw_discovery_model` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_sam_sw_install` | `discovery_model` | reference | 0 |
| `sn_apm_tpm_discovered_technology` | `discovered_model` | reference | 0 |
| `sn_apm_tpm_technology_lifecycle` | `discovered_model` | reference | 0 |

## → `cmdb_sam_sw_install` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_appl` | `software_install` | reference | 20 |
| `cmdb_ci_hardware` | `os_install` | reference | 32 |
| `cmdb_sam_sw_install` | `primary_install` | reference | 0 |
| `sn_vul_vulnerable_item` | `installation` | reference | 0 |

## → `cmdb_software_product_model` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `software_model` | reference | 0 |
| `cmdb_ci_business_app` | `cmdb_software_product_model` | reference | 0 |
| `cmdb_sam_sw_install` | `inferred_suite` | reference | 0 |
| `cmdb_sam_sw_install` | `software_model` | reference | 0 |
| `cmdb_software_product_model` | `next_version` | reference | 0 |
| `dmn_demand` | `software_model` | reference | 0 |
| `planned_task` | `software_model` | reference | 4 |
| `sn_apm_tpm_service_software_model` | `software_model` | reference | 0 |

## → `cmdb_sw_license_calculation` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `license_type` | reference | 0 |

## → `cmn_building` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user` | `building` | reference | 2 |

## → `cmn_cost_center` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `cost_center` | reference | 2 |
| `ast_contract` | `cost_center` | reference | 0 |
| `cmdb_ci` | `cost_center` | reference | 95 |
| `cmn_cost_center` | `parent` | reference | 0 |
| `cmn_department` | `cost_center` | reference | 0 |
| `fm_expense_line` | `cost_center` | reference | 0 |
| `sys_user` | `cost_center` | reference | 2 |
| `sys_user_group` | `cost_center` | reference | 0 |

## → `cmn_department` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `department` | reference | 2 |
| `cmdb_ci` | `department` | reference | 95 |
| `cmdb_ci_business_app` | `department` | reference | 0 |
| `cmn_department` | `parent` | reference | 0 |
| `dmn_demand` | `department` | reference | 0 |
| `pm_portfolio` | `department` | reference | 0 |
| `pm_project` | `department` | reference | 1 |
| `proc_po` | `department` | reference | 0 |
| `sn_bia_analysis` | `department` | reference | 0 |
| `sn_grc_profile` | `cmn_department` | reference | 0 |
| `sn_hr_core_case` | `department` | reference | 2 |
| `sn_hr_core_job` | `department` | reference | 0 |
| `sn_hr_core_position` | `department` | reference | 0 |
| `sn_si_incident` | `department` | glide_list | 0 |
| `sys_user` | `department` | reference | 2 |

## → `cmn_location` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `location` | reference | 2 |
| `ast_contract` | `location` | reference | 0 |
| `cmdb_ci` | `location` | reference | 95 |
| `cmn_cost_center` | `location` | reference | 0 |
| `cmn_location` | `parent` | reference | 0 |
| `cmn_location` | `primary_location` | reference | 0 |
| `interaction` | `location` | reference | 0 |
| `proc_po` | `bill_to` | reference | 0 |
| `proc_po` | `location` | reference | 0 |
| `sc_cat_item` | `location` | reference | 3 |
| `sn_grc_profile` | `cmn_location` | reference | 0 |
| `sn_hr_core_job` | `location` | reference | 0 |
| `sn_hr_core_profile` | `location` | reference | 0 |
| `sys_user` | `location` | reference | 2 |
| `task` | `location` | reference | 41 |

## → `cmn_location_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_location` | `type` | glide_list | 0 |

## → `cmn_notif_device` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_rota_esc_step_def` | `cmn_notif_devices` | glide_list | 0 |

## → `cmn_relative_duration` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `contract_sla` | `duration_type` | reference | 0 |

## → `cmn_rota` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_rota_escalation_set` | `cmn_rota` | reference | 0 |
| `cmn_rota_roster` | `rota` | reference | 0 |

## → `cmn_rota_escalation_set` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_rota_esc_step_def` | `escalation_set` | reference | 0 |

## → `cmn_rota_roster` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_rota` | `catch_all_roster` | reference | 0 |
| `cmn_rota_esc_step_def` | `cmn_rota_roster_rtm` | reference | 0 |
| `cmn_rota_esc_step_def` | `cmn_rota_rosters` | glide_list | 0 |
| `cmn_rota_member` | `roster` | reference | 0 |
| `roster_schedule_span` | `roster` | reference | 0 |

## → `cmn_schedule` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci` | `maintenance_schedule` | reference | 95 |
| `cmdb_ci` | `schedule` | reference | 95 |
| `cmn_rota` | `based_on` | reference | 0 |
| `cmn_rota` | `schedule` | reference | 0 |
| `cmn_rota_member` | `rotation_schedule` | reference | 0 |
| `cmn_schedule_span` | `schedule` | reference | 2 |
| `contract_sla` | `schedule` | reference | 0 |
| `pm_project` | `schedule` | reference | 1 |
| `resource_plan` | `planned_schedule` | reference | 0 |
| `sys_user` | `schedule` | reference | 2 |
| `task_sla` | `schedule` | reference | 0 |

## → `cmn_schedule_span` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_schedule_span` | `parent` | reference | 2 |

## → `cmn_skill` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `resource_plan` | `skills` | glide_list | 0 |
| `sys_user_has_skill` | `skill` | reference | 0 |
| `task` | `skills` | glide_list | 41 |

## → `cmn_skill_contains` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user_has_skill` | `included_in_skill_instance` | reference | 0 |

## → `cmn_skill_level` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user_has_skill` | `skill_level` | reference | 0 |

## → `cmn_skill_level_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_skill` | `level_type` | reference | 0 |

## → `comm_plan` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `comm_task` | `comm_plan` | reference | 1 |

## → `comm_plan_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `comm_plan` | `comm_plan_definition` | reference | 1 |

## → `comm_plan_type_lookup` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `comm_plan` | `comm_plan_type` | reference | 1 |

## → `comm_task_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `comm_task` | `comm_task_definition` | reference | 1 |

## → `comm_task_type_lookup` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `comm_task` | `comm_task_type` | reference | 1 |

## → `contract_sla` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `contract_sla` | `sys_overrides` | reference | 0 |
| `task_sla` | `sla` | reference | 0 |

## → `core_company` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `beneficiary` | reference | 2 |
| `alm_asset` | `company` | reference | 2 |
| `alm_asset` | `vendor` | reference | 2 |
| `ast_contract` | `customer` | reference | 0 |
| `ast_contract` | `vendor` | reference | 0 |
| `business_unit` | `company` | reference | 0 |
| `cmdb_ci` | `company` | reference | 95 |
| `cmdb_ci` | `manufacturer` | reference | 95 |
| `cmdb_ci` | `vendor` | reference | 95 |
| `cmdb_ci_business_app` | `support_vendor` | reference | 0 |
| `cmdb_ci_business_app` | `vendor` | reference | 0 |
| `cmdb_ci_computer` | `cpu_manufacturer` | reference | 26 |
| `cmdb_ci_netgear` | `cpu_manufacturer` | reference | 4 |
| `cmdb_ci_netgear` | `firmware_manufacturer` | reference | 4 |
| `cmdb_ci_network_adapter` | `mac_manufacturer` | reference | 0 |
| `cmdb_model` | `company` | reference | 3 |
| `cmdb_model` | `manufacturer` | reference | 3 |
| `cmdb_sam_sw_install` | `norm_publisher` | reference | 0 |
| `cmn_department` | `company` | reference | 0 |
| `cmn_location` | `company` | reference | 0 |
| `contract_sla` | `vendor` | reference | 0 |
| `core_company` | `parent` | reference | 1 |
| `interaction` | `company` | reference | 0 |
| `problem_task` | `vendor` | reference | 0 |
| `proc_po` | `vendor` | reference | 0 |
| `proc_po_item` | `vendor` | reference | 0 |
| `sc_cat_item` | `vendor` | reference | 3 |
| `sm_order` | `assigned_vendor` | reference | 2 |
| `sm_task` | `assigned_vendor` | reference | 2 |
| `sn_grc_profile` | `core_company` | reference | 0 |
| `sn_risk_risk` | `vendor` | reference | 0 |
| `sn_vdr_risk_asmt_assessment` | `vendor` | reference | 0 |
| `sn_vdr_risk_asmt_vdr_tiering_assessment` | `vendor` | reference | 0 |
| `sys_user` | `company` | reference | 2 |
| `sys_user_group` | `vendors` | glide_list | 0 |
| `task` | `company` | reference | 41 |

## → `core_country` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_profile` | `country` | reference | 0 |
| `sn_hr_core_profile` | `country_of_birth` | reference | 0 |

## → `cost_plan` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `fm_expense_line` | `cost_plan` | reference | 0 |

## → `csm_consumer` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `consumer` | reference | 2 |
| `ast_contract` | `consumer` | reference | 0 |
| `cmn_location` | `consumer` | reference | 0 |
| `interaction` | `consumer` | reference | 0 |
| `sn_customerservice_case` | `consumer` | reference | 0 |
| `sn_customerservice_case` | `related_party_consumers` | glide_list | 0 |

## → `customer_account` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `account` | reference | 2 |
| `ast_contract` | `account` | reference | 0 |
| `customer_account` | `account_parent` | reference | 0 |
| `customer_contact` | `account` | reference | 0 |
| `interaction` | `account` | reference | 0 |
| `sn_customerservice_case` | `account` | reference | 0 |
| `sn_customerservice_case` | `partner` | reference | 0 |

## → `customer_contact` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `primary_contact` | reference | 2 |
| `customer_account` | `primary_contact` | reference | 0 |
| `interaction` | `contact` | reference | 0 |
| `sn_customerservice_case` | `contact` | reference | 0 |
| `sn_customerservice_case` | `partner_contact` | reference | 0 |

## → `discovery_classy_proc` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_appl` | `classifier` | reference | 20 |

## → `discovery_credentials` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_cloud_service_account` | `discovery_credentials` | reference | 0 |

## → `discovery_status` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task_ci` | `discovery` | reference | 0 |
| `task_cmdb_ci_service` | `discovery` | reference | 0 |

## → `dmn_demand` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pm_project` | `demand` | reference | 1 |

## → `dms_document` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_task` | `hr_task_document` | reference | 0 |

## → `dynamic_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `risk_and_compliance_category` | reference | 0 |
| `pm_project` | `proj_dynamic_category` | reference | 1 |

## → `fiscal_period` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `apm_app_indicator_score` | `fiscal_period` | reference | 0 |
| `apm_app_score` | `fiscal_period` | reference | 0 |
| `fiscal_period` | `fiscal_year` | reference | 0 |
| `fiscal_period` | `parent_period` | reference | 0 |
| `sn_apm_tpm_technology_risk` | `fiscal_period` | reference | 0 |

## → `fm_expense_line` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `fm_expense_line` | `base_expense` | reference | 0 |
| `fm_expense_line` | `parent` | reference | 0 |

## → `fm_rate_card` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `fm_expense_line` | `rate_card` | reference | 0 |

## → `goal` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `dmn_demand` | `goal` | reference | 0 |
| `dmn_demand` | `goals` | glide_list | 0 |
| `pm_project` | `goal` | reference | 1 |
| `pm_project` | `goals` | glide_list | 1 |

## → `idea` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `dmn_demand` | `idea` | reference | 0 |

## → `incident` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident` | `parent_incident` | reference | 0 |
| `incident_alert` | `source_incident` | reference | 0 |
| `incident_task` | `incident` | reference | 0 |
| `sn_customerservice_case` | `incident` | reference | 0 |
| `sn_si_incident` | `incident` | reference | 0 |

## → `incident_alert` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident_alert_task` | `incident_alert` | reference | 0 |

## → `interaction` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `interaction` | `parent` | reference | 0 |
| `sc_request` | `parent_interaction` | reference | 0 |

## → `item_option_new` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_item_option` | `item_option_new` | reference | 0 |

## → `kb_article_checklist_summary` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `latest_aqi` | reference | 1 |

## → `kb_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `kb_category` | reference | 1 |

## → `kb_knowledge` (display field `display_number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `base_version` | reference | 1 |
| `kb_knowledge` | `replacement_article` | reference | 1 |
| `sn_audit_engagement` | `kb_article` | reference | 0 |
| `sn_audit_engagement` | `kb_article_draft` | reference | 0 |
| `sn_compliance_policy` | `kb_article` | reference | 0 |

## → `kb_knowledge_base` (display field `title`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `kb_knowledge_base` | reference | 1 |
| `sn_audit_engagement` | `kb_knowledge_base` | reference | 0 |
| `sn_compliance_policy` | `kb_knowledge_base` | reference | 0 |

## → `kb_knowledge_summary` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `summary` | reference | 1 |

## → `kb_quality_checklist` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge_base` | `checklist` | reference | 0 |

## → `kb_template_known_error_article` (display field `display_number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `problem` | `primary_known_error_article` | reference | 0 |

## → `kb_version` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `version` | reference | 1 |

## → `ldap_server_config` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user` | `ldap_server` | reference | 2 |

## → `life_cycle_stage` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `life_cycle_stage` | reference | 2 |
| `ast_contract` | `life_cycle_stage` | reference | 0 |
| `cmdb_ci` | `life_cycle_stage` | reference | 95 |
| `cmdb_model` | `life_cycle_stage` | reference | 3 |
| `cmn_location` | `life_cycle_stage` | reference | 0 |

## → `life_cycle_stage_status` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `life_cycle_stage_status` | reference | 2 |
| `ast_contract` | `life_cycle_stage_status` | reference | 0 |
| `cmdb_ci` | `life_cycle_stage_status` | reference | 95 |
| `cmdb_model` | `life_cycle_stage_status` | reference | 3 |
| `cmn_location` | `life_cycle_stage_status` | reference | 0 |

## → `live_group_profile` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_indicators` | `live_group_profile` | reference | 0 |

## → `major_incident_trigger_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident` | `trigger_rule` | reference | 0 |

## → `on_call_escalation_comm` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `on_call_escalation` | `acknowledged_comm` | reference | 0 |

## → `on_call_escalation_level` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `on_call_escalation` | `parent_escalation_level` | reference | 0 |

## → `on_call_group_escalation` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_rota_escalation_set` | `group_escalation` | reference | 0 |

## → `pa_aggregates` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_aggregates` | `sys_overrides` | reference | 0 |
| `pa_indicators` | `default_aggregate` | reference | 0 |
| `pa_targets` | `aggregate` | reference | 0 |

## → `pa_breakdowns` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_breakdowns` | `sys_overrides` | reference | 0 |
| `pa_indicator_breakdowns` | `breakdown` | reference | 0 |
| `pa_indicators` | `managed_breakdown` | reference | 0 |
| `pa_scores_l1` | `breakdown` | reference | 0 |
| `pa_scores_l2` | `breakdown_level2` | reference | 0 |
| `pa_targets` | `breakdown` | reference | 0 |
| `pa_targets` | `breakdown_level2` | reference | 0 |
| `treemap_metric` | `default_breakdown` | reference | 1 |

## → `pa_cubes` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_cubes` | `sys_overrides` | reference | 0 |
| `pa_indicators` | `cube` | reference | 0 |

## → `pa_dimensions` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_breakdowns` | `dimension` | reference | 0 |
| `pa_dimensions` | `sys_overrides` | reference | 0 |

## → `pa_filters` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_breakdowns` | `default_filter` | reference | 0 |

## → `pa_indicator_breakdowns` (display field `indicator`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_indicator_breakdowns` | `sys_overrides` | reference | 0 |

## → `pa_indicators` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_indicator_breakdowns` | `indicator` | reference | 0 |
| `pa_indicators` | `linked_indicator` | reference | 0 |
| `pa_indicators` | `managing_indicator` | reference | 0 |
| `pa_scores_l1` | `indicator` | reference | 0 |
| `pa_targets` | `indicator` | reference | 0 |
| `treemap_metric` | `source_pa_indicator` | reference | 1 |

## → `pa_indicators_definition` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_indicators_definition` | `sys_overrides` | reference | 1 |

## → `pa_scores_l1` (display field `id`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_scores_l2` | `ref_id` | reference | 0 |

## → `pa_scripts` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_breakdowns` | `script` | reference | 0 |
| `pa_indicators` | `script` | reference | 0 |

## → `pa_target_color_schemes` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_targets` | `color_scheme` | reference | 0 |

## → `pa_targets` (display field `indicator`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_target_values` | `target` | reference | 0 |
| `pa_targets` | `sys_overrides` | reference | 0 |

## → `pa_units` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_indicators_definition` | `unit` | reference | 1 |
| `treemap_metric` | `unit` | reference | 1 |

## → `planned_task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `planned_task` | `end_date_derived_from` | reference | 4 |
| `planned_task` | `orig_sys_id` | reference | 4 |
| `planned_task` | `orig_top_task_id` | reference | 4 |
| `planned_task` | `start_date_derived_from` | reference | 4 |
| `planned_task` | `sub_tree_root` | reference | 4 |
| `planned_task` | `top_task` | reference | 4 |
| `resource_plan` | `top_task` | reference | 0 |
| `time_card` | `top_task` | reference | 0 |

## → `planned_task_rel_planned_task` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `planned_task` | `relation_applied` | reference | 4 |

## → `pm_portfolio` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_app` | `portfolio` | reference | 0 |
| `dmn_demand` | `portfolio` | reference | 0 |
| `planned_task` | `top_portfolio` | reference | 4 |
| `pm_project` | `primary_portfolio` | reference | 1 |
| `resource_plan` | `portfolio` | reference | 0 |

## → `pm_program` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `dmn_demand` | `primary_program` | reference | 0 |
| `planned_task` | `top_program` | reference | 4 |
| `pm_project` | `primary_program` | reference | 1 |
| `resource_plan` | `program` | reference | 0 |

## → `pm_project` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `dmn_demand` | `project` | reference | 0 |

## → `prb_model` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `problem` | `prb_model` | reference | 0 |

## → `prb_task_model` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `problem_task` | `prb_task_model` | reference | 0 |

## → `problem` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident` | `problem_id` | reference | 0 |
| `problem` | `duplicate_of` | reference | 0 |
| `problem_task` | `problem` | reference | 0 |
| `sn_customerservice_case` | `problem` | reference | 0 |
| `sn_si_incident` | `problem` | reference | 0 |

## → `proc_po` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `proc_po_item` | `purchase_order` | reference | 0 |
| `proc_rec_slip` | `purchase_order` | reference | 0 |

## → `proc_po_item` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `purchase_line` | reference | 2 |
| `proc_rec_slip_item` | `purchase_line` | reference | 0 |

## → `proc_rec_slip` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `proc_rec_slip_item` | `receiving_slip` | reference | 0 |

## → `proc_rec_slip_item` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `receiving_line` | reference | 2 |

## → `process_step` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sysapproval_approver` | `process_step` | reference | 0 |

## → `project_status` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pm_project` | `status_report` | reference | 1 |

## → `project_time_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `time_card` | `project_time_category` | reference | 0 |

## → `project_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pm_project` | `proj_type` | reference | 1 |

## → `rate_model` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `dmn_demand` | `rate_model` | reference | 0 |
| `pm_project` | `rate_model` | reference | 1 |
| `resource_plan` | `rate_model` | reference | 0 |

## → `rate_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `fm_expense_line` | `rate_type` | reference | 0 |
| `time_card` | `rate_type` | reference | 0 |

## → `resource_plan` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `time_card` | `resource_plan` | reference | 0 |

## → `resource_role` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `resource_plan` | `role` | reference | 0 |

## → `resource_type_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `fm_expense_line` | `resource_type` | reference | 0 |

## → `risk_conditions` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_risk_details` | `risk_condition` | reference | 0 |

## → `roster_schedule_span` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `roster_schedule_span_proposal` | `roster_schedule_span` | reference | 0 |

## → `roster_schedule_span_proposal` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `roster_schedule_span` | `roster_schedule_span_proposal` | reference | 0 |

## → `sam_saas_consumption_summary` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `consumption_summary` | reference | 0 |

## → `sam_sw_product_lifecycle` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_apm_tpm_technology_lifecycle` | `software_lifecycles` | glide_list | 0 |

## → `sam_sw_product_lifecycle_report` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_sam_sw_install` | `lifecycle` | reference | 0 |

## → `samp_language` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `language` | reference | 0 |

## → `samp_license_metric_result` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `license_metric_result` | reference | 0 |
| `cmdb_sam_sw_install` | `license_metric_result` | reference | 0 |

## → `samp_named_user_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `named_user_type` | reference | 0 |

## → `samp_oracle_option_set` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `database_option` | reference | 0 |

## → `samp_processor_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_hardware` | `processor_name` | reference | 32 |

## → `samp_product_result` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_sam_sw_install` | `product_result` | reference | 0 |

## → `samp_software_model_result` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_sam_sw_install` | `software_model_result` | reference | 0 |

## → `samp_subscription_usage_summary` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `usage_summary` | reference | 0 |

## → `samp_sw_entitlement_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `discovery_map` | reference | 0 |

## → `samp_sw_license_key` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_entitlement` | `license_key` | reference | 0 |

## → `samp_sw_license_metric` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `license_metric` | reference | 0 |
| `proc_po_item` | `license_metric` | reference | 0 |

## → `samp_sw_metric_group` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `metric_group` | reference | 0 |
| `proc_po_item` | `metric_group` | reference | 0 |

## → `samp_sw_product` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_sam_sw_install` | `inferred_suite_product` | reference | 0 |
| `cmdb_sam_sw_install` | `norm_product` | reference | 0 |
| `cmdb_software_product_model` | `product` | reference | 0 |
| `sn_apm_tpm_technology_lifecycle` | `software_product` | reference | 0 |

## → `samp_sw_product_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `publisher_part_number` | reference | 0 |

## → `samp_upgraded_entitlement` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `upgrade_entitlement` | reference | 0 |

## → `sc_cart_item` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_item_option` | `cart_item` | reference | 0 |

## → `sc_cat_item` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_model` | `product_catalog_item` | reference | 3 |
| `proc_po_item` | `product_catalog` | reference | 0 |
| `sc_cat_item` | `published_ref` | reference | 3 |
| `sc_req_item` | `cat_item` | reference | 0 |
| `sc_task` | `cat_item` | reference | 0 |
| `sn_hr_core_task` | `sc_cat_item` | reference | 0 |

## → `sc_cat_item_delivery_plan` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `delivery_plan` | reference | 3 |
| `task` | `delivery_plan` | reference | 41 |

## → `sc_cat_item_delivery_task` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `delivery_task` | reference | 41 |

## → `sc_cat_item_guide` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_req_item` | `order_guide` | reference | 0 |
| `sn_hr_core_task` | `order_guide` | reference | 0 |

## → `sc_cat_item_option` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_item_option` | `sc_cat_item_option` | reference | 0 |

## → `sc_cat_item_producer` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_service` | `producer` | reference | 0 |

## → `sc_catalog` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `sc_catalogs` | glide_list | 3 |
| `sc_req_item` | `sc_catalog` | reference | 0 |
| `sc_task` | `sc_catalog` | reference | 0 |
| `std_change_proposal` | `catalog` | reference | 0 |

## → `sc_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `category` | reference | 3 |
| `std_change_proposal` | `category` | reference | 0 |

## → `sc_ic_item_staging` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `sc_ic_item_staging` | reference | 3 |

## → `sc_item_option` (display field `value`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_item_option_mtom` | `sc_item_option` | reference | 0 |

## → `sc_ordered_item_link` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `ordered_item_link` | reference | 3 |

## → `sc_req_item` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `request_line` | reference | 2 |
| `proc_po_item` | `request_line` | reference | 0 |
| `sc_item_option_mtom` | `request_item` | reference | 0 |
| `sc_task` | `request_item` | reference | 0 |

## → `sc_request` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `proc_po` | `init_request` | reference | 0 |
| `sc_req_item` | `request` | reference | 0 |
| `sc_task` | `request` | reference | 0 |

## → `sc_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `sc_template` | reference | 3 |

## → `service_entitlement` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_customerservice_case` | `entitlement` | reference | 0 |

## → `service_offering` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `service_offering` | reference | 41 |
| `task_service_offering` | `service_offering` | reference | 0 |

## → `sla` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service` | `sla` | reference | 8 |

## → `sla_condition_class` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `contract_sla` | `condition_class` | reference | 0 |

## → `sm_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sm_order` | `request_category` | reference | 2 |

## → `sm_task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sm_task` | `cloned_from` | reference | 2 |

## → `sn_apm_data_domain` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_information_object` | `sn_apm_data_domain` | reference | 0 |

## → `sn_apm_tpm_technology_lifecycle` (display field `description`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_apm_tpm_discovered_technology` | `technology_lifecycle` | reference | 0 |

## → `sn_app_cs_social_social_profile` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_customerservice_case` | `sn_app_cs_social_social_profile` | reference | 0 |

## → `sn_apptmnt_booking_appointment_booking` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sm_task` | `appointment` | reference | 2 |

## → `sn_audit_advanced_engagement_project` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_audit_engagement` | `project` | reference | 0 |

## → `sn_audit_advanced_plan` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_audit_advanced_engagement_project` | `plan` | reference | 0 |
| `sn_audit_engagement` | `top_plan` | reference | 0 |

## → `sn_audit_engagement` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_issue` | `sn_audit_engagement` | reference | 0 |

## → `sn_audit_report_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_audit_engagement` | `report_template` | reference | 0 |

## → `sn_bcm_element_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bia_dependency` | `element_definition` | reference | 0 |
| `sn_bia_template` | `dependency_assessments` | glide_list | 0 |
| `sn_bia_template` | `primary_element_assessed` | reference | 0 |

## → `sn_bcm_impact_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bia_template` | `impact_categories` | glide_list | 0 |

## → `sn_bcm_impact_rating` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bia_result` | `impact_rating` | reference | 0 |

## → `sn_bcm_recovery_tier` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bia_analysis` | `recovery_tier` | reference | 0 |
| `sn_bia_dependency` | `recovery_tier` | reference | 0 |

## → `sn_bcm_timeframe` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bcm_recovery_tier` | `recovery_time_objectives` | glide_list | 0 |
| `sn_bia_analysis` | `adjusted_rpo` | reference | 0 |
| `sn_bia_analysis` | `adjusted_rto` | reference | 0 |
| `sn_bia_analysis` | `finalized_rpo` | reference | 0 |
| `sn_bia_analysis` | `finalized_rto` | reference | 0 |
| `sn_bia_analysis` | `maximum_tolerable_period_of_disruption` | reference | 0 |
| `sn_bia_analysis` | `recovery_point_objective` | reference | 0 |
| `sn_bia_analysis` | `recovery_time_objective` | reference | 0 |
| `sn_bia_dependency` | `recovery_point_objective` | reference | 0 |
| `sn_bia_dependency` | `recovery_time_objective` | reference | 0 |
| `sn_bia_dependency` | `required_data_backup` | reference | 0 |
| `sn_bia_dependency` | `required_recovery_timeframe` | reference | 0 |
| `sn_bia_result` | `disruption_duration` | reference | 0 |

## → `sn_bia_analysis` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bia_dependency` | `impact_analysis` | reference | 0 |
| `sn_bia_dependency` | `related_item_bia` | reference | 0 |
| `sn_bia_result` | `impact_analysis` | reference | 0 |

## → `sn_bia_category_result` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bia_result` | `category_result` | reference | 0 |

## → `sn_bia_dependency_group` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bia_dependency` | `dependency_group` | reference | 0 |

## → `sn_bia_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bia_analysis` | `template` | reference | 0 |

## → `sn_cm_core_contract_configuration` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_cm_core_contract_request` | `contract_configuration` | reference | 0 |

## → `sn_cm_core_contract_request` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_cm_core_contract_request` | `parent_contract_request` | reference | 0 |

## → `sn_cm_core_contract_template_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_cm_core_contract_request` | `template_rule` | reference | 0 |

## → `sn_cm_core_contract_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_cm_core_contract_request` | `contract_type` | glide_list | 0 |

## → `sn_cm_core_signer_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_cm_core_contract_request` | `signer_rule` | reference | 0 |

## → `sn_compliance_article_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_compliance_policy` | `article_template` | reference | 0 |

## → `sn_compliance_authority_document` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_issue` | `authority_document` | reference | 0 |

## → `sn_compliance_citation` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_compliance_m2m_statement_citation` | `sn_compliance_citation` | reference | 0 |

## → `sn_compliance_control` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_compliance_control` | `source_control` | reference | 0 |
| `sn_risk_m2m_risk_control` | `sn_compliance_control` | reference | 0 |

## → `sn_compliance_policy` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_compliance_policy` | `parent` | reference | 0 |
| `sn_grc_issue` | `policy` | reference | 0 |

## → `sn_compliance_policy_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_compliance_policy` | `policy_category` | glide_list | 0 |

## → `sn_compliance_policy_statement` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_compliance_m2m_statement_citation` | `sn_compliance_policy_statement` | reference | 0 |
| `sn_compliance_policy_statement` | `source_control_objective` | reference | 0 |

## → `sn_csm_consumer_profile` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `interaction` | `consumer_profile` | reference | 0 |
| `sn_customerservice_case` | `consumer_profile` | reference | 0 |

## → `sn_customerservice_case_report` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_customerservice_case` | `case_report` | reference | 0 |

## → `sn_customerservice_escalation` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `customer_account` | `active_escalation` | reference | 0 |
| `sn_customerservice_case` | `active_account_escalation` | reference | 0 |
| `sn_customerservice_case` | `active_escalation` | reference | 0 |

## → `sn_customerservice_escalation_severity` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_customerservice_escalation` | `escalation_severity` | reference | 0 |

## → `sn_customerservice_escalation_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_customerservice_escalation` | `type` | reference | 0 |

## → `sn_devops_app` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_change_reference` | `app` | reference | 0 |
| `sn_devops_pipeline` | `app` | reference | 0 |
| `sn_devops_repository` | `app` | reference | 0 |

## → `sn_devops_artifact` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_artifact_version` | `artifact` | reference | 0 |

## → `sn_devops_base_planning_item` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_base_planning_item` | `previous_native_id` | glide_list | 2 |

## → `sn_devops_branch` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_pipeline_execution` | `branch` | reference | 0 |

## → `sn_devops_commit` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_commit` | `commit_reverted` | reference | 0 |

## → `sn_devops_committer` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_commit` | `user` | reference | 0 |

## → `sn_devops_environment` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_task_execution` | `environment` | reference | 0 |

## → `sn_devops_orchestration_task` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_step_execution` | `orchestration_task` | reference | 0 |
| `sn_devops_task_execution` | `orchestration_task` | reference | 0 |

## → `sn_devops_package` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_change_reference` | `package_ref` | reference | 0 |
| `sn_devops_pipeline_execution` | `package_ref` | reference | 0 |

## → `sn_devops_participant` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_work_item` | `assignees` | glide_list | 0 |

## → `sn_devops_pipeline` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_pipeline_execution` | `pipeline` | reference | 0 |
| `sn_devops_step` | `pipeline` | reference | 0 |

## → `sn_devops_pipeline_execution` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_artifact_version` | `pipeline_execution` | reference | 0 |
| `sn_devops_change_reference` | `pipeline_executions` | glide_list | 0 |
| `sn_devops_step_execution` | `pipeline_execution` | reference | 0 |

## → `sn_devops_plan` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_work_item` | `plan` | reference | 0 |

## → `sn_devops_project` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_base_planning_item` | `project` | reference | 2 |
| `sn_devops_pipeline` | `project` | reference | 0 |
| `sn_devops_repository` | `project` | reference | 0 |
| `sn_devops_test_summary` | `project` | reference | 0 |

## → `sn_devops_pull_request` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_pipeline_execution` | `pull_request` | reference | 0 |

## → `sn_devops_repository` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_commit` | `repository` | reference | 0 |

## → `sn_devops_step` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_step_execution` | `step` | reference | 0 |

## → `sn_devops_task_execution` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_artifact_version` | `task_execution` | reference | 0 |
| `sn_devops_package` | `task_execution` | reference | 0 |
| `sn_devops_step_execution` | `task_execution` | reference | 0 |
| `sn_devops_task_execution` | `downstream_executions` | glide_list | 0 |
| `sn_devops_task_execution` | `parent_execution` | reference | 0 |
| `sn_devops_task_execution` | `previous_attempt_execution` | reference | 0 |
| `sn_devops_task_execution` | `upstream_executions` | glide_list | 0 |

## → `sn_devops_test_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_test_summary` | `test_type` | reference | 0 |

## → `sn_devops_tool` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_base_planning_item` | `tool` | reference | 2 |
| `sn_devops_pipeline` | `tool` | reference | 0 |
| `sn_devops_repository` | `tool` | reference | 0 |
| `sn_devops_test_summary` | `tool` | reference | 0 |

## → `sn_devops_tool_integration` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_tool` | `tool_integration` | reference | 0 |

## → `sn_devops_work_item` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_commit` | `work_item` | reference | 0 |
| `sn_devops_work_item` | `parent` | reference | 0 |

## → `sn_disco_certmgmt_routing_policy` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_disco_certmgmt_task` | `routing_policy` | reference | 0 |

## → `sn_disco_firewall_rule_task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_disco_firewall_rule_task` | `previous_firewall_rule_task` | reference | 0 |

## → `sn_doc_participant` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_doc_task` | `participant` | reference | 0 |

## → `sn_doc_task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_doc_task` | `last_filled_task` | reference | 0 |
| `sn_doc_task` | `previous_task` | reference | 0 |
| `sn_doc_task` | `task_retriggered_by` | reference | 0 |

## → `sn_doc_task_execution` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_doc_task` | `document_task_execution` | reference | 0 |

## → `sn_doc_task_note` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_doc_task` | `checked_notes` | glide_list | 0 |

## → `sn_doc_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_doc_task` | `document_template` | reference | 0 |
| `sn_hr_core_case` | `document_template` | reference | 2 |

## → `sn_doc_template_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `document_template_category` | reference | 2 |

## → `sn_doc_word_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_cm_core_contract_request` | `template` | reference | 0 |

## → `sn_ent_model_classification` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_model` | `classification_code` | reference | 3 |

## → `sn_esign_configuration` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `sn_esign_esignature_configuration` | reference | 41 |

## → `sn_gf_goal` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `dmn_demand` | `primary_goal` | reference | 0 |
| `pm_project` | `primary_goal` | reference | 1 |

## → `sn_grc_appr_approval` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sysapproval_approver` | `sn_grc_appr_approval` | reference | 0 |

## → `sn_grc_appr_approval_configuration` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_compliance_policy` | `approval_rule` | reference | 0 |

## → `sn_grc_audience` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_compliance_policy` | `audience` | reference | 0 |

## → `sn_grc_choice` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `original_risk_rating` | reference | 0 |
| `asmt_assessment_instance` | `risk_rating` | reference | 0 |
| `asmt_metric_type` | `grc_classification` | reference | 1 |
| `core_company` | `asessment_risk_rating` | reference | 1 |
| `core_company` | `child_vendor_risk_rating` | reference | 1 |
| `core_company` | `computed_risk_rating` | reference | 1 |
| `core_company` | `engagement_risk_rating` | reference | 1 |
| `core_company` | `external_risk_rating` | reference | 1 |
| `core_company` | `overridden_risk_rating` | reference | 1 |
| `core_company` | `risk_rating` | reference | 1 |
| `core_company` | `risk_tier` | reference | 1 |
| `core_company` | `tprm_industry` | reference | 1 |
| `core_company` | `vendor_tier` | reference | 1 |
| `sn_compliance_citation` | `series` | reference | 0 |
| `sn_compliance_citation` | `standard` | reference | 0 |
| `sn_grc_content` | `category` | reference | 3 |
| `sn_grc_content` | `classification` | reference | 3 |
| `sn_grc_content` | `type` | reference | 3 |
| `sn_grc_document` | `category` | reference | 2 |
| `sn_grc_document` | `classification` | reference | 2 |
| `sn_grc_document` | `type` | reference | 2 |
| `sn_grc_issue` | `issue_source` | glide_list | 0 |
| `sn_grc_item` | `category` | reference | 2 |
| `sn_grc_item` | `classification` | reference | 2 |
| `sn_grc_item` | `type` | reference | 2 |
| `sn_grc_profile` | `framework` | glide_list | 0 |
| `sn_vdr_risk_asmt_assessment` | `computed_risk_rating` | reference | 0 |
| `sn_vdr_risk_asmt_assessment` | `issue_risk_rating` | reference | 0 |
| `sn_vdr_risk_asmt_assessment` | `original_risk_rating` | reference | 0 |
| `sn_vdr_risk_asmt_assessment` | `overridden_risk_rating` | reference | 0 |
| `sn_vdr_risk_asmt_assessment` | `risk_rating` | reference | 0 |
| `sn_vdr_risk_asmt_vdr_tiering_assessment` | `vendor_tier` | reference | 0 |

## → `sn_grc_content` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_content` | `current_version` | reference | 3 |
| `sn_grc_content` | `parent` | reference | 3 |
| `sn_grc_issue` | `content` | reference | 0 |
| `sn_grc_item` | `content` | reference | 2 |

## → `sn_grc_document` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_content` | `document` | reference | 3 |
| `sn_grc_issue` | `document` | reference | 0 |

## → `sn_grc_esignature` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `sn_vdr_risk_asmt_reviewer_signature` | reference | 0 |
| `asmt_assessment_instance` | `sn_vdr_risk_asmt_vendor_signature` | reference | 0 |

## → `sn_grc_functional_domain` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_audit_engagement` | `functional_domain` | glide_list | 0 |
| `sn_grc_content` | `functional_domain` | glide_list | 3 |
| `sn_grc_document` | `functional_domain` | glide_list | 2 |
| `sn_grc_issue` | `functional_domain` | glide_list | 0 |
| `sn_grc_item` | `functional_domain` | glide_list | 2 |
| `sn_grc_profile` | `functional_domain` | glide_list | 0 |

## → `sn_grc_issue` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_issue` | `parent_issue` | reference | 0 |
| `sn_grc_m2m_issue_base` | `sn_grc_issue` | reference | 1 |

## → `sn_grc_issue_group_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_content` | `issue_group_rule` | reference | 3 |
| `sn_grc_issue` | `issue_group_rule` | reference | 0 |

## → `sn_grc_issue_rating` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_issue` | `calculated_risk_rating` | reference | 0 |
| `sn_grc_issue` | `issue_rating` | reference | 0 |

## → `sn_grc_item` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `sn_grc_item` | reference | 0 |
| `sn_grc_issue` | `item` | reference | 0 |
| `sn_grc_m2m_issue_item` | `sn_grc_item` | reference | 0 |

## → `sn_grc_m2m_issue_base` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_m2m_issue_base` | `source` | glide_list | 1 |

## → `sn_grc_profile` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `sn_grc_profile` | reference | 0 |
| `sn_grc_issue` | `profile` | reference | 0 |
| `sn_grc_item` | `profile` | reference | 2 |

## → `sn_grc_profile_class` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_profile` | `profile_class` | reference | 0 |

## → `sn_grc_profile_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_item` | `profile_type` | reference | 2 |
| `sn_grc_item` | `source_list` | glide_list | 2 |

## → `sn_grc_provider` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_content` | `content_provider` | reference | 3 |
| `sn_grc_document` | `content_provider` | reference | 2 |

## → `sn_grc_user_hierarchy` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_issue` | `user_hierarchy_1` | reference | 0 |
| `sn_grc_issue` | `user_hierarchy_2` | reference | 0 |

## → `sn_hr_core_badge` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_service` | `badge` | reference | 0 |

## → `sn_hr_core_bulk_case_request` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `bulk_case_request` | reference | 2 |

## → `sn_hr_core_case` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `transferred_from` | reference | 2 |

## → `sn_hr_core_config_case` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_service` | `header_config_opened_for` | reference | 0 |
| `sn_hr_core_service` | `header_config_subject_person` | reference | 0 |

## → `sn_hr_core_config_case_creation_service` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_service` | `case_creation_service_config` | reference | 0 |

## → `sn_hr_core_criteria` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_service` | `hr_criteria` | glide_list | 0 |

## → `sn_hr_core_email_content` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_task` | `email_template` | reference | 0 |

## → `sn_hr_core_employee_form` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_task` | `employee_form` | reference | 0 |

## → `sn_hr_core_job` (display field `position`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `subject_person_job` | reference | 2 |
| `sn_hr_core_profile` | `primary_job` | reference | 0 |

## → `sn_hr_core_position` (display field `position`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_job` | `position` | reference | 0 |
| `sn_hr_core_profile` | `position` | reference | 0 |

## → `sn_hr_core_profile` (display field `user`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `hr_profile` | reference | 2 |
| `sn_hr_core_case` | `subject_person_hr_profile` | reference | 2 |
| `sn_hr_core_job` | `hr_profile` | reference | 0 |

## → `sn_hr_core_service` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `hr_service` | reference | 2 |
| `sn_hr_core_case` | `predicted_hr_service` | reference | 2 |
| `sn_hr_core_task` | `hr_service` | reference | 0 |

## → `sn_hr_core_service_approval_option` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_service` | `approval_options` | glide_list | 0 |
| `sn_hr_core_task` | `parent_case_users` | glide_list | 0 |

## → `sn_hr_core_service_option` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_service` | `case_options` | glide_list | 0 |

## → `sn_hr_core_task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_task` | `cloned_from` | reference | 0 |

## → `sn_hr_core_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `template` | reference | 2 |
| `sn_hr_core_service` | `template` | reference | 0 |
| `sn_hr_core_task` | `template` | reference | 0 |

## → `sn_hr_core_topic_category` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `topic_category` | reference | 2 |
| `sn_hr_core_topic_detail` | `topic_category` | reference | 0 |

## → `sn_hr_core_topic_detail` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `topic_detail` | reference | 2 |
| `sn_hr_core_service` | `topic_detail` | reference | 0 |

## → `sn_hr_er_allegation` (display field `allegation_subtype`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_er_corrective_action` | `allegation` | reference | 0 |

## → `sn_hr_er_allegation_subtype` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_er_allegation` | `allegation_subtype` | reference | 0 |

## → `sn_hr_er_allegation_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_er_allegation` | `allegation_type` | reference | 0 |

## → `sn_hr_er_case` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_er_allegation` | `hr_case` | reference | 0 |
| `sn_hr_er_corrective_action` | `hr_case` | reference | 0 |
| `sn_hr_er_involved_party` | `hr_case` | reference | 0 |

## → `sn_hr_er_involved_party` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_er_corrective_action` | `involved_party` | reference | 0 |

## → `sn_hr_integr_fw_source` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_department` | `sn_hr_integr_fw_source` | reference | 0 |
| `cmn_location` | `sn_hr_integr_fw_source` | reference | 0 |
| `sn_hr_core_case` | `sn_hr_integr_fw_source` | reference | 2 |
| `sn_hr_core_job` | `sn_hr_integr_fw_source` | reference | 0 |
| `sn_hr_core_profile` | `sn_hr_integr_fw_source` | reference | 0 |

## → `sn_hr_integrations_source` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_department` | `source` | reference | 0 |
| `cmn_location` | `source` | reference | 0 |
| `sn_hr_core_case` | `source` | reference | 2 |
| `sn_hr_core_job` | `source` | reference | 0 |
| `sn_hr_core_profile` | `source` | reference | 0 |
| `sys_user` | `hr_integration_source` | reference | 2 |

## → `sn_hr_le_activity_base` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `sn_hr_le_activity` | reference | 41 |

## → `sn_hr_le_activity_set` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `running_activity_set` | reference | 2 |
| `sn_hr_core_case` | `running_set` | glide_list | 2 |
| `sn_hr_core_case` | `stage` | reference | 2 |
| `sn_hr_core_task` | `stage` | reference | 0 |

## → `sn_hr_le_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_service` | `le_type` | reference | 0 |

## → `sn_invst_pln_invst_investment` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `fm_expense_line` | `investment` | reference | 0 |

## → `sn_patch_dm_update` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_vulnerable_item` | `preferred_patch_update` | reference | 0 |

## → `sn_plng_att_core_resource_assignment` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `time_card` | `resource_assignment` | reference | 0 |

## → `sn_risk_advanced_risk_assessment_instance` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vdr_risk_asmt_assessment` | `ara_risk_assessment` | reference | 0 |
| `sn_vdr_risk_asmt_vdr_tiering_assessment` | `ara_risk_assessment` | reference | 0 |

## → `sn_risk_criteria` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_grc_profile` | `sn_risk_calculated_score` | reference | 0 |
| `sn_grc_profile` | `sn_risk_residual_score` | reference | 0 |
| `sn_grc_profile` | `sn_risk_score` | reference | 0 |
| `sn_risk_definition` | `impact` | reference | 0 |
| `sn_risk_definition` | `likelihood` | reference | 0 |
| `sn_risk_definition` | `residual_impact` | reference | 0 |
| `sn_risk_definition` | `residual_likelihood` | reference | 0 |
| `sn_risk_risk` | `calculated_score` | reference | 0 |
| `sn_risk_risk` | `impact` | reference | 0 |
| `sn_risk_risk` | `likelihood` | reference | 0 |
| `sn_risk_risk` | `original_calculated_score` | reference | 0 |
| `sn_risk_risk` | `original_residual_score` | reference | 0 |
| `sn_risk_risk` | `original_score` | reference | 0 |
| `sn_risk_risk` | `residual_impact` | reference | 0 |
| `sn_risk_risk` | `residual_likelihood` | reference | 0 |
| `sn_risk_risk` | `residual_score` | reference | 0 |
| `sn_risk_risk` | `score` | reference | 0 |

## → `sn_risk_definition` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_risk_definition` | `source_risk_statement` | reference | 0 |
| `sn_risk_risk` | `statement` | reference | 0 |

## → `sn_risk_risk` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_risk_m2m_risk_control` | `sn_risk_risk` | reference | 0 |
| `sn_risk_risk` | `source_risk` | reference | 0 |

## → `sn_rtbi_report_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_case` | `rtbi_report_template` | reference | 2 |

## → `sn_sec_cmn_filter_group` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_vulnerability` | `filter_group` | reference | 0 |

## → `sn_sec_cmn_security_tag` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_si_incident` | `security_tags` | glide_list | 0 |
| `sn_si_task` | `security_tags` | glide_list | 0 |
| `sn_ti_observable` | `security_tags` | glide_list | 0 |
| `sn_vul_vulnerable_item` | `security_tags` | glide_list | 0 |

## → `sn_sec_cmn_src_ci` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_detection` | `src_ci` | reference | 0 |
| `sn_vul_vulnerable_item` | `src_ci` | reference | 0 |
| `sn_vulc_result` | `src_ci` | reference | 0 |

## → `sn_sec_core_integration_item` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_si_incident` | `integration_source` | glide_list | 0 |

## → `sn_sec_exception_change_approval` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `change_approval` | reference | 0 |
| `sn_vul_vulnerability` | `change_approval` | reference | 0 |
| `sn_vul_vulnerable_item` | `change_approval` | reference | 0 |
| `sn_vulc_result_group` | `change_approval` | reference | 0 |

## → `sn_sec_exception_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `auto_exception_rule` | reference | 0 |
| `sn_vul_vulnerable_item` | `auto_exception_rule` | reference | 0 |
| `sn_vulc_result` | `auto_exception_rule` | reference | 0 |

## → `sn_sec_int_impl` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `integration_instance` | reference | 0 |
| `sn_vul_detection` | `integration_instance` | reference | 0 |
| `sn_vul_entry` | `source_instance` | reference | 2 |
| `sn_vul_solution` | `integration_instance` | reference | 0 |
| `sn_vul_vulnerable_item` | `integration_instance` | reference | 0 |
| `sn_vulc_result` | `integration_instance` | reference | 0 |

## → `sn_sec_int_integration` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `integration` | reference | 0 |
| `sn_vul_nvd_entry` | `sources` | glide_list | 0 |
| `sn_vul_vulnerable_item` | `integration` | reference | 0 |
| `sn_vulc_result` | `integration` | reference | 0 |

## → `sn_sec_rem_task_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vulc_result_group` | `vulc_group_rule` | reference | 0 |

## → `sn_sec_wf_assign_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `assignment_rule` | reference | 0 |
| `sn_vul_vulnerable_item` | `assignment_rule` | reference | 0 |
| `sn_vulc_result` | `assignment_rule` | reference | 0 |

## → `sn_sec_wf_classification_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_entry` | `classification_rule` | reference | 2 |
| `sn_vulc_test` | `classification_rule` | reference | 0 |

## → `sn_sec_wf_ttr_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `ttr_applied_rule` | reference | 0 |
| `sn_vul_vulnerable_item` | `ttr_applied_rule` | reference | 0 |
| `sn_vulc_result` | `ttr_applied_rule` | reference | 0 |

## → `sn_si_alert_sensor` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_si_incident` | `alert_sensor` | reference | 0 |

## → `sn_si_attack_vector` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_si_incident` | `attack_vector` | glide_list | 0 |

## → `sn_si_incident` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_si_incident` | `parent_security_incident` | reference | 0 |
| `sn_si_incident` | `security_incident_self` | reference | 0 |

## → `sn_si_phishing_email` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_si_incident` | `phish_email` | reference | 0 |

## → `sn_smart_asmt_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_bia_template` | `impact_assessment_template` | glide_list | 0 |
| `sn_grc_content` | `smart_assessment` | reference | 3 |
| `sn_grc_item` | `smart_assessment` | reference | 2 |

## → `sn_spm_ewd_partition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `partition` | reference | 0 |
| `dmn_demand` | `partition` | reference | 0 |
| `fm_expense_line` | `partition` | reference | 0 |
| `pm_portfolio` | `partition` | reference | 0 |
| `pm_project` | `partition` | reference | 1 |
| `resource_plan` | `partition` | reference | 0 |
| `time_card` | `partition` | reference | 0 |

## → `sn_ti_attachment` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_ti_observable` | `malicious_attachment` | reference | 0 |

## → `sn_ti_observable` (display field `value`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_ti_m2m_task_observable` | `observable` | reference | 0 |

## → `sn_ti_observable_context_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_ti_m2m_task_observable` | `context` | reference | 0 |

## → `sn_ti_observable_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_ti_observable` | `type` | reference | 0 |

## → `sn_ti_observable_type_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_ti_observable` | `type_category` | reference | 0 |

## → `sn_vdr_risk_asmt_assessment` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `sn_vdr_risk_asmt_assessment` | reference | 0 |

## → `sn_vdr_risk_asmt_repeating_assessment` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vdr_risk_asmt_assessment` | `repeating_assessment` | reference | 0 |

## → `sn_vdr_risk_asmt_risk_area_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric_type` | `risk_area_definition` | reference | 1 |

## → `sn_vdr_risk_asmt_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vdr_risk_asmt_assessment` | `assessment_template` | reference | 0 |

## → `sn_vdr_risk_asmt_vdr_tiering_assessment` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `vdr_tiering_assessment` | reference | 0 |

## → `sn_vdr_risk_asmt_vendor_engagement` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vdr_risk_asmt_assessment` | `engagement` | reference | 0 |
| `sn_vdr_risk_asmt_vdr_tiering_assessment` | `engagement` | reference | 0 |

## → `sn_vdr_risk_asmt_vendor_risk_scoring_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `core_company` | `scoring_rule_ref` | reference | 1 |

## → `sn_vul_app_package` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `package_id` | reference | 0 |

## → `sn_vul_app_release` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `application_release` | reference | 0 |

## → `sn_vul_app_vul_scan_summary` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `app_vul_scan_summary` | reference | 0 |

## → `sn_vul_cmn_auto_exclusion_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_detection` | `sn_vul_cmn_auto_exclusion_rule` | reference | 0 |

## → `sn_vul_cwe` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `cwe` | reference | 0 |
| `sn_vul_entry` | `cwe_id` | reference | 2 |

## → `sn_vul_ds_import_q_entry` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_detection` | `import_q_entry` | reference | 0 |

## → `sn_vul_entry` (display field `classification`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_si_incident` | `vulnerability` | reference | 0 |
| `sn_vul_app_vulnerable_item` | `vulnerability` | reference | 0 |
| `sn_vul_detection` | `vulnerability` | reference | 0 |
| `sn_vul_remediation_task` | `sn_vul_entry` | reference | 0 |
| `sn_vul_vulnerability` | `sn_vul_entry` | reference | 0 |
| `sn_vul_vulnerable_item` | `vulnerability` | reference | 0 |

## → `sn_vul_grouping_rule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_vulnerability` | `vulnerability_group_rule` | reference | 0 |

## → `sn_vul_int_fw_ds_import_q_entry` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_detection` | `import_q_entry_v2` | reference | 0 |

## → `sn_vul_int_fw_integration_run` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `integration_fw_run` | reference | 0 |
| `sn_vul_detection` | `integration_fw_run` | reference | 0 |
| `sn_vul_entry` | `integration_fw_run` | reference | 2 |
| `sn_vul_vulnerable_item` | `integration_fw_run` | reference | 0 |
| `sn_vulc_result` | `integration_fw_run` | reference | 0 |

## → `sn_vul_integration_run` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `integration_run` | reference | 0 |
| `sn_vul_detection` | `integration_run` | reference | 0 |
| `sn_vul_entry` | `integration_run` | reference | 2 |
| `sn_vul_vulnerable_item` | `integration_run` | reference | 0 |
| `sn_vulc_result` | `integration_run` | reference | 0 |

## → `sn_vul_manual_ingestion_cvd_attributes` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_nvd_entry` | `manual_ingestion_cvd_attributes` | reference | 0 |

## → `sn_vul_nvd_entry` (display field `classification`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_nvd_entry` | `cvd_list` | glide_list | 0 |
| `sn_vul_third_party_entry` | `cve_id` | reference | 0 |
| `sn_vul_third_party_entry` | `cves_list` | glide_list | 0 |

## → `sn_vul_pen_test_assessment_request` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `assessment_request` | reference | 0 |

## → `sn_vul_product_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_solution` | `product_category` | glide_list | 0 |

## → `sn_vul_remediation_effort` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_app_vulnerable_item` | `effort` | reference | 0 |
| `sn_vul_remediation_task` | `remediation_effort` | reference | 0 |
| `sn_vul_vulnerability` | `effort` | reference | 0 |
| `sn_vul_vulnerable_item` | `effort` | reference | 0 |
| `sn_vulc_result` | `effort` | reference | 0 |
| `sn_vulc_result_group` | `effort` | reference | 0 |

## → `sn_vul_software` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_solution` | `affected_products` | glide_list | 0 |
| `sn_vul_vulnerable_item` | `sw_vulnerability` | reference | 0 |

## → `sn_vul_solution` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_detection` | `solution` | reference | 0 |
| `sn_vul_entry` | `preferred_solution` | reference | 2 |
| `sn_vul_vulnerable_item` | `preferred_solution` | reference | 0 |

## → `sn_vul_vulnerability` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_m2m_vul_group_item` | `sn_vul_vulnerability` | reference | 0 |

## → `sn_vul_vulnerable_item` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_detection` | `vulnerable_item` | reference | 0 |
| `sn_vul_m2m_vul_group_item` | `sn_vul_vulnerable_item` | reference | 0 |

## → `sn_vulc_policy` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vulc_test` | `test_group` | reference | 0 |

## → `sn_vulc_result` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vulc_m2m_result_result_group` | `result` | reference | 0 |

## → `sn_vulc_result_group` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vulc_m2m_result_result_group` | `group` | reference | 0 |

## → `sn_vulc_technology` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vulc_result` | `technology` | reference | 0 |
| `sn_vulc_test` | `technologies` | glide_list | 0 |

## → `sn_vulc_test` (display field `short_description`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_vul_remediation_task` | `control` | reference | 0 |
| `sn_vulc_result` | `control` | reference | 0 |
| `sn_vulc_result_group` | `control` | reference | 0 |

## → `sp_page` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `sn_ex_sp_pro_portal_page` | reference | 0 |

## → `sp_portal` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `sn_ex_sp_pro_portal` | reference | 0 |

## → `spm_service_portfolio` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service` | `spm_service_portfolio` | reference | 8 |

## → `spm_taxonomy_node` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service` | `spm_taxonomy_node` | reference | 8 |

## → `state_binding` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sysapproval_approver` | `state_binding` | reference | 0 |

## → `std_change_producer_version` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `std_change_producer_version` | reference | 0 |
| `std_change_proposal` | `std_change_producer_version` | reference | 0 |
| `std_change_record_producer` | `current_version` | reference | 0 |

## → `std_change_record_producer` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_step` | `standard_change_template` | reference | 0 |
| `std_change_proposal` | `std_change_producer` | reference | 0 |

## → `strategic_objective` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `dmn_demand` | `strategic_objectives` | glide_list | 0 |
| `pm_project` | `strategic_objectives` | glide_list | 1 |

## → `svc_by_tags_service_families` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service_by_tags` | `service_family` | reference | 0 |

## → `svc_layer` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service_auto` | `layer` | reference | 4 |

## → `sys_alias` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_tool` | `connection_alias` | reference | 0 |
| `sn_devops_tool` | `feed_connection_alias` | reference | 0 |
| `sn_devops_tool` | `release_connection_alias` | reference | 0 |
| `sn_disco_certmgmt_task` | `credential_alias` | reference | 0 |

## → `sys_alias_templates` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_tool` | `connection_credential_template` | reference | 0 |

## → `sys_attachment` (display field `file_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_doc_task` | `pdf_document` | reference | 0 |
| `sn_hr_core_case` | `generated_document` | reference | 2 |
| `sn_hr_er_case` | `summary_report_id` | reference | 0 |
| `task` | `sn_esign_document` | reference | 41 |

## → `sys_cs_channel_user_profile` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `interaction` | `channel_user_profile` | reference | 0 |

## → `sys_cs_field_script_validator` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric` | `field_validation` | reference | 0 |

## → `sys_cs_provider_application` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `interaction` | `provider_application` | reference | 0 |

## → `sys_cs_virtual_agent_context` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric` | `context` | reference | 0 |

## → `sys_data_policy2` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge_base` | `data_policy` | reference | 0 |

## → `sys_data_source` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_breakdowns` | `data_source` | reference | 0 |
| `pa_indicators` | `data_source` | reference | 0 |

## → `sys_db_object` (display field `label`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_db_object` | `super_class` | reference | 0 |
| `sys_dictionary` | `reference` | reference | 0 |

## → `sys_encryption_context` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_attachment` | `encryption_context` | reference | 0 |
| `sys_user_role` | `encryption_context` | reference | 0 |

## → `sys_filter_option_dynamic` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_dictionary` | `dynamic_default_value` | reference | 0 |
| `sys_dictionary` | `dynamic_ref_qual` | reference | 0 |

## → `sys_flow_context` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `notification_flow_context_id` | reference | 0 |
| `clm_m2m_contract_asset` | `cmn_flow_context` | reference | 0 |
| `on_call_escalation` | `subflow_context` | reference | 0 |
| `sc_req_item` | `flow_context` | reference | 0 |
| `sn_si_task` | `flow_context_id` | reference | 0 |

## → `sys_glide_object` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_dictionary` | `internal_type` | reference | 0 |

## → `sys_hub_flow` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `contract_sla` | `flow` | reference | 0 |
| `kb_knowledge_base` | `kb_publish_flow` | reference | 0 |
| `kb_knowledge_base` | `kb_retire_flow` | reference | 0 |
| `sc_cat_item` | `flow_designer_flow` | reference | 3 |
| `sn_hr_core_service` | `flow` | reference | 0 |

## → `sys_number` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_db_object` | `number_ref` | reference | 0 |

## → `sys_package` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_metadata` | `sys_package` | reference | 34 |

## → `sys_perspective` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user` | `default_perspective` | reference | 2 |

## → `sys_phone_territory` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_location` | `phone_territory` | reference | 0 |

## → `sys_relationship` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_hr_core_service` | `subject_person_related_lists` | glide_list | 0 |

## → `sys_report_source` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `pa_cubes` | `report_source` | reference | 0 |

## → `sys_scope` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `interaction` | `application` | reference | 0 |
| `kb_knowledge_base` | `application` | reference | 0 |
| `sn_cm_core_contract_request` | `scope_application` | reference | 0 |
| `sys_metadata` | `sys_scope` | reference | 34 |

## → `sys_script` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric_type` | `business_rule` | reference | 1 |
| `asmt_metric_type` | `delete_business_rule` | reference | 1 |
| `asmt_metric_type` | `user_field_business_rule` | reference | 1 |

## → `sys_script_include` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service_calculated` | `service_populator` | reference | 1 |

## → `sys_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `template` | reference | 3 |
| `sn_devops_step` | `template` | reference | 0 |

## → `sys_trigger` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric_type` | `job` | reference | 1 |

## → `sys_ui_action` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric_type` | `disable_ui_action` | reference | 1 |
| `asmt_metric_type` | `enable_ui_action` | reference | 1 |

## → `sys_ui_macro` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `custom_cart` | reference | 3 |

## → `sys_ui_theme` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `core_company` | `theme` | reference | 1 |

## → `sys_user` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `assigned_to` | reference | 2 |
| `alm_asset` | `managed_by` | reference | 2 |
| `alm_asset` | `owned_by` | reference | 2 |
| `alm_asset` | `reserved_for` | reference | 2 |
| `alm_asset` | `supported_by` | reference | 2 |
| `alm_entitlement` | `assigned_to` | reference | 0 |
| `asmt_assessment_instance` | `user` | reference | 0 |
| `asmt_metric_result` | `user` | reference | 0 |
| `asmt_metric_type` | `overdue_notify_user` | reference | 1 |
| `asmt_metric_type` | `survey_owners` | glide_list | 1 |
| `asset_task` | `requested_for` | reference | 0 |
| `ast_contract` | `approver` | reference | 0 |
| `ast_contract` | `business_owner` | reference | 0 |
| `ast_contract` | `contract_administrator` | reference | 0 |
| `ast_contract` | `contract_notification_participants` | glide_list | 0 |
| `ast_contract` | `renewal_contact` | reference | 0 |
| `business_unit` | `bu_head` | reference | 0 |
| `change_request` | `cab_delegate` | reference | 0 |
| `change_request` | `change_manager` | reference | 0 |
| `change_request` | `requested_by` | reference | 0 |
| `cmdb_ci` | `assigned_to` | reference | 95 |
| `cmdb_ci` | `attested_by` | reference | 95 |
| `cmdb_ci` | `managed_by` | reference | 95 |
| `cmdb_ci` | `owned_by` | reference | 95 |
| `cmdb_ci` | `supported_by` | reference | 95 |
| `cmdb_ci_business_app` | `application_manager` | reference | 0 |
| `cmdb_ci_business_app` | `it_application_owner` | reference | 0 |
| `cmdb_ci_firewall_sec_policy` | `last_audited_by` | reference | 0 |
| `cmdb_ci_hardware` | `most_frequent_user` | reference | 32 |
| `cmdb_ci_service` | `business_contact` | reference | 8 |
| `cmdb_ci_service` | `business_relation_manager` | reference | 8 |
| `cmdb_ci_service` | `delivery_manager` | reference | 8 |
| `cmdb_ci_service` | `service_owner_delegate` | reference | 8 |
| `cmdb_ci_service` | `stakeholders` | glide_list | 8 |
| `cmdb_model` | `owner` | reference | 3 |
| `cmdb_sam_sw_install` | `assigned_to` | reference | 0 |
| `cmn_cost_center` | `manager` | reference | 0 |
| `cmn_department` | `dept_head` | reference | 0 |
| `cmn_department` | `primary_contact` | reference | 0 |
| `cmn_location` | `contact` | reference | 0 |
| `cmn_rota` | `catch_all_member` | reference | 0 |
| `cmn_rota_esc_step_def` | `sys_users` | glide_list | 0 |
| `cmn_rota_member` | `member` | reference | 0 |
| `cmn_schedule_span` | `user` | reference | 2 |
| `comm_plan` | `assigned_to` | reference | 1 |
| `comm_plan` | `closed_by` | reference | 1 |
| `comm_plan` | `opened_by` | reference | 1 |
| `core_company` | `business_owners` | glide_list | 1 |
| `core_company` | `contact` | reference | 1 |
| `core_company` | `vendor_manager` | glide_list | 1 |
| `dmn_demand` | `collaborators` | glide_list | 0 |
| `dmn_demand` | `demand_manager` | reference | 0 |
| `dmn_demand` | `project_manager` | reference | 0 |
| `dmn_demand` | `submitter` | reference | 0 |
| `fm_expense_line` | `user` | reference | 0 |
| `incident` | `caller_id` | reference | 0 |
| `incident` | `promoted_by` | reference | 0 |
| `incident` | `proposed_by` | reference | 0 |
| `incident` | `reopened_by` | reference | 0 |
| `incident` | `resolved_by` | reference | 0 |
| `incident_alert` | `resolved_by` | reference | 0 |
| `interaction` | `assigned_to` | reference | 0 |
| `interaction` | `closed_by` | reference | 0 |
| `interaction` | `opened_by` | reference | 0 |
| `interaction` | `opened_for` | reference | 0 |
| `kb_knowledge` | `author` | reference | 1 |
| `kb_knowledge` | `revised_by` | reference | 1 |
| `kb_knowledge_base` | `kb_managers` | glide_list | 0 |
| `kb_knowledge_base` | `owner` | reference | 0 |
| `pa_breakdowns` | `users` | glide_list | 0 |
| `pa_indicators` | `contributor` | reference | 0 |
| `pa_indicators_definition` | `users` | glide_list | 1 |
| `pa_targets` | `owner` | reference | 0 |
| `pa_targets` | `responsible_users` | glide_list | 0 |
| `pm_portfolio` | `portfolio_manager` | reference | 0 |
| `pm_project` | `project_manager` | reference | 1 |
| `pm_project` | `resource_assignee` | glide_list | 1 |
| `pm_project` | `status_updated_by` | reference | 1 |
| `problem` | `confirmed_by` | reference | 0 |
| `problem` | `fix_by` | reference | 0 |
| `problem` | `fix_communicated_by` | reference | 0 |
| `problem` | `reopened_by` | reference | 0 |
| `problem` | `resolved_by` | reference | 0 |
| `problem` | `workaround_communicated_by` | reference | 0 |
| `problem_task` | `completed_by` | reference | 0 |
| `problem_task` | `reopened_by` | reference | 0 |
| `problem_task` | `started_by` | reference | 0 |
| `proc_po` | `assigned_to` | reference | 0 |
| `proc_po` | `requested_by` | reference | 0 |
| `proc_po` | `requested_for` | reference | 0 |
| `proc_po_item` | `requested_for` | reference | 0 |
| `proc_rec_slip_item` | `received_by` | reference | 0 |
| `proc_rec_slip_item` | `requested_for` | reference | 0 |
| `resource_plan` | `allocated_members_list` | glide_list | 0 |
| `resource_plan` | `members_list` | glide_list | 0 |
| `resource_plan` | `user_resource` | reference | 0 |
| `roster_schedule_span_proposal` | `proposed_cover` | reference | 0 |
| `sc_cat_item` | `owner` | reference | 3 |
| `sc_req_item` | `requested_for` | reference | 0 |
| `sc_request` | `requested_for` | reference | 0 |
| `service_offering` | `technical_contact` | reference | 0 |
| `sm_order` | `caller` | reference | 2 |
| `sm_order` | `opened_for` | reference | 2 |
| `sm_order` | `previous_agent` | reference | 2 |
| `sm_task` | `opened_for` | reference | 2 |
| `sm_task` | `previous_agent` | reference | 2 |
| `sn_audit_engagement` | `approvers` | glide_list | 0 |
| `sn_audit_engagement` | `auditors` | glide_list | 0 |
| `sn_audit_engagement` | `confidential_users` | glide_list | 0 |
| `sn_audit_engagement` | `timecard_approver` | glide_list | 0 |
| `sn_bia_analysis` | `bcm_lead` | reference | 0 |
| `sn_cm_core_contract_request` | `requested_for` | reference | 0 |
| `sn_compliance_policy` | `contributors` | glide_list | 0 |
| `sn_compliance_policy_statement` | `owners` | glide_list | 0 |
| `sn_customerservice_case` | `contributor_users` | glide_list | 0 |
| `sn_customerservice_case` | `internal_user` | reference | 0 |
| `sn_customerservice_case` | `related_party_users` | glide_list | 0 |
| `sn_customerservice_case` | `resolved_by` | reference | 0 |
| `sn_customerservice_case` | `support_manager` | reference | 0 |
| `sn_customerservice_escalation` | `approved_by` | reference | 0 |
| `sn_customerservice_escalation` | `de_escalated_by` | reference | 0 |
| `sn_customerservice_escalation` | `declined_by` | reference | 0 |
| `sn_customerservice_escalation` | `escalation_manager` | reference | 0 |
| `sn_customerservice_escalation` | `requested_by` | reference | 0 |
| `sn_devops_app` | `owner` | reference | 0 |
| `sn_devops_work_item` | `assignee` | reference | 0 |
| `sn_devops_work_item` | `owner` | reference | 0 |
| `sn_disco_certmgmt_certificate_task` | `approver` | reference | 0 |
| `sn_disco_certmgmt_certificate_task` | `requested_for` | reference | 0 |
| `sn_disco_certmgmt_task` | `certificate_owner` | reference | 0 |
| `sn_disco_firewall_audit_request` | `approver` | reference | 0 |
| `sn_disco_firewall_rule_task` | `approver` | reference | 0 |
| `sn_disco_firewall_rule_task` | `requested_for` | reference | 0 |
| `sn_grc_document` | `approvers` | glide_list | 2 |
| `sn_grc_document` | `owner` | reference | 2 |
| `sn_grc_document` | `reviewers` | glide_list | 2 |
| `sn_grc_issue` | `confidential_users` | glide_list | 0 |
| `sn_grc_issue` | `executive_owner` | reference | 0 |
| `sn_grc_issue` | `issue_manager` | reference | 0 |
| `sn_grc_item` | `owner` | reference | 2 |
| `sn_grc_item` | `respondents` | glide_list | 2 |
| `sn_grc_profile` | `owned_by` | reference | 0 |
| `sn_hr_core_case` | `case_support_team` | glide_list | 2 |
| `sn_hr_core_case` | `collaborators` | glide_list | 2 |
| `sn_hr_core_case` | `opened_for` | reference | 2 |
| `sn_hr_core_case` | `subject_person` | reference | 2 |
| `sn_hr_core_job` | `manager` | reference | 0 |
| `sn_hr_core_job` | `user` | reference | 0 |
| `sn_hr_core_profile` | `user` | reference | 0 |
| `sn_hr_core_task` | `attendees` | glide_list | 0 |
| `sn_hr_er_corrective_action` | `also_present` | glide_list | 0 |
| `sn_hr_er_corrective_action` | `discussion_held_by` | reference | 0 |
| `sn_hr_er_involved_party` | `user` | reference | 0 |
| `sn_si_incident` | `affected_user` | reference | 0 |
| `sn_si_incident` | `allowed_members` | glide_list | 0 |
| `sn_si_incident` | `new_pir_respondents` | glide_list | 0 |
| `sn_si_incident` | `pir_respondents` | glide_list | 0 |
| `sn_si_incident` | `special_access_read` | glide_list | 0 |
| `sn_si_incident` | `special_access_write` | glide_list | 0 |
| `sn_si_m2m_task_affected_user` | `user` | reference | 0 |
| `sn_si_task` | `affected_user` | reference | 0 |
| `sn_vdr_risk_asmt_vdr_tiering_assessment` | `tiering_assessment_assessors` | glide_list | 0 |
| `sn_vul_app_vulnerable_item` | `assigned_to` | reference | 0 |
| `sn_vul_app_vulnerable_item` | `closed_by` | reference | 0 |
| `sn_vul_app_vulnerable_item` | `ignored_by` | reference | 0 |
| `sn_vul_app_vulnerable_item` | `opened_by` | reference | 0 |
| `sn_vul_app_vulnerable_item` | `resolved_by` | reference | 0 |
| `sn_vul_app_vulnerable_item` | `security_team_contact` | reference | 0 |
| `sn_vul_remediation_task` | `assigned_to` | reference | 0 |
| `sn_vul_vulnerability` | `ignored_by` | reference | 0 |
| `sn_vul_vulnerability` | `resolved_by` | reference | 0 |
| `sn_vul_vulnerable_item` | `assigned_to` | reference | 0 |
| `sn_vul_vulnerable_item` | `closed_by` | reference | 0 |
| `sn_vul_vulnerable_item` | `ignored_by` | reference | 0 |
| `sn_vul_vulnerable_item` | `opened_by` | reference | 0 |
| `sn_vul_vulnerable_item` | `resolved_by` | reference | 0 |
| `sn_vulc_result` | `assigned_to` | reference | 0 |
| `sn_vulc_result` | `closed_by` | reference | 0 |
| `sn_vulc_result` | `ignored_by` | reference | 0 |
| `sn_vulc_result` | `opened_by` | reference | 0 |
| `sn_vulc_result` | `resolved_by` | reference | 0 |
| `sn_vulc_result_group` | `ignored_by` | reference | 0 |
| `sn_vulc_result_group` | `resolved_by` | reference | 0 |
| `sys_user` | `manager` | reference | 2 |
| `sys_user_delegate` | `delegate` | reference | 0 |
| `sys_user_delegate` | `user` | reference | 0 |
| `sys_user_grmember` | `user` | reference | 0 |
| `sys_user_group` | `default_assignee` | reference | 0 |
| `sys_user_group` | `manager` | reference | 0 |
| `sys_user_has_role` | `user` | reference | 0 |
| `sys_user_has_skill` | `user` | reference | 0 |
| `sysapproval_approver` | `approver` | reference | 0 |
| `sysapproval_group` | `approval_user` | reference | 0 |
| `sysrule_assignment` | `user` | reference | 0 |
| `task` | `additional_assignee_list` | glide_list | 41 |
| `task` | `assigned_to` | reference | 41 |
| `task` | `closed_by` | reference | 41 |
| `task` | `opened_by` | reference | 41 |
| `task` | `watch_list` | glide_list | 41 |
| `task` | `work_notes_list` | glide_list | 41 |
| `time_card` | `approved_by` | glide_list | 0 |
| `time_card` | `approver_list` | glide_list | 0 |
| `time_card` | `user` | reference | 0 |

## → `sys_user_group` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `support_group` | reference | 2 |
| `cmdb_ci` | `assignment_group` | reference | 95 |
| `cmdb_ci` | `change_control` | reference | 95 |
| `cmdb_ci` | `managed_by_group` | reference | 95 |
| `cmdb_ci` | `support_group` | reference | 95 |
| `cmdb_ci_service` | `user_group` | reference | 8 |
| `cmn_location` | `managed_by_group` | reference | 0 |
| `cmn_rota` | `group` | reference | 0 |
| `cmn_rota_esc_step_def` | `sys_user_groups` | glide_list | 0 |
| `cmn_rota_escalation_set` | `group` | reference | 0 |
| `cmn_schedule_span` | `group` | reference | 2 |
| `comm_plan` | `assignment_group` | reference | 1 |
| `interaction` | `assignment_group` | reference | 0 |
| `kb_knowledge` | `ownership_group` | reference | 1 |
| `on_call_escalation` | `group` | reference | 0 |
| `pa_breakdowns` | `groups` | glide_list | 0 |
| `pa_indicators_definition` | `groups` | glide_list | 1 |
| `pm_project` | `group_resource_assignee` | glide_list | 1 |
| `resource_plan` | `group_resource` | reference | 0 |
| `sc_cat_item` | `group` | reference | 3 |
| `sm_order` | `qualification_group` | reference | 2 |
| `sm_task` | `dispatch_group` | reference | 2 |
| `sn_audit_engagement` | `confidential_user_groups` | glide_list | 0 |
| `sn_bia_analysis` | `owner_group` | reference | 0 |
| `sn_compliance_policy_statement` | `owning_groups` | glide_list | 0 |
| `sn_customerservice_case` | `contributor_groups` | glide_list | 0 |
| `sn_devops_app` | `managed_by_group` | glide_list | 0 |
| `sn_devops_plan` | `team` | reference | 0 |
| `sn_devops_step` | `change_approval_group` | reference | 0 |
| `sn_devops_tool` | `managed_by_group` | glide_list | 0 |
| `sn_disco_certmgmt_task` | `approval_group` | reference | 0 |
| `sn_disco_certmgmt_task` | `certificate_owner_group` | reference | 0 |
| `sn_disco_firewall_rule_task` | `approval_group` | reference | 0 |
| `sn_grc_document` | `owning_group` | reference | 2 |
| `sn_grc_issue` | `confidential_user_groups` | glide_list | 0 |
| `sn_grc_issue` | `issue_manager_group` | reference | 0 |
| `sn_grc_item` | `owning_group` | reference | 2 |
| `sn_hr_core_task` | `groups` | glide_list | 0 |
| `sn_si_incident` | `allowed_groups` | glide_list | 0 |
| `sn_vul_app_vulnerable_item` | `assignment_group` | reference | 0 |
| `sn_vul_remediation_task` | `assignment_group` | reference | 0 |
| `sn_vul_vulnerable_item` | `assignment_group` | reference | 0 |
| `sn_vulc_result` | `assignment_group` | reference | 0 |
| `sys_group_has_role` | `granted_by` | reference | 0 |
| `sys_group_has_role` | `group` | reference | 0 |
| `sys_user_grmember` | `group` | reference | 0 |
| `sys_user_group` | `parent` | reference | 0 |
| `sys_user_has_role` | `granted_by` | reference | 0 |
| `sys_user_has_skill` | `inherited_from` | reference | 0 |
| `sysrule_assignment` | `group` | reference | 0 |
| `task` | `assignment_group` | reference | 41 |
| `task` | `group_list` | glide_list | 41 |

## → `sys_user_group_type` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user_group` | `type` | glide_list | 0 |

## → `sys_user_has_role` (display field `role`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user_has_role` | `included_in_role` | reference | 0 |

## → `sys_user_has_skill` (display field `skill`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user_has_skill` | `included_in_skill` | reference | 0 |

## → `sys_user_role` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_db_object` | `user_role` | reference | 0 |
| `sys_group_has_role` | `role` | reference | 0 |
| `sys_user_has_role` | `role` | reference | 0 |
| `sys_user_role` | `assignable_by` | reference | 0 |

## → `sys_user_role_contains` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user_has_role` | `included_in_role_instance` | reference | 0 |

## → `sysapproval_group` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sysapproval_approver` | `group` | reference | 0 |

## → `task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `task_id` | reference | 0 |
| `cmdb_ci_outage` | `task_number` | reference | 0 |
| `cmdb_health_result` | `additional_tasks` | glide_list | 0 |
| `cmdb_health_result` | `task` | reference | 0 |
| `comm_plan` | `source` | reference | 1 |
| `dmn_demand` | `related_records` | glide_list | 0 |
| `fm_expense_line` | `task` | reference | 0 |
| `kb_knowledge` | `source` | reference | 1 |
| `problem` | `first_reported_by_task` | reference | 0 |
| `resource_plan` | `task` | reference | 0 |
| `sm_order` | `initiated_from` | reference | 2 |
| `sm_task` | `initiated_from` | reference | 2 |
| `sn_grc_profile` | `task` | reference | 0 |
| `sn_hr_core_case` | `initiated_from` | reference | 2 |
| `sn_hr_core_case` | `transferred_to` | reference | 2 |
| `sn_hr_core_task` | `depends_on` | reference | 0 |
| `sn_si_m2m_task_affected_user` | `task` | reference | 0 |
| `sn_ti_m2m_task_observable` | `task` | reference | 0 |
| `sysapproval_approver` | `sysapproval` | reference | 0 |
| `task` | `parent` | reference | 41 |
| `task` | `rejection_goto` | reference | 41 |
| `task` | `universal_request` | reference | 41 |
| `task_ci` | `task` | reference | 0 |
| `task_cmdb_ci_business_app` | `task` | reference | 0 |
| `task_cmdb_ci_service` | `task` | reference | 0 |
| `task_outage` | `task` | reference | 0 |
| `task_service_offering` | `task` | reference | 0 |
| `task_sla` | `task` | reference | 0 |
| `time_card` | `task` | reference | 0 |

## → `time_card` (display field `week_starts_on`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `fm_expense_line` | `time_card` | reference | 0 |

## → `time_sheet` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `time_card` | `time_sheet` | reference | 0 |

## → `time_sheet_policy` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user` | `time_sheet_policy` | reference | 2 |

## → `token_verification` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sn_devops_tool` | `secure_token` | reference | 0 |

## → `topic` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_metric_result` | `sn_ex_sp_pro_topic` | reference | 0 |
| `kb_knowledge` | `taxonomy_topic` | reference | 1 |
| `sc_cat_item` | `taxonomy_topic` | reference | 3 |

## → `treemap_dimension` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `treemap_metric` | `dimension` | reference | 1 |

## → `user_criteria` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `can_read_user_criteria` | glide_list | 1 |
| `kb_knowledge` | `cannot_read_user_criteria` | glide_list | 1 |
| `sc_cat_item` | `secondary_owners` | glide_list | 3 |

## → `v_interaction_context` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `interaction` | `context` | reference | 0 |

## → `vendor_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `core_company` | `vendor_type` | glide_list | 1 |

## → `vm_vdr_contact` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `asmt_assessment_instance` | `sn_vdr_risk_asmt_additional_assignees` | glide_list | 0 |

## → `wf_activity` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `wf_activity` | reference | 41 |

## → `wf_context` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `on_call_escalation` | `workflow_context` | reference | 0 |
| `sc_req_item` | `context` | reference | 0 |

## → `wf_workflow` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `contract_sla` | `workflow` | reference | 0 |
| `sc_cat_item` | `workflow` | reference | 3 |
| `sn_hr_core_case` | `workflow` | reference | 2 |

## → `wm_order` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `wm_task` | `work_order` | reference | 0 |

## → `wm_work_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `wm_task` | `work_type` | reference | 0 |
