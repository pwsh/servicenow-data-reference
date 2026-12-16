---
plugin: cloud-discovery-workspace
title: "Cloud Discovery Workspace"
plugin_id: "sn_cloud_ops_ws"
kind: store_app
labels: ["Cloud Discovery Workspace", "Performance Analytics Content Pack for Cloud Resources"]
export: instance-hr
release: brazil
doc_type: plugin-catalog
part: 1
parts: 1
---

# Cloud Discovery Workspace: all tables

Every table of this plugin's packages, from a `--prefix` export of a Brazil developer instance (`sources/plugins/inventory.json`, `app_tables`). Own columns exclude inherited ones. Overview: [cloud-discovery-workspace.md](cloud-discovery-workspace.md).

## Cloud Discovery Workspace

44 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_cloud_operation_next_cloud_discovery_run` | Next Cloud Discovery Run |  | 9 | `schedule`→`discovery_schedule` | Next planned run of each cloud discovery. |
| `sn_cow_aws_k8s_cluster_analytics` | AWS Kubernetes Cluster Analytics | `sn_cow_k8s_cluster_analytics` | 0 |  |  |
| `sn_cow_aws_k8s_doc_container_analytics` | AWS Kubernetes Docker Container Analytics | `sn_cow_k8s_doc_container_analytics` | 0 |  |  |
| `sn_cow_aws_k8s_doc_img_analytics` | AWS Kubernetes Docker Image Analytics | `sn_cow_k8s_doc_img_analytics` | 0 |  |  |
| `sn_cow_aws_k8s_ingress_analytics` | AWS Kubernetes Ingress Analytics | `sn_cow_k8s_ingress_analytics` | 0 |  |  |
| `sn_cow_aws_k8s_namespace_analytics` | AWS Kubernetes Namespace Analytics | `sn_cow_k8s_namespace_analytics` | 0 |  |  |
| `sn_cow_aws_k8s_node_analytics` | AWS Kubernetes Node Analytics | `sn_cow_k8s_node_analytics` | 0 |  |  |
| `sn_cow_aws_k8s_pod_analytics` | AWS Kubernetes Pod Analytics | `sn_cow_k8s_pod_analytics` | 0 |  |  |
| `sn_cow_aws_k8s_service_analytics` | AWS Kubernetes Service Analytics | `sn_cow_k8s_service_analytics` | 0 |  |  |
| `sn_cow_aws_k8s_volume_analytics` | AWS Kubernetes Volume Analytics | `sn_cow_k8s_volume_analytics` | 0 |  |  |
| `sn_cow_aws_k8s_workload_analytics` | AWS Kubernetes Workload Analytics | `sn_cow_k8s_workload_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_cluster_analytics` | Azure Kubernetes Cluster Analytics | `sn_cow_k8s_cluster_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_doc_container_analytics` | Azure Kubernetes Docker Container Analytics | `sn_cow_k8s_doc_container_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_doc_img_analytics` | Azure Kubernetes Docker Image Analytics | `sn_cow_k8s_doc_img_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_ingress_analytics` | Azure Kubernetes Ingress Analytics | `sn_cow_k8s_ingress_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_namespace_analytics` | Azure Kubernetes Namespace Analytics | `sn_cow_k8s_namespace_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_node_analytics` | Azure Kubernetes Node Analytics | `sn_cow_k8s_node_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_pod_analytics` | Azure Kubernetes Pod Analytics | `sn_cow_k8s_pod_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_service_analytics` | Azure Kubernetes Service Analytics | `sn_cow_k8s_service_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_volume_analytics` | Azure Kubernetes Volume Analytics | `sn_cow_k8s_volume_analytics` | 0 |  |  |
| `sn_cow_azure_k8s_workload_analytics` | Azure Kubernetes Workload Analytics | `sn_cow_k8s_workload_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_cluster_analytics` | GCP Kubernetes Cluster Analytics | `sn_cow_k8s_cluster_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_doc_container_analytics` | GCP Kubernetes Docker Container Analytics | `sn_cow_k8s_doc_container_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_doc_img_analytics` | GCP Kubernetes Docker Image Analytics | `sn_cow_k8s_doc_img_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_ingress_analytics` | GCP Kubernetes Ingress Analytics | `sn_cow_k8s_ingress_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_namespace_analytics` | GCP Kubernetes Namespace Analytics | `sn_cow_k8s_namespace_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_node_analytics` | GCP Kubernetes Node Analytics | `sn_cow_k8s_node_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_pod_analytics` | GCP Kubernetes Pod Analytics | `sn_cow_k8s_pod_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_service_analytics` | GCP Kubernetes Service Analytics | `sn_cow_k8s_service_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_volume_analytics` | GCP Kubernetes Volume Analytics | `sn_cow_k8s_volume_analytics` | 0 |  |  |
| `sn_cow_gcp_k8s_workload_analytics` | GCP Kubernetes Workload Analytics | `sn_cow_k8s_workload_analytics` | 0 |  |  |
| `sn_cow_k8s_analytics` | Kubernetes Analytics |  | 16 | `component`→`cmdb_ci_kubernetes_component`, `country`→`core_country`, `datacenter`→`cmdb_ci_logical_datacenter`, `service_account`→[`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Parent of the Kubernetes count tables. |
| `sn_cow_k8s_cluster_analytics` | Kubernetes Cluster Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_cluster`→`cmdb_ci_kubernetes_cluster` |  |
| `sn_cow_k8s_dashboard_job_status` | Kubernetes Dashboard Job Status |  | 11 |  | Status of the Kubernetes count jobs. |
| `sn_cow_k8s_doc_container_analytics` | Kubernetes Docker Container Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_doc_container`→`cmdb_ci_docker_container` |  |
| `sn_cow_k8s_doc_img_analytics` | Kubernetes Docker Image Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_doc_img`→`cmdb_ci_docker_image` |  |
| `sn_cow_k8s_ingress_analytics` | Kubernetes Ingress Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_ingress`→`cmdb_ci_kubernetes_ingress` |  |
| `sn_cow_k8s_namespace_analytics` | Kubernetes Namespace Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_namespace`→`cmdb_ci_kubernetes_namespace` |  |
| `sn_cow_k8s_node_analytics` | Kubernetes Node Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_node`→`cmdb_ci_kubernetes_node` |  |
| `sn_cow_k8s_pod_analytics` | Kubernetes Pod Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_pod`→`cmdb_ci_kubernetes_pod` |  |
| `sn_cow_k8s_service_analytics` | Kubernetes Service Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_service`→`cmdb_ci_kubernetes_service` |  |
| `sn_cow_k8s_volume_analytics` | Kubernetes Volume Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_volume`→`cmdb_ci_kubernetes_volume` |  |
| `sn_cow_k8s_workload_analytics` | Kubernetes Workload Analytics | `sn_cow_k8s_analytics` | 1 | `k8s_workload`→`cmdb_ci_kubernetes_workload` |  |
| `sn_itom_common_navigation_data` | Navigation data |  | 10 |  |  |

## Performance Analytics Content Pack for Cloud Resources

55 tables.

| Table | Label | Extends | Own columns | References | Note |
|---|---|---|---|---|---|
| `sn_disco_cd_analytics` | Cloud Analytics |  | 13 | `datacenter`→`cmdb_ci_logical_datacenter`, `resource`→[`cmdb_ci`](../tables/cmdb_ci.md), `service_account`→[`cmdb_ci_cloud_service_account`](../tables/cmdb_ci_cloud_service_account.md) | Parent of the cloud resource count tables. |
| `sn_disco_cd_aws_api_gateway_analytics` | AWS API Gateway Analytics | `sn_disco_cd_cloud_gateway_analytics` | 0 |  |  |
| `sn_disco_cd_aws_ec2_instance_analytics` | AWS EC2 Instance Analytics | `sn_disco_cd_vm_analytics` | 0 |  |  |
| `sn_disco_cd_aws_gen_resource_analytics` | AWS Generic Cloud Resource Analytics | `sn_disco_cd_gen_resource_analytics` | 0 |  |  |
| `sn_disco_cd_aws_image_analytics` | AWS Image Analytics | `sn_disco_cd_os_template_analytics` | 0 |  |  |
| `sn_disco_cd_aws_lambda_analytics` | AWS Lambda Analytics | `sn_disco_cd_cloud_func_analytics` | 0 |  |  |
| `sn_disco_cd_aws_loadbalancer_analytics` | AWS Load Balancer Analytics | `sn_disco_cd_load_balancer_analytics` | 0 |  |  |
| `sn_disco_cd_aws_nw_interface_analytics` | AWS Network Interface Analytics | `sn_disco_cd_nic_analytics` | 0 |  |  |
| `sn_disco_cd_aws_rds_analytics` | AWS RDS Analytics | `sn_disco_cd_database_analytics` | 0 |  |  |
| `sn_disco_cd_aws_s3_bucket_analytics` | AWS S3 bucket Analytics | `sn_disco_cd_object_store_analytics` | 0 |  |  |
| `sn_disco_cd_aws_sec_group_analytics` | AWS Security Group Analytics | `sn_disco_cd_sec_group_analytics` | 0 |  |  |
| `sn_disco_cd_aws_storage_volume_analytics` | AWS Storage Volume Analytics | `sn_disco_cd_storage_vol_analytics` | 0 |  |  |
| `sn_disco_cd_aws_vpc_analytics` | AWS VPC Analytics | `sn_disco_cd_network_analytics` | 0 |  |  |
| `sn_disco_cd_azure_database_analytics` | Azure Database Analytics | `sn_disco_cd_database_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_azure_disk_analytics` | Azure Disk Analytics | `sn_disco_cd_storage_vol_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_azure_function_analytics` | Azure Function Analytics | `sn_disco_cd_cloud_func_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_azure_gen_resource_analytics` | Azure Generic Cloud Resource Analytics | `sn_disco_cd_gen_resource_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_azure_image_analytics` | Azure Image Analytics | `sn_disco_cd_os_template_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_azure_loadbalancer_analytics` | Azure Load Balancer Analytics | `sn_disco_cd_load_balancer_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_azure_nw_interface_analytics` | Azure Network Interface Analytics | `sn_disco_cd_nic_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_azure_nw_sec_group_analytics` | Azure Network Security Groups Analytics | `sn_disco_cd_sec_group_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_azure_virtual_nw_analytics` | Azure Virtual Network Analytics | `sn_disco_cd_network_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_azure_vm_analytics` | Azure VM Analytics | `sn_disco_cd_vm_analytics` | 1 | `resource_group`→`cmdb_ci_resource_group` |  |
| `sn_disco_cd_cloud_dashboard_job_status` | Cloud Dashboard Job Status |  | 11 |  |  |
| `sn_disco_cd_cloud_func_analytics` | Cloud Functions Analytics | `sn_disco_cd_analytics` | 1 | `cloud_function`→`cmdb_ci_cloud_function` |  |
| `sn_disco_cd_cloud_gateway_analytics` | Cloud Gateways Analytics | `sn_disco_cd_analytics` | 1 | `cloud_gateway`→`cmdb_ci_cloud_gateway` |  |
| `sn_disco_cd_daily_resource_cnt_by_provider` | Daily resource count by provider |  | 10 | `provider`→`discovery_cloud_provider` |  |
| `sn_disco_cd_database_analytics` | Cloud Database Analytics | `sn_disco_cd_analytics` | 1 | `database`→`cmdb_ci_cloud_database` |  |
| `sn_disco_cd_gcp_database_analytics` | GCP Database Analytics | `sn_disco_cd_database_analytics` | 0 |  |  |
| `sn_disco_cd_gcp_gen_resource_analytics` | GCP Generic Cloud Resource Analytics | `sn_disco_cd_gen_resource_analytics` | 0 |  |  |
| `sn_disco_cd_gcp_image_analytics` | GCP Image Analytics | `sn_disco_cd_os_template_analytics` | 0 |  |  |
| `sn_disco_cd_gcp_loadbalancer_analytics` | GCP Load Balancer Analytics | `sn_disco_cd_load_balancer_analytics` | 0 |  |  |
| `sn_disco_cd_gcp_nw_interface_analytics` | GCP Network Interface Analytics | `sn_disco_cd_nic_analytics` | 0 |  |  |
| `sn_disco_cd_gcp_storage_volume_analytics` | GCP Storage Volume Analytics | `sn_disco_cd_storage_vol_analytics` | 0 |  |  |
| `sn_disco_cd_gcp_virtual_nw_analytics` | GCP Virtual Network Analytics | `sn_disco_cd_network_analytics` | 0 |  |  |
| `sn_disco_cd_gcp_vm_analytics` | GCP VM Analytics | `sn_disco_cd_vm_analytics` | 0 |  |  |
| `sn_disco_cd_gen_resource_analytics` | Generic Cloud Resource Analytics | `sn_disco_cd_analytics` | 1 | `cloud_resource`→`cmdb_ci_cmp_resource` |  |
| `sn_disco_cd_load_balancer_analytics` | Load Balancer Analytics | `sn_disco_cd_analytics` | 1 | `load_balancer`→`cmdb_ci_cloud_load_balancer` |  |
| `sn_disco_cd_network_analytics` | Network Analytics | `sn_disco_cd_analytics` | 1 | `network`→`cmdb_ci_network` |  |
| `sn_disco_cd_nic_analytics` | Network Interface Analytics | `sn_disco_cd_analytics` | 1 | `network_interface`→`cmdb_ci_nic` |  |
| `sn_disco_cd_object_store_analytics` | S3 bucket Analytics | `sn_disco_cd_analytics` | 1 | `bucket`→`cmdb_ci_cloud_object_storage` |  |
| `sn_disco_cd_os_template_analytics` | OS Template Analytics | `sn_disco_cd_analytics` | 1 | `os_template`→`cmdb_ci_os_template` |  |
| `sn_disco_cd_sec_group_analytics` | Compute Security Groups Analytics | `sn_disco_cd_analytics` | 1 | `sec_group`→`cmdb_ci_compute_security_group` |  |
| `sn_disco_cd_storage_vol_analytics` | Storage Volume Analytics | `sn_disco_cd_analytics` | 1 | `storage_volume`→`cmdb_ci_storage_volume` |  |
| `sn_disco_cd_vm_analytics` | VM Analytics | `sn_disco_cd_analytics` | 1 | `vm_instance`→[`cmdb_ci_vm_instance`](../tables/cmdb_ci_vm_instance.md) |  |
| `sn_disco_cd_vmware_cluster_analytics` | VMware Cluster Analytics | `sn_disco_cd_analytics` | 1 | `cluster`→`cmdb_ci_vcenter_cluster` |  |
| `sn_disco_cd_vmware_datastore_analytics` | VMware Datastore Analytics | `sn_disco_cd_analytics` | 1 | `datastore`→`cmdb_ci_vcenter_datastore` |  |
| `sn_disco_cd_vmware_ds_disk_analytics` | VMware Datastore Disk Analytics | `sn_disco_cd_analytics` | 2 | `datastore`→`cmdb_ci_vcenter_datastore`, `ds_disk`→`cmdb_ci_vcenter_datastore_disk` |  |
| `sn_disco_cd_vmware_dv_port_grp_analytics` | VMware Distributed Virtual Port Group Analytics | `sn_disco_cd_analytics` | 1 | `vmware_dv`→`cmdb_ci_vcenter_dv_port_group` |  |
| `sn_disco_cd_vmware_dvs_analytics` | VMware Distributed Virtual Switch Analytics | `sn_disco_cd_network_analytics` | 1 | `vmware_dvs`→`cmdb_ci_vcenter_dvs` |  |
| `sn_disco_cd_vmware_esx_analytics` | ESX Server Analytics | `sn_disco_cd_analytics` | 2 | `datastore`→`cmdb_ci_vcenter_datastore`, `esx_server`→[`cmdb_ci_esx_server`](../tables/cmdb_ci_esx_server.md) |  |
| `sn_disco_cd_vmware_folder_analytics` | VMware Folder Analytics | `sn_disco_cd_analytics` | 1 | `vmware_folder`→`cmdb_ci_vcenter_folder` |  |
| `sn_disco_cd_vmware_network_analytics` | VMware Network Analytics | `sn_disco_cd_network_analytics` | 1 | `vcenter_network`→`cmdb_ci_vcenter_network` |  |
| `sn_disco_cd_vmware_vm_analytics` | VMware VM Analytics | `sn_disco_cd_vm_analytics` | 2 | `datastore`→`cmdb_ci_vcenter_datastore`, `vmware_vm_instance`→[`cmdb_ci_vmware_instance`](../tables/cmdb_ci_vmware_instance.md) |  |
| `sn_disco_cd_vmware_vm_template_analytics` | VMware VM Template Analytics | `sn_disco_cd_os_template_analytics` | 2 | `datastore`→`cmdb_ci_vcenter_datastore`, `vmware_template`→`cmdb_ci_vm_template` |  |

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
