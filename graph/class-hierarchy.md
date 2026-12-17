---
title: Class hierarchy of tables in this reference
kind: graph
release: brazil
---

# Class hierarchy

Indented = extends the table above. Querying a parent returns rows of all children.

```text
alm_asset  (Asset)
  alm_hardware  (Hardware)
  alm_license  (Software Entitlement)
alm_entitlement  (License Entitlement)
apm_app_indicator_score  (Indicator Score)
apm_app_score  (CI Score)
apm_application_profile  (Profile)
apm_application_profile_indicator  (Profile Indicator)
asmt_assessment_instance  (Assessment Instance)
asmt_metric_result  (Metric Result)
ast_contract  (Contract)
business_calendar_span  (Business Calendar Entry)
  cmn_schedule_span  (Schedule Entry)
    fiscal_period  (Fiscal Period)
    roster_schedule_span  (Roster Schedule Entry)
business_unit  (Business Unit)
change_risk_details  (Change Risk Details)
clm_m2m_contract_asset  (Asset Covered)
cmdb  (Base Configuration Item)
  cmdb_ci  (Configuration Item)
    cmdb_ci_appl  (Application)
      cmdb_ci_app_server  (Application Server)
        cmdb_ci_app_server_jboss  (JBoss)
        cmdb_ci_app_server_tomcat  (Tomcat)
        cmdb_ci_app_server_weblogic  (Oracle WebLogic)
        cmdb_ci_app_server_websphere  (IBM WebSphere AS)
      cmdb_ci_db_instance  (Database Instance)
        cmdb_ci_db_mssql_instance  (MSFT SQL Instance)
        cmdb_ci_db_mysql_instance  (MySQL Instance)
        cmdb_ci_db_ora_instance  (Oracle Instance)
        cmdb_ci_db_postgresql_instance  (PostgreSQL Instance)
        cmdb_ci_rubrik_db_ora_rac  (Rubrik Oracle RAC)
      cmdb_ci_infra_service  (Infrastructure Service)
        cmdb_ci_web_server  (Web Server)
          cmdb_ci_apache_web_server  (Apache Web Server)
      cmdb_ci_lb_appl  (Load Balancer Application)
        cmdb_ci_lb_haproxy  (HAProxy Load Balancer)
        cmdb_ci_lb_modjk  (Modjk Load Balancer)
        cmdb_ci_lb_modproxy  (ModProxy Load Balancer)
        cmdb_ci_lb_nginx  (Nginx Load Balancer)
      cmdb_ci_vcenter  (VMware vCenter Instance)
    cmdb_ci_business_app  (Business Application)
    cmdb_ci_business_capability  (Business Capability)
    cmdb_ci_business_process  (Business Process)
    cmdb_ci_certificate  (Unique Certificate)
    cmdb_ci_db_catalog  (Database Catalog)
    cmdb_ci_firewall_manager  (Firewall Manager)
    cmdb_ci_firewall_sec_policy  (Firewall Security Policy)
    cmdb_ci_group  (Group)
    cmdb_ci_hardware  (Hardware)
      cmdb_ci_computer  (Computer)
        cmdb_ci_server  (Server)
          cmdb_ci_lb  (Load Balancer)
            cmdb_ci_lb_a10  (A10 Load Balancer)
            cmdb_ci_lb_ace  (ACE)
            cmdb_ci_lb_alteon  (Alteon)
            cmdb_ci_lb_bigip  (F5 BIG-IP)
            cmdb_ci_lb_cisco_csm  (Cisco CSM)
            cmdb_ci_lb_cisco_css  (Cisco CSS)
            cmdb_ci_lb_cisco_gss  (Cisco GSS)
            cmdb_ci_lb_f5_gtm  (F5 BigIP GTM)
            cmdb_ci_lb_f5_ltm  (F5 BigIP LTM)
            cmdb_ci_lb_isa  (ISA Server)
            cmdb_ci_lb_netscaler  (Citrix Netscaler)
            cmdb_ci_lb_network  (Network Load Balancer)
            cmdb_ci_lb_radware  (Radware Load Balancer)
            cmdb_ci_nsx_lb  (NSX Load Balancer)
          cmdb_ci_linux_server  (Linux Server)
          cmdb_ci_mainframe  (IBM Mainframe)
          cmdb_ci_unix_server  (UNIX Server)
            cmdb_ci_aix_server  (AIX Server)
            cmdb_ci_hpux_server  (HPUX Server)
            cmdb_ci_solaris_server  (Solaris Server)
          cmdb_ci_virtualization_server  (Virtualization Server)
            cmdb_ci_vcenter_server_obj  (VMware vCenter Server Object)
              cmdb_ci_esx_server  (ESX Server)
          cmdb_ci_win_server  (Windows Server)
      cmdb_ci_netgear  (Network Gear)
        cmdb_ci_ip_firewall  (IP Firewall)
          cmdb_ci_firewall_device  (Firewall Device)
        cmdb_ci_ip_router  (IP Router)
        cmdb_ci_ip_switch  (IP Switch)
    cmdb_ci_information_object  (Information Object)
    cmdb_ci_ip_address  (IP Address)
    cmdb_ci_lb_a10_partition  (A10 Load Balancer Partition)
    cmdb_ci_lb_interface  (Load Balancer Interface)
    cmdb_ci_lb_pool  (Load Balancer Pool)
    cmdb_ci_lb_pool_member  (Load Balancer Pool Member)
    cmdb_ci_lb_service  (Load Balancer Service)
    cmdb_ci_lb_vlan  (Load Balancer VLAN)
    cmdb_ci_network_adapter  (Network Adapter)
    cmdb_ci_rubrik_sla_domain  (Rubrik SLA Domain)
    cmdb_ci_sdlc_component  (SDLC Component)
    cmdb_ci_service  (Service)
      cmdb_ci_service_auto  (Service Instance)
        cmdb_ci_query_based_service  (Dynamic CI Group)
        cmdb_ci_service_discovered  (Mapped Application Service)
          cmdb_ci_service_calculated  (Calculated Application Service)
            cmdb_ci_service_by_tags  (Tag-Based Application Service)
      cmdb_ci_service_business  (Business Service)
      cmdb_ci_service_technical  (Technology Management Service)
      service_offering  (Offering)
    cmdb_ci_spkg  (Software)
    cmdb_ci_vm_object  (Virtual Machine Object)
      cmdb_ci_avi_controller  (AVI Controller)
      cmdb_ci_avi_controller_cluster  (AVI Controller Cluster)
      cmdb_ci_avi_service_engine  (AVI Service Engine)
      cmdb_ci_avi_tenant  (AVI Tenant)
      cmdb_ci_cloud_service_account  (Cloud Service Account)
      cmdb_ci_lb_backend_server  (LB Backend Server)
      cmdb_ci_lb_health_service  (Cloud Load Balancer Health Service)
      cmdb_ci_lb_listener  (Load Balancer Listener)
      cmdb_ci_vm_instance  (Virtual Machine Instance)
        cmdb_ci_vmware_instance  (VMware Virtual Machine Instance)
    sn_devops_package  (Package)
  sn_disco_certmgmt_cmdb_installed_certificate  (Installed Certificate)
cmdb_ci_outage  (Outage)
cmdb_health_result  (CMDB Health Result)
cmdb_key_value  (Key Value)
cmdb_model  (Product Model)
  cmdb_application_product_model  (Application Model)
  cmdb_hardware_product_model  (Hardware Model)
  cmdb_software_product_model  (Software Model)
cmdb_outage_ci_mtom  (Affected CIs)
cmdb_rel_ci  (CI Relationship)
cmdb_sam_sw_install  (Software Installation)
cmdb_serial_number  (Serial Number)
cmdb_software_instance  (Software Instance)
cmn_cost_center  (Cost Center)
cmn_department  (Department)
cmn_location  (Location)
cmn_rota  (Shift)
cmn_rota_esc_step_def  (Shift Escalation Step Definition)
cmn_rota_escalation_set  (Shift Escalation Set)
cmn_rota_member  (On-call Member)
cmn_rota_roster  (Roster)
comm_plan  (Communication Plan)
  incident_alert  (Incident Communication Plan)
contract_rel_ci  (Contract CI)
core_company  (Company)
  customer_account  (Account)
dmn_demand  (Dmn Demand)
fm_expense_line  (Expense Line)
interaction  (Interaction)
kb_knowledge  (Knowledge)
  kb_template_known_error_article  (Known Error article)
kb_knowledge_base  (Knowledge Base)
on_call_escalation  (On-Call Escalation)
pa_scores_l1  (Score Level 1)
pa_scores_l2  (Score Level 2)
pm_portfolio  (Portfolio)
pm_project  (Pm Project)
  sn_audit_advanced_engagement_project  (Engagement Project)
proc_po  (Purchase Order)
proc_po_item  (Purchase order line items)
proc_rec_slip  (Receiving Slip)
proc_rec_slip_item  (Receiving Slip Line)
resource_plan  (Resource Plan)
sc_item_option  (Options)
sc_item_option_mtom  (Variable Ownership)
sn_apm_tpm_business_application_risk  (Business Application Risk)
sn_apm_tpm_discovered_technology  (TLM Discovered Technology)
sn_apm_tpm_service_software_model  (Application Service Software Model)
sn_apm_tpm_technology_lifecycle  (TLM Technology Lifecycle)
sn_apm_tpm_technology_risk  (TLM Technology Risk)
sn_bia_dependency  (Dependency)
sn_bia_result  (Result)
sn_compliance_m2m_statement_citation  (Control Objective to Citation)
sn_devops_app  (App)
sn_devops_artifact_version  (Artifact Version)
sn_devops_base_planning_item  (Base Planning Item)
  sn_devops_plan  (Plan)
  sn_devops_work_item  (Work Item)
sn_devops_change_reference  (Change Reference)
sn_devops_commit  (Commit)
sn_devops_pipeline  (Pipeline)
sn_devops_pipeline_execution  (Pipeline Execution)
sn_devops_repository  (Repository)
sn_devops_step  (Step)
sn_devops_step_execution  (Step Execution)
sn_devops_task_execution  (Task Execution)
sn_devops_test_summary  (Test Summary)
sn_devops_tool  (DevOps Tool)
sn_grc_content  (Content)
  sn_compliance_citation  (Citation)
  sn_compliance_policy_statement  (Control objective)
  sn_risk_definition  (Risk Statement)
sn_grc_document  (Document)
  sn_compliance_authority_document  (Authority document)
  sn_compliance_policy  (Policy)
sn_grc_item  (Item)
  sn_compliance_control  (Control)
  sn_risk_risk  (Risk)
sn_grc_m2m_issue_base  (Issue to base object)
  sn_grc_m2m_issue_item  (Issue to Item)
sn_grc_profile  (Entity)
sn_hr_core_job  (Job)
sn_hr_core_position  (Position)
sn_hr_core_profile  (HR Profile)
sn_hr_er_allegation  (Allegation)
sn_hr_er_corrective_action  (Corrective Action)
sn_hr_er_involved_party  (Involved Party)
sn_risk_m2m_risk_control  (Risk to Control)
sn_si_m2m_task_affected_user  (Task Affected User)
sn_ti_m2m_task_observable  (Task Observable)
sn_ti_observable  (Observable)
sn_vul_app_vulnerable_item  (Application Vulnerable Item)
sn_vul_detection  (Vulnerable Item Detection)
sn_vul_entry  (Vulnerability Entry)
  sn_vul_nvd_entry  (National Vulnerability Database Entry)
  sn_vul_third_party_entry  (Third-Party Vulnerability Entry)
sn_vul_m2m_vul_group_item  (Remediation Task Item)
sn_vul_remediation_task  (Remediation Task)
sn_vul_solution  (Vulnerability Solution)
sn_vul_vulnerable_item  (Vulnerable Item)
sn_vulc_m2m_result_result_group  (Remediation Tasks)
sn_vulc_result  (Test Result)
sn_vulc_test  (Configuration Test)
svc_ci_assoc  (Service Configuration Item Association)
sys_attachment  (Attachment)
sys_audit  (Sys Audit)
sys_choice  (Choice)
sys_group_has_role  (Group Role)
sys_journal_field  (Journal Entry)
sys_metadata  (Application File)
  asmt_metric  (Assessment Metric)
  asmt_metric_type  (Assessment Metric Type)
    change_risk_asmt  (Change Risk Assessment)
  business_calendar  (Business Calendar)
    cmn_schedule  (Schedule)
  cmdb_model_category  (Model Category)
  cmdb_rel_type  (CI Relationship Type)
  cmn_skill  (Skill)
  contract_sla  (SLA Definition)
  pa_aggregates  (Time series)
  pa_breakdowns  (Breakdown)
  pa_cubes  (Indicator Source)
  pa_dimensions  (Breakdown Source)
  pa_indicator_breakdowns  (Indicator Breakdown)
  pa_indicators_definition  (Pa Indicators Definition)
    pa_indicators  (Indicator)
  pa_target_values  (Target value)
  pa_targets  (Target)
  sc_cat_item  (Catalog Item)
    sc_cat_item_guide  (Order guide)
    sc_cat_item_producer  (Record Producer)
      std_change_record_producer  (Standard Change Template)
  sn_bcm_recovery_tier  (Recovery Tier)
  sn_bcm_timeframe  (Recovery Timeframe)
  sn_bia_template  (BIA template)
  sn_hr_core_service  (HR Service)
  sn_hr_core_topic_category  (Topic Category)
  sn_hr_core_topic_detail  (Topic Detail)
  sys_db_object  (Table)
  sys_dictionary  (Dictionary Entry)
  sys_documentation  (Field Label)
  sys_user_role  (Role)
  sysrule  (Rule)
    sysrule_assignment  (Assignment Rule)
sys_object_source  (Source)
sys_user  (User)
  customer_contact  (Contact)
  vm_vdr_contact  (Vendor Contact)
sys_user_delegate  (Delegate)
sys_user_grmember  (Group Member)
sys_user_group  (Group)
sys_user_group_type  (Group Type)
sys_user_has_role  (User Role)
sys_user_has_skill  (User Skill)
sysapproval_approver  (Approval)
task  (Task)
  asset_task  (Asset Task)
  change_request  (Change Request)
  change_task  (Change Task)
  comm_task  (Communication Task)
    incident_alert_task  (Incident Communication Task)
  incident  (Incident)
  incident_task  (Incident Task)
  planned_task  (Planned Task)
    sn_audit_engagement  (Engagement)
    sn_grc_issue  (Issue)
    sn_vdr_risk_asmt_assessment  (External assessment)
    sn_vdr_risk_asmt_vdr_tiering_assessment  (Internal assessment)
  problem  (Problem)
  problem_task  (Problem Task)
  roster_schedule_span_proposal  (Roster schedule entry proposal)
  sc_req_item  (Requested Item)
  sc_request  (Request)
  sc_task  (Catalog Task)
  sm_order  (Service Order)
    sn_si_incident  (Security Incident)
    wm_order  (Work Order)
  sm_task  (Service Order Task)
    sn_si_task  (Security Incident Response Task)
    wm_task  (Work Order Task)
  sn_bia_analysis  (Impact analysis)
  sn_cm_core_contract_request  (Contract Request)
  sn_customerservice_case  (Case)
  sn_customerservice_escalation  (Escalation)
  sn_disco_certmgmt_certificate_task  (Certificate task)
  sn_disco_certmgmt_task  (Certificate task)
  sn_disco_firewall_audit_request  (Firewall Audit Request)
  sn_disco_firewall_rule_task  (Firewall Rule Task)
  sn_doc_task  (Document Task)
  sn_hr_core_case  (HR Case)
    sn_hr_er_case  (Employee Relations Case)
    sn_hr_le_case  (HR Lifecycle Events Case)
  sn_hr_core_task  (HR Task)
  sn_vul_vulnerability  (Vulnerability)
  sn_vulc_result_group  (Remediation Task)
  std_change_proposal  (Standard Change Proposal)
  sysapproval_group  (Group approval)
task_ci  (CIs Affected)
task_cmdb_ci_business_app  (Impacted Business Applications)
task_cmdb_ci_service  (Impacted Services)
task_outage  (Outages Tasks Link)
task_service_offering  (Service Offerings)
task_sla  (Task SLA)
time_card  (Time Card)
treemap_metric  (Treemap Indicator)
  apm_metric  (Indicator)
```

```mermaid
graph TD
  alm_asset --> alm_hardware
  alm_asset --> alm_license
  business_calendar_span --> cmn_schedule_span
  cmn_schedule_span --> fiscal_period
  cmn_schedule_span --> roster_schedule_span
  cmdb --> cmdb_ci
  cmdb_ci --> cmdb_ci_appl
  cmdb_ci_appl --> cmdb_ci_app_server
  cmdb_ci_app_server --> cmdb_ci_app_server_jboss
  cmdb_ci_app_server --> cmdb_ci_app_server_tomcat
  cmdb_ci_app_server --> cmdb_ci_app_server_weblogic
  cmdb_ci_app_server --> cmdb_ci_app_server_websphere
  cmdb_ci_appl --> cmdb_ci_db_instance
  cmdb_ci_db_instance --> cmdb_ci_db_mssql_instance
  cmdb_ci_db_instance --> cmdb_ci_db_mysql_instance
  cmdb_ci_db_instance --> cmdb_ci_db_ora_instance
  cmdb_ci_db_instance --> cmdb_ci_db_postgresql_instance
  cmdb_ci_db_instance --> cmdb_ci_rubrik_db_ora_rac
  cmdb_ci_appl --> cmdb_ci_infra_service
  cmdb_ci_infra_service --> cmdb_ci_web_server
  cmdb_ci_web_server --> cmdb_ci_apache_web_server
  cmdb_ci_appl --> cmdb_ci_lb_appl
  cmdb_ci_lb_appl --> cmdb_ci_lb_haproxy
  cmdb_ci_lb_appl --> cmdb_ci_lb_modjk
  cmdb_ci_lb_appl --> cmdb_ci_lb_modproxy
  cmdb_ci_lb_appl --> cmdb_ci_lb_nginx
  cmdb_ci_appl --> cmdb_ci_vcenter
  cmdb_ci --> cmdb_ci_business_app
  cmdb_ci --> cmdb_ci_business_capability
  cmdb_ci --> cmdb_ci_business_process
  cmdb_ci --> cmdb_ci_certificate
  cmdb_ci --> cmdb_ci_db_catalog
  cmdb_ci --> cmdb_ci_firewall_manager
  cmdb_ci --> cmdb_ci_firewall_sec_policy
  cmdb_ci --> cmdb_ci_group
  cmdb_ci --> cmdb_ci_hardware
  cmdb_ci_hardware --> cmdb_ci_computer
  cmdb_ci_computer --> cmdb_ci_server
  cmdb_ci_server --> cmdb_ci_lb
  cmdb_ci_lb --> cmdb_ci_lb_a10
  cmdb_ci_lb --> cmdb_ci_lb_ace
  cmdb_ci_lb --> cmdb_ci_lb_alteon
  cmdb_ci_lb --> cmdb_ci_lb_bigip
  cmdb_ci_lb --> cmdb_ci_lb_cisco_csm
  cmdb_ci_lb --> cmdb_ci_lb_cisco_css
  cmdb_ci_lb --> cmdb_ci_lb_cisco_gss
  cmdb_ci_lb --> cmdb_ci_lb_f5_gtm
  cmdb_ci_lb --> cmdb_ci_lb_f5_ltm
  cmdb_ci_lb --> cmdb_ci_lb_isa
  cmdb_ci_lb --> cmdb_ci_lb_netscaler
  cmdb_ci_lb --> cmdb_ci_lb_network
  cmdb_ci_lb --> cmdb_ci_lb_radware
  cmdb_ci_lb --> cmdb_ci_nsx_lb
  cmdb_ci_server --> cmdb_ci_linux_server
  cmdb_ci_server --> cmdb_ci_mainframe
  cmdb_ci_server --> cmdb_ci_unix_server
  cmdb_ci_unix_server --> cmdb_ci_aix_server
  cmdb_ci_unix_server --> cmdb_ci_hpux_server
  cmdb_ci_unix_server --> cmdb_ci_solaris_server
  cmdb_ci_server --> cmdb_ci_virtualization_server
  cmdb_ci_virtualization_server --> cmdb_ci_vcenter_server_obj
  cmdb_ci_vcenter_server_obj --> cmdb_ci_esx_server
  cmdb_ci_server --> cmdb_ci_win_server
  cmdb_ci_hardware --> cmdb_ci_netgear
  cmdb_ci_netgear --> cmdb_ci_ip_firewall
  cmdb_ci_ip_firewall --> cmdb_ci_firewall_device
  cmdb_ci_netgear --> cmdb_ci_ip_router
  cmdb_ci_netgear --> cmdb_ci_ip_switch
  cmdb_ci --> cmdb_ci_information_object
  cmdb_ci --> cmdb_ci_ip_address
  cmdb_ci --> cmdb_ci_lb_a10_partition
  cmdb_ci --> cmdb_ci_lb_interface
  cmdb_ci --> cmdb_ci_lb_pool
  cmdb_ci --> cmdb_ci_lb_pool_member
  cmdb_ci --> cmdb_ci_lb_service
  cmdb_ci --> cmdb_ci_lb_vlan
  cmdb_ci --> cmdb_ci_network_adapter
  cmdb_ci --> cmdb_ci_rubrik_sla_domain
  cmdb_ci --> cmdb_ci_sdlc_component
  cmdb_ci --> cmdb_ci_service
  cmdb_ci_service --> cmdb_ci_service_auto
  cmdb_ci_service_auto --> cmdb_ci_query_based_service
  cmdb_ci_service_auto --> cmdb_ci_service_discovered
  cmdb_ci_service_discovered --> cmdb_ci_service_calculated
  cmdb_ci_service_calculated --> cmdb_ci_service_by_tags
  cmdb_ci_service --> cmdb_ci_service_business
  cmdb_ci_service --> cmdb_ci_service_technical
  cmdb_ci_service --> service_offering
  cmdb_ci --> cmdb_ci_spkg
  cmdb_ci --> cmdb_ci_vm_object
  cmdb_ci_vm_object --> cmdb_ci_avi_controller
  cmdb_ci_vm_object --> cmdb_ci_avi_controller_cluster
  cmdb_ci_vm_object --> cmdb_ci_avi_service_engine
  cmdb_ci_vm_object --> cmdb_ci_avi_tenant
  cmdb_ci_vm_object --> cmdb_ci_cloud_service_account
  cmdb_ci_vm_object --> cmdb_ci_lb_backend_server
  cmdb_ci_vm_object --> cmdb_ci_lb_health_service
  cmdb_ci_vm_object --> cmdb_ci_lb_listener
  cmdb_ci_vm_object --> cmdb_ci_vm_instance
  cmdb_ci_vm_instance --> cmdb_ci_vmware_instance
  cmdb_ci --> sn_devops_package
  cmdb --> sn_disco_certmgmt_cmdb_installed_certificate
  cmdb_model --> cmdb_application_product_model
  cmdb_model --> cmdb_hardware_product_model
  cmdb_model --> cmdb_software_product_model
  comm_plan --> incident_alert
  core_company --> customer_account
  kb_knowledge --> kb_template_known_error_article
  pm_project --> sn_audit_advanced_engagement_project
  sn_devops_base_planning_item --> sn_devops_plan
  sn_devops_base_planning_item --> sn_devops_work_item
  sn_grc_content --> sn_compliance_citation
  sn_grc_content --> sn_compliance_policy_statement
  sn_grc_content --> sn_risk_definition
  sn_grc_document --> sn_compliance_authority_document
  sn_grc_document --> sn_compliance_policy
  sn_grc_item --> sn_compliance_control
  sn_grc_item --> sn_risk_risk
  sn_grc_m2m_issue_base --> sn_grc_m2m_issue_item
  sn_vul_entry --> sn_vul_nvd_entry
  sn_vul_entry --> sn_vul_third_party_entry
  sys_metadata --> asmt_metric
  sys_metadata --> asmt_metric_type
  asmt_metric_type --> change_risk_asmt
  sys_metadata --> business_calendar
  business_calendar --> cmn_schedule
  sys_metadata --> cmdb_model_category
  sys_metadata --> cmdb_rel_type
  sys_metadata --> cmn_skill
  sys_metadata --> contract_sla
  sys_metadata --> pa_aggregates
  sys_metadata --> pa_breakdowns
  sys_metadata --> pa_cubes
  sys_metadata --> pa_dimensions
  sys_metadata --> pa_indicator_breakdowns
  sys_metadata --> pa_indicators_definition
  pa_indicators_definition --> pa_indicators
  sys_metadata --> pa_target_values
  sys_metadata --> pa_targets
  sys_metadata --> sc_cat_item
  sc_cat_item --> sc_cat_item_guide
  sc_cat_item --> sc_cat_item_producer
  sc_cat_item_producer --> std_change_record_producer
  sys_metadata --> sn_bcm_recovery_tier
  sys_metadata --> sn_bcm_timeframe
  sys_metadata --> sn_bia_template
  sys_metadata --> sn_hr_core_service
  sys_metadata --> sn_hr_core_topic_category
  sys_metadata --> sn_hr_core_topic_detail
  sys_metadata --> sys_db_object
  sys_metadata --> sys_dictionary
  sys_metadata --> sys_documentation
  sys_metadata --> sys_user_role
  sys_metadata --> sysrule
  sysrule --> sysrule_assignment
  sys_user --> customer_contact
  sys_user --> vm_vdr_contact
  task --> asset_task
  task --> change_request
  task --> change_task
  task --> comm_task
  comm_task --> incident_alert_task
  task --> incident
  task --> incident_task
  task --> planned_task
  planned_task --> sn_audit_engagement
  planned_task --> sn_grc_issue
  planned_task --> sn_vdr_risk_asmt_assessment
  planned_task --> sn_vdr_risk_asmt_vdr_tiering_assessment
  task --> problem
  task --> problem_task
  task --> roster_schedule_span_proposal
  task --> sc_req_item
  task --> sc_request
  task --> sc_task
  task --> sm_order
  sm_order --> sn_si_incident
  sm_order --> wm_order
  task --> sm_task
  sm_task --> sn_si_task
  sm_task --> wm_task
  task --> sn_bia_analysis
  task --> sn_cm_core_contract_request
  task --> sn_customerservice_case
  task --> sn_customerservice_escalation
  task --> sn_disco_certmgmt_certificate_task
  task --> sn_disco_certmgmt_task
  task --> sn_disco_firewall_audit_request
  task --> sn_disco_firewall_rule_task
  task --> sn_doc_task
  task --> sn_hr_core_case
  sn_hr_core_case --> sn_hr_er_case
  sn_hr_core_case --> sn_hr_le_case
  task --> sn_hr_core_task
  task --> sn_vul_vulnerability
  task --> sn_vulc_result_group
  task --> std_change_proposal
  task --> sysapproval_group
  treemap_metric --> apm_metric
```
