---
title: CMDB CI relationships (cmdb_rel_ci, cmdb_rel_type)
kind: concept
release: brazil
tags: [cmdb, relationships, cmdb_rel_ci, cmdb_rel_type, cmdb_rel_type_suggest, csdm, direction, dependent-ci, relation-qualifier]
sources:
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/ci-relationships.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_CIRelationships.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_SuggestedRelationshipModel.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/relationship-governance.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_RelationQualifier.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_ServiceRulesMetadata.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-computer.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-server.html
  - https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-vmware.html
  - https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/r_DiscoveryForHyperV.html
  - https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/populate-owned-by-field-ip-address.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/manage-tech-servs-domain.html
  - https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/design-domain.html
updated: September 10, 2026
---

# CMDB CI relationships

**TL;DR for models:** A CI-to-CI relationship is one row in `cmdb_rel_ci` with `parent` (sys_id of a `cmdb_ci`), `child` (sys_id of a `cmdb_ci`) and `type` (sys_id of a `cmdb_rel_type`). The type name is `"<parent descriptor>::<child descriptor>"`, read as "parent *parent-descriptor* child" (e.g. `Runs on::Runs`: Tomcat [parent] runs on Linux server [child]). Not every link is a relationship row: owners, support groups, cost centers, NIC→hardware etc. are **reference fields** on the CI. To show names, dot-walk `parent.name`, `child.name`, `type.name` or use display values.

## Tables involved

| Table | Role | Key columns |
|---|---|---|
| `cmdb_rel_ci` (CI Relationship) | One row per relationship | `parent` → `cmdb_ci`, `child` → `cmdb_ci`, `type` → `cmdb_rel_type` |
| `cmdb_rel_type` (relationship type) | Type catalogue | `name` = `Parent descriptor::Child descriptor`; also `parent_descriptor`, `child_descriptor` (general platform knowledge — verify on instance) |
| `cmdb_rel_type_suggest` (Suggested Relationship) | Which types are suggested per CI class | base class, relationship type, target class |
| `sys_rel_source` (Relationship Sources) | Discovery source + last scan time for *non-dependent* relationships; not populated by default (property `glide.identification_engine.populate_sys_rel_source`) | cascades on delete of the `cmdb_rel_ci` row |
| `cmdb_ci_qualifier` (Qualifier) | Relation qualifier CI that annotates a relationship | see "Relation qualifiers" |
| `cmdb_metadata_hosting`, `cmdb_metadata_containment`, `cmdb_metadata_reference` | Dependent-relationship (hosting/containment) and reference rules per class pair | used by IRE / Service Mapping |

- `parent`, `child` and `type` store 32-char sys_ids; see reference-fields.md and display-values.md for resolving them.
- `parent` and `child` point to `cmdb_ci`, so the referenced CI can be any class; read `parent.sys_class_name` / `child.sys_class_name` to know the class.

## Direction semantics (how to read a row)

A relationship is parent + type + child. Read it two ways:

- **Parent view:** `<parent> <parent_descriptor> <child>`.
- **Child view:** `<child> <child_descriptor> <parent>`.

Worked example from the docs: "Server1 Managed by Server2" is stored as parent = Server2, child = Server1, type = `Manages::Managed by`.

Rules for a model:
- Before you filter, decide which side the CI you are given is on. "What does app X run on?" → `parent=<X sys_id>^type.name=Runs on::Runs`, then read `child`. "What runs on server S?" → `child=<S sys_id>^type.name=Runs on::Runs`, then read `parent`.
- If you don't know the direction, query both sides: `parent=<id>^ORchild=<id>`.
- Filter on `type` sys_id or `type.name` (the exact string including `::`), not on a translated label.

## Common relationship types (as documented)

| `cmdb_rel_type.name` | Parent is… / Child is… | Documented example |
|---|---|---|
| `Runs on::Runs` | software/application (parent) runs on host hardware/VM (child) | Tomcat runs on Linux server; CSDM: Application Runs on::Runs Infrastructure CIs |
| `Depends on::Used by` | parent depends on child; a problem/change on the child can affect the parent | Service instance Depends on::Used by Application; Business service offering Depends on::Used by Service instance |
| `Contains::Contained by` | container (parent) contains contained CI (child), usually one parent per child | Tomcat contains WAR; VMware Datacenter contains Network; Technology management offering contains Service instance / Dynamic CI group |
| `Hosted on::Hosts` | hosted element (parent) on its host (child) | cloud resource on logical datacenter; k8s workload on k8s cluster; VM instance hosted on computer |
| `Owns::Owned by` | owner (parent) owns owned CI (child), usually one parent per child | NIC / IP address to their hardware (see note below) |
| `Members::Member of` | cluster (parent), member node (child) | ESXi server member of vCenter cluster; Hyper-V cluster Members::Member of Hyper-V server |
| `Manages::Managed by` | manager (parent) manages child | vCenter manages vCenter Datacenter |
| `Connects to::Connected by` | network connection between elements | workstation to switch, switch to switch |
| `Defines resources for::Gets resources from` | resource definition | ESX resource pool gets resources from ESX server |
| `Virtualized by::Virtualizes` | guest/VM OS (parent) virtualized by hypervisor host (child) | Hyper-V: OS installed on the VM is Virtualized by the Hyper-V server |
| `Uses::Used by` | CSDM: Business application (parent) uses Information object (child); CSDM v5 also uses it for Business application → Application service | |
| `Consumes::Consumed by` | Business application (parent) consumes Service instance (child) (pre-v5 CSDM; still used by Enterprise Architecture Workspace) | |
| `Provided By::Provides` | Business capability (parent) provided by Business application / Business service (child) | |
| `Receives data from::Sends data to` (governance example) / "Sends Data To" (Service Delivery page) | data flow between apps/service instances; the docs show it in both orders, so check `type.name` on the instance | app Receives data from::Sends data to service |
| `Provides Power for::Receives Power From` | rack (parent) provides power for server (child) | suggested-relationship example |
| `Provisioned From::Provisioned` | VM provisioned from image (reference rule, Cloud Management) | |
| `Applicative Flow To::Applicative Flow From`, `Implement End Point To::…From`, `Use End Point To::…From` | internal, used by the Service Mapping service model with `cmdb_ci_endpoint` | |

Notes on wording in the sources:
- The descriptor casing differs between pages (`Used by` / `Used By`). Match on `type` sys_id, or do a case-insensitive match on `type.name`. The exact stored string is instance data (general platform knowledge — verify on instance).
- The Computer/Server class pages write "Owned By::Owns" for NIC and IP address → hardware, but the key-relationship table lists the type as `Owns::Owned by` (parent = owner). The VMware page writes "Virtualizes::Virtualized by" while the Hyper-V and Linux pages write `Virtualized by::Virtualizes`. Treat these as one type seen from the other side. Read the actual `type.name` on the instance and work out direction from `parent`/`child`.

## Reference fields vs relationship rows

Some links between records are reference columns on the CI. Others are `cmdb_rel_ci` rows. Check both before you conclude that "no relationship exists".

| Link | Stored as | Column(s) |
|---|---|---|
| CI → owner / assignee / manager / supporter user | reference to `sys_user` | `owned_by`, `assigned_to`, `managed_by`, `supported_by` on `cmdb_ci` |
| CI → support / change / approval group | reference to `sys_user_group` | `support_group`, `change_control` (label Change Group), `approval_group`. The column name for Change Group is general platform knowledge — verify on instance |
| CI → cost center, department, company, location, manufacturer, model | references | `cost_center` → `cmn_cost_center`, `department` → `cmn_department`, `company`/`manufacturer`/`vendor` → `core_company`, `location` → `cmn_location`, `model_id` → `cmdb_model` |
| Network adapter → hardware | reference on NIC **and** an Owns/Owned-by `cmdb_rel_ci` row | `cmdb_ci_network_adapter.cmdb_ci` (general platform knowledge — verify on instance) |
| IP address → NIC → main CI | reference chain; the doc gives the path as `nic.configuration_item` | optional direct "Owned By Configuration Item" field on `cmdb_ci_ip_address`, filled only when `add.owned.by.attribute=true` (AIX discovery only) |
| Serial numbers → hardware | many-to-one reference from `cmdb_serial_number` | lookup table used by IRE |
| Software instance → server / software package | references | `cmdb_software_instance` "Installed on" and "Product Name". With SAM installed, `cmdb_sam_sw_install` is used instead |
| Business service → offering, Technology management service → offering, Service portfolio → business service | reference attributes (CSDM) | `service_offering` references its parent service (column name `parent` — general platform knowledge — verify on instance) |
| Dynamic CI group → member CIs | CMDB group query, shown as a related list, not rel rows | `cmdb_ci_query_based_service` → `cmdb_group` |

## Dependent vs non-dependent relationships

- **Dependent relationships** (e.g. Tomcat `Runs on::Runs` hardware, NIC owned by hardware) let IRE identify dependent CIs in the context of their host. Don't delete them directly; they are not tracked in `sys_rel_source`.
- **Non-dependent relationships** are not used for identification. Their sources can be tracked in `sys_rel_source`, and they can be deleted when stale.
- Which class pairs are dependent is defined by **hosting rules** (`cmdb_metadata_hosting`, one level, always involving a resource) and **containment rules** (`cmdb_metadata_containment`, chained hierarchy with a root class). Reference rules (`cmdb_metadata_reference`, e.g. `Provisioned From::Provisioned`) are not used for identification.
- When a CI is deleted, its `cmdb_rel_ci` rows are deleted too. Archiving a CI archives its relationships. See cmdb-identification-and-lifecycle.md for the cascade handling of orphaned dependent CIs.

## Suggested relationships and relationship governance

- `cmdb_rel_type_suggest` lists relationship types that make sense for a base class. The relationship editor walks up the class hierarchy (e.g. for a Linux server: `cmdb_ci_linux_server`, `cmdb_ci_server`, `cmdb_ci_computer`, `cmdb_ci_hardware`, `cmdb_ci`) and collects the suggestions of every ancestor.
- **Relationship governance rules** decide which type and direction are valid between two classes. They are the union of: dependent relationship rules (hosting/containment), suggested relationships, reference rules, and built-in endpoint rules.
- Rules are inherited. For example, `cmdb_ci_appl Runs on::Runs cmdb_ci_hardware` also makes a .NET app on a Windows server valid.
- More than one type between the same two classes is allowed (e.g. app `Depends on::Used by` service *and* `Receives data from::Sends data to`).
- Governance rules are not domain-separated. A relationship is "valid" if it matches any rule. The Relationship Health Dashboard reports non-compliant ones.
- For data reading: governance says what *should* exist, but `cmdb_rel_ci` can still hold non-compliant rows (e.g. imports). Don't assume direction from the rules. Read `parent`/`child`.

## Relation qualifiers

- A relation qualifier is a CI of class `cmdb_ci_qualifier` (subclasses such as a traffic-based connection qualifier). It annotates a relationship.
- When a qualifier is present, the one logical relationship becomes **two** `cmdb_rel_ci` rows: parent → qualifier and qualifier → child. Several qualifiers form a chain, and there is only one chain per relationship type between two CIs.
- Query impact: to find "real" neighbours, skip over CIs whose `sys_class_name` starts with `cmdb_ci_qualifier` and continue to the next hop.

## Query patterns

REST (Table API, see rest-table-api.md and query-syntax.md):

```
GET /api/now/table/cmdb_rel_ci
  ?sysparm_query=parent=<ci_sys_id>^ORchild=<ci_sys_id>
  &sysparm_fields=sys_id,type.name,parent,parent.name,parent.sys_class_name,child,child.name,child.sys_class_name
  &sysparm_display_value=false
```

- Only "runs on" from an app: `parent=<app_sys_id>^type.name=Runs on::Runs`.
- Infrastructure under a service instance usually takes several hops: `Depends on::Used by` to applications, then `Runs on::Runs` to hosts. Recurse hop by hop and keep the sys_ids.

SQL on replicated tables (column names as in the dictionary; see table-inheritance-and-storage.md for how CI classes are stored):

```sql
SELECT r.sys_id, t.name AS rel_type,
       p.sys_id AS parent_id, p.name AS parent_name, p.sys_class_name AS parent_class,
       c.sys_id AS child_id,  c.name AS child_name,  c.sys_class_name AS child_class
FROM cmdb_rel_ci r
JOIN cmdb_rel_type t ON t.sys_id = r.type
JOIN cmdb_ci p ON p.sys_id = r.parent
JOIN cmdb_ci c ON c.sys_id = r.child
WHERE r.parent = :ci OR r.child = :ci;
```

## Security and rollups (brief)

- Access to relationships is controlled by ACLs on `cmdb_rel_ci` plus an `editCIRelations` operation ACL on `*`. Read access to the relationship does not guarantee read access to both CIs.
- CI relation rollups can sum/count/max/min/mean values across a relationship type, for reporting.

## Sources

- CI relationships (CSDM) — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/ci-relationships.html
- CI relationships in the CMDB — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_CIRelationships.html
- Suggested class relationships — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/r_SuggestedRelationshipModel.html
- Relationship governance rules — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/relationship-governance.html
- Relation qualifier — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_RelationQualifier.html
- CMDB dependent relationship rules — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/c_ServiceRulesMetadata.html
- Computer [cmdb_ci_computer] class — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-computer.html
- Server [cmdb_ci_server] class — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-server.html
- VMware vCenter Object class — https://www.servicenow.com/docs/r/servicenow-platform/configuration-management-database-cmdb/class-vmware.html
- Hyper-V — https://www.servicenow.com/docs/r/it-operations-management/itom-visibility/r_DiscoveryForHyperV.html
- Reference the main CI on discovered IP addresses — https://www.servicenow.com/docs/r/it-operations-management/discovery-and-service-mapping-patterns/populate-owned-by-field-ip-address.html
- Service Delivery domain — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/manage-tech-servs-domain.html
- Design & Planning domain — https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/design-domain.html
