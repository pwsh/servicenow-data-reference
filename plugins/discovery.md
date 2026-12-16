---
plugin: discovery
title: "Discovery"
plugin_id: "com.snc.discovery"
kind: plugin
labels: ["Discovery", "Discovery - IP Based", "Discovery Core", "Discovery and Service Mapping Patterns", "CMDB CI Class Models", "Normalization Data Services Client", "ITOM Content Service", "Base ITOM Error Management", "Cloud Provisioning and Governance", "Expanded Model and Asset Classes", "Data Foundation Model", "Configuration Management (CMDB)", "Global"]
export: instance-discovery
release: brazil
doc_type: plugin
---

# Discovery

Discovery scans networks, hosts, cloud accounts and applications and writes what it finds into the CMDB as configuration items and relationships. Activating it also pulls in the large set of CI classes and the shared patterns that both Discovery and Service Mapping use. Its data is consumed by anyone working with the CMDB: incident, change and asset processes, Service Mapping and Software Asset Management.

## What it adds

- About 245 new tables in this install, most of them CMDB CI classes (application, middleware, database, cloud, storage, network, mainframe, telco and hardware classes).
- Horizontal discovery with probes and sensors (JavaScript) and with patterns (NDL, designed in Pattern Designer); both end up updating the same CMDB classes.
- Discovery status and schedule records that summarise each run; task_ci and task_cmdb_ci_service gain columns that link a task to a discovery run.
- Cloud account support: cmdb_ci_cloud_service_account gains account hierarchy, credentials and discovery-status columns.
- IP network columns for network discovery (range bounds and a link to the discovery that found the network).
- Vendor-specific columns on many existing classes: IBM MQ, DB2, mainframe LPAR, Hyper-V, Rubrik-protected storage and databases, storage pool and server capacity, NAT pools, container images.
- Cloud Provisioning and Governance adds pricing and workload-provider columns (cmdb_ci_cmp_price_base, cmdb_ci_workload_config_provider).
- Base ITOM Error Management adds the error-handler task columns used by Discovery and Service Mapping error handling.
- Normalization Data Services Client adds canonical and hash columns on core_company.

## Install and dependencies

- Name: Discovery (`com.snc.discovery`)
- Kind: plugin
- Checked in export `instance-discovery`. The installer recorded: Discovery (com.snc.discovery).
- Installed with it: CMDB CI Class Models (store app); Discovery and Service Mapping Patterns (sn_itom_pattern); Normalization Data Services Client; ITOM Content Service; Base ITOM Error Management; Cloud Provisioning and Governance; Data Foundation Model; Expanded Model and Asset Classes
- Packages (`sys_package` names used in `plugin` tags): Discovery, Discovery - IP Based, Discovery Core, Discovery and Service Mapping Patterns, CMDB CI Class Models, Normalization Data Services Client, ITOM Content Service, Base ITOM Error Management, Cloud Provisioning and Governance, Expanded Model and Asset Classes, Data Foundation Model, Configuration Management (CMDB), Global
- Requires:
  - Discovery (com.snc.discovery) itself requires the ITOM Visibility foundation; activating it installs the other apps listed above.
  - CMDB CI Class Models (store app) and Discovery and Service Mapping Patterns (sn_itom_pattern) were installed as dependencies on this PDI.

## License

Discovery is a separately licensed subscription in production; it is available on a PDI at no charge.

## On the developer instance (PDI)

- Installed on a Brazil Patch 2 PDI as com.snc.discovery; the install brought in CMDB CI Class Models and Discovery and Service Mapping Patterns as store apps.
- Caveat: the inventory compares this export with the base export, which predates sys_package and covered fewer curated tables. Some classes listed here, especially subclasses of Configuration Management (CMDB) tables that were curated later, may be base classes that merely came into scope rather than classes added by Discovery. Confirm with a --catalog export.
- Software Asset Management items first show up in this same export; see the software-asset-management plugin file.

> **Inventory caveat for `instance-discovery`:** Compared with the base export, which predates sys_package in the export and covered fewer curated tables. Some classes listed here (for example Configuration Management (CMDB) subclasses of tables first curated later) may be base classes that only came into scope. Software Asset Management items first appear here too. Confirm with a --catalog export.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`cmdb_ci`](../tables/cmdb_ci.md) | Every discovered configuration item; the root of all CI classes listed in this plugin. | Discovery (probes/sensors and patterns) through the identification and reconciliation engine; users and integrations too. |
| `cmdb_ci_ip_network` | An IP network (subnet) with its low and high address. | Network discovery; users define networks to feed IP-based discovery. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | A cloud account, subscription or project and its credentials and parent account. | Cloud discovery setup and discovery of the cloud organization; users add accounts. |
| `cmdb_ci_incomplete_ip` | A device Discovery found by IP but could not classify or identify completely. | Discovery, when classification or identification is partial. |
| `cmdb_ci_discovered_subnet` | A subnet seen during discovery. | Discovery network sensors. |
| `cmdb_ci_appl_kafka_topic` | A Kafka topic; representative of the middleware classes added by patterns. | The Kafka application pattern. |
| `cmdb_ci_cloud_function` | A serverless function in a cloud account. | Cloud discovery patterns. |
| [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | A unique TLS/SSL certificate shared by the endpoints that use it. | Certificate discovery patterns. |
| [`task_ci`](../tables/task_ci.md) | Link between a task and a CI; gains discovery columns here. | Users on the task form and Discovery for the discovery columns. |
| [`core_company`](../tables/core_company.md) | Companies and manufacturers; gains normalization flags here. | The normalization service and users. |

## Tables added

239 tables, grouped by the class they extend.

### Extends [`cmdb_ci`](../tables/cmdb_ci.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_allocated_ip_address` | Allocated IP Address | no | An IP address allocated to a CI or pool, typically from a cloud or IPAM source. |
| `cmdb_ci_api` | API | no | An API definition or published API; typically created by API-gateway discovery or integrations. |
| `cmdb_ci_api_component` | API Component | no | A component or operation belonging to an API; created together with API discovery. |
| `cmdb_ci_api_consumer_subscription` | API Consumer Subscription | no | A consumer subscription to an API product; populated from API management integrations. |
| `cmdb_ci_api_product_bundle` | API Product Bundle | no | Bundle of APIs offered together as a product; populated from API gateway discovery. |
| `cmdb_ci_appl_ibm_mq_channel` | IBM MQ Channel | no | IBM MQ channel between queue managers; populated by IBM MQ discovery. |
| `cmdb_ci_business_process_activity` | Business Process Activity | no | A step or activity in a business process model; populated by process mapping or manually. |
| [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | Unique Certificate | yes | A unique TLS/SSL certificate, shared across the endpoints that use it; populated by certificate discovery. |
| `cmdb_ci_cloud_org` | Cloud Organizations | no | Cloud organization or tenant grouping several accounts; populated by cloud discovery. |
| `cmdb_ci_cloud_space` | IBM Cloud Space | no | IBM Cloud / Cloud Foundry space; populated by cloud discovery. |
| `cmdb_ci_cluster_resource_group` | Cluster Resource Group | no | Resource group of a failover cluster; populated by cluster discovery. |
| `cmdb_ci_container_repository` | Container Repository | no | Container image registry or repository; populated by cloud or container discovery. |
| `cmdb_ci_container_repository_entry` | Container Repository Entry | no | An image entry (tag) in a container repository; populated by registry discovery. |
| `cmdb_ci_custom_application` | Custom Application | no | Customer-defined application CI used when no specific class applies; created by users or integrations. |
| `cmdb_ci_deployment_component` | Deployment Component | no | Component of a deployment (release/deployment mapping); populated by DevOps or deployment integrations. |
| `cmdb_ci_discovered_subnet` | Discovered subnet | no | Subnet found by network discovery; created by Discovery IP-based network scans. |
| `cmdb_ci_dns_domain_info` | DNS Domain Info | no | DNS domain information record; populated by DNS discovery or imports. |
| `cmdb_ci_dns_resource_record` | DNS Resource Record | no | A DNS resource record (A, CNAME and so on); populated by DNS or IPAM integrations. |
| `cmdb_ci_dns_zone` | Azure DNS Zone | no | Azure DNS zone; populated by Azure discovery. |
| `cmdb_ci_firewall_device_group` | Firewall Device Group | no | Group of firewall devices managed together; populated by firewall-manager patterns. |
| [`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md) | Firewall Manager | yes | Central firewall management server; populated by firewall patterns. |
| [`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) | Firewall Security Policy | yes | Firewall security policy; populated by firewall patterns. |
| `cmdb_ci_gcp_folder` | Google Organization Folder | no | Google Cloud organization folder; populated by GCP discovery. |
| `cmdb_ci_good` | Good | no | BlackBerry/Good mobile management server; populated by its pattern. |
| `cmdb_ci_incomplete_ip` | Incomplete IP Identified Device | no | Device identified only by IP address because Discovery could not classify it fully; created by Discovery. |
| `cmdb_ci_infinibox_link` | Infinibox Link | no | Infinibox replication link; populated by Infinibox storage patterns. |
| `cmdb_ci_initiator_group` | Initiator Group | no | Storage initiator group (hosts allowed to reach volumes); populated by storage patterns. |
| `cmdb_ci_ip_pool` | Managed IP Pool | no | Managed pool of IP addresses (for example NAT or DHCP pool); populated by network patterns. |
| `cmdb_ci_kubernetes_component` | Kubernetes Component | no | Kubernetes control-plane or node component; populated by Kubernetes discovery. |
| [`cmdb_ci_lb_a10_partition`](../tables/cmdb_ci_lb_a10_partition.md) | A10 Load Balancer Partition | yes | Partition of an A10 device. |
| `cmdb_ci_logical_composite` | Logical Composite | no | Logical grouping of CIs used for composite modelling; created by users or integrations. |
| `cmdb_ci_lpar_resource` | LPAR Resource | no | Resource allocated to an LPAR; populated by HMC discovery. |
| `cmdb_ci_managed_network` | Managed Network | no | Managed network segment in network management tooling; populated by network integrations. |
| `cmdb_ci_multiservice_network_manager` | Multi Service Network Manager | no | Manager for multi-service networks; populated by network integrations. |
| `cmdb_ci_network_circuit` | Network Circuit | no | Network circuit leased from a carrier; created manually or imported from telco systems. |
| `cmdb_ci_network_link` | Network Link | no | Link between network nodes; populated by network discovery or imports. |
| `cmdb_ci_pcf_component` | CloudFoundry Component | no | Cloud Foundry / Tanzu component; populated by Cloud Foundry discovery. |
| `cmdb_ci_policy_group` | Policy Group | no | Group of policies, for example for firewalls; populated by firewall patterns. |
| `cmdb_ci_provider_dns_zone` | DNS Zone | no | DNS zone at a provider; populated by DNS or cloud discovery. |
| `cmdb_ci_rubrik_fileset_template` | Rubrik Fileset Template | no | Rubrik fileset template; populated by the Rubrik integration. |
| [`cmdb_ci_rubrik_sla_domain`](../tables/cmdb_ci_rubrik_sla_domain.md) | Rubrik SLA Domain | yes | Rubrik SLA domain (backup policy); populated by the Rubrik integration. |
| `cmdb_ci_sap_abap_software_component` | SAP ABAP Software Component | no | SAP ABAP software component; populated by SAP discovery. |
| `cmdb_ci_sap_client` | SAP Client | no | SAP client (mandant); populated by SAP discovery. |
| `cmdb_ci_sap_j2ee_software_component` | SAP J2EE Software Component | no | SAP J2EE software component; populated by SAP discovery. |
| `cmdb_ci_sap_namespace` | SAP Namespace | no | SAP namespace; populated by SAP discovery. |
| `cmdb_ci_sap_note` | SAP Note | no | SAP note; populated by SAP discovery or imports. |
| `cmdb_ci_sap_note_implementation` | SAP Note Implementation | no | Implementation status of an SAP note on a system; populated by SAP discovery. |
| [`cmdb_ci_sdlc_component`](../tables/cmdb_ci_sdlc_component.md) | SDLC Component | yes | Software development lifecycle component (repo, pipeline); populated by DevOps integrations. |
| `cmdb_ci_sim_card` | SIM Card | no | Mobile SIM card; created manually or imported. |
| `cmdb_ci_site` | Site | no | Physical site or location-like CI; created manually or imported. |
| `cmdb_ci_storage_cg` | Storage Consistency Group | no | Storage consistency group; populated by storage patterns. |
| `cmdb_ci_storage_enclosure` | Storage Enclosure | no | Storage enclosure; populated by storage patterns. |
| `cmdb_ci_storage_processor_pure` | Pure Storage Processor | no | Pure Storage processor (controller); populated by the Pure Storage pattern. |
| `cmdb_ci_storage_replica` | Storage Replica | no | Storage replica/replication relationship; populated by storage patterns. |
| `cmdb_ci_topology` | Topology | no | Network or service topology object; created by integrations or modelling. |
| `cmdb_ci_transport` | Transport Type | no | Transport type (link technology) in network modelling; usually imported. |
| `cmdb_ci_unmatched_api_endpoint` | Unmatched API Endpoint | no | API endpoint seen but not matched to a known API; created by API discovery. |
| `cmdb_ci_virtual_routing_forwarding` | Virtual Routing and Forwarding (VRF) | no | Virtual Routing and Forwarding (VRF) instance on a router; populated by network patterns. |
| `cmdb_ci_vnet_peering` | Virtual Network Peering | no | Virtual network peering between cloud networks; populated by cloud discovery. |
| `cmdb_ci_wireless_sector` | Wireless Sector | no | Wireless sector antenna; usually imported from telco systems. |

### Extends [`cmdb_ci_app_server`](../tables/cmdb_ci_app_server.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_coldfusion_server` | Coldfusion Server | no | Adobe ColdFusion application server; populated by the ColdFusion pattern. |

### Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_apache_active_mq` | Apache Active MQ | no | Apache ActiveMQ message broker; populated by its application pattern. |
| `cmdb_ci_api_gateway` | API Gateway | no | API gateway application (for example a gateway runtime); found by gateway patterns. |
| `cmdb_ci_appl_apigee_srv` | APIGee Service | no | Apigee Edge service component; populated by the Apigee discovery pattern. |
| `cmdb_ci_appl_ibm_cics_program` | IBM CICS Program | no | IBM CICS program on a mainframe region; populated by mainframe discovery. |
| `cmdb_ci_appl_ibm_cics_region` | IBM CICS Region | no | IBM CICS region (a running CICS system); populated by mainframe discovery. |
| `cmdb_ci_appl_ibm_cics_transaction` | IBM CICS Transaction | no | IBM CICS transaction definition; populated by mainframe discovery. |
| `cmdb_ci_appl_ims_program` | IMS Program | no | IBM IMS program; populated by mainframe discovery. |
| `cmdb_ci_appl_ims_region` | IMS Subsystem Region | no | IBM IMS subsystem region; populated by mainframe discovery. |
| `cmdb_ci_appl_ims_transaction` | IMS Transaction | no | IBM IMS transaction; populated by mainframe discovery. |
| `cmdb_ci_appl_intel_ema` | Intel® EMA Application | no | Intel Endpoint Management Assistant application; populated by its pattern. |
| `cmdb_ci_appl_jboss_fuse` | Jboss Fuse | no | JBoss Fuse integration runtime; populated by its application pattern. |
| `cmdb_ci_appl_kafka_broker` | Kafka Broker | no | Apache Kafka broker; populated by the Kafka/ZooKeeper pattern. |
| `cmdb_ci_appl_kafka_connect` | Kafka Connect | no | Apache Kafka Connect worker; populated by the Kafka pattern. |
| `cmdb_ci_appl_kafka_consumer` | Kafka Consumer | no | Kafka consumer group or client; populated by the Kafka pattern. |
| `cmdb_ci_appl_kafka_topic` | Kafka Topic | no | Kafka topic hosted on a broker; populated by the Kafka pattern. |
| `cmdb_ci_appl_ora_gg_extract` | Oracle Golden Gate Extract Process | no | Oracle GoldenGate Extract process; populated by the GoldenGate pattern. |
| `cmdb_ci_appl_ora_gg_replicat` | Oracle Golden Gate Replicat Process | no | Oracle GoldenGate Replicat process; populated by the GoldenGate pattern. |
| `cmdb_ci_appl_oracle_golden_gate` | Oracle Golden Gate | no | Oracle GoldenGate installation; populated by the GoldenGate pattern. |
| `cmdb_ci_appl_zoo_keeper` | Kafka Zoo Keeper | no | Apache ZooKeeper node used by Kafka; populated by the Kafka/ZooKeeper pattern. |
| `cmdb_ci_application_server_resource` | Application Server Resource | no | A resource defined inside an application server (data source, queue); found by app-server patterns. |
| `cmdb_ci_base_rpa_robot` | Base Robot | no | Robotic process automation robot; populated by RPA integrations. |
| `cmdb_ci_boks` | BoKS | no | BoKS access-control server software; found by its discovery pattern. |
| `cmdb_ci_cloud_authentication` | Cloud Authentication | no | Cloud identity or authentication service; populated by cloud discovery. |
| `cmdb_ci_cloud_function` | Cloud Function | no | Serverless function (Lambda, Azure Function and similar); populated by cloud discovery. |
| `cmdb_ci_cloud_gateway` | Cloud Gateway | no | Cloud network or API gateway; populated by cloud discovery. |
| `cmdb_ci_cloud_object_storage` | Cloud Object Storage | no | A storage bucket or container within an object service; populated by cloud discovery. |
| `cmdb_ci_connect_direct` | Connect Direct | no | IBM/Sterling Connect:Direct file-transfer node; populated by its pattern. |
| `cmdb_ci_consul` | Consul | no | HashiCorp Consul agent or server; populated by its pattern. |
| `cmdb_ci_db_db2_stored_procedure` | DB2 Stored Procedure | no | DB2 stored procedure; populated by mainframe or DB2 discovery. |
| `cmdb_ci_db_ims_area` | IMS Area | no | IMS database area; populated by mainframe discovery. |
| `cmdb_ci_edge_appl` | Edge Application | no | Application running on an edge device; populated by edge/IoT integrations. |
| `cmdb_ci_network_function_application` | Network Function Application | no | Network function application (virtual network function); populated by telco imports. |
| `cmdb_ci_nutanix_controller_vm` | Nutanix Controller VM | no | Nutanix controller VM; populated by Nutanix discovery. |
| `cmdb_ci_oracle_asm` | Automatic Storage Management | no | Oracle Automatic Storage Management instance; populated by the Oracle pattern. |
| `cmdb_ci_oracle_bi_presentation_service` | Oracle BI Presentation Service | no | Oracle BI presentation service; populated by the Oracle BI pattern. |
| `cmdb_ci_oracle_bi_scheduler` | Oracle BI Scheduler | no | Oracle BI scheduler; populated by the Oracle BI pattern. |
| `cmdb_ci_oracle_bi_server` | Oracle BI Server | no | Oracle BI server; populated by the Oracle BI pattern. |
| `cmdb_ci_oracle_enqueue_monitor` | Oracle Enqueue Monitor | no | Oracle enqueue monitor process; populated by Oracle patterns. |
| `cmdb_ci_oracle_management_agent` | Oracle Management Agent | no | Oracle Enterprise Manager agent; populated by its pattern. |
| `cmdb_ci_rhv_manager` | RHV Manager | no | Red Hat Virtualization manager; populated by RHV discovery. |
| `cmdb_ci_sap_sid` | SAP SID | no | SAP system identifier (SID) application; populated by SAP discovery. |
| `cmdb_ci_veritas_replicator` | Veritas Replicator | no | Veritas replicator; populated by Veritas patterns. |
| `cmdb_ci_vms_appl` | Video Management System | no | Video management system application; populated by its pattern. |

### Extends [`cmdb_ci_computer`](../tables/cmdb_ci_computer.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_handheld_computing` | Handheld Computing Device | no | Handheld computing device such as a tablet or scanner; created manually or by integrations. |
| `cmdb_ci_hpe_bladesystem_blade` | HPE BladeSystem Blade | no | HPE BladeSystem blade server; populated by HPE patterns. |

### Extends [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_cassandra_keyspace` | Cassandra Keyspace | no | Cassandra keyspace (database-like container); populated by the Cassandra pattern. |
| `cmdb_ci_couchbase_bucket` | Couchbase Bucket | no | Couchbase bucket; populated by the Couchbase pattern. |
| `cmdb_ci_db_hana_catalog` | SAP Hana Catalog | no | SAP HANA catalog/schema; populated by the HANA pattern. |
| `cmdb_ci_db_ims_database` | IMS Database | no | IMS database; populated by mainframe discovery. |
| `cmdb_ci_mongo_database` | Mongo Database | no | MongoDB database; populated by the MongoDB pattern. |
| `cmdb_ci_oracle_database` | Oracle Database | no | Oracle database (logical database as opposed to instance); populated by the Oracle pattern. |
| `cmdb_ci_postgresql_schema` | PostgreSQL Schema | no | PostgreSQL schema; populated by the PostgreSQL pattern. |

### Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_cassandra_instance` | Cassandra Instance | no | Apache Cassandra node or instance; populated by the Cassandra pattern. |
| `cmdb_ci_couchbase_instance` | Couchbase Instance | no | Couchbase server instance; populated by the Couchbase pattern. |
| `cmdb_ci_db_ims_subsystem` | IMS Subsystem | no | IMS database subsystem; populated by mainframe discovery. |
| `cmdb_ci_db_informix_catalog` | Informix Catalog | no | Informix database catalog; populated by the Informix pattern. |
| `cmdb_ci_db_informix_instance` | Informix Instance | no | Informix server instance; populated by the Informix pattern. |
| `cmdb_ci_db_instance_size` | DB Instance Size | no | Size/shape catalogue entry for cloud database instances; populated by cloud discovery. |
| `cmdb_ci_db_ora_pdb_instance` | Oracle PDB Instance | no | Oracle pluggable database inside a container database; populated by the Oracle pattern. |
| `cmdb_ci_db_ora_service` | Oracle DB Service | no | Oracle database service name; populated by the Oracle pattern. |
| `cmdb_ci_dynamodb_global_table` | DynamoDB Global Table | no | AWS DynamoDB global table; populated by AWS discovery. |
| `cmdb_ci_dynamodb_table` | DynamoDB Table | no | AWS DynamoDB table; populated by AWS discovery. |
| [`cmdb_ci_rubrik_db_ora_rac`](../tables/cmdb_ci_rubrik_db_ora_rac.md) | Rubrik Oracle RAC | yes | Oracle RAC database protected by Rubrik; populated by the Rubrik integration. |

### Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_chassis` | Chassis | no | Physical chassis that holds blades or modules; populated by hardware discovery or manually. |
| `cmdb_ci_comm_hardware` | Communication Hardware | no | Communication hardware such as modems or terminal servers; created manually or by discovery. |
| `cmdb_ci_connection_medium` | Connection Medium | no | Physical or logical medium that carries a connection (cable, fibre); mostly manual or telco imports. |
| `cmdb_ci_console_extender` | Console Extender | no | Console or KVM extender hardware; created manually. |
| `cmdb_ci_converged_infra` | Converged Infrastructure | no | Converged infrastructure system (compute, storage and network as one unit); created manually or by vendor patterns. |
| `cmdb_ci_diskshelf_chassis` | Disk Shelf Chassis | no | Disk shelf chassis for storage arrays; populated by storage discovery or manually. |
| `cmdb_ci_enclosure` | Enclosure | no | Physical enclosure that houses hardware modules; created by hardware discovery or manually. |
| `cmdb_ci_equipment_holder` | Equipment holder | no | Rack-like equipment holder; created manually or by data-center import. |
| `cmdb_ci_fan_module` | Fan Shelf | no | Fan shelf or module in a chassis; created manually or by hardware discovery. |
| `cmdb_ci_filler_component` | Filler Component | no | Blank filler panel in a rack or chassis; created manually. |
| `cmdb_ci_hc_device` | Healthcare device | no | Healthcare device (medical equipment); created by integrations or manually. |
| `cmdb_ci_iot` | IoT Device | no | IoT device; populated by IoT integrations. |
| `cmdb_ci_keyboard_video_mouse_switch` | Keyboard Video Mouse Switch | no | KVM switch; created manually or from hardware discovery. |
| `cmdb_ci_monitoring_unit` | Monitoring Unit Shelf | no | Monitoring unit shelf in a rack; created manually. |
| `cmdb_ci_multimedia_production_equipment` | Multimedia Production Equipment | no | Broadcast or multimedia production equipment; created manually. |
| `cmdb_ci_oe` | Operational Equipment | no | Operational equipment (plant or field equipment); populated by OT integrations. |
| `cmdb_ci_ot` | Operational Technology (OT) | no | Operational technology device; populated by OT discovery or integrations. |
| `cmdb_ci_processing_unit` | Processing Unit | no | Processing unit (compute module); created manually or by hardware discovery. |
| `cmdb_ci_rack_rail` | Rack Rail | no | Rack rail kit; created manually. |
| `cmdb_ci_serverless_hardware` | Serverless Hardware | no | Placeholder hardware for serverless/managed compute; created by cloud discovery. |
| `cmdb_ci_unclassed_hardware` | Unclassed Hardware | no | Hardware that could not be matched to a specific class; created by discovery or imports. |
| `cmdb_ci_wire_manager` | Wire Manager | no | Wire manager hardware in a rack; created manually. |

### Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_ad_domain` | AD Domain | no | Active Directory domain as a service CI; populated by Discovery of Windows domain controllers. |
| `cmdb_ci_appl_ca_dir_server` | CA eTrust Directory Server | no | CA eTrust Directory Server instance; found by the directory-service discovery patterns. |
| `cmdb_ci_dir_policy_server` | Policy Server | no | Directory policy server (SiteMinder family); populated by directory-service patterns. |
| `cmdb_ci_dir_site_minder_server` | Site Minder | no | CA SiteMinder server; populated by directory-service patterns. |
| `cmdb_ci_directory_ad_forest` | AD Forest | no | Active Directory forest; populated by Discovery of domain controllers. |
| `cmdb_ci_directory_ha` | HA Proxy | no | HAProxy used in front of directory services; populated by directory-service patterns. |
| `cmdb_ci_directory_iifp` | IIFP | no | IIFP directory component; populated by directory-service patterns. |
| `cmdb_ci_directory_server` | Directory Server | no | Generic directory server; parent for LDAP-style directory services. |
| `cmdb_ci_email_server` | Email Server | no | Generic email server service; parent for mail-server classes. |
| `cmdb_ci_email_server_ent_vault` | Enterprise Vault | no | Symantec Enterprise Vault email archive service; populated by its pattern. |
| `cmdb_ci_email_server_jes` | JES | no | Java Email Server (JES) service; populated by its pattern. |
| `cmdb_ci_ftp_server` | FTP Server | no | FTP server service; populated by discovery of FTP daemons. |
| `cmdb_ci_iisdirectory` | IIS Virtual Directory | no | IIS virtual directory; populated by IIS discovery. |
| `cmdb_ci_inetinfo` | Inetinfo service | no | Windows Inetinfo (IIS administration) service; populated by Discovery. |
| `cmdb_ci_infra_service_ldap` | LDAP Service | no | LDAP directory service; populated by directory patterns. |
| `cmdb_ci_ip_server` | IP Server | no | IP server infrastructure service; populated by Discovery. |
| `cmdb_ci_sun_dir_proxy_server` | Sun Directory Proxy Server | no | Sun directory proxy server; populated by directory patterns. |
| `cmdb_ci_sun_ldap_dir_server` | Sun LDAP Server | no | Sun LDAP directory server; populated by directory patterns. |

### Extends [`cmdb_ci_ip_firewall`](../tables/cmdb_ci_ip_firewall.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| [`cmdb_ci_firewall_device`](../tables/cmdb_ci_firewall_device.md) | Firewall Device | yes | A firewall device, usually found through its central manager. |

### Extends [`cmdb_ci_lb`](../tables/cmdb_ci_lb.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| [`cmdb_ci_nsx_lb`](../tables/cmdb_ci_nsx_lb.md) | NSX Load Balancer | yes | VMware NSX load balancer (edge); added by the CMDB CI Class Models app. |

### Extends [`cmdb_ci_lb_appl`](../tables/cmdb_ci_lb_appl.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_kong_lb` | Kong Load Balancer | no | Kong gateway acting as a load balancer; populated by the Kong pattern. |

### Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_edge_device` | Edge Device | no | Edge computing or network edge device; populated by integrations. |
| `cmdb_ci_fabric_interconnect` | Fabric Interconnect | no | Fabric interconnect network device (for example UCS); populated by vendor patterns. |
| `cmdb_ci_interface_card` | Network Interface Card | no | Network interface card as a network gear CI; created by hardware patterns. |
| `cmdb_ci_multi_service_network_router` | Multi Service Network Router | no | Multi-service network router; populated by network patterns or imports. |
| `cmdb_ci_network_monitoring` | Network Monitoring | no | Network monitoring appliance; created manually or by patterns. |
| `cmdb_ci_network_node` | Network Node | no | Generic network node; parent for network elements in telco modelling. |
| `cmdb_ci_network_security_equipment` | Network Security Equipment | no | Network security appliance; created manually or by patterns. |
| `cmdb_ci_network_testing_unit` | Network Testing Unit | no | Network testing unit; created manually. |
| `cmdb_ci_ni_telco_equipment` | Telco equipment | no | Telecom network equipment; usually imported from network inventory systems. |
| `cmdb_ci_protocol_converter` | Protocol Converter | no | Protocol converter gateway; created manually. |
| `cmdb_ci_provider_device` | Provider Device | no | Provider-side network device; usually imported from telco systems. |
| `cmdb_ci_sdwan_edge` | SDWAN Edge | no | SD-WAN edge device; populated by SD-WAN integrations. |
| `cmdb_ci_sdwan_port` | SDWAN Port | no | SD-WAN port; populated by SD-WAN integrations. |
| `cmdb_ci_universal_customer_premises_equipment` | Universal Customer Premises Equipment (uCPE) | no | Universal CPE device; populated by SD-WAN or telco imports. |

### Extends [`cmdb_ci_server`](../tables/cmdb_ci_server.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_backup_server` | Backup Server | no | Server that runs backup software; created by backup-tool discovery or manually. |
| `cmdb_ci_hmc_server` | IBM HMC Server | no | IBM Hardware Management Console server; populated by HMC discovery. |
| `cmdb_ci_ibm_frame` | IBM Frame | no | IBM Power frame (physical system hosting LPARs); populated by HMC discovery. |
| `cmdb_ci_ibm_i_server` | IBM i Server | no | IBM i (AS/400) server; populated by IBM i discovery. |
| `cmdb_ci_ibm_vios_server` | IBM viOS Server | no | IBM Virtual I/O Server; populated by HMC/VIOS discovery. |
| `cmdb_ci_ibm_ztpf_server` | IBM zTPF Server | no | IBM z/TPF mainframe system; populated by mainframe discovery. |
| `cmdb_ci_ibm_zvse_server` | IBM zVSE Server | no | IBM z/VSE system; populated by mainframe discovery. |

### Extends [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_connection_service_instance` | Connection Service Instance | no | Service instance of a connectivity service; telecom service model, usually imported. |
| `cmdb_ci_data_service_instance` | Data Service Instance | no | Service instance of a data service; telecom service model, usually imported. |
| `cmdb_ci_facility_service_instance` | Facility Service Instance | no | Service instance of a facility service; telecom service model, usually imported. |
| `cmdb_ci_network_service_instance` | Network Service Instance | no | Service instance of a network service; telecom service model, usually imported. |
| `cmdb_ci_operational_process_service_instance` | Operational Process Service Instance | no | Service instance of an operational process; telecom service model, usually imported. |

### Extends [`cmdb_ci_virtualization_server`](../tables/cmdb_ci_virtualization_server.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_citrix_netscaler_sdx` | Citrix NetScaler SDX | no | Citrix NetScaler SDX appliance hosting virtual ADC instances; populated by the SDX pattern. |
| `cmdb_ci_hyper_v_storage` | Hyper-V Storage | no | Hyper-V storage resource; populated by Hyper-V discovery. |
| `cmdb_ci_ibm_zvm_server` | IBM zVM Server | no | IBM z/VM hypervisor system; populated by mainframe discovery. |
| `cmdb_ci_nutanix_host` | Nutanix Host | no | Nutanix host (hypervisor node); populated by Nutanix discovery. |
| `cmdb_ci_rhv_server` | RHV Server | no | RHV host; populated by RHV discovery. |

### Extends [`cmdb_ci_vm_instance`](../tables/cmdb_ci_vm_instance.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_lpar_instance` | IBM LPAR Instance | no | IBM LPAR instance running as a virtual machine; populated by HMC/mainframe discovery. |
| `cmdb_ci_nutanix_vm_instance` | Nutanix Virtual Machine Instance | no | Virtual machine on Nutanix; populated by Nutanix discovery. |
| `cmdb_ci_rhv_vm_instance` | RHV Virtual Machine Instance | no | Virtual machine on RHV; populated by RHV discovery. |
| `cmdb_ci_rubrik_vm_instance` | Rubrik Virtual Machine Instance | no | VM protected by Rubrik; populated by the Rubrik integration. |

### Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| [`cmdb_ci_avi_controller`](../tables/cmdb_ci_avi_controller.md) | AVI Controller | yes | Management/control node of Avi Vantage (usually a 3-node cluster). |
| [`cmdb_ci_avi_controller_cluster`](../tables/cmdb_ci_avi_controller_cluster.md) | AVI Controller Cluster | yes | Cluster of Avi controllers. |
| [`cmdb_ci_avi_service_engine`](../tables/cmdb_ci_avi_service_engine.md) | AVI Service Engine | yes | Data-plane node of Avi executing controller instructions. |
| [`cmdb_ci_avi_tenant`](../tables/cmdb_ci_avi_tenant.md) | AVI Tenant | yes | Tenant in an Avi controller cluster. |
| `cmdb_ci_cloud_direct_connect` | Cloud Direct Connect | no | Dedicated private connection to a cloud provider; populated by cloud discovery. |
| `cmdb_ci_cloud_ecs_cluster` | AWS Cloud ECS Cluster | no | AWS ECS cluster; populated by AWS cloud discovery. |
| `cmdb_ci_cloud_ecs_service` | AWS Cloud ECS Service | no | AWS ECS service within a cluster; populated by AWS cloud discovery. |
| `cmdb_ci_cloud_ecs_task` | AWS Cloud ECS Task | no | Running AWS ECS task; populated by AWS cloud discovery. |
| `cmdb_ci_cloud_ecs_task_definition` | AWS Cloud ECS TaskDefinition | no | AWS ECS task definition; populated by AWS cloud discovery. |
| `cmdb_ci_cloud_file_service` | Cloud File Service | no | Managed cloud file storage service (for example EFS or Azure Files); populated by cloud discovery. |
| `cmdb_ci_cloud_file_share` | Cloud File Share | no | A file share inside a cloud file service; populated by cloud discovery. |
| `cmdb_ci_cloud_location_group` | Cloud Location Group | no | Grouping of cloud regions or zones used to organise datacenters; populated by cloud discovery. |
| `cmdb_ci_cloud_node_pool` | Cloud Node Pool | no | Pool of worker nodes in a managed Kubernetes cluster; populated by cloud discovery. |
| `cmdb_ci_cloud_object_service` | Cloud Object Service | no | Cloud object storage service (S3-style); populated by cloud discovery. |
| `cmdb_ci_cloud_openstack_domain` | OpenStack Domain | no | OpenStack identity domain; populated by OpenStack discovery. |
| `cmdb_ci_cloud_openstack_endpoint` | OpenStack Endpoint | no | OpenStack service endpoint; populated by OpenStack discovery. |
| `cmdb_ci_cloud_openstack_service` | OpenStack Service | no | OpenStack service in the catalog; populated by OpenStack discovery. |
| `cmdb_ci_cloud_queue_service` | Cloud Queue Service | no | Cloud message queue service (SQS, Service Bus and similar); populated by cloud discovery. |
| `cmdb_ci_cloud_system_management_agent` | Cloud System Management Agent | no | Management agent running in a cloud VM (for example an SSM agent); populated by cloud discovery. |
| `cmdb_ci_cloud_table_service` | Cloud Table Service | no | Cloud table or NoSQL storage service; populated by cloud discovery. |
| `cmdb_ci_compute_security_group_rule` | Security Group Rule | no | A rule in a cloud security group; populated by cloud discovery. |
| `cmdb_ci_deployed_marketplace_product` | Deployed Marketplace Product | no | Marketplace product deployed in a cloud account; populated by cloud discovery. |
| `cmdb_ci_disk_type` | Cloud Disk Type | no | Cloud disk type/SKU catalogue entry; populated by cloud discovery. |
| `cmdb_ci_distributed_event_stream` | Distributed Event Stream | no | Managed event streaming service (Kafka-compatible cloud service); populated by cloud discovery. |
| `cmdb_ci_gcp_project` | Google Organization Project | no | Google Cloud project; populated by GCP discovery. |
| `cmdb_ci_instance_scale_set` | Instance Scale Set | no | Cloud autoscaling group or scale set; populated by cloud discovery. |
| `cmdb_ci_instance_template` | Instance template | no | Cloud VM instance template; populated by cloud discovery. |
| [`cmdb_ci_lb_health_service`](../tables/cmdb_ci_lb_health_service.md) | Cloud Load Balancer Health Service | yes | Health monitor/check used by pools of NSX and cloud load balancers. |
| `cmdb_ci_nsx_resource` | NSX Resource | no | VMware NSX resource; populated by NSX discovery. |
| `cmdb_ci_nutanix_cluster` | Nutanix Cluster | no | Nutanix cluster; populated by Nutanix discovery. |
| `cmdb_ci_nutanix_prism_central` | Nutanix Prism Central | no | Nutanix Prism Central manager; populated by Nutanix discovery. |
| `cmdb_ci_openstack_object` | OpenStack Object | no | Generic OpenStack object; parent for OpenStack classes. |
| `cmdb_ci_processor_pool` | IBM HMC Processor pool | no | IBM HMC shared processor pool; populated by HMC discovery. |
| `cmdb_ci_rhv_object` | RHV Object | no | Generic RHV object; parent for RHV classes. |
| `cmdb_ci_vpc_gateway_connection` | Virtual Network Gateway Connection | no | Virtual network gateway connection in a cloud; populated by cloud discovery. |
| `cmdb_ci_web_acl` | Web ACL | no | Web application firewall ACL in a cloud; populated by cloud discovery. |

### Extends [`cmdb_ci_web_server`](../tables/cmdb_ci_web_server.md)

| Table | Label | Curated | Note |
|---|---|---|---|
| `cmdb_ci_gunicorn` | Gunicorn | no | Gunicorn Python web server; populated by its pattern. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [discovery-catalog.md](discovery-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| CMDB CI Class Models | 17 | 154 | [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md), [`cmdb_ci_firewall_device`](../tables/cmdb_ci_firewall_device.md), [`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md), [`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) |
| Configuration Management (CMDB) | 20 | 165 | [`cmdb_health_result`](../tables/cmdb_health_result.md) |
| Discovery and Service Mapping Patterns | 40 | 301 |  |
| Global | 8 | 248 |  |
| ITOM Content Service | 13 | 137 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`alm_asset`](../tables/alm_asset.md) | `mac_addr` | MAC address | string |  | MAC on the asset; used in OT asset/CI sync and the source of the MAC shown on hardware assets. (inactive) |
| [`cmdb_ci`](../tables/cmdb_ci.md) | `cmdb_ot_entity` | OT device details | reference | `cmdb_ot_entity` | Operational technology (OT) details record for the CI, when it is an industrial device. (inactive) |
| [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md) | `classifier` | Classifier | reference | `discovery_classy_proc` | Discovery classification rule (process classifier) that matched the running process and so created this application CI. Set by Discovery. |
| [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md) | `component` | Component | string |  | Component (inactive) |
| [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md) | `product` | Product | string |  | Product (inactive) |
| [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md) | `publisher` | Publisher | string |  | Publisher (inactive) |
| [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md) | `running_process` | Running process | reference | `cmdb_running_process` | The running-process record Discovery saw on the host that led to this application CI. Set by Discovery; follow it to see the command line and process id. |
| `cmdb_ci_appl_ibm_wmq` | `command_queue` | Command Queue | string |  | Name of the queue manager's command queue. (inactive) |
| `cmdb_ci_appl_ibm_wmq` | `command_user` | Command User | string |  | User ID under which MQ commands run. (inactive) |
| `cmdb_ci_appl_ibm_wmq` | `dead_queue` | Dead Queue | string |  | Dead-letter queue for undeliverable messages. (inactive) |
| `cmdb_ci_appl_ibm_wmq` | `default_transmission_queue` | Default Transmission Queue | string |  | Default queue used to send messages to remote queue managers. (inactive) |
| `cmdb_ci_appl_ibm_wmq` | `max_channels` | Max Channels | integer |  | Maximum number of channels the queue manager allows. (inactive) |
| `cmdb_ci_appl_ibm_wmq` | `max_message_length` | Max Message Length in bytes | integer |  | Largest message in bytes the queue manager accepts. (inactive) |
| `cmdb_ci_appl_ibm_wmq` | `mq_platform` | MQ Platform | string |  | Platform the queue manager runs on (z/OS, Unix and so on). (inactive) |
| `cmdb_ci_appl_ibm_wmq` | `op_mode` | OP Mode | string |  | Operating mode of the queue manager. (inactive) |
| `cmdb_ci_appl_ibm_wmq` | `system_control_version` | System Control Version | string |  | Version of the system control component. (inactive) |
| `cmdb_ci_appl_ibm_wmq` | `tcp_name` | TCP Name | string |  | Name of the TCP/IP stack the queue manager uses. (inactive) |
| `cmdb_ci_appl_ibm_wmq_queue` | `get_permission` | Get Operation Enabled | boolean |  | True when applications may read messages from the queue. (inactive) |
| `cmdb_ci_appl_ibm_wmq_queue` | `ibm_mq_manager` | IBM MQ Manager | reference | `cmdb_ci_appl_ibm_wmq` | Queue manager that owns the queue. (inactive) |
| `cmdb_ci_appl_ibm_wmq_queue` | `max_depth` | Max Depth | integer |  | Maximum number of messages the queue can hold. (inactive) |
| `cmdb_ci_appl_ibm_wmq_queue` | `max_message_length` | Max Message Length in bytes | integer |  | Largest message in bytes the queue accepts. (inactive) |
| `cmdb_ci_appl_ibm_wmq_queue` | `put_permission` | Put Operation Enabled | boolean |  | True when applications may put messages on the queue. (inactive) |
| `cmdb_ci_appl_ibm_wmq_queue` | `queue_creation_date` | Queue Creation Date | glide_date_time |  | When the queue was created. (inactive) |
| `cmdb_ci_appl_ibm_wmq_queue` | `transmission_usage` | Transmission Usage | choice |  | Whether the queue is a transmission queue and how it is used. (inactive) |
| `cmdb_ci_appl_ibm_wmq_queue` | `x_mitq` | X Mitq | string |  | Initiation queue setting (MQ trigger configuration); name is as imported. (inactive) |
| `cmdb_ci_azure_ai_foundry` | `azure_service_kind` | Azure Service Kind | string |  | Azure resource kind reported for the AI Foundry resource. (inactive) |
| `cmdb_ci_azure_ai_foundry` | `azure_service_type` | Azure Service Type | string |  | Azure resource type string for the AI Foundry resource. (inactive) |
| `cmdb_ci_azure_ai_project` | `azure_project_kind` | Azure Project Kind | string |  | Azure resource kind reported for the AI project. (inactive) |
| [`cmdb_ci_business_app`](../tables/cmdb_ci_business_app.md) | `planned_disposition_date` | Planned disposition date | glide_date |  | Day the planned disposition should take effect. |
| `cmdb_ci_cloud_database` | `automated_backup` | Automated Backups | string |  | Automated backup setting or retention reported by the provider. (inactive) |
| `cmdb_ci_cloud_database` | `cpu_count` | CPU Count | string |  | Number of vCPUs of the database instance. (inactive) |
| `cmdb_ci_cloud_database` | `deletion_protection_enabled` | Deletion Protection Enabled | boolean |  | True when the provider blocks deletion of the database. (inactive) |
| `cmdb_ci_cloud_database` | `discovery_entrypoint` | Discovery Entrypoint | string |  | Name of the discovery entry point that found this database. (inactive) |
| `cmdb_ci_cloud_database` | `iam_authentication_enabled` | IAM Authentication Enabled | boolean |  | True when database login through cloud IAM is enabled. (inactive) |
| `cmdb_ci_cloud_database` | `memory_size` | Memory Size (GB) | string |  | Memory of the database instance in GB. (inactive) |
| `cmdb_ci_cloud_database` | `multi_az` | Multiple Availability Zones | boolean |  | True when deployed across multiple availability zones. (inactive) |
| `cmdb_ci_cloud_database` | `node_count` | Node Count | string |  | Number of nodes in the database cluster. (inactive) |
| `cmdb_ci_cloud_database` | `processing_units` | Processing Units | string |  | Processing units provisioned (for providers that size by units). (inactive) |
| `cmdb_ci_cloud_database` | `publicly_enabled` | Publicly Enabled | boolean |  | True when the database is reachable from the public internet. (inactive) |
| `cmdb_ci_cloud_database` | `replica_source` | Replication Source | string |  | Source database this one replicates from. (inactive) |
| `cmdb_ci_cloud_database` | `replication_enabled` | Replication Enabled | boolean |  | True when replication is configured. (inactive) |
| `cmdb_ci_cloud_database` | `replication_type` | Replication Type | string |  | Kind of replication in use. (inactive) |
| `cmdb_ci_cloud_database` | `storage_encrypted` | Storage Encrypted | boolean |  | True when storage is encrypted at rest. (inactive) |
| `cmdb_ci_cloud_key_pair` | `created_date` | Create date | string |  | Creation date of the key pair as reported by the cloud, kept as text; inactive. (inactive) |
| `cmdb_ci_cloud_key_pair` | `key` | public key | string |  | Public key material or fingerprint; inactive. (inactive) |
| `cmdb_ci_cloud_key_pair` | `modify_date` | Modify Date | string |  | Last modification date reported by the cloud, kept as text; inactive. (inactive) |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `accessor_account` | Accessor account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Account used to get access to the resources of this one. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `account_email` | Account Email | email |  | Email address of the account. (inactive) |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `account_id` | Account Id | string |  | Account identifier at the cloud provider. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `datacenter_discovery_status` | Datacenter discovery status | string |  | Status of the last discovery of datacenters. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `datacenter_type` | Datacenter Type | table_name |  | Table of the provider's datacenter class. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `datacenter_url` | Datacenter URL | string |  | Optional provider URL for finding datacenters. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `discovery_credentials` | Discovery credentials | reference | `discovery_credentials` | Credentials Discovery uses for the account. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `exclude_from_discovery` | Exclude From Discovery Configuration | boolean |  | If true, cloud discovery skips the account. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `is_master_account` | Is management account | boolean |  | True for a management account that has member accounts. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `is_validated` | Is Validated | boolean |  | True if the account was validated. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `organization_id` | Organization Id | string |  | Organisation at the provider that the account belongs to. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `parent_account` | Parent account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Account above this one. |
| [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | `should_pull_events` | Should pull events | boolean |  | If true, events are read from the provider. (inactive) |
| `cmdb_ci_cloud_storage_account` | `blob_service` | Blob Service | boolean |  | True when the Azure blob service is enabled on the storage account. (inactive) |
| `cmdb_ci_cloud_storage_account` | `file_service` | File Service | boolean |  | True when the file service is enabled on the storage account. (inactive) |
| `cmdb_ci_cloud_storage_account` | `queue_service` | Queue Service | boolean |  | True when the queue service is enabled on the storage account. (inactive) |
| `cmdb_ci_cloud_storage_account` | `table_service` | Table Service | boolean |  | True when the table service is enabled on the storage account. (inactive) |
| `cmdb_ci_cluster` | `disk_space` | Disk Space (GB) | decimal |  | Total disk space of the cluster in GB. (inactive) |
| `cmdb_ci_cmp_price_base` | `measuring_unit` | Measuring Unit | integer |  | Unit code the price is quoted in; set by pricing import. |
| `cmdb_ci_cmp_price_base` | `price_per_unit` | Price | currency |  | Price for one measuring unit. |
| `cmdb_ci_cmp_price_base` | `product_id` | Product ID | string |  | Provider product or SKU identifier of the priced item. |
| `cmdb_ci_cmp_price_base` | `quantity` | Quantity | decimal |  | Quantity the price applies to. |
| `cmdb_ci_cmp_price_product_base` | `offer` | Offer | reference | `sn_cmp_pricing_resource_offer` | Pricing offer this price belongs to. |
| `cmdb_ci_cmp_price_product_base` | `region` | Region | string |  | Cloud region the price applies to. |
| `cmdb_ci_cmp_resource` | `version` | Version | string |  | Version of the cloud resource. (inactive) |
| `cmdb_ci_compute_template` | `zone` | Zone | string |  | Availability zone of the compute template; inactive. (inactive) |
| `cmdb_ci_database` | `max_idle_time` | Max Idle Time | integer |  | Maximum idle time for database connections. (inactive) |
| [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md) | `catalog_create_time` | Catalog Create Time | glide_date_time |  | When the database catalog was created in the database system. (inactive) |
| [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md) | `catalog_owner` | Catalog Owner | string |  | Owner of the catalog in the database system, as text; not a sys_user reference. (inactive) |
| [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md) | `disk_allocated_size_mb` | Disk Allocated Size (MB) | decimal |  | Disk space allocated to the catalog, in MB. (inactive) |
| `cmdb_ci_db_db2_catalog` | `buffer_pool_name` | Buffer Pool Name | string |  | Default buffer pool used by the DB2 database. (inactive) |
| `cmdb_ci_db_db2_catalog` | `db2_database_creator` | DB2 Database Creator | string |  | User that created the DB2 database. (inactive) |
| `cmdb_ci_db_db2_catalog` | `db2_database_date_created` | DB2 Database Date Created | glide_date_time |  | When the DB2 database was created. (inactive) |
| `cmdb_ci_db_db2_catalog` | `db2_database_type` | DB2 Database Type | choice |  | DB2 database type (choice). (inactive) |
| `cmdb_ci_db_db2_catalog` | `default_storage_group` | Default Storage Group | string |  | Default storage group of the DB2 database. (inactive) |
| `cmdb_ci_db_db2_catalog` | `encoding_scheme` | Encoding Scheme | choice |  | Character encoding scheme of the DB2 database (choice). (inactive) |
| `cmdb_ci_db_db2_instance` | `db2_server_class` | DB2 Service Class | string |  | DB2 service class. (inactive) |
| `cmdb_ci_db_db2_instance` | `db2_subsystem_user` | DB2 Subsystem User | string |  | User ID of the DB2 subsystem. (inactive) |
| `cmdb_ci_db_db2_instance` | `db2_workload_name` | DB2 Workload Name | string |  | DB2 workload name. (inactive) |
| [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md) | `cloud_service_account` | Cloud Service Account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Cloud account the database runs in. (inactive) |
| [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md) | `logical_datacenter` | Logical Datacenter | reference | `cmdb_ci_logical_datacenter` | Cloud region the database runs in. (inactive) |
| `cmdb_ci_db_mssql_database` | `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik cluster protecting the database. (inactive) |
| `cmdb_ci_db_mssql_database` | `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik cluster protecting the database. (inactive) |
| `cmdb_ci_db_mssql_database` | `effective_sla_domain` | Effective SLA domain | string |  | Effective Rubrik SLA domain identifier. (inactive) |
| `cmdb_ci_db_mssql_database` | `effective_sla_domain_name` | Effective SLA domain name | reference | [`cmdb_ci_rubrik_sla_domain`](../tables/cmdb_ci_rubrik_sla_domain.md) | Effective Rubrik SLA domain record. (inactive) |
| `cmdb_ci_db_mssql_database` | `host` | Host | reference | [`cmdb_ci_server`](../tables/cmdb_ci_server.md) | Server that hosts the database. (inactive) |
| `cmdb_ci_db_mssql_database` | `host_id` | Host ID | string |  | Rubrik identifier of the host. (inactive) |
| `cmdb_ci_db_mssql_database` | `instance_id` | Instance ID | string |  | Rubrik identifier of the SQL Server instance. (inactive) |
| `cmdb_ci_db_mssql_database` | `instance_name` | Instance name | reference | [`cmdb_ci_db_mssql_instance`](../tables/cmdb_ci_db_mssql_instance.md) | SQL Server instance that contains the database. (inactive) |
| `cmdb_ci_db_mssql_database` | `last_snapshot` | Last Snapshot | glide_date_time |  | Time of the latest Rubrik snapshot. (inactive) |
| `cmdb_ci_db_mssql_database` | `missed_snapshot_count` | Missed Snapshot count | integer |  | Number of snapshots missed. (inactive) |
| `cmdb_ci_db_mssql_database` | `recovery_model` | Recovery model | string |  | SQL Server recovery model (full, simple, bulk-logged). (inactive) |
| `cmdb_ci_db_mssql_database` | `state` | State | string |  | Database state as reported by the backup integration. (inactive) |
| [`cmdb_ci_db_mssql_instance`](../tables/cmdb_ci_db_mssql_instance.md) | `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik backup cluster, as text (Rubrik meaning inferred from the sibling cluster_name reference). (inactive) |
| [`cmdb_ci_db_mssql_instance`](../tables/cmdb_ci_db_mssql_instance.md) | `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik backup cluster that this record belongs to. Despite the name it is a reference, not text. (inactive) |
| [`cmdb_ci_db_mssql_instance`](../tables/cmdb_ci_db_mssql_instance.md) | `host` | Host | reference | [`cmdb_ci_server`](../tables/cmdb_ci_server.md) | Server that hosts the database instance. (inactive) |
| [`cmdb_ci_db_mssql_instance`](../tables/cmdb_ci_db_mssql_instance.md) | `host_id` | Host ID | string |  | Identifier of the host in the source system, as text (inferred). (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik backup cluster, as text (Rubrik meaning inferred from the sibling cluster_name reference). (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik backup cluster that this record belongs to. Despite the name it is a reference, not text. (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `effective_sla_domain` | Effective SLA domain | string |  | Identifier of the backup SLA domain (protection policy) in effect, as text (inferred). (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `effective_sla_domain_name` | Effective SLA domain name | reference | [`cmdb_ci_rubrik_sla_domain`](../tables/cmdb_ci_rubrik_sla_domain.md) | Rubrik SLA domain (backup protection policy) in effect. A reference, despite the name. (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `host` | Host | reference | [`cmdb_ci_server`](../tables/cmdb_ci_server.md) | Server that hosts the database instance. (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `host_id` | Host ID | string |  | Identifier of the host in the source system, as text (inferred). (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `instance_count` | Instance count | integer |  | Number of Oracle instances counted for this database (inferred). (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `last_snapshot` | Last Snapshot | glide_date_time |  | Time of the most recent backup snapshot. (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `missed_snapshot_count` | Missed Snapshot count | integer |  | Number of scheduled backup snapshots that were missed. (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `object_id` | Object ID | string |  | Identifier of the object in the source backup system (inferred). (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `rac_id` | RAC_ID | string |  | Identifier of the Oracle RAC the instance belongs to, as text. (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `rac_name` | RAC name | reference | [`cmdb_ci_rubrik_db_ora_rac`](../tables/cmdb_ci_rubrik_db_ora_rac.md) | Oracle RAC record (Rubrik class) the instance belongs to. A reference, despite the name. (inactive) |
| [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | `tablespaces_count` | Tablespaces count | integer |  | Number of tablespaces in the database. (inactive) |
| `cmdb_ci_endpoint` | `cloud_service_account` | Cloud Service Account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Cloud account the endpoint belongs to; inactive. (inactive) |
| `cmdb_ci_endpoint` | `logical_datacenter` | Logical Datacenter | reference | `cmdb_ci_logical_datacenter` | Logical datacenter the endpoint belongs to; inactive. (inactive) |
| `cmdb_ci_endpoint` | `network_partition_identifier` | Network Partition Identifier | string |  | Identifier of the network partition (VPC/VNet) the endpoint sits in. (inactive) |
| `cmdb_ci_fc_port` | `link_state` | Link State | string |  | Link state of the Fibre Channel port. (inactive) |
| `cmdb_ci_fc_port` | `port_role` | Port Role | string |  | Role of the port (initiator, target and so on). (inactive) |
| `cmdb_ci_fc_port` | `state` | State | string |  | Operational state of the port. (inactive) |
| `cmdb_ci_function_ai` | `card` | Card | json |  | JSON card describing an AI agent or function, as published by it. (inactive) |
| `cmdb_ci_function_ai` | `well_known_uri` | Well-Known URI | string |  | Well-known URI where the AI function publishes its card. (inactive) |
| [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md) | `allotted_electric_power` | Allotted Electric Power | decimal |  | Electric power allotted to the device. Read it with allotted_electric_power_unit. (inactive) |
| [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md) | `allotted_electric_power_unit` | Allotted Electric Power unit | choice |  | Unit for allotted_electric_power. (inactive) |
| [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md) | `cmdb_ci_vm_object` | Virtual Machine Object | reference | [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md) | Virtual machine object that corresponds to this hardware record. (inactive) |
| [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md) | `frame_identification_code` | Frame Identification Code | string |  | Identification code of the frame, as text (exact use not verified). (inactive) |
| [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md) | `os_install` | OS Install | reference | [`cmdb_sam_sw_install`](../tables/cmdb_sam_sw_install.md) | Software installation record for the operating system on this device. |
| [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md) | `service_tag` | Service Tag | string |  | Manufacturer's service tag of the device. Compare with serial_number, which is a separate column. (inactive) |
| `cmdb_ci_hyper_v_instance` | `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik cluster protecting the VM. (inactive) |
| `cmdb_ci_hyper_v_instance` | `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik cluster protecting the VM. (inactive) |
| `cmdb_ci_hyper_v_instance` | `effective_sla_domain` | Effective SLA domain | string |  | Effective Rubrik SLA domain identifier. (inactive) |
| `cmdb_ci_hyper_v_instance` | `effective_sla_domain_name` | Effective SLA domain name | reference | [`cmdb_ci_rubrik_sla_domain`](../tables/cmdb_ci_rubrik_sla_domain.md) | Effective Rubrik SLA domain record. (inactive) |
| `cmdb_ci_hyper_v_instance` | `host_id` | Host ID | string |  | Rubrik identifier of the host. (inactive) |
| `cmdb_ci_hyper_v_server` | `edition` | Edition | string |  | Edition of the Hyper-V host operating system. (inactive) |
| `cmdb_ci_hyper_v_server` | `free_memory` | Free Memory | integer |  | Free memory on the host. (inactive) |
| `cmdb_ci_hyper_v_server` | `pool_name` | Pool Name | reference | `cmdb_ci_hyper_v_resource_pool` | Resource pool the host belongs to. (inactive) |
| `cmdb_ci_hyper_v_server` | `software_version` | Software Version | string |  | Hyper-V software version. (inactive) |
| `cmdb_ci_hyper_v_server` | `total_memory` | Total Memory | integer |  | Total memory on the host. (inactive) |
| `cmdb_ci_hyper_v_server` | `version` | Version | string |  | Host version string. (inactive) |
| [`cmdb_ci_ip_address`](../tables/cmdb_ci_ip_address.md) | `network_partition_identifier` | Network Partition Identifier | string |  | Tells apart identical IP addresses used in separate network partitions (inferred). (inactive) |
| [`cmdb_ci_ip_address`](../tables/cmdb_ci_ip_address.md) | `owned_by_cmdb_ci` | Owned By Configuration Item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | CI that owns the IP address. Not a person: owned_by holds the user. (inactive) |
| `cmdb_ci_ip_network` | `hi_ip` | Hi IP | decimal |  | Highest address of the network as a decimal number. |
| `cmdb_ci_ip_network` | `hi_ip_expanded` | Hi IP expanded | ip_addr |  | Highest address of the network in dotted/expanded form. |
| `cmdb_ci_ip_network` | `lo_ip` | Lo IP | decimal |  | Lowest address of the network as a decimal number. |
| `cmdb_ci_ip_network` | `lo_ip_expanded` | Lo IP expanded | ip_addr |  | Lowest address of the network in dotted/expanded form. |
| `cmdb_ci_ip_network` | `network_discovery` | Network discovery | reference | `discovery_status` | Discovery status record of the network discovery that found this network. |
| [`cmdb_ci_lb_service`](../tables/cmdb_ci_lb_service.md) | `avi_domain_names` | AVI Domains | string |  | Domain names of an AVI load balancer service. (inactive) |
| [`cmdb_ci_lb_service`](../tables/cmdb_ci_lb_service.md) | `avi_tenant` | AVI Tenant | reference | [`cmdb_ci_avi_tenant`](../tables/cmdb_ci_avi_tenant.md) | AVI tenant the service belongs to. (inactive) |
| [`cmdb_ci_lb_service`](../tables/cmdb_ci_lb_service.md) | `service_type` | Service Type | string |  | Frontend or Backend (GCP). (inactive) |
| [`cmdb_ci_mainframe`](../tables/cmdb_ci_mainframe.md) | `cpc_id` | CPC ID | string |  | Identifier of the central processor complex (CPC). (inactive) |
| [`cmdb_ci_mainframe`](../tables/cmdb_ci_mainframe.md) | `cpc_nd` | CPC ND | string |  | Node descriptor of the central processor complex (expansion of ND inferred). (inactive) |
| `cmdb_ci_mainframe_lpar` | `architecture_mode` | Architecture Mode | string |  | Architecture mode of the LPAR. (inactive) |
| `cmdb_ci_mainframe_lpar` | `channel_subsystem_identifier` | Channel Subsystem Identifier | string |  | Channel subsystem identifier. (inactive) |
| `cmdb_ci_mainframe_lpar` | `ieasym_list` | IEASYM List | string |  | IEASYM member list used at IPL. (inactive) |
| `cmdb_ci_mainframe_lpar` | `ieasys_list` | IEASYS List | string |  | IEASYS member list used at IPL. (inactive) |
| `cmdb_ci_mainframe_lpar` | `iodf_device_name` | IODF Device Name | string |  | IODF device name. (inactive) |
| `cmdb_ci_mainframe_lpar` | `ipl_device_address` | IPL Device Address | string |  | Device address used for IPL. (inactive) |
| `cmdb_ci_mainframe_lpar` | `ipl_parm_load_member` | IPL Parm Load Member | string |  | Load parameter member used at IPL. (inactive) |
| `cmdb_ci_mainframe_lpar` | `ipl_time_date` | IPL Time/Date | glide_date_time |  | When the LPAR was last IPLed. (inactive) |
| `cmdb_ci_mainframe_lpar` | `ipl_volume_name` | IPL Volume Name | string |  | Volume used for IPL. (inactive) |
| `cmdb_ci_mainframe_lpar` | `lpar_id` | LPAR ID | string |  | Identifier of the LPAR. (inactive) |
| `cmdb_ci_mainframe_lpar` | `multiple_image_facility_image_identifier` | Multiple Image Facility Identifier | string |  | Multiple Image Facility image identifier. (inactive) |
| `cmdb_ci_mainframe_lpar` | `smf_id` | SMF ID | string |  | System Management Facility id of the LPAR. (inactive) |
| `cmdb_ci_nas_storage` | `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik cluster protecting the NAS. (inactive) |
| `cmdb_ci_nas_storage` | `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik cluster protecting the NAS. (inactive) |
| `cmdb_ci_nas_storage` | `host_name` | Host name | string |  | Host name of the NAS system. (inactive) |
| `cmdb_ci_nat_gateway` | `state` | State | choice |  | State of the NAT gateway (choice). (inactive) |
| [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md) | `virtual` | Is Virtual | boolean |  | True when the network device is virtual rather than physical. (inactive) |
| `cmdb_ci_network_acl_rule` | `allowed_denied_traffic` | Allowed\Denied Traffic | string |  | Whether the rule allows or denies the traffic. (inactive) |
| `cmdb_ci_network_acl_rule` | `destination_ranges` | Destination Ranges | string |  | Destination address ranges matched by the rule. (inactive) |
| `cmdb_ci_network_acl_rule` | `source_ranges` | Source Ranges | string |  | Source address ranges matched by the rule. (inactive) |
| `cmdb_ci_network_acl_rule` | `target_tags` | Target Tags | string |  | Network tags the rule is applied to. (inactive) |
| `cmdb_ci_nic` | `cloud_service_account` | Cloud Service Account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Cloud account that owns the interface; inactive. (inactive) |
| `cmdb_ci_nic` | `logical_datacenter` | Logical Datacenter | reference | `cmdb_ci_logical_datacenter` | Logical datacenter of the interface; inactive. (inactive) |
| `cmdb_ci_oslv_container` | `v_cpu` | Virtual CPU | float |  | Virtual CPUs allocated to the container. (inactive) |
| `cmdb_ci_oslv_image` | `architecture` | Architecture | string |  | CPU architecture of the container image. (inactive) |
| `cmdb_ci_oslv_image` | `command` | Command | string |  | Default command of the image. (inactive) |
| `cmdb_ci_oslv_image` | `os` | Operating System | string |  | Operating system of the image. (inactive) |
| `cmdb_ci_oslv_image` | `os_family` | OS Family | string |  | OS family of the image. (inactive) |
| `cmdb_ci_oslv_image` | `os_version` | OS Version | string |  | OS version of the image. (inactive) |
| `cmdb_ci_resource_group` | `quota_id` | Quota ID | string |  | Quota identifier of the resource group; inactive. (inactive) |
| [`cmdb_ci_server`](../tables/cmdb_ci_server.md) | `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik backup cluster, as text (Rubrik meaning inferred from the sibling cluster_name reference). (inactive) |
| [`cmdb_ci_server`](../tables/cmdb_ci_server.md) | `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik backup cluster that this record belongs to. Despite the name it is a reference, not text. (inactive) |
| [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | `total_vulnerable_items` | Total vulnerable items | integer |  | Number of vulnerable items counted for the service (inferred: filled by Vulnerability Response). (inactive) |
| [`cmdb_ci_service`](../tables/cmdb_ci_service.md) | `vulnerability_risk_score` | Vulnerability risk score | integer |  | Vulnerability risk score rolled up to the service (inferred: filled by Vulnerability Response). (inactive) |
| `cmdb_ci_snat_ip_pool` | `cmdb_ci` | Configuration Item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | CI (device) that owns the pool. (inactive) |
| `cmdb_ci_snat_ip_pool` | `ha_group` | HA Group | string |  | High availability group the pool belongs to. (inactive) |
| `cmdb_ci_snat_ip_pool` | `nat_pool_end_address` | NAT Pool End Address | ip_addr |  | Last address of the NAT pool. (inactive) |
| `cmdb_ci_snat_ip_pool` | `nat_pool_failed` | NAT Pool Failed | integer |  | Count of failed NAT allocations. (inactive) |
| `cmdb_ci_snat_ip_pool` | `nat_pool_port_usage` | NAT Pool Port Usage | integer |  | Port usage of the pool. (inactive) |
| `cmdb_ci_snat_ip_pool` | `nat_pool_start_address` | NAT Pool Start Address | ip_addr |  | First address of the NAT pool. (inactive) |
| `cmdb_ci_snat_ip_pool` | `nat_pool_total_free` | NAT Pool Total Free | integer |  | Free translations left in the pool. (inactive) |
| `cmdb_ci_snat_ip_pool` | `nat_pool_total_used` | NAT Pool Total Used | integer |  | Translations in use in the pool. (inactive) |
| `cmdb_ci_snat_ip_pool` | `net_mask` | NET Mask | string |  | Network mask of the pool. (inactive) |
| [`cmdb_ci_solaris_server`](../tables/cmdb_ci_solaris_server.md) | `ldom_role` | LDOM Role | string |  | Role of the Solaris logical domain (LDOM). (inactive) |
| [`cmdb_ci_solaris_server`](../tables/cmdb_ci_solaris_server.md) | `ldom_state` | LDOM State | string |  | State of the Solaris logical domain (LDOM). (inactive) |
| [`cmdb_ci_solaris_server`](../tables/cmdb_ci_solaris_server.md) | `ldom_version` | LDOM Version | string |  | Version of the LDOM software. (inactive) |
| `cmdb_ci_storage_fileshare` | `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik cluster protecting the share. (inactive) |
| `cmdb_ci_storage_fileshare` | `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik cluster protecting the share. (inactive) |
| `cmdb_ci_storage_fileshare` | `host` | Host | reference | [`cmdb_ci_server`](../tables/cmdb_ci_server.md) | Server that hosts the share. (inactive) |
| `cmdb_ci_storage_fileshare` | `host_id` | Host ID | string |  | Rubrik identifier of the host. (inactive) |
| `cmdb_ci_storage_fileshare` | `share_type` | Share type | string |  | Protocol type of the share (NFS, SMB). (inactive) |
| `cmdb_ci_storage_fileshare` | `state` | State | string |  | State of the share. (inactive) |
| `cmdb_ci_storage_fileshare` | `vendor_type` | Vendor type | string |  | Vendor-specific share type. (inactive) |
| `cmdb_ci_storage_node_element` | `chassis` | Chassis | reference | `cmdb_ci_chassis` | Chassis that houses the storage node. (inactive) |
| `cmdb_ci_storage_node_element` | `node_state` | Node State | string |  | State of the storage node. (inactive) |
| `cmdb_ci_storage_pool` | `free_phys_capacity` | Free Physical Capacity (GB) | decimal |  | Free physical capacity in GB. (inactive) |
| `cmdb_ci_storage_pool` | `free_virt_capacity` | Free Virtual Capacity (GB) | decimal |  | Free virtual capacity in GB. (inactive) |
| `cmdb_ci_storage_pool` | `num_file_sys` | File systems count | integer |  | Number of file systems in the pool. (inactive) |
| `cmdb_ci_storage_pool` | `num_file_sys_snap` | File system snapshots count | integer |  | Number of file system snapshots. (inactive) |
| `cmdb_ci_storage_pool` | `num_vol_snap` | Volume snapshots count | integer |  | Number of volume snapshots. (inactive) |
| `cmdb_ci_storage_pool` | `physical_capacity` | Physical Capacity (GB) | decimal |  | Physical capacity in GB. (inactive) |
| `cmdb_ci_storage_pool` | `pool_state` | Pool State | string |  | State of the pool. (inactive) |
| `cmdb_ci_storage_pool` | `virtual_capacity` | Virtual Capacity (GB) | decimal |  | Virtual capacity in GB. (inactive) |
| `cmdb_ci_storage_server` | `encryption_algorithm` | Encryption algorithm | choice |  | Algorithm used for encryption at rest (choice). (inactive) |
| `cmdb_ci_storage_server` | `encryption_at_rest` | Encryption at rest | choice |  | Whether data is encrypted at rest (choice). (inactive) |
| `cmdb_ci_storage_server` | `free_physical_capacity` | Free Physical Capacity (GB) | decimal |  | Free physical capacity in GB. (inactive) |
| `cmdb_ci_storage_server` | `free_virtual_capacity` | Free Virtual Capacity (GB) | decimal |  | Free virtual capacity in GB. (inactive) |
| `cmdb_ci_storage_server` | `physical_capacity` | Physical Capacity (GB) | decimal |  | Physical capacity in GB. (inactive) |
| `cmdb_ci_storage_server` | `total_free_capacity` | Total Free Capacity (GB) | decimal |  | Total free capacity in GB. (inactive) |
| `cmdb_ci_storage_server` | `total_used_capacity` | Total Used Capacity (GB) | decimal |  | Total used capacity in GB. (inactive) |
| `cmdb_ci_storage_server` | `used_physical_capacity` | Used Physical Capacity (GB) | decimal |  | Used physical capacity in GB. (inactive) |
| `cmdb_ci_storage_server` | `used_virtual_capacity` | Used Virtual Capacity (GB) | decimal |  | Used virtual capacity in GB. (inactive) |
| `cmdb_ci_storage_server` | `virtual_capacity` | Virtual Capacity (GB) | decimal |  | Virtual capacity in GB. (inactive) |
| `cmdb_ci_storage_vol_snapshot` | `dataset_type` | Dataset Type | string |  | Type of dataset the snapshot covers. (inactive) |
| `cmdb_ci_storage_vol_snapshot` | `parent_id` | Parent ID | string |  | Identifier of the parent volume. (inactive) |
| `cmdb_ci_storage_vol_snapshot` | `pool_id` | Pool ID | string |  | Identifier of the storage pool. (inactive) |
| `cmdb_ci_storage_vol_snapshot` | `provided_by` | Provided by | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | CI that provides the snapshot. (inactive) |
| `cmdb_ci_storage_vol_snapshot` | `provisioning_type` | Provisioning Type | string |  | Provisioning type (thick or thin). (inactive) |
| `cmdb_ci_storage_vol_snapshot` | `size` | Size (GB) | decimal |  | Size in GB. (inactive) |
| `cmdb_ci_storage_vol_snapshot` | `size_bytes` | Size bytes | decimal |  | Size in bytes. (inactive) |
| `cmdb_ci_storage_volume` | `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik cluster protecting the volume. (inactive) |
| `cmdb_ci_storage_volume` | `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik cluster protecting the volume. (inactive) |
| `cmdb_ci_storage_volume` | `dataset_type` | Dataset Type | string |  | Type of dataset on the volume. (inactive) |
| `cmdb_ci_storage_volume` | `effective_sla_domain` | Effective SLA domain | string |  | Effective Rubrik SLA domain identifier. (inactive) |
| `cmdb_ci_storage_volume` | `effective_sla_domain_name` | Effective SLA domain name | reference | [`cmdb_ci_rubrik_sla_domain`](../tables/cmdb_ci_rubrik_sla_domain.md) | Effective Rubrik SLA domain record. (inactive) |
| `cmdb_ci_storage_volume` | `parent_id` | Parent ID | string |  | Identifier of the parent volume. (inactive) |
| `cmdb_ci_storage_volume` | `pool_id` | Pool ID | string |  | Identifier of the storage pool. (inactive) |
| `cmdb_ci_storage_volume` | `provisioning_type` | Provisioning Type | string |  | Provisioning type (thick or thin). (inactive) |
| `cmdb_ci_storage_volume` | `share_type` | Share type | string |  | Share protocol type of the volume. (inactive) |
| `cmdb_ci_storage_volume` | `snapshot_count` | Snapshot count | integer |  | Number of snapshots of the volume. (inactive) |
| `cmdb_ci_storage_volume` | `used_size_bytes` | Used Size bytes | decimal |  | Used size in bytes. (inactive) |
| `cmdb_ci_virtual_pvt_gateway` | `state` | State | choice |  | State of the virtual private gateway (choice). (inactive) |
| [`cmdb_ci_vm_instance`](../tables/cmdb_ci_vm_instance.md) | `placement_group_id` | Placement Group ID | string |  | Cloud placement group of the instance. (inactive) |
| [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md) | `cloud_service_account` | Cloud Service Account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Cloud account the object belongs to. (inactive) |
| [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md) | `logical_datacenter` | Logical Datacenter | reference | `cmdb_ci_logical_datacenter` | Cloud region the object belongs to. (inactive) |
| [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md) | `persistence_type` | Persistence Type | choice |  | Whether the virtual object is persistent (inferred from the label). (inactive) |
| [`cmdb_ci_vmware_instance`](../tables/cmdb_ci_vmware_instance.md) | `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik backup cluster, as text (Rubrik meaning inferred from the sibling cluster_name reference). (inactive) |
| [`cmdb_ci_vmware_instance`](../tables/cmdb_ci_vmware_instance.md) | `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik backup cluster that this record belongs to. Despite the name it is a reference, not text. (inactive) |
| [`cmdb_ci_vmware_instance`](../tables/cmdb_ci_vmware_instance.md) | `effective_sla_domain` | Effective SLA domain | string |  | Identifier of the backup SLA domain (protection policy) in effect, as text (inferred). (inactive) |
| [`cmdb_ci_vmware_instance`](../tables/cmdb_ci_vmware_instance.md) | `effective_sla_domain_name` | Effective SLA domain name | reference | [`cmdb_ci_rubrik_sla_domain`](../tables/cmdb_ci_rubrik_sla_domain.md) | Rubrik SLA domain (backup protection policy) in effect. A reference, despite the name. (inactive) |
| [`cmdb_ci_vmware_instance`](../tables/cmdb_ci_vmware_instance.md) | `host_id` | Host ID | string |  | Identifier of the host in the source system, as text (inferred). (inactive) |
| [`cmdb_ci_vmware_instance`](../tables/cmdb_ci_vmware_instance.md) | `host_name` | Host name | string |  | Name of the host that runs the virtual machine, as text. (inactive) |
| [`cmdb_ci_vmware_instance`](../tables/cmdb_ci_vmware_instance.md) | `vm_cluster_name` | VM Cluster name | string |  | Name of the VMware cluster, as text. cluster_name is the Rubrik cluster. (inactive) |
| `cmdb_ci_workload_config_provider` | `is_default` | Default | boolean |  | True when this is the default provider for the workload config. |
| `cmdb_ci_workload_config_provider` | `object_id` | Object ID | string |  | Identifier of the provider-side object. |
| `cmdb_ci_workload_config_provider` | `provider` | Provider | reference | `sn_cmp_workload_provider_type` | Workload provider type. |
| `cmdb_ci_workload_config_provider` | `service_category` | Service Category | reference | `sn_capi_service_category` | Cloud API service category the config provides. |
| `cmdb_ci_workload_config_provider` | `url` | URL | string |  | Endpoint URL of the provider. |
| [`cmdb_model`](../tables/cmdb_model.md) | `classification_code` | Classification | reference | `sn_ent_model_classification` | Classification record assigned to the model. (inactive) |
| [`cmdb_model`](../tables/cmdb_model.md) | `max_weight_capacity` | Max weight capacity | decimal |  | Maximum weight the model can carry. Read it with max_weight_capacity_unit. (inactive) |
| [`cmdb_model`](../tables/cmdb_model.md) | `max_weight_capacity_unit` | Max weight capacity unit | choice |  | Unit for max_weight_capacity. (inactive) |
| [`cmdb_model_category`](../tables/cmdb_model_category.md) | `description` | Description | string |  | Free-text description of the model category. (inactive) |
| `cmdb_service_product_model` | `service_type` | Service type | choice |  | Kind of service the product model describes (choice). (inactive) |
| [`core_company`](../tables/core_company.md) | `canonical` | Normalized | boolean |  | True when the company name was normalized against the Normalization Data Services library. Written by the normalization service; normalized companies can be shared as one canonical publisher/manufacturer. |
| [`core_company`](../tables/core_company.md) | `hash` | Hash | string |  | Hash of the company's normalized name, used by normalization to detect duplicates and changes. Set by the system; do not edit. |
| `sa_error_handler_task` | `application` | Source application | reference | `automation_source_application` | Application that raised the error (Discovery or Service Mapping source application). |
| `sa_error_handler_task` | `group_id` | Group id | string |  | Identifier grouping errors handled by one task. |
| `sa_error_handler_task` | `impacted_services` | Impacted Services | glide_list | [`cmdb_ci_service_discovered`](../tables/cmdb_ci_service_discovered.md) | Discovered services affected by the error. |
| [`task_ci`](../tables/task_ci.md) | `discovery` | Discovery | reference | `discovery_status` | Discovery run (status record) that was launched for this task's CI, for example a verify-CI discovery started from a change or incident. Set by the platform. |
| [`task_ci`](../tables/task_ci.md) | `discovery_last_updated` | Discovery Last Updated | glide_date_time |  | When the linked discovery last reported progress. Updated by Discovery. |
| [`task_ci`](../tables/task_ci.md) | `discovery_log_url` | Discovery Log URL | string |  | Discovery Log URL (inactive) |
| [`task_ci`](../tables/task_ci.md) | `discovery_manually_triggered` | Discovery Manually Triggered | boolean |  | True when a person started the discovery from the task rather than an automated rule. |
| [`task_ci`](../tables/task_ci.md) | `discovery_result` | Discovery Result | string |  | Discovery Result (inactive) |
| [`task_ci`](../tables/task_ci.md) | `discovery_state` | Discovery State | string |  | State of the discovery for this CI on the task (for example running or complete). Updated by Discovery. |
| [`task_cmdb_ci_service`](../tables/task_cmdb_ci_service.md) | `discovery` | TD Discovery | reference | `discovery_status` | Discovery run (status record) launched for this task's service CI. Set by the platform. |
| [`task_cmdb_ci_service`](../tables/task_cmdb_ci_service.md) | `discovery_last_updated` | TD Discovery Last Updated | glide_date_time |  | When the linked discovery last reported progress for the service CI. |
| [`task_cmdb_ci_service`](../tables/task_cmdb_ci_service.md) | `discovery_log_url` | TD Discovery Log URL | string |  | TD Discovery Log URL (inactive) |
| [`task_cmdb_ci_service`](../tables/task_cmdb_ci_service.md) | `discovery_result` | TD Discovery Result | string |  | TD Discovery Result (inactive) |
| [`task_cmdb_ci_service`](../tables/task_cmdb_ci_service.md) | `discovery_state` | TD Discovery State | string |  | State of the discovery for the service CI on the task. Updated by Discovery. |

## Choices added

### `cmdb_ci_cmp_price_base.measuring_unit`

| Value | Label |
|---|---|
| `1` | Hrs |
| `2` | GB |

### `cmdb_ci_directory_server.type`

| Value | Label |
|---|---|
| `Apache Directory Server` | Apache Directory Server |
| `Fedora Directory Server` | Fedora Directory Server |
| `IBM Tivoli Directory Server` | IBM Tivoli Directory Server |
| `Netscape Directory Server` | Netscape Directory Server |
| `Novell eDirectory` | Novell eDirectory |
| `OpenLDAP` | OpenLDAP |
| `Red Hat Directory Server` | Red Hat Directory Server |
| `Sun Java System Directory Server` | Sun Java System Directory Server |
| `Windows Active Directory` | Windows Active Directory |

### `cmdb_ci_email_server.type`

| Value | Label |
|---|---|
| `IMAP` | IMAP |
| `Microsoft Exchange` | Microsoft Exchange |
| `POP3` | POP3 |
| `SMTP` | SMTP |

### `cmdb_ci_ip_server.type`

| Value | Label |
|---|---|
| `BOOTP` | BOOTP |
| `DHCP` | DHCP |
| `DNS` | DNS |
| `NIS` | NIS |
| `NTP` | NTP |
| `VNC` | VNC |

### `task_ci.discovery_result`

| Value | Label |
|---|---|
| `canceled` | Canceled |
| `error` | Completed with Errors |
| `in_progress` | In Progress |
| `not_applicable` | Not applicable |
| `successful` | Completed Successfully |
| `warning` | Completed Successfully with Warnings |

### `task_cmdb_ci_service.discovery_result`

| Value | Label |
|---|---|
| `canceled` | Canceled |
| `in_progress` | In Progress |
| `not_applicable` | Not applicable |
| `successful` | Completed Successfully |

## Columns of the new tables

The column lists are on separate pages:

- [discovery-tables.md](discovery-tables.md)

## Notes for models

- Package 01681f828305d31021889730ceaad310 appears as a raw sys_id in the inventory (it owns sa_storage_paths, 'File System To Storage Path'). It is not a label here; the table is still described in table_notes.
- Table notes and column notes are mostly derived from table labels, parent classes and general knowledge of the discovery patterns; the docs describe the product but not each class. Treat them as inferred.
- Horizontal discovery creates CIs and runs-on style relationships; it does not know about business services. Service Mapping adds top-down service maps on top.
- Many vendor-specific columns arrive inactive (active false in the dictionary); check the dictionary before relying on them.
- Most of the new classes are empty on a fresh PDI; they fill only when a matching pattern or integration runs.

## Sources

- https://www.servicenow.com/docs/r/it-operations-management/discovery/c_GetStartedWithDiscovery.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/t_ActivateTheDiscoveryPlugin.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/c_MappingPatternsCustomization.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/install-discovery-service-mapping-patterns.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/c_DiscoveryStatus.html
- https://www.servicenow.com/docs/r/it-operations-management/discovery/discovery-ip-address-configuration.html
- Confidence of the descriptions: inferred
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
