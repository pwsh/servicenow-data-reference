# Instance comparison report

Export: 2026-12-10T19:04:03+00:00  build: {'glide.war': 'glide-brazil-08-25-2026__patch2m-11-05-2026_11-18-2026_1514.zip'}

## Totals

| Finding | Count |
|---|---|
| confirmed:instance | 1344 |
| inactive:instance | 3 |
| not_found:crosscheck | 5 |
| not_found:documented | 12 |
| not_found:inferred | 8 |
| tables_missing | 8 |
| uncurated_columns | 38 |

Reading the keys: `<status>:<curated confidence>`. E.g. `confirmed:inferred` = an inferred column that the instance confirms; `not_found:documented` = a docs-derived name that does not exist.

## `alm_asset`

- `mac_addr` (documented): **not_found** 
- `ot_entity` (documented): **not_found** 

## `alm_hardware`

- `mac_address` (documented): **not_found** 

## `change_request`

- `state` (instance): **confirmed** defined on task, curated on change_request
- `cab_date` (instance): **inactive** 

## `change_task`

- `state` (instance): **confirmed** defined on task, curated on change_task

## `cmdb`

- uncurated instance columns (37): `asset`, `asset_tag`, `assigned`, `assigned_to`, `assignment_group`, `checked_in`, `checked_out`, `company`, `cost`, `cost_cc`, `cost_center`, `delivery_date`, `department`, `due`, `due_in`, `gl_account`, `install_date`, `install_status`, `invoice_number`, `justification`, `lease_id`, `location`, `managed_by`, `manufacturer`, `model_id`, `name`, `order_date`, `owned_by`, `po_number`, `purchase_date`, `serial_number`, `skip_sync`, `support_group`, `supported_by`, `unverified`, `vendor`, `warranty_expiration`

## `cmdb_ci_avi_controller`

- table not found on instance

## `cmdb_ci_avi_controller_cluster`

- table not found on instance

## `cmdb_ci_avi_service_engine`

- table not found on instance

## `cmdb_ci_avi_tenant`

- table not found on instance

## `cmdb_ci_business_app`

- `application_category` (inferred): **not_found** 
- `application_family` (inferred): **not_found** 
- `planned_disposition` (inferred): **not_found** 

## `cmdb_ci_db_catalog`

- `instance` (inferred): **not_found** 

## `cmdb_ci_db_instance`

- `type` (inferred): **not_found** 

## `cmdb_ci_db_mssql_instance`

- uncurated instance columns (1): `type`

## `cmdb_ci_ip_router`

- `port` (documented): **not_found** 

## `cmdb_ci_lb_a10_partition`

- table not found on instance

## `cmdb_ci_lb_health_service`

- table not found on instance

## `cmdb_ci_lb_interface`

- `index` (documented): **not_found** 

## `cmdb_ci_lb_pool`

- `index` (documented): **not_found** 

## `cmdb_ci_lb_service`

- `service_port` (documented): **not_found** 
- `service_type` (documented): **not_found** 

## `cmdb_ci_nsx_lb`

- table not found on instance

## `cmdb_ci_service_by_tags`

- table not found on instance

## `cmdb_model_category`

- `model_class` (documented): **not_found** 
- `parent` (documented): **not_found** 

## `incident`

- `problem_id` (crosscheck): **not_found** 
- `rfc` (crosscheck): **not_found** 
- `caused_by` (crosscheck): **not_found** 
- `skills` (crosscheck): **not_found** 

## `problem`

- `state` (instance): **confirmed** defined on task, curated on problem

## `problem_task`

- `state` (instance): **confirmed** defined on task, curated on problem_task
- `completed_by` (documented): **not_found** 
- `completed_at` (documented): **not_found** 

## `sys_group_has_role`

- `include_members` (inferred): **not_found** 

## `sys_user`

- `sso_source` (crosscheck): **not_found** 

## `task`

- `wf_activity` (instance): **inactive** 
- `rejection_goto` (instance): **inactive** 

## `task_ci`

- `asset_action` (inferred): **not_found** 
- `swapped_ci` (inferred): **not_found** 

