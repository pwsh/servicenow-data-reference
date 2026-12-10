---
title: How tasks link to CIs (cmdb_ci, task_ci, task_cmdb_ci_service, business_service, service_offering)
kind: concept
release: brazil
tags: [task, cmdb_ci, task_ci, task_cmdb_ci_service, task_service_offering, task_cmdb_ci_business_app, business_service, service_offering, affected-ci, impacted-services, refresh-impacted-services, svc_ci_assoc, com.snc.task.associate_ci, cmdb_rel_ci, reverse-lookup]
sources:
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/associate-cis-with-incident.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/track-ci.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/refresh-impacted-cis.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/copy-incident-or-create-child-incident.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/itsm-incident-use-case.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/c_AffectedCIsAndImpactedServices.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/refresh-impacted-services-cis.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/refreshing-impacted-services-properties.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/t_ExtendMultipleCIAssociation.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/itsm-change-use-case.html
  - https://www.servicenow.com/docs/r/it-service-management/incident-management/t_PromoteAnIncident.html
updated: December 10, 2026
---

# How tasks link to CIs

**TL;DR for models:** A task can point at CIs in at least four places. Check them all before you say "no tasks for this CI".
1. `task.cmdb_ci`: the **primary** CI (label Configuration item), a reference on the task row.
2. `task_ci`: **Affected CIs**, a many-to-many table (`task` → `task`, `ci_item` → `cmdb_ci`).
3. `task_cmdb_ci_service`: **Impacted Services/CIs**, a many-to-many table, usually filled by *Refresh Impacted Services*.
4. `task.business_service` / `task.service_offering`: service references on the task, plus the `task_service_offering` and `task_cmdb_ci_business_app` related lists.

Indirect impact (a server's outage touching an app) lives in `cmdb_rel_ci` / `svc_ci_assoc`, not on the task. You reach it only by expanding the CI first.

## The link paths at a glance

| # | Path | Stored as | Columns | Filled by |
|---|---|---|---|---|
| 1 | Primary CI | reference on the task | `task.cmdb_ci` → `cmdb_ci` | user, or copied when creating change from incident (`cmdb_ci` is copied) |
| 2 | Affected CIs | `task_ci` rows | `task` → `task`, `ci_item` → `cmdb_ci` (`ci_item` name: general platform knowledge — verify on instance) | user (Add / Add All), dependency view "Add Affected CIs" |
| 3 | Impacted Services/CIs | `task_cmdb_ci_service` rows | `task` → `task`, `cmdb_ci_service` → `cmdb_ci`, `manually_added` (boolean, documented flag) | Refresh Impacted Services, or manual add |
| 4a | Service (business service) | reference on the task | `task.business_service` → `cmdb_ci_service` (label Service; general platform knowledge — verify on instance) | user / CSDM rules |
| 4b | Service offering | reference on the task | `task.service_offering` → `service_offering` (label Service Offerings, documented on incident) | user |
| 4c | Service Offerings related list | `task_service_offering` rows | `task`, `service_offering` (column names inferred) | refresh, if populate property on |
| 4d | Business Applications related list | `task_cmdb_ci_business_app` rows | `task`, `business_application` (column names inferred) | refresh, if populate property on |

- Documented: the Impacted Services/CIs and Service Offering related lists are a **many-to-many between `task` and `cmdb_ci`**, and can be added to any task form.
- The four related tables above are the ones that are copied when an incident is copied or a child incident is created (`task_ci`, `task_cmdb_ci_service`, `task_service_offering`, `task_cmdb_ci_business_app`).
- Other task-to-CI columns exist on some classes, e.g. `change_task.cmdb_ci` (documented label Configuration item), `incident_task.cmdb_ci`, and `problem.cmdb_ci` shown in problem search results.
- CSDM: incident and change forms reference service instances (`cmdb_ci_service_discovered` / `cmdb_ci_service_auto` family), any `cmdb_ci*` CI, business and technology management services, and `service_offering`. See csdm-overview.md.

## Primary CI vs affected CIs

- Docs guidance: use **Configuration item** (`cmdb_ci`) when one CI is the cause. Use the **Affected CIs** or **Impacted Services/CIs** lists when several CIs are affected.
- The primary CI is usually **not** duplicated into `task_ci` automatically. Platform business rules may sync it (general platform knowledge — verify on instance). Query both.
- By default the CI pickers hide `service_offering` and filter to **Principal Class** CIs. Property `com.snc.task.principal_class_filter` lists the task types that use this filter.
- On change, affected CIs can be added only while the change is in **New**.
- With Hardware Asset Management Professional, `task_ci` rows carry an **Asset Action** (No action, Update/Repair, Swap, Retire) and a **Swapped CI**. They are applied when a non-caller resolves the incident.

## Multiple CI association (com.snc.task.associate_ci)

- System property `com.snc.task.associate_ci` lists the task tables that may associate CIs through a list. Default: `change_request,incident`. Add e.g. `problem` to extend it.
- To disable it for change, remove `change_request` from the property and adjust the List Control entries for the `task_ci.task` and `task_cmdb_ci_service.task` related lists.
- For data reading: rows in `task_ci` / `task_cmdb_ci_service` can exist for **any** task class (imports, scripts, older config), whatever this property says.

## How impacted services are calculated (Refresh Impacted Services)

The UI action **Refresh Impacted Services** exists for `change_request` and other task tables, listed in `com.snc.task.refresh_impacted_services`. Documented flow for change:

1. Collect services for the affected CIs:
   - property `include_affected_cis` **true**: look up **all** Affected CIs in `svc_ci_assoc` (the Application services mapping table). This is faster and required when dynamic CI groups are used.
   - property **false**: use **only the primary CI** (`task.cmdb_ci`) and walk the CMDB relationship tree via the `CIUtils` script include.
2. If `change.conflict.populateimpactedcis` is true, add business services for **conflicting** CIs (`ChangeCollisionHelper`, checking `svc_ci_assoc` and `cmdb_ci_service`).
3. If Service Mapping is active, add application services where the association type is **Runs On** and the child is an affected CI.
4. **Delete** existing `task_cmdb_ci_service` rows whose `manually_added` = false, then insert the new list. Manually added rows survive.
5. If enabled, fill **Service Offerings** (only offerings with a `Depends on::Used by` relationship to an impacted service) and **Business Applications**.

Related properties (as named on the docs pages):

| Area | Property | Effect |
|---|---|---|
| Change | `com.snc.change_request.refresh_impacted.include_affected_cis` | all affected CIs via `svc_ci_assoc` vs primary CI via `CIUtils` |
| Change | `com.snc.change_request.refresh_impacted.event` | run as background event (notify on finish) vs in session |
| Change | `com.snc.change_request.populate_service_offering` / `.populate_business_application` | fill the offering / business app lists |
| Change | `change.conflict.populateimpactedcis` | add services of conflicting CIs |
| Incident | `com.snc.incident.refresh_impacted.include_affected_cis` | populate impacted services from affected CIs (business services must have been converted to application services) |
| Incident | `com.snc.incident.refresh_impacted.event`, `com.snc.incident.populate_business_application`, `com.snc.incident.populate_service_offering` | same as change |

- Refresh is **on demand** (UI action), so `task_cmdb_ci_service` is a snapshot from the last refresh. It is not live impact. Compare the refresh time (`sys_created_on` of the rows) with CMDB changes.
- The property names are spelled inconsistently in the docs (with and without underscores, and once as `change.refresh_impacted.include_affected_cis`). Check `sys_properties` on the instance.

## Reverse lookup: CI → tasks (check every path)

Given a CI sys_id `:ci`, collect tasks from every path and tag each row with how it matched:

```sql
SELECT t.sys_id, t.number, t.sys_class_name, t.state, t.active, 'primary_ci' AS link_path
FROM task t WHERE t.cmdb_ci = :ci
UNION ALL
SELECT t.sys_id, t.number, t.sys_class_name, t.state, t.active, 'affected_ci'
FROM task_ci x JOIN task t ON t.sys_id = x.task WHERE x.ci_item = :ci
UNION ALL
SELECT t.sys_id, t.number, t.sys_class_name, t.state, t.active, 'impacted_service'
FROM task_cmdb_ci_service x JOIN task t ON t.sys_id = x.task WHERE x.cmdb_ci_service = :ci
UNION ALL
SELECT t.sys_id, t.number, t.sys_class_name, t.state, t.active, 'business_service'
FROM task t WHERE t.business_service = :ci
UNION ALL
SELECT t.sys_id, t.number, t.sys_class_name, t.state, t.active, 'service_offering'
FROM task t WHERE t.service_offering = :ci;
```

Then group by `sys_id` and aggregate the `link_path` values (e.g. `STRING_AGG(DISTINCT link_path, ',')`). One task often matches several paths.

REST equivalents (Table API, see rest-table-api.md):

```
GET /api/now/table/task?sysparm_query=cmdb_ci=<ci>^ORbusiness_service=<ci>^ORservice_offering=<ci>&sysparm_fields=sys_id,number,sys_class_name,state,active
GET /api/now/table/task_ci?sysparm_query=ci_item=<ci>&sysparm_fields=task,task.number,task.sys_class_name,task.active
GET /api/now/table/task_cmdb_ci_service?sysparm_query=cmdb_ci_service=<ci>&sysparm_fields=task,task.number,task.sys_class_name,manually_added
```

- Restrict by class with `task.sys_class_name=incident` (on the m2m tables) or `sys_class_name=change_request` (on `task`).
- On replicated data, `task` may be the single flattened table. See table-inheritance-and-storage.md.

## Indirect impact via cmdb_rel_ci

Tasks record only what was linked when they were worked. To answer "which incidents touched anything this server supports":

1. Expand the CI **upward** through `cmdb_rel_ci` (e.g. server ← `Runs on::Runs` ← app ← `Depends on::Used by` ← service instance), as in queries/09-impact-upward-from-ci.md. Or read `svc_ci_assoc` for service membership (columns `service_id`, `ci_id`: general platform knowledge — verify on instance).
2. Run the reverse lookup above for **each** CI in the expanded set, and keep the hop distance and relationship type with each result.
3. To go the other way (task → infrastructure under its impacted service), start from `task_cmdb_ci_service.cmdb_ci_service` and walk **down**. See cmdb-relationships.md.

Keep sys_ids as keys throughout, and display `number` / `name` only at the end.

## Sources

- Associate CIs with an incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/associate-cis-with-incident.html
- Capture affected CI information — https://www.servicenow.com/docs/r/it-service-management/incident-management/track-ci.html
- Refresh impacted services and CIs for an incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/refresh-impacted-cis.html
- Incident Management properties — https://www.servicenow.com/docs/r/it-service-management/incident-management/incident-management-properties.html
- Copy an incident or create a child incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/copy-incident-or-create-child-incident.html
- Incident Management and CSDM tables — https://www.servicenow.com/docs/r/it-service-management/incident-management/itsm-incident-use-case.html
- Associated CIs on a change request — https://www.servicenow.com/docs/r/it-service-management/change-management/c_AffectedCIsAndImpactedServices.html
- Refresh impacted services and CIs for Change — https://www.servicenow.com/docs/r/it-service-management/change-management/refresh-impacted-services-cis.html
- Refresh impacted services properties — https://www.servicenow.com/docs/r/it-service-management/change-management/refreshing-impacted-services-properties.html
- Extend or disable multiple CI association — https://www.servicenow.com/docs/r/it-service-management/change-management/t_ExtendMultipleCIAssociation.html
- Change Management and CSDM tables — https://www.servicenow.com/docs/r/it-service-management/change-management/itsm-change-use-case.html
- Create a record from an incident — https://www.servicenow.com/docs/r/it-service-management/incident-management/t_PromoteAnIncident.html
