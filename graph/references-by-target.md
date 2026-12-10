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

## → `business_unit` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `business_unit` | `parent` | reference | 0 |
| `cmdb_ci_business_app` | `business_unit` | reference | 0 |

## → `cmdb_ci` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `ci` | reference | 1 |
| `cmdb_ci` | `duplicate_of` | reference | 77 |
| `cmdb_ci_network_adapter` | `cmdb_ci` | reference | 0 |
| `cmdb_rel_ci` | `child` | reference | 0 |
| `cmdb_rel_ci` | `parent` | reference | 0 |
| `svc_ci_assoc` | `ci_id` | reference | 0 |

## → `cmdb_ci_business_app` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci_business_app` | `platform_host` | reference | 0 |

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

## → `cmdb_ci_spkg` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_software_instance` | `software` | reference | 0 |

## → `cmdb_model` (display field `display_name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `model` | reference | 1 |
| `cmdb_ci` | `model_id` | reference | 77 |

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
| `sys_user` | `location` | reference | 0 |

## → `cmn_schedule` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `cmdb_ci` | `maintenance_schedule` | reference | 77 |
| `cmdb_ci` | `schedule` | reference | 77 |
| `sys_user` | `schedule` | reference | 0 |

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
| `sys_user` | `company` | reference | 0 |

## → `ldap_server_config` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_user` | `ldap_server` | reference | 0 |

## → `sc_req_item` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `request_line` | reference | 1 |

## → `sys_db_object` (display field `label`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_db_object` | `super_class` | reference | 0 |
| `sys_dictionary` | `reference` | reference | 0 |

## → `sys_glide_object` (display field `?`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `sys_dictionary` | `internal_type` | reference | 0 |

## → `sys_user` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `assigned_to` | reference | 1 |
| `alm_asset` | `managed_by` | reference | 1 |
| `alm_asset` | `owned_by` | reference | 1 |
| `alm_asset` | `reserved_for` | reference | 1 |
| `alm_asset` | `supported_by` | reference | 1 |
| `business_unit` | `bu_head` | reference | 0 |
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
| `sys_user` | `manager` | reference | 0 |
| `sys_user_grmember` | `user` | reference | 0 |
| `sys_user_group` | `default_assignee` | reference | 0 |
| `sys_user_group` | `manager` | reference | 0 |
| `sys_user_has_role` | `granted_by` | reference | 0 |
| `sys_user_has_role` | `user` | reference | 0 |

## → `sys_user_group` (display field `name`)

| From table | Column | Type | Also on subclasses |
|---|---|---|---|
| `alm_asset` | `support_group` | reference | 1 |
| `cmdb_ci` | `assignment_group` | reference | 77 |
| `cmdb_ci` | `change_control` | reference | 77 |
| `cmdb_ci` | `support_group` | reference | 77 |
| `sys_group_has_role` | `group` | reference | 0 |
| `sys_user_grmember` | `group` | reference | 0 |
| `sys_user_group` | `parent` | reference | 0 |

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
