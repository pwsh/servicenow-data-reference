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
business_unit  (Business Unit)
cmdb_ci  (Configuration Item)
  cmdb_ci_appl  (Application)
    cmdb_ci_app_server  (Application Server)
      cmdb_ci_app_server_jboss  (JBoss)
      cmdb_ci_app_server_tomcat  (Tomcat)
      cmdb_ci_app_server_weblogic  (BEA Weblogic)
      cmdb_ci_app_server_websphere  (IBM Websphere)
    cmdb_ci_db_instance  (Database Instance)
      cmdb_ci_db_mssql_instance  (MSFT SQL Instance)
      cmdb_ci_db_mysql_instance  (MySQL Instance)
      cmdb_ci_db_ora_instance  (Oracle Instance)
      cmdb_ci_db_postgresql_instance  (PostgreSQL Instance)
    cmdb_ci_lb_appl  (Load Balancer Application)
      cmdb_ci_lb_haproxy  (HAProxy Load Balancer)
      cmdb_ci_lb_modjk  (Modjk Load Balancer)
      cmdb_ci_lb_modproxy  (ModProxy Load Balancer)
      cmdb_ci_lb_nginx  (Nginx Load Balancer)
    cmdb_ci_web_server  (Web Server)
      cmdb_ci_apache_web_server  (Apache Web Server)
  cmdb_ci_avi_tenant  (Avi Tenant)
  cmdb_ci_business_app  (Business Application)
  cmdb_ci_db_catalog  (Database Catalog)
  cmdb_ci_hardware  (Hardware)
    cmdb_ci_computer  (Computer)
      cmdb_ci_server  (Server)
        cmdb_ci_aix_server  (AIX Server)
        cmdb_ci_hpux_server  (HPUX Server)
        cmdb_ci_lb  (Load Balancer)
          cmdb_ci_lb_a10  (A10 Load Balancer)
          cmdb_ci_lb_ace  (Cisco ACE)
          cmdb_ci_lb_alteon  (Alteon)
          cmdb_ci_lb_backend_server  (LB Backend Server)
          cmdb_ci_lb_bigip  (F5 BIG-IP)
            cmdb_ci_lb_f5_gtm  (F5 BigIP GTM)
            cmdb_ci_lb_f5_ltm  (F5 BigIP LTM)
          cmdb_ci_lb_cisco_csm  (Cisco CSM)
          cmdb_ci_lb_cisco_css  (Cisco CSS)
          cmdb_ci_lb_cisco_gss  (Cisco GSS)
          cmdb_ci_lb_isa  (ISA Server)
          cmdb_ci_lb_netscaler  (Citrix NetScaler)
          cmdb_ci_lb_radware  (Radware Load Balancer)
          cmdb_ci_nsx_lb  (NSX Load Balancer)
        cmdb_ci_lb_network  (Network Load Balancer)
        cmdb_ci_linux_server  (Linux Server)
        cmdb_ci_mainframe  (IBM Mainframe)
        cmdb_ci_solaris_server  (Solaris Server)
        cmdb_ci_unix_server  (UNIX Server)
        cmdb_ci_virtualization_server  (Virtualization Server)
          cmdb_ci_esx_server  (ESX Server)
        cmdb_ci_win_server  (Windows Server)
    cmdb_ci_netgear  (Network Gear)
      cmdb_ci_ip_router  (IP Router)
      cmdb_ci_ip_switch  (IP Switch)
  cmdb_ci_ip_address  (IP Address)
  cmdb_ci_lb_a10_partition  (A10 Load Balancer Partition)
  cmdb_ci_lb_health_service  (Load Balancer Health Service)
  cmdb_ci_lb_interface  (Load Balancer Interface)
  cmdb_ci_lb_pool  (Load Balancer Pool)
  cmdb_ci_lb_pool_member  (Load Balancer Pool Member)
  cmdb_ci_lb_service  (Load Balancer Service)
  cmdb_ci_lb_vlan  (Load Balancer VLAN)
  cmdb_ci_network_adapter  (Network Adapter)
  cmdb_ci_service  (Service)
    cmdb_ci_service_auto  (Service Instance)
      cmdb_ci_query_based_service  (Dynamic CI Group)
      cmdb_ci_service_by_tags  (Tag-based Application Service)
      cmdb_ci_service_calculated  (Calculated Application Service)
      cmdb_ci_service_discovered  (Mapped Application Service)
    cmdb_ci_service_business  (Business Service)
    cmdb_ci_service_technical  (Technology Management Service)
    service_offering  (Service Offering)
  cmdb_ci_spkg  (Software)
  cmdb_ci_vm_object  (Virtual Machine Object)
    cmdb_ci_avi_controller  (Avi Controller)
    cmdb_ci_avi_controller_cluster  (Avi Controller Cluster)
    cmdb_ci_avi_service_engine  (Avi Service Engine)
    cmdb_ci_vm_instance  (Virtual Machine Instance)
      cmdb_ci_vmware_instance  (VMware Virtual Machine Instance)
cmdb_model  (Product Model)
cmdb_model_category  (Model Category)
cmdb_rel_ci  (CI Relationship)
cmdb_rel_type  (CI Relationship Type)
cmdb_serial_number  (Serial Number)
cmdb_software_instance  (Software Instance)
cmn_cost_center  (Cost Center)
cmn_department  (Department)
cmn_location  (Location)
contract_sla  (SLA Definition)
core_company  (Company)
kb_knowledge  (Knowledge)
sc_cat_item  (Catalog Item)
svc_ci_assoc  (Service CI Association)
sys_attachment  (Attachment)
sys_audit  (Audit Record)
sys_choice  (Choice)
sys_db_object  (Table)
sys_dictionary  (Dictionary Entry)
sys_documentation  (Field Label)
sys_group_has_role  (Group Role)
sys_journal_field  (Journal Entry)
sys_user  (User)
sys_user_grmember  (Group Member)
sys_user_group  (Group)
sys_user_group_type  (Group Type)
sys_user_has_role  (User Role)
sys_user_role  (Role)
sysapproval_approver  (Approval)
task  (Task)
  change_request  (Change Request)
  change_task  (Change Task)
  incident  (Incident)
  incident_task  (Incident Task)
  problem  (Problem)
  problem_task  (Problem Task)
  sc_req_item  (Requested Item)
  sc_request  (Request)
  sc_task  (Catalog Task)
task_ci  (Task CI)
task_cmdb_ci_business_app  (Task Business Application)
task_cmdb_ci_service  (Task Affected Service)
task_service_offering  (Task Service Offering)
task_sla  (Task SLA)
```

```mermaid
graph TD
  alm_asset --> alm_hardware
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
  cmdb_ci_appl --> cmdb_ci_lb_appl
  cmdb_ci_lb_appl --> cmdb_ci_lb_haproxy
  cmdb_ci_lb_appl --> cmdb_ci_lb_modjk
  cmdb_ci_lb_appl --> cmdb_ci_lb_modproxy
  cmdb_ci_lb_appl --> cmdb_ci_lb_nginx
  cmdb_ci_appl --> cmdb_ci_web_server
  cmdb_ci_web_server --> cmdb_ci_apache_web_server
  cmdb_ci --> cmdb_ci_avi_tenant
  cmdb_ci --> cmdb_ci_business_app
  cmdb_ci --> cmdb_ci_db_catalog
  cmdb_ci --> cmdb_ci_hardware
  cmdb_ci_hardware --> cmdb_ci_computer
  cmdb_ci_computer --> cmdb_ci_server
  cmdb_ci_server --> cmdb_ci_aix_server
  cmdb_ci_server --> cmdb_ci_hpux_server
  cmdb_ci_server --> cmdb_ci_lb
  cmdb_ci_lb --> cmdb_ci_lb_a10
  cmdb_ci_lb --> cmdb_ci_lb_ace
  cmdb_ci_lb --> cmdb_ci_lb_alteon
  cmdb_ci_lb --> cmdb_ci_lb_backend_server
  cmdb_ci_lb --> cmdb_ci_lb_bigip
  cmdb_ci_lb_bigip --> cmdb_ci_lb_f5_gtm
  cmdb_ci_lb_bigip --> cmdb_ci_lb_f5_ltm
  cmdb_ci_lb --> cmdb_ci_lb_cisco_csm
  cmdb_ci_lb --> cmdb_ci_lb_cisco_css
  cmdb_ci_lb --> cmdb_ci_lb_cisco_gss
  cmdb_ci_lb --> cmdb_ci_lb_isa
  cmdb_ci_lb --> cmdb_ci_lb_netscaler
  cmdb_ci_lb --> cmdb_ci_lb_radware
  cmdb_ci_lb --> cmdb_ci_nsx_lb
  cmdb_ci_server --> cmdb_ci_lb_network
  cmdb_ci_server --> cmdb_ci_linux_server
  cmdb_ci_server --> cmdb_ci_mainframe
  cmdb_ci_server --> cmdb_ci_solaris_server
  cmdb_ci_server --> cmdb_ci_unix_server
  cmdb_ci_server --> cmdb_ci_virtualization_server
  cmdb_ci_virtualization_server --> cmdb_ci_esx_server
  cmdb_ci_server --> cmdb_ci_win_server
  cmdb_ci_hardware --> cmdb_ci_netgear
  cmdb_ci_netgear --> cmdb_ci_ip_router
  cmdb_ci_netgear --> cmdb_ci_ip_switch
  cmdb_ci --> cmdb_ci_ip_address
  cmdb_ci --> cmdb_ci_lb_a10_partition
  cmdb_ci --> cmdb_ci_lb_health_service
  cmdb_ci --> cmdb_ci_lb_interface
  cmdb_ci --> cmdb_ci_lb_pool
  cmdb_ci --> cmdb_ci_lb_pool_member
  cmdb_ci --> cmdb_ci_lb_service
  cmdb_ci --> cmdb_ci_lb_vlan
  cmdb_ci --> cmdb_ci_network_adapter
  cmdb_ci --> cmdb_ci_service
  cmdb_ci_service --> cmdb_ci_service_auto
  cmdb_ci_service_auto --> cmdb_ci_query_based_service
  cmdb_ci_service_auto --> cmdb_ci_service_by_tags
  cmdb_ci_service_auto --> cmdb_ci_service_calculated
  cmdb_ci_service_auto --> cmdb_ci_service_discovered
  cmdb_ci_service --> cmdb_ci_service_business
  cmdb_ci_service --> cmdb_ci_service_technical
  cmdb_ci_service --> service_offering
  cmdb_ci --> cmdb_ci_spkg
  cmdb_ci --> cmdb_ci_vm_object
  cmdb_ci_vm_object --> cmdb_ci_avi_controller
  cmdb_ci_vm_object --> cmdb_ci_avi_controller_cluster
  cmdb_ci_vm_object --> cmdb_ci_avi_service_engine
  cmdb_ci_vm_object --> cmdb_ci_vm_instance
  cmdb_ci_vm_instance --> cmdb_ci_vmware_instance
  task --> change_request
  task --> change_task
  task --> incident
  task --> incident_task
  task --> problem
  task --> problem_task
  task --> sc_req_item
  task --> sc_request
  task --> sc_task
```
