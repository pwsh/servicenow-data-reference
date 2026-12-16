---
plugin: discovery
title: "Discovery"
plugin_id: "com.snc.discovery"
kind: plugin
labels: ["Discovery", "Discovery - IP Based", "Discovery Core", "Discovery and Service Mapping Patterns", "CMDB CI Class Models", "Normalization Data Services Client", "ITOM Content Service", "Base ITOM Error Management", "Cloud Provisioning and Governance", "Expanded Model and Asset Classes", "Data Foundation Model", "Configuration Management (CMDB)", "Global"]
export: instance-discovery
release: brazil
doc_type: plugin-tables
part: 1
parts: 1
---

# Discovery: columns of the new tables

Own columns of each table this plugin adds. Overview: [discovery.md](discovery.md).

### `cmdb_ci_ad_domain` AD Domain

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `domain_controller_name` | Domain controller name | string |  | Domain controller name |
| `domain_name` | Domain name | string |  | Domain name |
| `forest_name` | Forest name | string |  | Forest name |

### `cmdb_ci_allocated_ip_address` Allocated IP Address

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `binary_ipv4` | Binary IPV4 | integer |  | Binary IPV4 (inactive) |
| `ci_match_status` | CI match status | string |  | CI match status (inactive) |
| `ip_version` | IP Version | integer |  | IP Version (inactive) |
| `is_broadcast` | Is Broadcast | boolean |  | Is Broadcast (inactive) |
| `is_conflict` | Is Conflict | boolean |  | Is Conflict (inactive) |
| `is_dhcp` | Is DHCP | boolean |  | Is DHCP (inactive) |
| `is_dns` | Is DNS | boolean |  | Is DNS (inactive) |
| `is_managed` | Is Managed | boolean |  | Is Managed (inactive) |
| `is_reserved` | Is Reserved | boolean |  | Is Reserved (inactive) |
| `managed_network` | Managed Network | reference | `cmdb_ci_managed_network` | Managed Network (inactive) |
| `subnet` | Subnet | reference | `cmdb_ci_ip_network_subnet` | Subnet (inactive) |

### `cmdb_ci_apache_active_mq` Apache Active MQ

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_api` API

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `base_url` | Base URL | string |  | Base URL (inactive) |
| `design_spec_location` | Design Specification Location | string |  | Design Specification Location (inactive) |
| `id` | ID | string |  | ID (inactive) |
| `minor_version` | Minor Version | string |  | Minor Version (inactive) |
| `technical_spec_location` | Technical Specification Location | string |  | Technical Specification Location (inactive) |
| `type` | Type | string |  | Type (inactive) |
| `version` | Version | string |  | Version (inactive) |

### `cmdb_ci_api_component` API Component

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `api_minor_version` | API Minor Version | string |  | API Minor Version (inactive) |
| `api_version` | API Version | string |  | API Version (inactive) |
| `authorization` | Authorization | string |  | Authorization (inactive) |
| `host` | Host | string |  | Host (inactive) |
| `id` | ID | string |  | ID (inactive) |
| `internet_facing` | Internet Facing | boolean |  | Internet Facing (inactive) |
| `method` | Method | string |  | Method (inactive) |
| `path` | Path | string |  | Path (inactive) |
| `port` | Port | string |  | Port (inactive) |
| `protocol` | Protocol | string |  | Protocol (inactive) |
| `request_data_types` | Request Data Types | string |  | Request Data Types (inactive) |
| `response_data_types` | Response Data Types | string |  | Response Data Types (inactive) |
| `url` | URL | string |  | URL (inactive) |

### `cmdb_ci_api_consumer_subscription` API Consumer Subscription

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `api_consumer` | API Consumer | reference | `api_consumer` | API Consumer (inactive) |
| `creation_date` | Creation Date | glide_date_time |  | Creation Date (inactive) |
| `discovered_scope` | Discovered Scope | string |  | Discovered Scope (inactive) |
| `discovered_state` | Discovered State | string |  | Discovered State (inactive) |
| `id` | ID | string |  | ID (inactive) |
| `last_modified_date` | Last Modified Date | glide_date_time |  | Last Modified Date (inactive) |

### `cmdb_ci_api_gateway` API Gateway

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `id` | ID | string |  | ID (inactive) |

### `cmdb_ci_api_product_bundle` API Product Bundle

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `creation_date` | Creation Date | glide_date_time |  | Creation Date (inactive) |
| `discovered_access_type` | Discovered Access Type | string |  | Discovered Access Type (inactive) |
| `discovered_approval_type` | Discovered Approval Type | string |  | Discovered Approval Type (inactive) |
| `discovered_state` | Discovered State | string |  | Discovered State (inactive) |
| `id` | ID | string |  | ID (inactive) |
| `last_modified_date` | Last Modified Date | glide_date_time |  | Last Modified Date (inactive) |

### `cmdb_ci_appl_apigee_srv` APIGee Service

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_appl_ca_dir_server` CA eTrust Directory Server

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `command_line` | Command line | string |  | Command line |
| `process_directory` | Process directory | string |  | Process directory |
| `process_name` | Process name | string |  | Process name |

### `cmdb_ci_appl_ibm_cics_program` IBM CICS Program

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ibm_cics_region` | IBM CICS Region | reference | `cmdb_ci_appl_ibm_cics_region` | IBM CICS Region (inactive) |
| `program_is_resident` | Program is Resident | boolean |  | Program is Resident (inactive) |
| `program_language` | Program Language | choice |  | Program Language (inactive) |
| `program_reload_enabled` | Program Reload Enabled | boolean |  | Program Reload Enabled (inactive) |

### `cmdb_ci_appl_ibm_cics_region` IBM CICS Region

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `activity_key_point_freq` | Activity Key Point Frequency | string |  | Activity Key Point Frequency (inactive) |
| `cics_version` | CICS Version | string |  | CICS Version (inactive) |
| `debug_tool_enabled` | Debug Tool Enabled | boolean |  | Debug Tool Enabled (inactive) |
| `default_user` | Default User | string |  | Default User (inactive) |
| `distributed_system_routing_program` | Distributed System Routing Program | string |  | Distributed System Routing Program (inactive) |
| `dynamic_storage_area_limit` | Dynamic Storage Area Limit in bytes | integer |  | Dynamic Storage Area Limit in bytes (inactive) |
| `extended_dynamic_storage_area_limit` | Extended Dynamic Storage Area Limit in bytes | integer |  | Extended Dynamic Storage Area Limit in bytes (inactive) |

### `cmdb_ci_appl_ibm_cics_transaction` IBM CICS Transaction

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `command_security_enabled` | Command Security Enabled | boolean |  | Command Security Enabled (inactive) |
| `ibm_cics_region` | IBM CICS Region | reference | `cmdb_ci_appl_ibm_cics_region` | IBM CICS Region (inactive) |
| `isolation_enabled` | Isolation Enabled | boolean |  | Isolation Enabled (inactive) |
| `local_queue_enabled` | Local Queue Enabled | boolean |  | Local Queue Enabled (inactive) |
| `resource_security_enabled` | Resource Security Enabled | boolean |  | Resource Security Enabled (inactive) |
| `transaction_class_name` | Transaction Class Name | string |  | Transaction Class Name (inactive) |
| `transaction_profile` | Transaction Profile | string |  | Transaction Profile (inactive) |

### `cmdb_ci_appl_ibm_mq_channel` IBM MQ Channel

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `channel_type` | Channel Type | choice |  | Channel Type (inactive) |
| `connection_name` | Connection Name | string |  | Connection Name (inactive) |
| `max_message_length` | Max Message Length in bytes | integer |  | Max Message Length in bytes (inactive) |
| `transport_type` | Transport Type | choice |  | Transport Type (inactive) |

### `cmdb_ci_appl_ims_program` IMS Program

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ims_program_state` | IMS Program State | choice |  | IMS Program State (inactive) |
| `ims_program_type` | IMS Program Type | choice |  | IMS Program Type (inactive) |
| `ims_subsystem` | IMS Subsystem | reference | `cmdb_ci_db_ims_subsystem` | IMS Subsystem (inactive) |
| `ims_transaction` | IMS Transaction | reference | `cmdb_ci_appl_ims_transaction` | IMS Transaction (inactive) |

### `cmdb_ci_appl_ims_region` IMS Subsystem Region

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ims_region_id` | IMS Region ID | integer |  | IMS Region ID (inactive) |
| `ims_region_type` | IMS Region Type | choice |  | IMS Region Type (inactive) |
| `ims_subsystem` | IMS Subsystem | reference | `cmdb_ci_db_ims_subsystem` | IMS Subsystem (inactive) |

### `cmdb_ci_appl_ims_transaction` IMS Transaction

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `current_priority` | Current Priority | integer |  | Current Priority (inactive) |
| `enq_count` | ENQ Count | integer |  | ENQ Count (inactive) |
| `ims_subsystem` | IMS Subsystem | reference | `cmdb_ci_db_ims_subsystem` | IMS Subsystem (inactive) |
| `local_priority` | Local Priority | integer |  | Local Priority (inactive) |
| `message_limit_count` | Message Limit Count | integer |  | Message Limit Count (inactive) |
| `normal_priority` | Normal Priority | integer |  | Normal Priority (inactive) |
| `parallel_limit` | Parallel Limit | integer |  | Parallel Limit (inactive) |
| `process_limit_count` | Process Limit Count | integer |  | Process Limit Count (inactive) |
| `program_status_block_name` | Program Status Block Name | string |  | Program Status Block Name (inactive) |
| `q_count` | Q Count | integer |  | Q Count (inactive) |
| `segment_limit` | Segment Limit | integer |  | Segment Limit (inactive) |
| `segment_size` | Segment Size | integer |  | Segment Size (inactive) |
| `transaction_class` | Transaction Class | string |  | Transaction Class (inactive) |

### `cmdb_ci_appl_intel_ema` Intel® EMA Application

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `agent_id` | Agent ID | string |  | Agent ID (inactive) |
| `mesh_id` | Mesh ID | string |  | Mesh ID (inactive) |
| `mesh_name` | Mesh Name | string |  | Mesh Name (inactive) |
| `mesh_serial` | Mesh Serial | integer |  | Mesh Serial (inactive) |

### `cmdb_ci_appl_jboss_fuse` Jboss Fuse

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_appl_kafka_broker` Kafka Broker

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `node` | Node | string |  | Node (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `tier` | Tier | string |  | Tier (inactive) |

### `cmdb_ci_appl_kafka_connect` Kafka Connect

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cloud_provider` | Cloud Provider | string |  | Cloud Provider (inactive) |
| `connector_category` | Connector Category | string |  | Connector Category (inactive) |
| `connector_type` | Connector Type | choice |  | Connector Type (inactive) |
| `discovered_state` | Discovered State | string |  | Discovered State (inactive) |
| `node` | Node | string |  | Node (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `tier` | Tier | string |  | Tier (inactive) |
| `topics` | Topics | string |  | Topics (inactive) |

### `cmdb_ci_appl_kafka_consumer` Kafka Consumer

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `object_id` | Object ID | string |  | Object ID (inactive) |

### `cmdb_ci_appl_kafka_topic` Kafka Topic

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cleanup_policy` | Cleanup Policy | choice |  | Cleanup Policy (inactive) |
| `isr` | In Sync Replica | string |  | In Sync Replica (inactive) |
| `partition_count` | Partition Count | string |  | Partition Count (inactive) |
| `replicas` | Replicas | string |  | Replicas (inactive) |
| `replication_factor` | Replication Factor | string |  | Replication Factor (inactive) |
| `retention_bytes` | Retention Bytes | integer |  | Retention Bytes (inactive) |
| `retention_ms` | Retention ms | integer |  | Retention ms (inactive) |
| `topic` | Topic | string |  | Topic (inactive) |
| `topic_id` | Topic ID | string |  | Topic ID (inactive) |

### `cmdb_ci_appl_ora_gg_extract` Oracle Golden Gate Extract Process

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `report_file` | Replicat File | string |  | Replicat File (inactive) |
| `source_db` | Source DB SID | string |  | Source DB SID (inactive) |

### `cmdb_ci_appl_ora_gg_replicat` Oracle Golden Gate Replicat Process

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `report_file` | Replicat File | string |  | Replicat File (inactive) |
| `source_db` | Source DB SID | string |  | Source DB SID (inactive) |

### `cmdb_ci_appl_oracle_golden_gate` Oracle Golden Gate

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `count_extract` | Counter for extract processes | integer |  | Counter for extract processes (inactive) |
| `count_replicat` | Counter for replicat processes | integer |  | Counter for replicat processes (inactive) |
| `report_file` | Replicat File | string |  | Replicat File (inactive) |
| `source_db` | Source DB SID | string |  | Source DB SID (inactive) |
| `type` | Type | string |  | Type (inactive) |

### `cmdb_ci_appl_zoo_keeper` Kafka Zoo Keeper

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `node` | Node | string |  | Node (inactive) |
| `tier` | Tier | string |  | Tier (inactive) |

### `cmdb_ci_application_server_resource` Application Server Resource

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### [`cmdb_ci_avi_controller`](../tables/cmdb_ci_avi_controller.md) AVI Controller

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `avi_cluster` | Avi Controller Cluster | reference | [`cmdb_ci_avi_controller_cluster`](../tables/cmdb_ci_avi_controller_cluster.md) | Avi controller cluster this controller is part of. (inactive) |
| `version` | AVI Controller version | string |  | Software version of the Avi controller. (inactive) |

### [`cmdb_ci_avi_controller_cluster`](../tables/cmdb_ci_avi_controller_cluster.md) AVI Controller Cluster

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### [`cmdb_ci_avi_service_engine`](../tables/cmdb_ci_avi_service_engine.md) AVI Service Engine

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `version` | Version | string |  | Service engine version. (inactive) |
| `object_id` | Object ID | string |  | Identifier the Avi controller assigns to this service engine (its unique id in the Avi API). Written by the Avi load balancer discovery. |

### [`cmdb_ci_avi_tenant`](../tables/cmdb_ci_avi_tenant.md) AVI Tenant

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `avi_cluster` | Avi Controller Cluster | reference | [`cmdb_ci_avi_controller_cluster`](../tables/cmdb_ci_avi_controller_cluster.md) | Avi controller cluster that holds the tenant. (inactive) |
| `object_id` | Object ID | string |  | Identifier of the tenant in the Avi controller, written by the Avi discovery pattern. Use it to match against the Avi API. |

### `cmdb_ci_backup_server` Backup Server

Extends [`cmdb_ci_server`](../tables/cmdb_ci_server.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_base_rpa_robot` Base Robot

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `machine_name` | Machine Name | string |  | Machine Name (inactive) |
| `robot_state` | State | string |  | State (inactive) |
| `type` | Robot Type | string |  | Robot Type (inactive) |

### `cmdb_ci_boks` BoKS

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_business_process_activity` Business Process Activity

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `activity_marker` | Activity Marker | choice |  | Activity Marker (inactive) |
| `activity_type` | Activity Type | choice |  | Activity Type (inactive) |

### `cmdb_ci_cassandra_instance` Cassandra Instance

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster_name` | Cluster Name | string |  | Cluster Name (inactive) |
| `data_center` | Data Center | string |  | Data Center (inactive) |
| `dse_version` | DSE Version | string |  | DSE Version (inactive) |
| `keyspaces` | Keyspaces | string |  | Keyspaces (inactive) |
| `rack` | Rack | string |  | Rack (inactive) |
| `uid` | UID | string |  | UID (inactive) |
| `workload_running` | Workload Running | string |  | Workload Running (inactive) |

### `cmdb_ci_cassandra_keyspace` Cassandra Keyspace

Extends [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster` | Cluster | reference | `cmdb_ci_cassandra_cluster` | Cluster (inactive) |
| `cluster_name` | Cluster Name | string |  | Cluster Name (inactive) |
| `keyspace_name` | Keyspace Name | string |  | Keyspace Name (inactive) |

### [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) Unique Certificate

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cert_template` | Certificate Template | string |  | Template at the certificate authority from which the certificate was issued. (inactive) |
| `certificate_file` | Certificate file | file_attachment |  | The certificate itself as a file. Leave out of exports. (inactive) |
| `effective_revocation_date` | Effective Revocation Date | glide_date_time |  | When the revocation took effect. Empty if not revoked. (inactive) |
| `fingerprint` | Fingerprint | string |  | Hash that identifies the certificate. Best key for matching the same certificate across sources. (inactive) |
| `fingerprint_algorithm` | Fingerprint algorithm | string |  | Method used to calculate the fingerprint. (inactive) |
| `is_ca` | Is certificate authority | boolean |  | True for certificates of an authority, such as root and intermediate. Exclude them when you list server certificates. (inactive) |
| `is_self_signed` | Is self-signed | boolean |  | True if the certificate signed itself instead of being issued by an authority. (inactive) |
| `issuer` | Issuer | reference | [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | Certificate that signed this one. Can be empty when the chain is incomplete. (inactive) |
| `issuer_common_name` | Issuer common name | string |  | Short name of the issuer. Use it to group by certificate authority. (inactive) |
| `issuer_distinguished_name` | Issuer distinguished name | string |  | Full name of the issuer with organization and country. (inactive) |
| `key_size` | Key size | integer |  | Length of the key in bits. Use it to find weak keys. (inactive) |
| `other_state` | Other state | string |  | State in words, for when state is Other (inferred). (inactive) |
| `renewal_tracking` | Renewal tracking | string |  | Whether renewal tasks are created before expiry, and with which priority. (inactive) |
| `request_resolution_date` | Request Resolution Date | glide_date_time |  | When the certificate authority settled the request. (inactive) |
| `request_revocation_date` | Request Revocation Date | glide_date_time |  | When someone asked for the revocation. The revocation itself has its own date. (inactive) |
| `request_submission_date` | Request Submission Date | glide_date_time |  | When the certificate was requested. (inactive) |
| `request_type` | Request Type | string |  | Format in which the certificate was requested. Technical. (inactive) |
| `requester_name` | Requester Name | string |  | Requester as plain text. Not a link to sys_user. (inactive) |
| `revocation_reason` | Revocation Reason | string |  | Why the certificate was revoked. (inactive) |
| `root_issuer` | Root issuer | reference | [`cmdb_ci_certificate`](../tables/cmdb_ci_certificate.md) | Certificate at the top of the chain. (inactive) |
| `service_type` | Service type | choice |  | Whether the certificate protects internal or external services. (inactive) |
| `signature_algorithm` | Signature algorithm | string |  | Method used for the signature. Use it to find outdated ones such as SHA-1. (inactive) |
| `state` | State | string |  | Life stage of the certificate. Has no value for expired, so compare valid_to with today. (inactive) |
| `subject_alternative_name` | Subject alternative name | glide_list | `certificate_domain` | All host names the certificate covers, as links to certificate_domain. A list. (inactive) |
| `subject_common_name` | Subject common name | string |  | Main host name of the certificate. Use it as the label. (inactive) |
| `subject_country` | Subject country | string |  | Country of the certificate holder as a two-letter code. (inactive) |
| `subject_distinguished_name` | Subject distinguished name | string |  | Full name of the holder, with all parts in one text. (inactive) |
| `subject_email` | Subject email | string |  | Email address given for the holder. (inactive) |
| `subject_locality` | Subject locality | string |  | City of the certificate holder. (inactive) |
| `subject_organization` | Subject organization | string |  | Organization the certificate was issued to. (inactive) |
| `subject_organizational_unit` | Subject organizational unit | string |  | Department or unit named in the certificate. Free text, not a link to cmn_department. (inactive) |
| `subject_state` | Subject state | string |  | State or province of the holder. Not the state of the certificate. (inactive) |
| `template_enrollment_flags` | Template Enrollment Flags | string |  | Technical flags of the authority's template. (inactive) |
| `thumb_print` | Certificate ThumbPrint | string |  | Thumbprint of the certificate. Prefer fingerprint for matching. (inactive) |
| `valid_from` | Valid from | glide_date_time |  | First moment the certificate is valid. (inactive) |
| `valid_to` | Valid to | glide_date_time |  | Expiry date and time. Main column for expiry reports. (inactive) |
| `version` | Version | integer |  | X.509 version number. Technical. (inactive) |

### `cmdb_ci_chassis` Chassis

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_citrix_netscaler_sdx` Citrix NetScaler SDX

Extends [`cmdb_ci_virtualization_server`](../tables/cmdb_ci_virtualization_server.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_cloud_authentication` Cloud Authentication

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `state` | State | string |  | State (inactive) |

### `cmdb_ci_cloud_direct_connect` Cloud Direct Connect

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `state` | State | choice |  | State (inactive) |
| `vlanid` | VLAN ID | string |  | VLAN ID (inactive) |

### `cmdb_ci_cloud_ecs_cluster` AWS Cloud ECS Cluster

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `registered_container_instances_count` | Registered Container Instances Count | integer |  | Registered Container Instances Count (inactive) |

### `cmdb_ci_cloud_ecs_service` AWS Cloud ECS Service

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `launch_type` | Launch Type | string |  | Launch Type (inactive) |
| `scheduling_strategy` | Scheduling Strategy | string |  | Scheduling Strategy (inactive) |

### `cmdb_ci_cloud_ecs_task` AWS Cloud ECS Task

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `compatibilities` | Compatibilities | string |  | Compatibilities (inactive) |
| `cpu` | CPU | integer |  | CPU (inactive) |
| `launch_type` | Launch Type | string |  | Launch Type (inactive) |
| `memory` | Memory | integer |  | Memory (inactive) |

### `cmdb_ci_cloud_ecs_task_definition` AWS Cloud ECS TaskDefinition

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cpu` | CPU | integer |  | CPU (inactive) |
| `memory` | Memory | integer |  | Memory (inactive) |
| `network_mode` | Network Mode | string |  | Network Mode (inactive) |
| `revision` | Revision | integer |  | Revision (inactive) |

### `cmdb_ci_cloud_file_service` Cloud File Service

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_cloud_file_share` Cloud File Share

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_cloud_function` Cloud Function

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `access_url` | Function App access URL | string |  | Function App access URL (inactive) |
| `app_function_state` | App Function state | string |  | App Function state (inactive) |
| `aws_resource_name` | AWS Resource Name | string |  | AWS Resource Name (inactive) |
| `cloud_service_account` | Cloud Service Account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Cloud Service Account (inactive) |
| `code_location_url` | Code Location URL | string |  | Code Location URL (inactive) |
| `code_size` | Code Size | integer |  | Code Size (inactive) |
| `codesha256` | CodeSha256 | string |  | CodeSha256 (inactive) |
| `function_last_modified` | Function Last Modified | string |  | Function Last Modified (inactive) |
| `function_state` | Function state | string |  | Function state (inactive) |
| `language` | Language | string |  | Language (inactive) |
| `logical_datacenter` | Logical Datacenter | reference | `cmdb_ci_logical_datacenter` | Logical Datacenter (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |

### `cmdb_ci_cloud_gateway` Cloud Gateway

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cloud_service_account` | Cloud Service Account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Cloud Service Account (inactive) |
| `logical_datacenter` | Logical Datacenter | reference | `cmdb_ci_logical_datacenter` | Logical Datacenter (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |

### `cmdb_ci_cloud_location_group` Cloud Location Group

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `location_group_type` | Location Group Type | string |  | Location Group Type (inactive) |
| `location_group_type_id` | Location Group Type ID | string |  | Location Group Type ID (inactive) |

### `cmdb_ci_cloud_node_pool` Cloud Node Pool

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_cloud_object_service` Cloud Object Service

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_cloud_object_storage` Cloud Object Storage

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `acl_access_type` | ACL Access Type | string |  | ACL Access Type (inactive) |
| `cloud_provider` | Cloud Provider | string |  | Cloud Provider (inactive) |
| `cloud_service_account` | Cloud Service Account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Cloud Service Account (inactive) |
| `creation_date` | Creation Date | string |  | Creation Date (inactive) |
| `encryption_type` | Encryption Type | string |  | Encryption Type (inactive) |
| `logical_datacenter` | Logical Datacenter | reference | `cmdb_ci_logical_datacenter` | Logical Datacenter (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `owner` | Owner | string |  | Owner (inactive) |
| `policy_access_type` | Policy Access Type | string |  | Policy Access Type (inactive) |
| `replication_destination` | Replication Destination | string |  | Replication Destination (inactive) |
| `service_name` | Service Name | string |  | Service Name (inactive) |

### `cmdb_ci_cloud_openstack_domain` OpenStack Domain

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `enabled` | Enabled | string |  | Enabled (inactive) |

### `cmdb_ci_cloud_openstack_endpoint` OpenStack Endpoint

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `enabled` | Catalog Enabled | string |  | Catalog Enabled (inactive) |
| `interface` | Interface | string |  | Interface (inactive) |

### `cmdb_ci_cloud_openstack_service` OpenStack Service

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `enabled` | Catalog Enabled | string |  | Catalog Enabled (inactive) |
| `type` | Type | string |  | Type (inactive) |

### `cmdb_ci_cloud_org` Cloud Organizations

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `billing_enabled` | Billing Enabled | string |  | Billing Enabled (inactive) |
| `guid` | Guid | string |  | Guid (inactive) |
| `master_email` | Master Email | email |  | Master Email (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `quota_definition_url` | Quota definition url | string |  | Quota definition url (inactive) |
| `root_id` | Root ID | string |  | Root ID (inactive) |
| `spaces_url` | Spaces url | string |  | Spaces url (inactive) |
| `time` | Time | glide_date_time |  | Time (inactive) |
| `url` | URL | string |  | URL (inactive) |

### `cmdb_ci_cloud_queue_service` Cloud Queue Service

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_cloud_space` IBM Cloud Space

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `allow_ssh` | Allow ssh | string |  | Allow ssh (inactive) |
| `billing_enabled` | Billing Enabled | string |  | Billing Enabled (inactive) |
| `guid` | Guid | string |  | Guid (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `organization_guid` | Organization guid | string |  | Organization guid (inactive) |
| `url` | URL | string |  | URL (inactive) |

### `cmdb_ci_cloud_system_management_agent` Cloud System Management Agent

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cloud_agent_type` | Cloud Agent Type | choice |  | Cloud Agent Type (inactive) |
| `operating_system_platform` | Operating System Platform | choice |  | Operating System Platform (inactive) |
| `resource_type` | Resource Type | string |  | Resource Type (inactive) |
| `version` | Version | string |  | Version (inactive) |

### `cmdb_ci_cloud_table_service` Cloud Table Service

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_cluster_resource_group` Cluster Resource Group

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster` | Cluster | reference | `cmdb_ci_cluster` | Cluster (inactive) |
| `node` | Node | reference | `cmdb_ci_unix_cluster_node` | Node (inactive) |
| `resource_group_status` | Resource Group Status | string |  | Resource Group Status (inactive) |
| `resource_group_type` | Resource Group Type | string |  | Resource Group Type (inactive) |
| `server` | Server | string |  | Server (inactive) |

### `cmdb_ci_coldfusion_server` Coldfusion Server

Extends [`cmdb_ci_app_server`](../tables/cmdb_ci_app_server.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_comm_hardware` Communication Hardware

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `carrier` | Carrier | reference | [`core_company`](../tables/core_company.md) | Carrier (inactive) |
| `imei` | IMEI | string |  | IMEI (inactive) |
| `meid` | MEID | string |  | MEID (inactive) |
| `phone_number` | Phone Number | ph_number |  | Phone Number (inactive) |

### `cmdb_ci_compute_security_group_rule` Security Group Rule

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `direction` | Direction | string |  | Direction (inactive) |
| `ethertype` | Ethertype | string |  | Ethertype (inactive) |
| `port_range_max` | Port range max | string |  | Port range max (inactive) |
| `port_range_min` | Port range min | string |  | Port range min (inactive) |
| `protocol` | Protocol | string |  | Protocol (inactive) |
| `remote_group_id` | Remote group ID | string |  | Remote group ID (inactive) |

### `cmdb_ci_connect_direct` Connect Direct

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_connection_medium` Connection Medium

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `a_end_connector` | A end connector | string |  | A end connector (inactive) |
| `a_end_termination` | A end termination | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | A end termination (inactive) |
| `length` | Length | decimal |  | Length (inactive) |
| `length_unit` | Length unit | string |  | Length unit (inactive) |
| `z_end_connector` | Z end connector | string |  | Z end connector (inactive) |
| `z_end_termination` | Z end termination | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Z end termination (inactive) |

### `cmdb_ci_connection_service_instance` Connection Service Instance

Extends [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_console_extender` Console Extender

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_consul` Consul

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_container_repository` Container Repository

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cloud_service_account` | Cloud Service Account | reference | [`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Cloud Service Account (inactive) |
| `logical_datacenter` | Logical Datacenter | reference | `cmdb_ci_logical_datacenter` | Logical Datacenter (inactive) |

### `cmdb_ci_container_repository_entry` Container Repository Entry

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_converged_infra` Converged Infrastructure

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_couchbase_bucket` Couchbase Bucket

Extends [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster` | Couchbase Cluster | reference | `cmdb_ci_couchbase_cluster` | Couchbase Cluster (inactive) |

### `cmdb_ci_couchbase_instance` Couchbase Instance

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_custom_application` Custom Application

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `is_internet_facing` | Internet facing | boolean |  | Internet facing (inactive) |

### `cmdb_ci_data_service_instance` Data Service Instance

Extends [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_db_db2_stored_procedure` DB2 Stored Procedure

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `db2_instance` | DB2 Instance | reference | `cmdb_ci_db_db2_instance` | DB2 Instance (inactive) |
| `external_name` | External Name | string |  | External Name (inactive) |
| `origin_of_routine` | Origin of Routine | choice |  | Origin of Routine (inactive) |
| `package_collection_id` | Package Collection ID | string |  | Package Collection ID (inactive) |
| `routine_type` | Routine Type | choice |  | Routine Type (inactive) |
| `routing_program_language` | Routine Programming Language | choice |  | Routine Programming Language (inactive) |
| `specific_name` | Specific Name | string |  | Specific Name (inactive) |

### `cmdb_ci_db_hana_catalog` SAP Hana Catalog

Extends [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_db_ims_area` IMS Area

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ims_database` | IMS Database | reference | `cmdb_ci_db_ims_database` | IMS Database (inactive) |

### `cmdb_ci_db_ims_database` IMS Database

Extends [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ims_db_access_type` | IMS DB Access Type | choice |  | IMS DB Access Type (inactive) |
| `ims_db_type` | IMS DB Type | choice |  | IMS DB Type (inactive) |
| `ims_subsystem` | IMS Subsystem | reference | `cmdb_ci_db_ims_subsystem` | IMS Subsystem (inactive) |

### `cmdb_ci_db_ims_subsystem` IMS Subsystem

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `command_prefix` | Command Prefix | string |  | Command Prefix (inactive) |

### `cmdb_ci_db_informix_catalog` Informix Catalog

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `database` | Data Base | string |  | Data Base (inactive) |

### `cmdb_ci_db_informix_instance` Informix Instance

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_db_instance_size` DB Instance Size

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `db_size` | DB Size(GB) | string |  | DB Size(GB) (inactive) |
| `free_size` | Free Size(GB) | string |  | Free Size(GB) (inactive) |
| `sid` | Sid | string |  | Sid (inactive) |
| `used_size` | Used Size(GB) | string |  | Used Size(GB) (inactive) |

### `cmdb_ci_db_ora_pdb_instance` Oracle PDB Instance

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cdb` | CDB | string |  | CDB (inactive) |
| `cdb_name` | CDB Name | reference | [`cmdb_ci_db_ora_instance`](../tables/cmdb_ci_db_ora_instance.md) | CDB Name (inactive) |
| `oracle_home` | Oracle Home | string |  | Oracle Home (inactive) |
| `sid` | SID | string |  | SID (inactive) |

### `cmdb_ci_db_ora_service` Oracle DB Service

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_deployed_marketplace_product` Deployed Marketplace Product

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `market` | Market | string |  | Market (inactive) |
| `organization_id` | Organization Id | string |  | Organization Id (inactive) |
| `plan_name` | Plan Name | string |  | Plan Name (inactive) |
| `resource_type` | Resource Type | string |  | Resource Type (inactive) |

### `cmdb_ci_deployment_component` Deployment Component

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_dir_policy_server` Policy Server

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `domain` | Domain name | string |  | Domain name |

### `cmdb_ci_dir_site_minder_server` Site Minder

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_directory_ad_forest` AD Forest

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `forest_name` | Forest name | string |  | Forest name |

### `cmdb_ci_directory_ha` HA Proxy

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_directory_iifp` IIFP

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `forest_name` | Forest name | string |  | Forest name |

### `cmdb_ci_directory_server` Directory Server

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `type` | Type | string |  | Type |

### `cmdb_ci_discovered_subnet` Discovered subnet

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cidr` | CIDR | string |  | CIDR (inactive) |
| `netmask` | Netmask | string |  | Netmask (inactive) |
| `network_partition_identifier` | Network partition identifier | string |  | Network partition identifier (inactive) |
| `subnet` | Subnet | reference | `cmdb_ci_ip_network_subnet` | Subnet (inactive) |

### `cmdb_ci_disk_type` Cloud Disk Type

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `default_disk_size_gb` | Default Disk Size (GB) | integer |  | Default Disk Size (GB) (inactive) |
| `valid_disk_size` | Valid Disk Size (GB) | string |  | Valid Disk Size (GB) (inactive) |

### `cmdb_ci_diskshelf_chassis` Disk Shelf Chassis

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `chassis` | Chassis | reference | `cmdb_ci_chassis` | Chassis (inactive) |

### `cmdb_ci_distributed_event_stream` Distributed Event Stream

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `state` | State | string |  | State (inactive) |

### `cmdb_ci_dns_domain_info` DNS Domain Info

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `domain_creation_date` | Domain Creation Date | glide_date_time |  | Domain Creation Date (inactive) |
| `domain_updated_date` | Domain Updated Date | glide_date_time |  | Domain Updated Date (inactive) |
| `registrar` | Registrar | string |  | Registrar (inactive) |
| `registrar_registration_expiration_date` | Registrar Registration Expiration Date | glide_date_time |  | Registrar Registration Expiration Date (inactive) |
| `registry_domain_id` | Registry Domain ID | string |  | Registry Domain ID (inactive) |

### `cmdb_ci_dns_resource_record` DNS Resource Record

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `created_on_date` | Created on Date | glide_date_time |  | Created on Date (inactive) |
| `last_modified_on_date` | Last Modified on Date | glide_date_time |  | Last Modified on Date (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `record_class` | Record class | choice |  | Record class (inactive) |
| `service_provider` | DNS Service Provider | string |  | DNS Service Provider (inactive) |
| `ttl` | Time to live | integer |  | Time to live (inactive) |

### `cmdb_ci_dns_zone` Azure DNS Zone

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `number_of_recordsets` | Number Of RecordSets | string |  | Number Of RecordSets (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `state` | State | choice |  | State (inactive) |

### `cmdb_ci_dynamodb_global_table` DynamoDB Global Table

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `object_id` | Object ID | string |  | Object ID (inactive) |

### `cmdb_ci_dynamodb_table` DynamoDB Table

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cloud_provider` | Cloud Provider | string |  | Cloud Provider (inactive) |
| `creation_date` | Creation Date | string |  | Creation Date (inactive) |
| `encryption` | Encryption | string |  | Encryption (inactive) |
| `global_arn` | Global ARN | string |  | Global ARN (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `point_in_time` | Point In Time | string |  | Point In Time (inactive) |
| `read_autoscaling` | Read Autoscaling | string |  | Read Autoscaling (inactive) |
| `read_max_units` | Read Max Units | string |  | Read Max Units (inactive) |
| `read_min_units` | Read Min Units | string |  | Read Min Units (inactive) |
| `read_units` | Read Units | string |  | Read Units (inactive) |
| `replication_group` | Replication Group | string |  | Replication Group (inactive) |
| `service_name` | Service Name | string |  | Service Name (inactive) |
| `stream_arn` | Stream ARN | string |  | Stream ARN (inactive) |
| `table_size` | Table Size (Bytes) | string |  | Table Size (Bytes) (inactive) |
| `write_autoscaling` | Write Autoscaling | string |  | Write Autoscaling (inactive) |
| `write_max_units` | Write Max Units | string |  | Write Max Units (inactive) |
| `write_min_units` | Write Min Units | string |  | Write Min Units (inactive) |
| `write_units` | Write Units | string |  | Write Units (inactive) |

### `cmdb_ci_edge_appl` Edge Application

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `configuration_version` | Configuration version | string |  | Configuration version (inactive) |

### `cmdb_ci_edge_device` Edge Device

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `edge_role` | Edge Role | string |  | Edge Role (inactive) |
| `edge_type` | Edge Type | string |  | Edge Type (inactive) |
| `host_name` | Host Name | string |  | Host Name (inactive) |
| `software_version` | Software Version | string |  | Software Version (inactive) |

### `cmdb_ci_email_server` Email Server

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `type` | Type | string |  | Type |

### `cmdb_ci_email_server_ent_vault` Enterprise Vault

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `site_id` | Site ID | string |  | Site ID |

### `cmdb_ci_email_server_jes` JES

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `storage` | Storage | string |  | Storage |
| `webmail` | Webmail | string |  | Webmail |

### `cmdb_ci_enclosure` Enclosure

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_equipment_holder` Equipment holder

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `alarmable` | Alarmable | boolean |  | Alarmable (inactive) |
| `rack_units` | Units occupied | integer |  | Units occupied (inactive) |
| `rack_units_available` | Units available | integer |  | Units available (inactive) |
| `rack_units_in_use` | Units in use | integer |  | Units in use (inactive) |
| `slot_orientation` | Orientation | string |  | Orientation (inactive) |
| `unit_position` | Absolute unit position | integer |  | Absolute unit position (inactive) |
| `unit_position_string` | Unit position | string |  | Unit position (inactive) |

### `cmdb_ci_fabric_interconnect` Fabric Interconnect

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_facility_service_instance` Facility Service Instance

Extends [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_fan_module` Fan Shelf

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_filler_component` Filler Component

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### [`cmdb_ci_firewall_device`](../tables/cmdb_ci_firewall_device.md) Firewall Device

Extends [`cmdb_ci_ip_firewall`](../tables/cmdb_ci_ip_firewall.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `app_version` | Application version | string |  | Version of the application package on the device (inferred), not of the operating system. |
| `family` | Family | string |  | Product family of the device. |
| `firewall_manager` | Firewall Manager | reference | [`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md) | Central manager that controls the device. Empty if none is known. |
| `ha_role` | High Availability Role | string |  | Role in a high availability pair: standalone, primary or secondary. |
| `hostname` | Hostname | string |  | Host name of the device. |
| `ipv6_address` | IPv6 address | string |  | IPv6 address of the device. The inherited ip_address normally holds the IPv4 one. |
| `ipv6_default_gateway` | IPV6 default gateway | string |  | Gateway the device uses for IPv6 traffic. |
| `ipv6_link_local_address` | IPv6 link local address | string |  | IPv6 address valid only on the local network segment. |
| `is_connected` | Is connected | boolean |  | True if the device was connected to its manager at the last discovery (inferred). |
| `is_deactivated` | Is deactivated | boolean |  | True if the device has been deactivated. |
| `netmask` | Netmask | string |  | Network mask that belongs to the device address. |
| `platform_family` | Platform family | string |  | Hardware or virtual platform the device belongs to. |
| `uptime` | Uptime | string |  | Time since the last restart, stored as text. |

### `cmdb_ci_firewall_device_group` Firewall Device Group

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `device_count` | Device Count | integer |  | Device Count (inactive) |
| `firewall_manager` | Firewall Manager | reference | [`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md) | Firewall Manager (inactive) |
| `uuid` | UUID | string |  | UUID (inactive) |

### [`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md) Firewall Manager

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `app_release_date` | Application release date | glide_date_time |  | When the installed application package was released. (inactive) |
| `application_version` | Application version | string |  | Version of the application package on the manager. (inactive) |
| `cloud_mode` | Cloud mode | string |  | Cloud operating mode of the manager, as text. (inactive) |
| `cpu` | CPU | string |  | Number of processors, stored as text. (inactive) |
| `default_gateway` | Default gateway | string |  | Gateway of the management interface. (inactive) |
| `family` | Family | string |  | Product family of the manager. (inactive) |
| `host` | Host | string |  | Host name taken from the manager's web address. (inactive) |
| `hostname` | Hostname | string |  | Host name set on the manager itself. (inactive) |
| `ipv6_address` | IPv6 address | string |  | IPv6 address used to manage it. (inactive) |
| `ipv6_default_gateway` | IPV6 default gateway | string |  | IPv6 gateway of the management interface. (inactive) |
| `ipv6_link_local_address` | IPv6 link local address | string |  | IPv6 address valid only on the local network segment. (inactive) |
| `memory` | Memory | string |  | Amount of memory, stored as text. (inactive) |
| `netmask` | Netmask | string |  | Network mask of the management interface. (inactive) |
| `platform_family` | Platform family | string |  | Hardware or virtual platform the manager belongs to. (inactive) |
| `public_ip_address` | Public IP address | string |  | Public address of the management interface. A value can mean it is reachable from outside. (inactive) |
| `software_version` | Software version | string |  | Version of the management software. Use it for patch reports. (inactive) |
| `uptime` | Uptime | string |  | Time since the last restart, stored as text. (inactive) |
| `vm_cpuid` | VM cpu id | string |  | Technical processor identifier when the manager is a virtual machine. (inactive) |
| `vm_uuid` | VM UUID | string |  | Identifier of the virtual machine that runs the manager. (inactive) |

### [`cmdb_ci_firewall_sec_policy`](../tables/cmdb_ci_firewall_sec_policy.md) Firewall Security Policy

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `action` | Action | string |  | What the rule does with matching traffic, such as allow or deny. (inactive) |
| `destination_address` | Destination address | string |  | Addresses the traffic goes to. Text that can hold several values or object names. (inactive) |
| `destination_interface` | Destination interface | string |  | Network interface through which the traffic leaves. (inactive) |
| `destination_zones` | Destination zones | string |  | Security zones the traffic goes to, as text. (inactive) |
| `firewall_manager` | Firewall Manager | reference | [`cmdb_ci_firewall_manager`](../tables/cmdb_ci_firewall_manager.md) | Manager the rule was read from. There is no direct link to a device. (inactive) |
| `first_hit` | First hit | glide_date_time |  | When traffic first matched the rule. Empty can mean never used. (inactive) |
| `hits` | Hits | integer |  | How often traffic matched the rule. Zero marks a candidate for removal. (inactive) |
| `last_audited` | Last audited on | glide_date_time |  | When the rule was last reviewed. Empty means no audit is recorded. (inactive) |
| `last_audited_by` | Last audited by | reference | [`sys_user`](../tables/sys_user.md) | Person who did the last review. (inactive) |
| `last_hit` | Last hit | glide_date_time |  | When traffic last matched the rule. An old date points to an unused rule. (inactive) |
| `ordinal` | Ordinal | integer |  | Position of the rule. Firewalls normally apply the first match, so order matters. (inactive) |
| `policy_enabled` | Policy Enabled | boolean |  | True if the rule is active. Filter on it before you assess exposure. (inactive) |
| `policy_schedule_name` | Policy Schedule | string |  | Name of the time schedule during which the rule applies. (inactive) |
| `policy_tags` | Policy tags | string |  | Labels set on the rule in the firewall tool, as text. (inactive) |
| `source_address` | Source address | string |  | Addresses the traffic comes from. Text that can hold several values or object names. (inactive) |
| `source_applications` | Source applications | string |  | Applications the rule applies to, as text. (inactive) |
| `source_interface` | Source interface | string |  | Network interface through which the traffic enters. (inactive) |
| `source_services` | Source services | string |  | Services or ports the rule applies to, as text. (inactive) |
| `source_zones` | Source zones | string |  | Security zones the traffic comes from, as text. (inactive) |
| `url_categories` | URL categories | string |  | Categories of websites the rule applies to. (inactive) |
| `uuid` | UUID | string |  | Unique identifier of the rule in the firewall tool. (inactive) |

### `cmdb_ci_ftp_server` FTP Server

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_gcp_folder` Google Organization Folder

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `display_name` | Display Name | string |  | Display Name (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `parent_ci` | Parent | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Parent (inactive) |
| `parent_id` | Parent Id | string |  | Parent Id (inactive) |
| `parent_type` | Parent Type | string |  | Parent Type (inactive) |
| `status` | Status | string |  | Status (inactive) |
| `time` | Time | glide_date_time |  | Time (inactive) |

### `cmdb_ci_gcp_project` Google Organization Project

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `discovery_credentials` | Discovery credentials | reference | `discovery_credentials` | Discovery credentials (inactive) |
| `parent_ci` | Parent | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Parent (inactive) |
| `parent_id` | Parent Id | string |  | Parent Id (inactive) |
| `parent_type` | Parent Type | string |  | Parent Type (inactive) |
| `project_id` | Project Id | string |  | Project Id (inactive) |
| `project_number` | Project Number | string |  | Project Number (inactive) |
| `status` | Status | string |  | Status (inactive) |
| `time` | Time | glide_date_time |  | Time (inactive) |

### `cmdb_ci_good` Good

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_gunicorn` Gunicorn

Extends [`cmdb_ci_web_server`](../tables/cmdb_ci_web_server.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_handheld_computing` Handheld Computing Device

Extends [`cmdb_ci_computer`](../tables/cmdb_ci_computer.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `carrier` | Carrier | reference | [`core_company`](../tables/core_company.md) | Carrier (inactive) |
| `iccid` | ICCID | string |  | ICCID (inactive) |
| `imei` | IMEI | string |  | IMEI (inactive) |
| `meid` | MEID | string |  | MEID (inactive) |
| `phone_number` | Phone Number | ph_number |  | Phone Number (inactive) |
| `root_access` | Root Access | boolean |  | Root Access (inactive) |

### `cmdb_ci_hc_device` Healthcare device

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `critical_alarm` | Critical alarm(s) | boolean |  | Critical alarm(s) (inactive) |
| `firmware_version` | Firmware version | string |  | Firmware version (inactive) |

### `cmdb_ci_hmc_server` IBM HMC Server

Extends [`cmdb_ci_server`](../tables/cmdb_ci_server.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `frame_count` | Frame count | string |  | Frame count (inactive) |

### `cmdb_ci_hpe_bladesystem_blade` HPE BladeSystem Blade

Extends [`cmdb_ci_computer`](../tables/cmdb_ci_computer.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `bay_number` | Bay Number | integer |  | Bay Number (inactive) |
| `boot_mode` | Boot Mode | string |  | Boot Mode (inactive) |
| `ilo_federation_capable` | iLO Federation Capable | string |  | iLO Federation Capable (inactive) |
| `management_processor_firmware_version` | Management Processor Firmware Version | string |  | Management Processor Firmware Version (inactive) |
| `management_processor_ip_address` | Management Processor IP Address | string |  | Management Processor IP Address (inactive) |
| `management_processor_mac_address` | Management Processor MAC Address | string |  | Management Processor MAC Address (inactive) |
| `management_processor_name` | Management Processor Name | string |  | Management Processor Name (inactive) |
| `management_processor_type` | Management Processor Type | string |  | Management Processor Type (inactive) |
| `power_management_controller_version` | Power Management Controller Version | string |  | Power Management Controller Version (inactive) |
| `rom_version` | ROM Version | string |  | ROM Version (inactive) |
| `secure_boot_status` | Secure Boot Status | string |  | Secure Boot Status (inactive) |
| `serial_number_logical` | Logical serial number | string |  | Logical serial number (inactive) |
| `system_board_spare_part_number` | System Board Spare Part Number | reference | [`cmdb_hardware_product_model`](../tables/cmdb_hardware_product_model.md) | System Board Spare Part Number (inactive) |
| `uuid` | UUID | string |  | UUID (inactive) |
| `uuid_logical` | Logical UUID | string |  | Logical UUID (inactive) |

### `cmdb_ci_hyper_v_storage` Hyper-V Storage

Extends [`cmdb_ci_virtualization_server`](../tables/cmdb_ci_virtualization_server.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `capacity` | Capacity | integer |  | Capacity (inactive) |
| `description` | Short Description | string |  | Short Description (inactive) |
| `is_a_snapshot` | Is A Snapshot | boolean |  | Is A Snapshot (inactive) |
| `snapshot_of` | Snapshot Of | string |  | Snapshot Of (inactive) |
| `snapshot_time` | Snapshot Time | string |  | Snapshot Time (inactive) |
| `type` | Type | string |  | Type (inactive) |
| `vm_object_id` | VM Object Id | string |  | VM Object Id (inactive) |

### `cmdb_ci_ibm_frame` IBM Frame

Extends [`cmdb_ci_server`](../tables/cmdb_ci_server.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `configurable_sys_mem` | Configurable memory units | string |  | Configurable memory units (inactive) |
| `configurable_sys_proc_units` | Configurable processor units | string |  | Configurable processor units (inactive) |
| `curr_avail_sys_mem` | Current available memory units | string |  | Current available memory units (inactive) |
| `curr_avail_sys_proc_units` | Current available processor units | string |  | Current available processor units (inactive) |
| `installed_sys_mem` | Installed memory units | string |  | Installed memory units (inactive) |
| `installed_sys_proc_units` | Installed processor units | string |  | Installed processor units (inactive) |
| `interactive_feature` | Interactive Feature | string |  | Interactive Feature (inactive) |
| `processor_feature_code` | Processor Feature Code | string |  | Processor Feature Code (inactive) |
| `processor_group` | Processor Group | string |  | Processor Group (inactive) |

### `cmdb_ci_ibm_i_server` IBM i Server

Extends [`cmdb_ci_server`](../tables/cmdb_ci_server.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_ibm_vios_server` IBM viOS Server

Extends [`cmdb_ci_server`](../tables/cmdb_ci_server.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_ibm_ztpf_server` IBM zTPF Server

Extends [`cmdb_ci_server`](../tables/cmdb_ci_server.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_ibm_zvm_server` IBM zVM Server

Extends [`cmdb_ci_virtualization_server`](../tables/cmdb_ci_virtualization_server.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_ibm_zvse_server` IBM zVSE Server

Extends [`cmdb_ci_server`](../tables/cmdb_ci_server.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_iisdirectory` IIS Virtual Directory

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `alias` | Alias | string |  | Alias |
| `application_pool` | Application pool | string |  | Application pool |

### `cmdb_ci_incomplete_ip` Incomplete IP Identified Device

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ip_version` | IP Version | integer |  | IP Version (inactive) |
| `netmask` | Netmask | string |  | Netmask (inactive) |
| `network_partition_identifier` | Network Partition Identifier | string |  | Network Partition Identifier (inactive) |

### `cmdb_ci_inetinfo` Inetinfo service

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_infinibox_link` Infinibox Link

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `last_connection_time` | Last Connection time | glide_date_time |  | Last Connection time (inactive) |
| `link_config_id` | Link GUID | string |  | Link GUID (inactive) |
| `link_mode` | Link mode | string |  | Link mode (inactive) |
| `link_replication_type` | Link Replication Type | string |  | Link Replication Type (inactive) |
| `link_state` | Link State | string |  | Link State (inactive) |
| `local_replica_net_space_id` | Local Replication Network Space ID | string |  | Local Replication Network Space ID (inactive) |
| `local_witness_state` | Local Witness state | string |  | Local Witness state (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `remote_host` | Remote Host | string |  | Remote Host (inactive) |
| `remote_ip` | Remote IP Address | string |  | Remote IP Address (inactive) |
| `remote_link_id` | Remote Link ID | string |  | Remote Link ID (inactive) |
| `remote_serial_number` | Remote Serial number | string |  | Remote Serial number (inactive) |
| `remote_sys_name` | Remote System Name | string |  | Remote System Name (inactive) |
| `remote_version` | Remote Version | string |  | Remote Version (inactive) |
| `resiliency_mode` | Resiliency Mode | string |  | Resiliency Mode (inactive) |
| `witness_address` | Witness Address | string |  | Witness Address (inactive) |

### `cmdb_ci_infra_service_ldap` LDAP Service

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_initiator_group` Initiator Group

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `number_of_initiators` | Number of Initiators | string |  | Number of Initiators (inactive) |
| `number_of_volumes` | Number of Volumes | string |  | Number of Volumes (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |

### `cmdb_ci_instance_scale_set` Instance Scale Set

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `desired_capacity` | Desired Capacity | integer |  | Desired Capacity (inactive) |
| `health_check_type` | Health Check Type | string |  | Health Check Type (inactive) |
| `max_size` | Maximum Size | integer |  | Maximum Size (inactive) |
| `min_size` | Minimum Size | integer |  | Minimum Size (inactive) |
| `state` | State | choice |  | State (inactive) |

### `cmdb_ci_instance_template` Instance template

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_interface_card` Network Interface Card

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `card_type` | Card Type | string |  | Card Type (inactive) |
| `id` | ID | string |  | ID (inactive) |
| `parent_device` | Parent Device | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Parent Device (inactive) |
| `ports_in_use` | Ports in use | integer |  | Ports in use (inactive) |
| `slots` | Slots | integer |  | Slots (inactive) |
| `software_version` | Software Version | string |  | Software Version (inactive) |

### `cmdb_ci_iot` IoT Device

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_ip_pool` Managed IP Pool

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cidr` | CIDR | string |  | CIDR (inactive) |
| `ip_version` | IP Version | integer |  | IP Version (inactive) |
| `managed_network` | Managed Network | reference | `cmdb_ci_managed_network` | Managed Network (inactive) |
| `parent_pool` | Parent Pool | reference | `cmdb_ci_ip_pool` | Parent Pool (inactive) |
| `reported_addresses_in_use` | Reported Addresses In Use | integer |  | Reported Addresses In Use (inactive) |
| `reported_free_addresses` | Reported Free Addresses | integer |  | Reported Free Addresses (inactive) |
| `reported_reserved_addresses` | Reported Reserved Addresses | integer |  | Reported Reserved Addresses (inactive) |

### `cmdb_ci_ip_server` IP Server

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `type` | Type | string |  | Type |

### `cmdb_ci_keyboard_video_mouse_switch` Keyboard Video Mouse Switch

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_kong_lb` Kong Load Balancer

Extends [`cmdb_ci_lb_appl`](../tables/cmdb_ci_lb_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `algorithm` | Algorithm | string |  | Algorithm (inactive) |
| `id` | ID | string |  | ID (inactive) |

### `cmdb_ci_kubernetes_component` Kubernetes Component

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `api_version` | API version | string |  | API version (inactive) |
| `cluster` | Kubernetes Cluster | reference | `cmdb_ci_kubernetes_cluster` | Kubernetes Cluster (inactive) |
| `k8s_uid` | Kubernetes UID | string |  | Kubernetes UID (inactive) |
| `kind` | Kind | string |  | Kind (inactive) |
| `namespace` | Namespace | string |  | Namespace (inactive) |
| `namespace_ref` | Namespace Ref | reference | `cmdb_ci_kubernetes_namespace` | Namespace Ref (inactive) |
| `self_link` | SelfLink | string |  | SelfLink (inactive) |
| `state` | State | string |  | State (inactive) |

### [`cmdb_ci_lb_a10_partition`](../tables/cmdb_ci_lb_a10_partition.md) A10 Load Balancer Partition

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `admin_count` | Admin Count | string |  | Admins assigned to the partition. (inactive) |
| `index` | Index | string |  | Partition id assigned by the admin. (inactive) |
| `l3v` | L3V | string |  | Whether Layer 2/3 virtualization is enabled. (inactive) |
| `max_aflex` | Max Aflex | string |  | Maximum aFleX scripts in the partition. (inactive) |

### [`cmdb_ci_lb_health_service`](../tables/cmdb_ci_lb_health_service.md) Cloud Load Balancer Health Service

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `check_interval_sec` | Interval in seconds | integer |  | Seconds between checks. (inactive) |
| `healthy_threshold` | Healthy threshold | integer |  | Consecutive successes to mark healthy (GCP). (inactive) |
| `max_retries` | Max retries | integer |  | Failed tests before marking down (NSX). (inactive) |
| `monitor_type` | Monitor type protocol | string |  | Protocol, e.g. HTTP, HTTPS, TCP. (inactive) |
| `port` | Port | integer |  | Health-check port (GCP). (inactive) |
| `provisioning_status` | Provisioning status | string |  | Provisioning status reported by the cloud provider. (inactive) |
| `request_path` | Request path | string |  | Path requested by HTTP checks. (inactive) |
| `timeout_sec` | Timeout in seconds | integer |  | Seconds to wait for a response. (inactive) |
| `unhealthy_threshold` | Unhealthy threshold | integer |  | Consecutive failures to mark unhealthy (GCP). (inactive) |
| `object_id` | Object ID | string |  | Platform-assigned unique id of the health monitor, written by the cloud, NSX or Avi load-balancer discovery patterns. Use it to match records back to the source system. |

### `cmdb_ci_logical_composite` Logical Composite

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_lpar_instance` IBM LPAR Instance

Extends [`cmdb_ci_vm_instance`](../tables/cmdb_ci_vm_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `curr_mem` | Current Memory | string |  | Current Memory (inactive) |
| `curr_min_proc_units` | Current Min Proc Units | string |  | Current Min Proc Units (inactive) |
| `frame_parent` | Frame Name | reference | `cmdb_ci_ibm_frame` | Frame Name (inactive) |
| `frame_serial_number` | Frame Serial Number | string |  | Frame Serial Number (inactive) |
| `high_watermark_vcpu` | High Watermark VCPU | string |  | High Watermark VCPU (inactive) |
| `is_vio` | Is VIO | boolean |  | Is VIO (inactive) |
| `run_mem` | Running Memory | string |  | Running Memory (inactive) |
| `run_proc_units` | Running Proc Units | string |  | Running Proc Units (inactive) |
| `vio_servers` | VIO Servers | string |  | VIO Servers (inactive) |

### `cmdb_ci_lpar_resource` LPAR Resource

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `active_cpus_in_pool` | Active CPUs in Pool | string |  | Active CPUs in Pool (inactive) |
| `active_physical_cpus` | Active Physical CPUs in system | string |  | Active Physical CPUs in system (inactive) |
| `capacity_increment` | Capacity Increment | string |  | Capacity Increment (inactive) |
| `desired_capacity` | Desired Capacity | string |  | Desired Capacity (inactive) |
| `desired_memory` | Desired Memory | string |  | Desired Memory (inactive) |
| `desired_variable_capacity_weight` | Desired Variable Capacity Weight | string |  | Desired Variable Capacity Weight (inactive) |
| `desired_virtual_cpus` | Desired Virtual CPUs | string |  | Desired Virtual CPUs (inactive) |
| `entitled_capacity` | Entitled Capacity | string |  | Entitled Capacity (inactive) |
| `entitled_capacity_of_pool` | Entitled Capacity of Pool | string |  | Entitled Capacity of Pool (inactive) |
| `high_watermark_vcpu` | High Watermark VCPU | string |  | High Watermark VCPU (inactive) |
| `maximum_capacity` | Maximum Capacity | string |  | Maximum Capacity (inactive) |
| `maximum_capacity_of_pool` | Maximum Capacity of Pool | string |  | Maximum Capacity of Pool (inactive) |
| `maximum_memory` | Maximum Memory | string |  | Maximum Memory (inactive) |
| `maximum_physical_cpus` | Maximum Physical CPUs in system | string |  | Maximum Physical CPUs in system (inactive) |
| `maximum_virtual_cpus` | Maximum Virtual CPUs | string |  | Maximum Virtual CPUs (inactive) |
| `minimum_capacity` | Minimum Capacity | string |  | Minimum Capacity (inactive) |
| `minimum_memory` | Minimum Memory | string |  | Minimum Memory (inactive) |
| `minimum_virtual_cpus` | Minimum Virtual CPUs | string |  | Minimum Virtual CPUs (inactive) |
| `mode` | Mode | string |  | Mode (inactive) |
| `node_name` | Node name | reference | `cmdb_ci_lpar_instance` | Node name (inactive) |
| `online_memory` | Online Memory | string |  | Online Memory (inactive) |
| `online_virtual_cpus` | Online Virtual CPUs | string |  | Online Virtual CPUs (inactive) |
| `partition_group_id` | Partition Group-ID | string |  | Partition Group-ID (inactive) |
| `partition_name` | Partition Name | string |  | Partition Name (inactive) |
| `partition_number` | Partition Number | string |  | Partition Number (inactive) |
| `physical_cpu_percentage` | Physical CPU Percentage | string |  | Physical CPU Percentage (inactive) |
| `shared_physical_cpus_in_system` | Shared Physical CPUs in system | string |  | Shared Physical CPUs in system (inactive) |
| `shared_pool_id` | Shared Pool ID | string |  | Shared Pool ID (inactive) |
| `type` | Type | string |  | Type (inactive) |
| `unallocated_capacity` | Unallocated Capacity | string |  | Unallocated Capacity (inactive) |
| `unallocated_weight` | Unallocated Weight | string |  | Unallocated Weight (inactive) |
| `variable_capacity_weight` | Variable Capacity Weight | string |  | Variable Capacity Weight (inactive) |

### `cmdb_ci_managed_network` Managed Network

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `contained_by_ci` | Contained by CI | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Contained by CI (inactive) |

### `cmdb_ci_mongo_database` Mongo Database

Extends [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `database_name` | Database Name | string |  | Database Name (inactive) |

### `cmdb_ci_monitoring_unit` Monitoring Unit Shelf

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `radio_type` | Radio Type | choice |  | Radio Type (inactive) |

### `cmdb_ci_multi_service_network_router` Multi Service Network Router

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_multimedia_production_equipment` Multimedia Production Equipment

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `clockwork_ref` | Clockwork reference | string |  | Clockwork reference (inactive) |
| `virtual` | Is Virtual | boolean |  | Is Virtual (inactive) |

### `cmdb_ci_multiservice_network_manager` Multi Service Network Manager

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ha_mode` | High Availability Mode | string |  | High Availability Mode (inactive) |
| `platform_type` | Platform Type | string |  | Platform Type (inactive) |
| `time_zone` | Time Zone | string |  | Time Zone (inactive) |
| `virtual` | Is Virtual | boolean |  | Is Virtual (inactive) |

### `cmdb_ci_network_circuit` Network Circuit

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `a_end_ctp` | aEndCTP | string |  | aEndCTP (inactive) |
| `a_end_port_logical_name` | aEndPort Logical Name | string |  | aEndPort Logical Name (inactive) |
| `a_end_ptp` | aEndPTP | string |  | aEndPTP (inactive) |
| `access_type` | Access Type | string |  | Access Type (inactive) |
| `bandwidth_downstream` | Bandwidth - Downstream | string |  | Bandwidth - Downstream (inactive) |
| `bandwidth_upstream` | Bandwidth - Upstream | string |  | Bandwidth - Upstream (inactive) |
| `inner_vlan` | Inner VLAN  | string |  | Inner VLAN  (inactive) |
| `ip_addressing_type` | IP Addressing type | string |  | IP Addressing type (inactive) |
| `network_type` | Network Type | string |  | Network Type (inactive) |
| `outer_vlan` | Outer VLAN | string |  | Outer VLAN (inactive) |
| `product_type` | Product Type | string |  | Product Type (inactive) |
| `resilience` | Resilience | boolean |  | Resilience (inactive) |
| `service_instance_identifier` | Service Instance Identifier | string |  | Service Instance Identifier (inactive) |
| `vlan_id` | VLAN_ID | string |  | VLAN_ID (inactive) |
| `z_end_ctp` | zEndCTP | string |  | zEndCTP (inactive) |
| `z_end_port_logical_name` | zEndPort Logical Name | string |  | zEndPort Logical Name (inactive) |
| `z_end_ptp` | zEndPTP | string |  | zEndPTP (inactive) |

### `cmdb_ci_network_function_application` Network Function Application

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_network_link` Network Link

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `length` | Length | string |  | Length (inactive) |
| `link_type` | Link Type | reference | `cmdb_ci_telecom_type` | Link Type (inactive) |
| `maximum_length` | Maximum length | string |  | Maximum length (inactive) |
| `path` | Path | string |  | Path (inactive) |
| `wireless` | Wireless | boolean |  | Wireless (inactive) |

### `cmdb_ci_network_monitoring` Network Monitoring

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_network_node` Network Node

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `area_serviced` | Area serviced | string |  | Area serviced (inactive) |
| `composite` | Composite | boolean |  | Composite (inactive) |
| `managed` | Managed | boolean |  | Managed (inactive) |
| `management_type` | Management Type | string |  | Management Type (inactive) |
| `node_type` | Node Type | reference | `cmdb_ci_telecom_type` | Node Type (inactive) |

### `cmdb_ci_network_security_equipment` Network Security Equipment

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_network_service_instance` Network Service Instance

Extends [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_network_testing_unit` Network Testing Unit

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_ni_telco_equipment` Telco equipment

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### [`cmdb_ci_nsx_lb`](../tables/cmdb_ci_nsx_lb.md) NSX Load Balancer

Extends [`cmdb_ci_lb`](../tables/cmdb_ci_lb.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_nsx_resource` NSX Resource

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster` | Cluster | reference | `cmdb_ci_cluster` | Cluster (inactive) |

### `cmdb_ci_nutanix_cluster` Nutanix Cluster

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `block_serial_numbers` | Block Serial Numbers | string |  | Block Serial Numbers (inactive) |
| `cluster_id` | Cluster ID | string |  | Cluster ID (inactive) |
| `external_subnet` | External Subnet | string |  | External Subnet (inactive) |
| `full_version` | Full Version | string |  | Full Version (inactive) |
| `hypervisor_types` | Hypervisor Types | string |  | Hypervisor Types (inactive) |
| `internal_subnet` | Internal Subnet | string |  | Internal Subnet (inactive) |
| `ncc_version` | NCC Version | string |  | NCC Version (inactive) |
| `ntp_servers` | NTP Servers | string |  | NTP Servers (inactive) |
| `num_nodes` | Number of Nodes | string |  | Number of Nodes (inactive) |
| `timezone` | Timezone | string |  | Timezone (inactive) |
| `version` | Version | string |  | Version (inactive) |

### `cmdb_ci_nutanix_controller_vm` Nutanix Controller VM

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `hypervisor_type` | Hypervisor Type | string |  | Hypervisor Type (inactive) |
| `memory` | Memory (MB) | string |  | Memory (MB) (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `state` | State | string |  | State (inactive) |
| `vm_id` | VM ID | string |  | VM ID (inactive) |

### `cmdb_ci_nutanix_host` Nutanix Host

Extends [`cmdb_ci_virtualization_server`](../tables/cmdb_ci_virtualization_server.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `block_serial_number` | Block Serial Number | string |  | Block Serial Number (inactive) |
| `hypervisor_types` | Hypervisor Types | string |  | Hypervisor Types (inactive) |

### `cmdb_ci_nutanix_prism_central` Nutanix Prism Central

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_nutanix_vm_instance` Nutanix Virtual Machine Instance

Extends [`cmdb_ci_vm_instance`](../tables/cmdb_ci_vm_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster_id` | Cluster ID | string |  | Cluster ID (inactive) |
| `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Cluster Name (inactive) |
| `effective_sla_domain` | Effective SLA domain | string |  | Effective SLA domain (inactive) |
| `effective_sla_domain_name` | Effective SLA domain name | reference | [`cmdb_ci_rubrik_sla_domain`](../tables/cmdb_ci_rubrik_sla_domain.md) | Effective SLA domain name (inactive) |
| `os_type` | OS type | string |  | OS type (inactive) |
| `vm_cluster_id` | VM Cluster ID | string |  | VM Cluster ID (inactive) |
| `vm_cluster_name` | VM Cluster name | string |  | VM Cluster name (inactive) |

### `cmdb_ci_oe` Operational Equipment

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_openstack_object` OpenStack Object

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_operational_process_service_instance` Operational Process Service Instance

Extends [`cmdb_ci_service_auto`](../tables/cmdb_ci_service_auto.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_oracle_asm` Automatic Storage Management

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_oracle_bi_presentation_service` Oracle BI Presentation Service

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_oracle_bi_scheduler` Oracle BI Scheduler

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_oracle_bi_server` Oracle BI Server

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_oracle_database` Oracle Database

Extends [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster` | Cluster | string |  | Cluster (inactive) |
| `node` | Node | string |  | Node (inactive) |
| `type` | Type | string |  | Type (inactive) |

### `cmdb_ci_oracle_enqueue_monitor` Oracle Enqueue Monitor

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_oracle_management_agent` Oracle Management Agent

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_ot` Operational Technology (OT)

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `firmware_version` | Firmware version | string |  | Firmware version (inactive) |
| `hardware_version` | Hardware version | string |  | Hardware version (inactive) |
| `virtual` | Is Virtual | boolean |  | Is Virtual (inactive) |

### `cmdb_ci_pcf_component` CloudFoundry Component

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `organization` | Organization | string |  | Organization (inactive) |
| `pcf_guid` | CloudFoundry UID | string |  | CloudFoundry UID (inactive) |
| `url` | Url | string |  | Url (inactive) |

### `cmdb_ci_policy_group` Policy Group

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `policy_count` | Policy Count | integer |  | Policy Count (inactive) |
| `policy_last_modified` | Policy Last Modified | glide_date_time |  | Policy Last Modified (inactive) |
| `uuid` | UUID | string |  | UUID (inactive) |

### `cmdb_ci_postgresql_schema` PostgreSQL Schema

Extends [`cmdb_ci_db_catalog`](../tables/cmdb_ci_db_catalog.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_processing_unit` Processing Unit

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_processor_pool` IBM HMC Processor pool

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cpu_core_count` | CPU Core count | string |  | CPU Core count (inactive) |
| `frame_name` | Frame name | string |  | Frame name (inactive) |
| `lpar_ids` | LPAR IDs | string |  | LPAR IDs (inactive) |
| `lpar_names` | LPAR names | string |  | LPAR names (inactive) |
| `memory_count` | Memory count | string |  | Memory count (inactive) |
| `pool_id` | Pool ID | string |  | Pool ID (inactive) |
| `unassigned_cores` | Unassigned cores | string |  | Unassigned cores (inactive) |
| `unassigned_memory` | Unassigned memory | string |  | Unassigned memory (inactive) |

### `cmdb_ci_protocol_converter` Protocol Converter

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_provider_device` Provider Device

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `provider_edge_identifier` | Provider Edge Identifier | string |  | Provider Edge Identifier (inactive) |

### `cmdb_ci_provider_dns_zone` DNS Zone

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `currency` | Currency | string |  | Currency (inactive) |
| `frequency` | Frequency | string |  | Frequency (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `parent_zone` | Parent Zone | reference | `cmdb_ci_provider_dns_zone` | Parent Zone (inactive) |
| `price` | Price | currency |  | Price (inactive) |

### `cmdb_ci_rack_rail` Rack Rail

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_rhv_manager` RHV Manager

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `product_name` | Product Name | string |  | Product Name (inactive) |
| `url` | URL | url |  | URL (inactive) |

### `cmdb_ci_rhv_object` RHV Object

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `href_id` | Href ID | string |  | Href ID (inactive) |
| `manager_id` | Manager ID | reference | `cmdb_ci_rhv_manager` | Manager ID (inactive) |
| `url` | URL | url |  | URL (inactive) |

### `cmdb_ci_rhv_server` RHV Server

Extends [`cmdb_ci_virtualization_server`](../tables/cmdb_ci_virtualization_server.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `url` | URL | url |  | URL (inactive) |

### `cmdb_ci_rhv_vm_instance` RHV Virtual Machine Instance

Extends [`cmdb_ci_vm_instance`](../tables/cmdb_ci_vm_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cpu_architecture` | CPU Architecture | string |  | CPU Architecture (inactive) |
| `delete_protected` | Delete Protected | boolean |  | Delete Protected (inactive) |
| `ha_priority` | HA Priority | integer |  | HA Priority (inactive) |
| `high_availability` | High Availability | boolean |  | High Availability (inactive) |
| `ksm` | KSM | boolean |  | KSM (inactive) |
| `memory_policy_guaranteed` | Memory Guarantee (MB) | integer |  | Memory Guarantee (MB) (inactive) |
| `memory_policy_max` | Memory MAX | integer |  | Memory MAX (inactive) |
| `mgmt_url` | Management URL | url |  | Management URL (inactive) |
| `multi_queues` | Multi Queues | boolean |  | Multi Queues (inactive) |
| `placement_policy` | Placement Policy | string |  | Placement Policy (inactive) |
| `rhv_type` | RHV Type | string |  | RHV Type (inactive) |
| `run_once` | Run Once | boolean |  | Run Once (inactive) |
| `start_time` | Start Time | string |  | Start Time (inactive) |
| `stateless` | Stateless | boolean |  | Stateless (inactive) |
| `stop_time` | Stop Time | string |  | Stop Time (inactive) |
| `storage_error_resume_behaviour` | On Storage Error | string |  | On Storage Error (inactive) |
| `threads` | Threads | integer |  | Threads (inactive) |
| `time_zone` | Time Zone | string |  | Time Zone (inactive) |
| `usb` | USB | boolean |  | USB (inactive) |

### [`cmdb_ci_rubrik_db_ora_rac`](../tables/cmdb_ci_rubrik_db_ora_rac.md) Rubrik Oracle RAC

Extends [`cmdb_ci_db_instance`](../tables/cmdb_ci_db_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik backup cluster, as text (Rubrik meaning inferred from the sibling cluster_name reference). (inactive) |
| `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik backup cluster that this record belongs to. Despite the name it is a reference, not text. (inactive) |
| `db_count` | DB count | integer |  | Number of databases on the RAC. (inactive) |
| `node_count` | Node count | integer |  | Number of nodes in the RAC. (inactive) |
| `object_id` | Object ID | string |  | Identifier of the object in the source backup system (inferred). (inactive) |
| `state` | State | string |  | State of the RAC as text (inferred: as reported by the source system). (inactive) |

### `cmdb_ci_rubrik_fileset_template` Rubrik Fileset Template

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster_id` | Cluster ID | string |  | Cluster ID (inactive) |
| `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Cluster Name (inactive) |
| `host_count` | Host count | integer |  | Host count (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `os_type` | OS type | string |  | OS type (inactive) |
| `share_count` | Share count | integer |  | Share count (inactive) |
| `share_type` | Share type | string |  | Share type (inactive) |

### [`cmdb_ci_rubrik_sla_domain`](../tables/cmdb_ci_rubrik_sla_domain.md) Rubrik SLA Domain

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cluster_id` | Cluster ID | string |  | Identifier of the Rubrik backup cluster, as text (Rubrik meaning inferred from the sibling cluster_name reference). (inactive) |
| `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Rubrik backup cluster that this record belongs to. Despite the name it is a reference, not text. (inactive) |
| `max_local_retention_limit` | Max Local Retention limit | integer |  | Upper limit for keeping backups locally; the unit is not stated. (inactive) |
| `object_id` | Object ID | string |  | Identifier of the object in the source backup system (inferred). (inactive) |

### `cmdb_ci_rubrik_vm_instance` Rubrik Virtual Machine Instance

Extends [`cmdb_ci_vm_instance`](../tables/cmdb_ci_vm_instance.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `account_id` | Account ID | string |  | Account ID (inactive) |
| `account_name` | Account name | string |  | Account name (inactive) |
| `cluster_id` | Cluster ID | string |  | Cluster ID (inactive) |
| `cluster_name` | Cluster Name | reference | `cmdb_ci_rubrik_cluster` | Cluster Name (inactive) |
| `effective_sla_domain` | Effective SLA domain | string |  | Effective SLA domain (inactive) |
| `effective_sla_domain_name` | Effective SLA domain name | reference | [`cmdb_ci_rubrik_sla_domain`](../tables/cmdb_ci_rubrik_sla_domain.md) | Effective SLA domain name (inactive) |
| `instance_id` | Instance ID | string |  | Instance ID (inactive) |
| `instance_name` | Instance name | string |  | Instance name (inactive) |
| `instance_type` | Instance type | string |  | Instance type (inactive) |
| `region` | Region | string |  | Region (inactive) |

### `cmdb_ci_sap_abap_software_component` SAP ABAP Software Component

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `latest_patch` | Latest patch | string |  | Latest patch (inactive) |
| `modifiable` | Modifiable | string |  | Modifiable (inactive) |
| `patch_implementation_date` | Patch implementation date | date |  | Patch implementation date (inactive) |
| `patch_level` | Patch level | integer |  | Patch level (inactive) |
| `release` | Release | string |  | Release (inactive) |
| `sap_system` | SAP system | reference | `cmdb_ci_sap_sid` | SAP system (inactive) |
| `type` | Type | string |  | Type (inactive) |

### `cmdb_ci_sap_client` SAP Client

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `change_date` | Change date | date |  | Change date (inactive) |
| `changes_and_transports_for_client_specific_objects` | Changes and transports for client specific objects | string |  | Changes and transports for client specific objects (inactive) |
| `client` | Client | string |  | Client (inactive) |
| `client_location` | Client location | string |  | Client location (inactive) |
| `client_role` | Client role | string |  | Client role (inactive) |
| `last_changed_by` | Last changed by | string |  | Last changed by (inactive) |
| `logical_system` | Logical system | string |  | Logical system (inactive) |
| `maintenance_authorization_for_objects_in_all_clients` | Maintenance authorization for objects in all clients | string |  | Maintenance authorization for objects in all clients (inactive) |
| `sap_system` | SAP system | reference | `cmdb_ci_sap_sid` | SAP system (inactive) |
| `standard_currency` | Standard currency | string |  | Standard currency (inactive) |

### `cmdb_ci_sap_j2ee_software_component` SAP J2EE Software Component

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `applied` | Applied | date |  | Applied (inactive) |
| `component_location` | Component location | string |  | Component location (inactive) |
| `sap_system` | SAP System | reference | `cmdb_ci_sap_sid` | SAP System (inactive) |
| `version` | Version | string |  | Version (inactive) |

### `cmdb_ci_sap_namespace` SAP Namespace

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `modifiable` | Modifiable | string |  | Modifiable (inactive) |
| `prefix` | Prefix | string |  | Prefix (inactive) |
| `sap_system` | SAP system | reference | `cmdb_ci_sap_sid` | SAP system (inactive) |

### `cmdb_ci_sap_note` SAP Note

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `component` | Component | string |  | Component (inactive) |
| `note_language` | Note language | string |  | Note language (inactive) |
| `note_number` | Note number | string |  | Note number (inactive) |
| `note_version` | Note version | string |  | Note version (inactive) |

### `cmdb_ci_sap_note_implementation` SAP Note Implementation

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `implementation_date` | Implementation date | date |  | Implementation date (inactive) |
| `implementation_status` | Implementation status | string |  | Implementation status (inactive) |
| `implementation_user` | Implementation user | string |  | Implementation user (inactive) |
| `note_number` | Note number | string |  | Note number (inactive) |
| `note_version` | Note version | string |  | Note version (inactive) |
| `sap_note` | SAP note | reference | `cmdb_ci_sap_note` | SAP note (inactive) |
| `sap_system` | SAP system | reference | `cmdb_ci_sap_sid` | SAP system (inactive) |

### `cmdb_ci_sap_sid` SAP SID

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `sap_patch_info` | Patch Level Info | string |  | Patch Level Info (inactive) |

### [`cmdb_ci_sdlc_component`](../tables/cmdb_ci_sdlc_component.md) SDLC Component

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `type` | SDLC type | choice |  | Whether the component is application code or infrastructure. (inactive) |

### `cmdb_ci_sdwan_edge` SDWAN Edge

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `contact_information` | Contact Information | string |  | Contact Information (inactive) |
| `controller_1` | Controller 1 | reference | `cmdb_ci_sdwan_controller` | Controller 1 (inactive) |
| `controller_2` | Controller 2 | reference | `cmdb_ci_sdwan_controller` | Controller 2 (inactive) |
| `cpe_type` | CPE Type | boolean |  | CPE Type (inactive) |
| `device_groups` | Device Groups | integer |  | Device Groups (inactive) |
| `installed_date` | Installed Date | glide_date_time |  | Installed Date (inactive) |
| `last_reachable_time` | Last Reachable Time | glide_date_time |  | Last Reachable Time (inactive) |
| `operating_system` | Operating System | string |  | Operating System (inactive) |
| `site_id` | Site ID | string |  | Site ID (inactive) |

### `cmdb_ci_sdwan_port` SDWAN Port

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `ipv6_address` | IPv6 Address | string |  | IPv6 Address (inactive) |
| `port_type` | Port Type | string |  | Port Type (inactive) |
| `speed` | Speed | string |  | Speed (inactive) |
| `tcp_mss_adjust` | TCP MSS Adjust | integer |  | TCP MSS Adjust (inactive) |
| `vpn` | VPN | integer |  | VPN (inactive) |
| `wan_circuit_id` | WAN Circuit ID | string |  | WAN Circuit ID (inactive) |

### `cmdb_ci_serverless_hardware` Serverless Hardware

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `cloud_vendor` | Cloud Vendor | string |  | Cloud Vendor (inactive) |
| `cpu_core_count` | CPU core count | integer |  | CPU core count (inactive) |
| `cpu_core_thread` | CPU core thread | integer |  | CPU core thread (inactive) |
| `cpu_count` | CPU count | integer |  | CPU count (inactive) |
| `host_type` | Host Type | string |  | Host Type (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |

### `cmdb_ci_sim_card` SIM Card

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `mobile_number` | Mobile Number | string |  | Mobile Number (inactive) |
| `sim_number` | SIM Number | string |  | SIM Number (inactive) |
| `sim_status` | SIM Status | string |  | SIM Status (inactive) |
| `sim_type` | SIM Type | string |  | SIM Type (inactive) |

### `cmdb_ci_site` Site

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `level_number` | Level number | string |  | Level number (inactive) |
| `level_type` | Level type | string |  | Level type (inactive) |
| `site_identifier` | Site identifier | string |  | Site identifier (inactive) |
| `subunit_number` | Subunit number | string |  | Subunit number (inactive) |
| `subunit_type` | Subunit type | string |  | Subunit type (inactive) |

### `cmdb_ci_storage_cg` Storage Consistency Group

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `created_time` | Time Created | glide_date_time |  | Time Created (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `type` | Type | string |  | Type (inactive) |
| `updated_time` | Time Updated | glide_date_time |  | Time Updated (inactive) |

### `cmdb_ci_storage_enclosure` Storage Enclosure

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `drives_count` | Drives Count | integer |  | Drives Count (inactive) |
| `firmware` | Firmware | string |  | Firmware (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `state` | State | string |  | State (inactive) |

### `cmdb_ci_storage_processor_pure` Pure Storage Processor

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `device_id` | Device ID | string |  | Device ID (inactive) |
| `model` | Model | string |  | Model (inactive) |
| `serial` | Serial | string |  | Serial (inactive) |
| `slot` | Slot | string |  | Slot (inactive) |
| `status` | Status | string |  | Status (inactive) |
| `type` | Type | string |  | Type (inactive) |

### `cmdb_ci_storage_replica` Storage Replica

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `entity_id` | Entity ID | string |  | Entity ID (inactive) |
| `entity_name` | Entity Name | string |  | Entity Name (inactive) |
| `entity_type` | Entity Type | string |  | Entity Type (inactive) |
| `link_id` | Link ID | string |  | Link ID (inactive) |
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `remote_entity_id` | Remote Entity ID | string |  | Remote Entity ID (inactive) |
| `remote_entity_name` | Remote Entity Name | string |  | Remote Entity Name (inactive) |
| `replica_role` | Replica Role | string |  | Replica Role (inactive) |
| `replica_state` | Replica State | string |  | Replica State (inactive) |
| `replication_type` | Replication Type | string |  | Replication Type (inactive) |
| `sync_state` | Synchronization State | string |  | Synchronization State (inactive) |

### `cmdb_ci_sun_dir_proxy_server` Sun Directory Proxy Server

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_sun_ldap_dir_server` Sun LDAP Server

Extends [`cmdb_ci_infra_service`](../tables/cmdb_ci_infra_service.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `instance` | Instance Name | string |  | Instance Name |

### `cmdb_ci_topology` Topology

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_transport` Transport Type

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_unclassed_hardware` Unclassed Hardware

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_universal_customer_premises_equipment` Universal Customer Premises Equipment (uCPE)

Extends [`cmdb_ci_netgear`](../tables/cmdb_ci_netgear.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_unmatched_api_endpoint` Unmatched API Endpoint

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `authorization` | Authorization | string |  | Authorization (inactive) |
| `id` | ID | string |  | ID (inactive) |
| `internet_facing` | Internet Facing | boolean |  | Internet Facing (inactive) |
| `method` | Method | string |  | Method (inactive) |
| `protocol` | Protocol | string |  | Protocol (inactive) |
| `request_data_types` | Request Data Types | string |  | Request Data Types (inactive) |
| `response_data_types` | Response Data Types | string |  | Response Data Types (inactive) |
| `url` | URL | string |  | URL (inactive) |

### `cmdb_ci_veritas_replicator` Veritas Replicator

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_virtual_routing_forwarding` Virtual Routing and Forwarding (VRF)

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `configuration_item` | Configuration Item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | Configuration Item (inactive) |
| `display_name` | Display Name | string |  | Display Name (inactive) |
| `vrf_id` | Vrf Id | string |  | Vrf Id (inactive) |

### `cmdb_ci_vms_appl` Video Management System

Extends [`cmdb_ci_appl`](../tables/cmdb_ci_appl.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `credential` | Credential | reference | `sys_alias` | Credential (inactive) |
| `site` | Site (Deprecated) | reference | `cmdb_ci_site` | Site (Deprecated) (inactive) |
| `url` | URL | string |  | URL (inactive) |
| `vms_vendor` | VMS Vendor | string |  | VMS Vendor (inactive) |

### `cmdb_ci_vnet_peering` Virtual Network Peering

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `object_id` | Object ID | string |  | Object ID (inactive) |
| `state` | State | choice |  | State (inactive) |
| `use_remotegateways` | Use Remote Gateways | string |  | Use Remote Gateways (inactive) |

### `cmdb_ci_vpc_gateway_connection` Virtual Network Gateway Connection

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `connection_status` | Connection Status | string |  | Connection Status (inactive) |
| `connection_type` | Connection Type | string |  | Connection Type (inactive) |
| `protocol` | Protocol | string |  | Protocol (inactive) |
| `state` | State | choice |  | State (inactive) |

### `cmdb_ci_web_acl` Web ACL

Extends [`cmdb_ci_vm_object`](../tables/cmdb_ci_vm_object.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `default_action` | Default Action | choice |  | Default Action (inactive) |

### `cmdb_ci_wire_manager` Wire Manager

Extends [`cmdb_ci_hardware`](../tables/cmdb_ci_hardware.md). Inherited columns are not repeated here.

_No own columns were in the export's scope._

### `cmdb_ci_wireless_sector` Wireless Sector

Extends [`cmdb_ci`](../tables/cmdb_ci.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `antenna_face` | Antenna Face | string |  | Antenna Face (inactive) |
| `carrier_number` | Carrier Number | string |  | Carrier Number (inactive) |
| `eutran_cell_global_identifier` | E-Utran Cell Global Identifier (ECGI) | string |  | E-Utran Cell Global Identifier (ECGI) (inactive) |
| `radio_band` | Radio Band | reference | `cmn_radio_band` | Radio Band (inactive) |
| `transmission_technology` | Transmission Technology | string |  | Transmission Technology (inactive) |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
