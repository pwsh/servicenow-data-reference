---
plugin: configuration-compliance
title: "Configuration Compliance"
plugin_id: "sn_vulc"
kind: store_app
labels: ["Configuration Compliance"]
export: instance-modules
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Configuration Compliance: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [configuration-compliance.md](configuration-compliance.md).

## Configuration Compliance

25 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_vulc_action_associate_cr` | Change request association | `sn_vulc_cr_form` | 2 | `change_request`→[`change_request`](../tables/change_request.md) |  |
| `sn_vulc_action_create_cr` | Change request creation | `sn_vulc_cr_form` | 13 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| `sn_vulc_action_split_trg` | Split remediation task | `sn_vulc_cr_form` | 1 |  |  |
| `sn_vulc_auth_src` | Authoritative Source |  | 16 |  | Standard or regulation from the scanner. |
| `sn_vulc_cc_configuration_item_count` | CC Configuration Item Count |  | 8 |  |  |
| `sn_vulc_ci_di_manifest` | Manifest for Decommissioned DI and CI |  | 8 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `src_ci`→`sn_sec_cmn_src_ci` |  |
| `sn_vulc_citation` | Citation |  | 12 | `auth_src`→`sn_vulc_auth_src`, `control`→[`sn_vulc_test`](../tables/sn_vulc_test.md) | Section of a standard a test belongs to. |
| `sn_vulc_cr_form` | Change request form |  | 14 | `result_group`→[`sn_vulc_result_group`](../tables/sn_vulc_result_group.md) |  |
| `sn_vulc_grouping_rule` | Remediation Task Rule |  | 40 | `user_group`→[`sys_user_group`](../tables/sys_user_group.md) |  |
| [`sn_vulc_m2m_result_result_group`](../tables/sn_vulc_m2m_result_result_group.md) | Remediation Tasks |  | 10 | `group`→[`sn_vulc_result_group`](../tables/sn_vulc_result_group.md), `result`→[`sn_vulc_result`](../tables/sn_vulc_result.md) | Link between a configuration test result and a remediation task. |
| `sn_vulc_m2m_trg_change_request` | Remediation Task Change Requests |  | 9 | `change_request`→[`change_request`](../tables/change_request.md), `result_group`→[`sn_vulc_result_group`](../tables/sn_vulc_result_group.md) |  |
| `sn_vulc_performance_config` | Configure Configuration Compliance Performance |  | 7 |  |  |
| `sn_vulc_policy` | Test Group |  | 34 | `business_application`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `business_applications`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `classification_rule`→`sn_sec_wf_classification_rule`, `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `services`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `technologies`→`sn_vulc_technology` | Test group; called policy before version 14.9. |
| `sn_vulc_policy_test` | Policy Configuration Test |  | 11 | `control`→[`sn_vulc_test`](../tables/sn_vulc_test.md), `policy`→`sn_vulc_policy` | Which tests are in a test group. |
| [`sn_vulc_result`](../tables/sn_vulc_result.md) | Test Result |  | 86 | `assigned_to`→[`sys_user`](../tables/sys_user.md), `assignment_group`→[`sys_user_group`](../tables/sys_user_group.md), `assignment_rule`→`sn_sec_wf_assign_rule`, `auto_exception_rule`→`sn_sec_exception_rule`, `closed_by`→[`sys_user`](../tables/sys_user.md), `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `control`→[`sn_vulc_test`](../tables/sn_vulc_test.md), `effort`→`sn_vul_remediation_effort`, `ignored_by`→[`sys_user`](../tables/sys_user.md), `integration`→`sn_sec_int_integration`, `integration_fw_run`→`sn_vul_int_fw_integration_run`, `integration_instance`→`sn_sec_int_impl`, `integration_run`→`sn_vul_integration_run`, `opened_by`→[`sys_user`](../tables/sys_user.md), `resolved_by`→[`sys_user`](../tables/sys_user.md), `src_ci`→`sn_sec_cmn_src_ci`, `technology`→`sn_vulc_technology`, `ttr_applied_rule`→`sn_sec_wf_ttr_rule` | The result of one configuration test on one CI, imported from a scanner such as Qualys or Tenable. |
| [`sn_vulc_result_group`](../tables/sn_vulc_result_group.md) | Remediation Task | [`task`](../tables/task.md) | 41 | `change_approval`→`sn_sec_exception_change_approval`, `change_request`→[`change_request`](../tables/change_request.md), `control`→[`sn_vulc_test`](../tables/sn_vulc_test.md), `effort`→`sn_vul_remediation_effort`, `ignored_by`→[`sys_user`](../tables/sys_user.md), `resolved_by`→[`sys_user`](../tables/sys_user.md), `vulc_group_rule`→`sn_sec_rem_task_rule` | A remediation task of Configuration Compliance: a group of test results that one team fixes together. |
| `sn_vulc_result_group_manifest` | Remediation Task manifest |  | 8 | `result_group`→[`sn_vulc_result_group`](../tables/sn_vulc_result_group.md) |  |
| `sn_vulc_result_history` | Test Result History |  | 26 | `cmdb_ci`→[`cmdb_ci`](../tables/cmdb_ci.md), `control`→[`sn_vulc_test`](../tables/sn_vulc_test.md), `latest`→[`sn_vulc_result`](../tables/sn_vulc_result.md), `technology`→`sn_vulc_technology` | Earlier outcomes of a result. |
| `sn_vulc_technology` | Technology |  | 17 | `business_application`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `business_applications`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `classification_rule`→`sn_sec_wf_classification_rule`, `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `services`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md) | Operating system or product a test applies to. |
| [`sn_vulc_test`](../tables/sn_vulc_test.md) | Configuration Test |  | 40 | `business_application`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `business_applications`→[`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md), `classification_rule`→`sn_sec_wf_classification_rule`, `service`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `services`→[`cmdb_ci_service`](../tables/cmdb_ci_service.md), `technologies`→`sn_vulc_technology`, `test_group`→`sn_vulc_policy` | A configuration test: one check of how a system should be set up, with its criticality and the number of open results. |
| `sn_vulc_test_criticality_map` | Test Criticality Map |  | 9 |  |  |
| `sn_vulc_test_manifest` | Configuration test manifest |  | 8 | `control`→[`sn_vulc_test`](../tables/sn_vulc_test.md) |  |
| `sn_vulc_test_result_manifest` | Configuration test result manifest |  | 7 | `result`→[`sn_vulc_result`](../tables/sn_vulc_result.md) |  |
| `sn_vulc_test_technology` | Configuration Test Technology |  | 10 | `control`→[`sn_vulc_test`](../tables/sn_vulc_test.md), `technology`→`sn_vulc_technology` | Expected values of a test per technology. |
| `sn_vulc_wt_test_counts` | Watch Topic Test Counts |  | 9 | `control`→[`sn_vulc_test`](../tables/sn_vulc_test.md), `watch_topic`→`sn_vul_watch_topic` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
