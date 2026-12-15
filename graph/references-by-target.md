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
| `cmdb_ci` | `asset` | reference | 81 |

## → `alm_license` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `merged_into` | reference | 0 |
| `alm_license` | `source_entitlement` | reference | 0 |
| `cmdb_ci_business_app` | `software_license` | reference | 0 |

## → `alm_stockroom` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `stockroom` | reference | 2 |

## → `ast_contract` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `service_offering` | `contract` | reference | 0 |
| `task` | `contract` | reference | 10 |

## → `business_unit` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `business_unit` | `parent` | reference | 0 |
| `cmdb_ci` | `business_unit` | reference | 81 |
| `cmdb_ci_business_app` | `business_unit` | reference | 0 |
| `cmn_department` | `business_unit` | reference | 0 |

## → `change_request` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `copied_from` | reference | 0 |
| `change_task` | `change_request` | reference | 0 |
| `incident` | `caused_by` | reference | 0 |
| `incident` | `rfc` | reference | 0 |
| `problem` | `rfc` | reference | 0 |

## → `change_task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `on_hold_task` | glide_list | 0 |

## → `chg_model` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `chg_model` | reference | 0 |

## → `chg_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `chg_model_template` | reference | 0 |

## → `cmdb_application_product_model` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `application_model` | reference | 0 |

## → `cmdb_ci` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `ci` | reference | 2 |
| `cmdb_ci` | `duplicate_of` | reference | 81 |
| `cmdb_ci_lb_interface` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_pool` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_pool_member` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_service` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_vlan` | `load_balancer` | reference | 0 |
| `cmdb_ci_network_adapter` | `cmdb_ci` | reference | 0 |
| `cmdb_rel_ci` | `child` | reference | 0 |
| `cmdb_rel_ci` | `parent` | reference | 0 |
| `cmdb_serial_number` | `cmdb_ci` | reference | 0 |
| `cmdb_software_instance` | `installed_on` | reference | 0 |
| `kb_knowledge` | `cmdb_ci` | reference | 1 |
| `sc_req_item` | `configuration_item` | reference | 0 |
| `svc_ci_assoc` | `ci_id` | reference | 0 |
| `task` | `cmdb_ci` | reference | 10 |
| `task_ci` | `ci_item` | reference | 0 |
| `task_ci` | `swapped_ci` | reference | 0 |
| `task_cmdb_ci_service` | `cmdb_ci_service` | reference | 0 |

## → `cmdb_ci_business_app` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_app` | `platform_host` | reference | 0 |
| `task_cmdb_ci_business_app` | `business_application` | reference | 0 |

## → `cmdb_ci_business_process` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_app` | `apm_business_process` | reference | 0 |
| `cmdb_ci_business_process` | `parent` | reference | 0 |

## → `cmdb_ci_computer` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_infra_service` | `provided_by` | reference | 2 |

## → `cmdb_ci_db_instance` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_db_catalog` | `database_instance` | reference | 0 |
| `cmdb_ci_db_catalog` | `instance` | reference | 0 |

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

## → `cmdb_ci_network_adapter` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_ip_address` | `nic` | reference | 0 |

## → `cmdb_ci_query_based_service` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task_ci` | `added_from_dynamic_ci` | reference | 0 |

## → `cmdb_ci_server` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_aix_server` | `mainframe` | reference | 0 |
| `cmdb_ci_server` | `dr_backup` | reference | 25 |
| `cmdb_ci_vm_object` | `server` | reference | 8 |

## → `cmdb_ci_service` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service` | `parent` | reference | 8 |
| `cmdb_ci_service` | `published_ref` | reference | 8 |
| `service_offering` | `parent` | reference | 0 |
| `svc_ci_assoc` | `service_id` | reference | 0 |
| `task` | `business_service` | reference | 10 |

## → `cmdb_ci_spkg` (display field `package_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_instance` | `software` | reference | 0 |

## → `cmdb_ci_vcenter` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_vcenter_server_obj` | `vcenter_ref` | reference | 1 |
| `cmdb_ci_vmware_instance` | `vcenter_ref` | reference | 0 |

## → `cmdb_depreciation` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `depreciation` | reference | 2 |
| `cmdb_model` | `depreciation` | reference | 2 |

## → `cmdb_group` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_query_based_service` | `cmdb_group` | reference | 0 |

## → `cmdb_m2m_model_component` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `model_component_id` | reference | 2 |
| `cmdb_model` | `main_component` | reference | 2 |

## → `cmdb_model` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `model` | reference | 2 |
| `cmdb_ci` | `model_id` | reference | 81 |
| `sc_cat_item` | `model` | reference | 1 |

## → `cmdb_model_category` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `model_category` | reference | 2 |
| `cmdb_model` | `cmdb_model_category` | glide_list | 2 |
| `cmdb_model_category` | `parent` | reference | 0 |
| `cmdb_model_category` | `parent_cateogry` | reference | 0 |

## → `cmdb_model_unit` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_model` | `asset_tracking_unit` | reference | 2 |

## → `cmdb_rel_type` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_rel_ci` | `type` | reference | 0 |

## → `cmdb_running_process` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_appl` | `running_process` | reference | 19 |

## → `cmdb_sam_sw_install` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_appl` | `software_install` | reference | 19 |

## → `cmdb_software_product_model` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `software_model` | reference | 0 |
| `cmdb_ci_business_app` | `cmdb_software_product_model` | reference | 0 |
| `cmdb_software_product_model` | `next_version` | reference | 0 |

## → `cmdb_sw_license_calculation` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `license_type` | reference | 0 |

## → `cmn_building` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user` | `building` | reference | 0 |

## → `cmn_cost_center` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `cost_center` | reference | 2 |
| `cmdb_ci` | `cost_center` | reference | 81 |
| `cmn_cost_center` | `parent` | reference | 0 |
| `cmn_department` | `cost_center` | reference | 0 |
| `sys_user` | `cost_center` | reference | 0 |
| `sys_user_group` | `cost_center` | reference | 0 |

## → `cmn_department` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `department` | reference | 2 |
| `cmdb_ci` | `department` | reference | 81 |
| `cmdb_ci_business_app` | `department` | reference | 0 |
| `cmn_department` | `parent` | reference | 0 |
| `sys_user` | `department` | reference | 0 |

## → `cmn_location` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `location` | reference | 2 |
| `cmdb_ci` | `location` | reference | 81 |
| `cmn_cost_center` | `location` | reference | 0 |
| `cmn_location` | `parent` | reference | 0 |
| `cmn_location` | `primary_location` | reference | 0 |
| `sc_cat_item` | `location` | reference | 1 |
| `sys_user` | `location` | reference | 0 |
| `task` | `location` | reference | 10 |

## → `cmn_relative_duration` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `contract_sla` | `duration_type` | reference | 0 |

## → `cmn_schedule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci` | `maintenance_schedule` | reference | 81 |
| `cmdb_ci` | `schedule` | reference | 81 |
| `contract_sla` | `schedule` | reference | 0 |
| `sys_user` | `schedule` | reference | 0 |
| `task_sla` | `schedule` | reference | 0 |

## → `cmn_skill` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `skills` | glide_list | 10 |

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
| `business_unit` | `company` | reference | 0 |
| `cmdb_ci` | `company` | reference | 81 |
| `cmdb_ci` | `manufacturer` | reference | 81 |
| `cmdb_ci` | `vendor` | reference | 81 |
| `cmdb_ci_business_app` | `support_vendor` | reference | 0 |
| `cmdb_ci_business_app` | `vendor` | reference | 0 |
| `cmdb_ci_computer` | `cpu_manufacturer` | reference | 26 |
| `cmdb_ci_netgear` | `cpu_manufacturer` | reference | 2 |
| `cmdb_ci_netgear` | `firmware_manufacturer` | reference | 2 |
| `cmdb_ci_network_adapter` | `mac_manufacturer` | reference | 0 |
| `cmdb_model` | `manufacturer` | reference | 2 |
| `cmn_department` | `company` | reference | 0 |
| `cmn_location` | `company` | reference | 0 |
| `contract_sla` | `vendor` | reference | 0 |
| `core_company` | `parent` | reference | 0 |
| `problem_task` | `vendor` | reference | 0 |
| `sc_cat_item` | `vendor` | reference | 1 |
| `sys_user` | `company` | reference | 0 |
| `sys_user_group` | `vendors` | glide_list | 0 |
| `task` | `company` | reference | 10 |

## → `discovery_classy_proc` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_appl` | `classifier` | reference | 19 |

## → `discovery_status` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task_ci` | `discovery` | reference | 0 |
| `task_cmdb_ci_service` | `discovery` | reference | 0 |

## → `dynamic_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `risk_and_compliance_category` | reference | 0 |

## → `incident` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident` | `parent_incident` | reference | 0 |
| `incident_task` | `incident` | reference | 0 |

## → `interaction` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_request` | `parent_interaction` | reference | 0 |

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

## → `kb_knowledge_base` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `kb_knowledge_base` | reference | 1 |

## → `kb_knowledge_summary` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `summary` | reference | 1 |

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
| `sys_user` | `ldap_server` | reference | 0 |

## → `life_cycle_stage` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `life_cycle_stage` | reference | 2 |
| `cmdb_ci` | `life_cycle_stage` | reference | 81 |
| `cmdb_model` | `life_cycle_stage` | reference | 2 |
| `cmn_location` | `life_cycle_stage` | reference | 0 |

## → `life_cycle_stage_status` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `life_cycle_stage_status` | reference | 2 |
| `cmdb_ci` | `life_cycle_stage_status` | reference | 81 |
| `cmdb_model` | `life_cycle_stage_status` | reference | 2 |
| `cmn_location` | `life_cycle_stage_status` | reference | 0 |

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

## → `process_step` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sysapproval_approver` | `process_step` | reference | 0 |

## → `sam_saas_consumption_summary` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `consumption_summary` | reference | 0 |

## → `samp_language` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `language` | reference | 0 |

## → `samp_license_metric_result` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `license_metric_result` | reference | 0 |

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
| `cmdb_ci_hardware` | `processor_name` | reference | 30 |

## → `samp_subscription_usage_summary` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `usage_summary` | reference | 0 |

## → `samp_sw_entitlement_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `discovery_map` | reference | 0 |

## → `samp_sw_license_metric` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `license_metric` | reference | 0 |

## → `samp_sw_metric_group` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `metric_group` | reference | 0 |

## → `samp_sw_product` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_product_model` | `product` | reference | 0 |

## → `samp_sw_product_definition` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `publisher_part_number` | reference | 0 |

## → `samp_upgraded_entitlement` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_license` | `upgrade_entitlement` | reference | 0 |

## → `sc_cat_item` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_model` | `product_catalog_item` | reference | 2 |
| `sc_cat_item` | `published_ref` | reference | 1 |
| `sc_req_item` | `cat_item` | reference | 0 |
| `sc_task` | `cat_item` | reference | 0 |

## → `sc_cat_item_delivery_plan` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `delivery_plan` | reference | 1 |
| `task` | `delivery_plan` | reference | 10 |

## → `sc_cat_item_delivery_task` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `delivery_task` | reference | 10 |

## → `sc_cat_item_guide` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_req_item` | `order_guide` | reference | 0 |

## → `sc_catalog` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `sc_catalogs` | glide_list | 1 |
| `sc_req_item` | `sc_catalog` | reference | 0 |
| `sc_task` | `sc_catalog` | reference | 0 |

## → `sc_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `category` | reference | 1 |

## → `sc_ic_item_staging` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `sc_ic_item_staging` | reference | 1 |

## → `sc_ordered_item_link` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `ordered_item_link` | reference | 1 |

## → `sc_req_item` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `request_line` | reference | 2 |
| `sc_task` | `request_item` | reference | 0 |

## → `sc_request` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_req_item` | `request` | reference | 0 |
| `sc_task` | `request` | reference | 0 |

## → `sc_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `sc_template` | reference | 1 |

## → `service_offering` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `service_offering` | reference | 10 |
| `task_service_offering` | `service_offering` | reference | 0 |

## → `sla` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service` | `sla` | reference | 8 |

## → `sla_condition_class` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `contract_sla` | `condition_class` | reference | 0 |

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

## → `svc_by_tags_service_families` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service_by_tags` | `service_family` | reference | 0 |

## → `svc_layer` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service_auto` | `layer` | reference | 4 |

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
| `sc_req_item` | `flow_context` | reference | 0 |

## → `sys_glide_object` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_dictionary` | `internal_type` | reference | 0 |

## → `sys_hub_flow` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `contract_sla` | `flow` | reference | 0 |
| `sc_cat_item` | `flow_designer_flow` | reference | 1 |

## → `sys_number` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_db_object` | `number_ref` | reference | 0 |

## → `sys_package` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_metadata` | `sys_package` | reference | 9 |

## → `sys_perspective` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user` | `default_perspective` | reference | 0 |

## → `sys_phone_territory` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmn_location` | `phone_territory` | reference | 0 |

## → `sys_scope` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_metadata` | `sys_scope` | reference | 9 |

## → `sys_script_include` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_service_calculated` | `service_populator` | reference | 1 |

## → `sys_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `template` | reference | 1 |

## → `sys_ui_macro` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `custom_cart` | reference | 1 |

## → `sys_ui_theme` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `core_company` | `theme` | reference | 0 |

## → `sys_user` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `assigned_to` | reference | 2 |
| `alm_asset` | `managed_by` | reference | 2 |
| `alm_asset` | `owned_by` | reference | 2 |
| `alm_asset` | `reserved_for` | reference | 2 |
| `alm_asset` | `supported_by` | reference | 2 |
| `business_unit` | `bu_head` | reference | 0 |
| `change_request` | `cab_delegate` | reference | 0 |
| `change_request` | `change_manager` | reference | 0 |
| `change_request` | `requested_by` | reference | 0 |
| `cmdb_ci` | `assigned_to` | reference | 81 |
| `cmdb_ci` | `attested_by` | reference | 81 |
| `cmdb_ci` | `managed_by` | reference | 81 |
| `cmdb_ci` | `owned_by` | reference | 81 |
| `cmdb_ci` | `supported_by` | reference | 81 |
| `cmdb_ci_business_app` | `application_manager` | reference | 0 |
| `cmdb_ci_business_app` | `it_application_owner` | reference | 0 |
| `cmdb_ci_hardware` | `most_frequent_user` | reference | 30 |
| `cmdb_ci_service` | `business_contact` | reference | 8 |
| `cmdb_ci_service` | `business_relation_manager` | reference | 8 |
| `cmdb_ci_service` | `delivery_manager` | reference | 8 |
| `cmdb_ci_service` | `service_owner_delegate` | reference | 8 |
| `cmdb_ci_service` | `stakeholders` | glide_list | 8 |
| `cmdb_model` | `owner` | reference | 2 |
| `cmn_cost_center` | `manager` | reference | 0 |
| `cmn_department` | `dept_head` | reference | 0 |
| `cmn_department` | `primary_contact` | reference | 0 |
| `cmn_location` | `contact` | reference | 0 |
| `core_company` | `contact` | reference | 0 |
| `core_company` | `vendor_manager` | glide_list | 0 |
| `incident` | `caller_id` | reference | 0 |
| `incident` | `reopened_by` | reference | 0 |
| `incident` | `resolved_by` | reference | 0 |
| `kb_knowledge` | `author` | reference | 1 |
| `kb_knowledge` | `revised_by` | reference | 1 |
| `problem` | `confirmed_by` | reference | 0 |
| `problem` | `fix_by` | reference | 0 |
| `problem` | `fix_communicated_by` | reference | 0 |
| `problem` | `reopened_by` | reference | 0 |
| `problem` | `resolved_by` | reference | 0 |
| `problem` | `workaround_communicated_by` | reference | 0 |
| `problem_task` | `completed_by` | reference | 0 |
| `problem_task` | `reopened_by` | reference | 0 |
| `problem_task` | `started_by` | reference | 0 |
| `sc_cat_item` | `owner` | reference | 1 |
| `sc_req_item` | `requested_for` | reference | 0 |
| `sc_request` | `requested_for` | reference | 0 |
| `service_offering` | `technical_contact` | reference | 0 |
| `sys_user` | `manager` | reference | 0 |
| `sys_user_grmember` | `user` | reference | 0 |
| `sys_user_group` | `default_assignee` | reference | 0 |
| `sys_user_group` | `manager` | reference | 0 |
| `sys_user_has_role` | `user` | reference | 0 |
| `sysapproval_approver` | `approver` | reference | 0 |
| `sysapproval_group` | `approval_user` | reference | 0 |
| `task` | `additional_assignee_list` | glide_list | 10 |
| `task` | `assigned_to` | reference | 10 |
| `task` | `closed_by` | reference | 10 |
| `task` | `opened_by` | reference | 10 |
| `task` | `watch_list` | glide_list | 10 |
| `task` | `work_notes_list` | glide_list | 10 |

## → `sys_user_group` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `support_group` | reference | 2 |
| `cmdb_ci` | `assignment_group` | reference | 81 |
| `cmdb_ci` | `change_control` | reference | 81 |
| `cmdb_ci` | `managed_by_group` | reference | 81 |
| `cmdb_ci` | `support_group` | reference | 81 |
| `cmdb_ci_service` | `user_group` | reference | 8 |
| `cmn_location` | `managed_by_group` | reference | 0 |
| `kb_knowledge` | `ownership_group` | reference | 1 |
| `sc_cat_item` | `group` | reference | 1 |
| `sys_group_has_role` | `granted_by` | reference | 0 |
| `sys_group_has_role` | `group` | reference | 0 |
| `sys_user_grmember` | `group` | reference | 0 |
| `sys_user_group` | `parent` | reference | 0 |
| `sys_user_has_role` | `granted_by` | reference | 0 |
| `task` | `assignment_group` | reference | 10 |
| `task` | `group_list` | glide_list | 10 |

## → `sys_user_group_type` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user_group` | `type` | glide_list | 0 |

## → `sys_user_has_role` (display field `role`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user_has_role` | `included_in_role` | reference | 0 |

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
| `kb_knowledge` | `source` | reference | 1 |
| `problem` | `first_reported_by_task` | reference | 0 |
| `sysapproval_approver` | `sysapproval` | reference | 0 |
| `task` | `parent` | reference | 10 |
| `task` | `rejection_goto` | reference | 10 |
| `task` | `universal_request` | reference | 10 |
| `task_ci` | `task` | reference | 0 |
| `task_cmdb_ci_business_app` | `task` | reference | 0 |
| `task_cmdb_ci_service` | `task` | reference | 0 |
| `task_service_offering` | `task` | reference | 0 |
| `task_sla` | `task` | reference | 0 |

## → `topic` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `taxonomy_topic` | reference | 1 |
| `sc_cat_item` | `taxonomy_topic` | reference | 1 |

## → `user_criteria` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `can_read_user_criteria` | glide_list | 1 |
| `kb_knowledge` | `cannot_read_user_criteria` | glide_list | 1 |
| `sc_cat_item` | `secondary_owners` | glide_list | 1 |

## → `vendor_type` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `core_company` | `vendor_type` | glide_list | 0 |

## → `wf_activity` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `wf_activity` | reference | 10 |

## → `wf_context` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_req_item` | `context` | reference | 0 |

## → `wf_workflow` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `contract_sla` | `workflow` | reference | 0 |
| `sc_cat_item` | `workflow` | reference | 1 |
