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
| `alm_asset` | `parent` | reference | 1 |
| `cmdb_ci` | `asset` | reference | 77 |

## → `alm_stockroom` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `stockroom` | reference | 1 |

## → `ast_contract` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident` | `contract` | reference | 0 |

## → `business_unit` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `business_unit` | `parent` | reference | 0 |
| `cmdb_ci_business_app` | `business_unit` | reference | 0 |

## → `change_request` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_task` | `change_request` | reference | 0 |
| `incident` | `caused_by` | reference | 0 |
| `incident` | `rfc` | reference | 0 |
| `problem` | `rfc` | reference | 0 |

## → `chg_model` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `chg_model` | reference | 0 |

## → `cmdb_ci` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `ci` | reference | 1 |
| `cmdb_ci` | `duplicate_of` | reference | 77 |
| `cmdb_ci_network_adapter` | `cmdb_ci` | reference | 0 |
| `cmdb_rel_ci` | `child` | reference | 0 |
| `cmdb_rel_ci` | `parent` | reference | 0 |
| `sc_req_item` | `configuration_item` | reference | 0 |
| `svc_ci_assoc` | `ci_id` | reference | 0 |
| `task` | `cmdb_ci` | reference | 9 |
| `task_ci` | `ci_item` | reference | 0 |
| `task_ci` | `swapped_ci` | reference | 0 |

## → `cmdb_ci_business_app` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_app` | `platform_host` | reference | 0 |
| `task_cmdb_ci_business_app` | `business_application` | reference | 0 |

## → `cmdb_ci_db_instance` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_db_catalog` | `instance` | reference | 0 |

## → `cmdb_ci_hardware` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_serial_number` | `cmdb_ci` | reference | 0 |

## → `cmdb_ci_lb` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_lb_interface` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_pool` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_pool_member` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_service` | `load_balancer` | reference | 0 |
| `cmdb_ci_lb_vlan` | `load_balancer` | reference | 0 |

## → `cmdb_ci_lb_pool` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_lb_pool_member` | `pool` | reference | 0 |
| `cmdb_ci_lb_service` | `pool` | reference | 0 |

## → `cmdb_ci_network_adapter` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_ip_address` | `nic` | reference | 0 |

## → `cmdb_ci_server` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_server` | `disaster_backup` | reference | 25 |
| `cmdb_software_instance` | `installed_on` | reference | 0 |

## → `cmdb_ci_service` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `service_offering` | `parent` | reference | 0 |
| `svc_ci_assoc` | `service_id` | reference | 0 |
| `task` | `business_service` | reference | 9 |
| `task_cmdb_ci_service` | `cmdb_ci_service` | reference | 0 |

## → `cmdb_ci_spkg` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_instance` | `software` | reference | 0 |

## → `cmdb_model` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `model` | reference | 1 |
| `cmdb_ci` | `model_id` | reference | 77 |
| `sc_cat_item` | `model` | reference | 0 |

## → `cmdb_model_category` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `model_category` | reference | 1 |
| `cmdb_model` | `cmdb_model_category` | glide_list | 0 |
| `cmdb_model_category` | `parent` | reference | 0 |

## → `cmdb_rel_type` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_rel_ci` | `type` | reference | 0 |

## → `cmn_building` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user` | `building` | reference | 0 |

## → `cmn_cost_center` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `cost_center` | reference | 1 |
| `cmdb_ci` | `cost_center` | reference | 77 |
| `cmn_cost_center` | `parent` | reference | 0 |
| `cmn_department` | `cost_center` | reference | 0 |
| `sys_user` | `cost_center` | reference | 0 |
| `sys_user_group` | `cost_center` | reference | 0 |

## → `cmn_department` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `department` | reference | 1 |
| `cmdb_ci` | `department` | reference | 77 |
| `cmdb_ci_business_app` | `department` | reference | 0 |
| `cmn_department` | `parent` | reference | 0 |
| `sys_user` | `department` | reference | 0 |

## → `cmn_depreciation` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `depreciation` | reference | 1 |

## → `cmn_location` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `location` | reference | 1 |
| `cmdb_ci` | `location` | reference | 77 |
| `cmn_cost_center` | `location` | reference | 0 |
| `cmn_location` | `parent` | reference | 0 |
| `sc_cat_item` | `location` | reference | 0 |
| `sys_user` | `location` | reference | 0 |
| `task` | `location` | reference | 9 |

## → `cmn_schedule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci` | `maintenance_schedule` | reference | 77 |
| `cmdb_ci` | `schedule` | reference | 77 |
| `contract_sla` | `schedule` | reference | 0 |
| `sys_user` | `schedule` | reference | 0 |

## → `cmn_skill` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident` | `skills` | glide_list | 0 |

## → `contract_sla` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task_sla` | `sla` | reference | 0 |

## → `core_company` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `company` | reference | 1 |
| `alm_asset` | `vendor` | reference | 1 |
| `business_unit` | `company` | reference | 0 |
| `cmdb_ci` | `company` | reference | 77 |
| `cmdb_ci` | `manufacturer` | reference | 77 |
| `cmdb_ci` | `vendor` | reference | 77 |
| `cmdb_ci_business_app` | `support_vendor` | reference | 0 |
| `cmdb_ci_business_app` | `vendor` | reference | 0 |
| `cmdb_ci_computer` | `cpu_manufacturer` | reference | 26 |
| `cmdb_model` | `manufacturer` | reference | 0 |
| `cmn_department` | `company` | reference | 0 |
| `cmn_location` | `company` | reference | 0 |
| `core_company` | `parent` | reference | 0 |
| `sc_cat_item` | `vendor` | reference | 0 |
| `sys_user` | `company` | reference | 0 |
| `task` | `company` | reference | 9 |

## → `incident` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident` | `parent_incident` | reference | 0 |
| `incident_task` | `incident` | reference | 0 |

## → `kb_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `kb_category` | reference | 0 |

## → `kb_knowledge` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `problem` | `known_error_article` | reference | 0 |

## → `kb_knowledge_base` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `kb_knowledge_base` | reference | 0 |

## → `kb_version` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `version` | reference | 0 |

## → `ldap_server_config` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user` | `ldap_server` | reference | 0 |

## → `problem` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident` | `problem_id` | reference | 0 |
| `problem` | `duplicate_of` | reference | 0 |
| `problem_task` | `problem` | reference | 0 |

## → `sc_cat_item` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_req_item` | `cat_item` | reference | 0 |

## → `sc_cat_item_delivery_plan` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `delivery_plan` | reference | 0 |
| `task` | `delivery_plan` | reference | 9 |

## → `sc_cat_item_delivery_task` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `delivery_task` | reference | 9 |

## → `sc_cat_item_guide` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_req_item` | `order_guide` | reference | 0 |

## → `sc_catalog` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `sc_catalogs` | glide_list | 0 |

## → `sc_category` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `category` | reference | 0 |

## → `sc_req_item` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `request_line` | reference | 1 |
| `sc_task` | `request_item` | reference | 0 |

## → `sc_request` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_req_item` | `request` | reference | 0 |
| `sc_task` | `request` | reference | 0 |

## → `service_offering` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `service_offering` | reference | 9 |
| `task_service_offering` | `service_offering` | reference | 0 |

## → `std_change_producer_version` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `change_request` | `std_change_producer_version` | reference | 0 |

## → `sys_db_object` (display field `label`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_db_object` | `super_class` | reference | 0 |
| `sys_dictionary` | `reference` | reference | 0 |

## → `sys_glide_object` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_dictionary` | `internal_type` | reference | 0 |

## → `sys_template` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `template` | reference | 0 |

## → `sys_user` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `assigned_to` | reference | 1 |
| `alm_asset` | `managed_by` | reference | 1 |
| `alm_asset` | `owned_by` | reference | 1 |
| `alm_asset` | `reserved_for` | reference | 1 |
| `alm_asset` | `supported_by` | reference | 1 |
| `business_unit` | `bu_head` | reference | 0 |
| `change_request` | `requested_by` | reference | 0 |
| `cmdb_ci` | `assigned_to` | reference | 77 |
| `cmdb_ci` | `managed_by` | reference | 77 |
| `cmdb_ci` | `owned_by` | reference | 77 |
| `cmdb_ci` | `supported_by` | reference | 77 |
| `cmdb_model` | `owner` | reference | 0 |
| `cmn_cost_center` | `manager` | reference | 0 |
| `cmn_department` | `dept_head` | reference | 0 |
| `cmn_department` | `primary_contact` | reference | 0 |
| `cmn_location` | `contact` | reference | 0 |
| `core_company` | `contact` | reference | 0 |
| `incident` | `caller_id` | reference | 0 |
| `incident` | `reopened_by` | reference | 0 |
| `incident` | `resolved_by` | reference | 0 |
| `problem` | `confirmed_by` | reference | 0 |
| `problem` | `fix_by` | reference | 0 |
| `problem` | `fix_communicated_by` | reference | 0 |
| `problem` | `resolved_by` | reference | 0 |
| `problem` | `workaround_communicated_by` | reference | 0 |
| `problem_task` | `completed_by` | reference | 0 |
| `sc_cat_item` | `owner` | reference | 0 |
| `sc_req_item` | `requested_for` | reference | 0 |
| `sc_request` | `requested_for` | reference | 0 |
| `sys_user` | `manager` | reference | 0 |
| `sys_user_grmember` | `user` | reference | 0 |
| `sys_user_group` | `default_assignee` | reference | 0 |
| `sys_user_group` | `manager` | reference | 0 |
| `sys_user_has_role` | `granted_by` | reference | 0 |
| `sys_user_has_role` | `user` | reference | 0 |
| `sysapproval_approver` | `approver` | reference | 0 |
| `task` | `additional_assignee_list` | glide_list | 9 |
| `task` | `assigned_to` | reference | 9 |
| `task` | `closed_by` | reference | 9 |
| `task` | `opened_by` | reference | 9 |
| `task` | `watch_list` | glide_list | 9 |
| `task` | `work_notes_list` | glide_list | 9 |

## → `sys_user_group` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `support_group` | reference | 1 |
| `cmdb_ci` | `assignment_group` | reference | 77 |
| `cmdb_ci` | `change_control` | reference | 77 |
| `cmdb_ci` | `support_group` | reference | 77 |
| `sc_cat_item` | `group` | reference | 0 |
| `sys_group_has_role` | `group` | reference | 0 |
| `sys_user_grmember` | `group` | reference | 0 |
| `sys_user_group` | `parent` | reference | 0 |
| `sysapproval_approver` | `group` | reference | 0 |
| `task` | `assignment_group` | reference | 9 |
| `task` | `group_list` | glide_list | 9 |

## → `sys_user_group_type` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user_group` | `type` | glide_list | 0 |

## → `sys_user_role` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_group_has_role` | `role` | reference | 0 |
| `sys_user_has_role` | `role` | reference | 0 |
| `sys_user_role` | `assignable_by` | reference | 0 |

## → `task` (display field `number`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `kb_knowledge` | `source` | reference | 0 |
| `problem` | `first_reported_by_task` | reference | 0 |
| `sysapproval_approver` | `sysapproval` | reference | 0 |
| `task` | `parent` | reference | 9 |
| `task` | `rejection_goto` | reference | 9 |
| `task_ci` | `task` | reference | 0 |
| `task_cmdb_ci_business_app` | `task` | reference | 0 |
| `task_cmdb_ci_service` | `task` | reference | 0 |
| `task_service_offering` | `task` | reference | 0 |
| `task_sla` | `task` | reference | 0 |

## → `universal_request` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `incident` | `universal_request` | reference | 0 |

## → `wf_activity` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `task` | `wf_activity` | reference | 9 |

## → `wf_context` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_req_item` | `context` | reference | 0 |

## → `wf_workflow` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sc_cat_item` | `workflow` | reference | 0 |
