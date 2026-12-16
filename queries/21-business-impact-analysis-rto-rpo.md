---
title: "Business impact analyses per business application or process: finalized RTO/RPO, MTPD, recovery tier, owners and the CIs they depend on"
kind: query
release: brazil
base_table: sn_bia_analysis
tags: [bcm, bia, business-impact-analysis, rto, rpo, mtpd, recovery-tier, sn_bia_analysis, sn_bia_dependency, sn_bcm_timeframe, sn_bcm_recovery_tier, cmdb_ci_business_app, cmdb_ci_business_process, document_id, glide_duration, glide_list, store-app, display-values, choice-labels]
uses:
  - sn_bia_analysis.sys_id
  - sn_bia_analysis.number
  - sn_bia_analysis.name
  - sn_bia_analysis.state
  - sn_bia_analysis.expires
  - sn_bia_analysis.template
  - sn_bia_analysis.applies_to
  - sn_bia_analysis.applies_to_table
  - sn_bia_analysis.finalized_rto
  - sn_bia_analysis.finalized_rpo
  - sn_bia_analysis.recovery_time_objective
  - sn_bia_analysis.adjusted_rto
  - sn_bia_analysis.maximum_tolerable_period_of_disruption
  - sn_bia_analysis.recovery_tier
  - sn_bia_analysis.bcm_lead
  - sn_bia_analysis.assigned_to
  - sn_bia_analysis.owner_group
  - sn_bia_template.name
  - sn_bia_dependency.sys_id
  - sn_bia_dependency.impact_analysis
  - sn_bia_dependency.depends_on
  - sn_bia_dependency.depends_on_table
  - sn_bia_dependency.configuration_item
  - sn_bia_dependency.element_definition
  - sn_bia_dependency.required_recovery_timeframe
  - sn_bia_dependency.required_data_backup
  - sn_bia_dependency.recovery_time_objective
  - sn_bia_dependency.recovery_point_objective
  - sn_bia_dependency.recovery_tier
  - sn_bia_dependency.related_item_bia
  - sn_bia_dependency.status_in_source
  - sn_bcm_timeframe.sys_id
  - sn_bcm_timeframe.name
  - sn_bcm_timeframe.starts_at
  - sn_bcm_recovery_tier.sys_id
  - sn_bcm_recovery_tier.name
  - sn_bcm_recovery_tier.recovery_time_objectives
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.operational_status
  - cmdb_ci_business_app.sys_id
  - cmdb_ci_business_app.name
  - cmdb_ci_business_app.business_criticality
  - cmdb_ci_business_app.it_application_owner
  - cmdb_ci_business_process.sys_id
  - cmdb_ci_business_process.name
  - cmdb_ci_business_process.owned_by
  - sys_user.sys_id
  - sys_user.name
  - sys_user_group.sys_id
  - sys_user_group.name
  - sys_choice.name
  - sys_choice.element
  - sys_choice.value
  - sys_choice.label
  - sys_choice.language
  - sys_choice.inactive
  - sys_db_object.name
  - sys_db_object.label
rest_paths:
  - sn_bia_analysis:template.name
  - sn_bia_analysis:finalized_rto.starts_at
  - sn_bia_analysis:finalized_rpo.starts_at
  - sn_bia_analysis:recovery_time_objective.starts_at
  - sn_bia_analysis:adjusted_rto.starts_at
  - sn_bia_analysis:maximum_tolerable_period_of_disruption.starts_at
  - sn_bia_analysis:recovery_tier.recovery_time_objectives
  - sn_bia_dependency:impact_analysis.number
  - sn_bia_dependency:impact_analysis.state
  - sn_bia_dependency:impact_analysis.expires
  - sn_bia_dependency:impact_analysis.applies_to_table
  - sn_bia_dependency:configuration_item.name
  - sn_bia_dependency:configuration_item.sys_class_name
  - sn_bia_dependency:required_recovery_timeframe.starts_at
  - sn_bia_dependency:required_data_backup.starts_at
  - sn_bia_dependency:recovery_time_objective.starts_at
  - sn_bia_dependency:recovery_point_objective.starts_at
  - sn_bia_dependency:related_item_bia.number
  - sn_bia_dependency:related_item_bia.state
---

# Business impact analyses: finalized RTO/RPO, recovery tier, owners and dependent CIs

> **Store app.** Every `sn_bia_*` and `sn_bcm_*` table here comes from the store app **GRC: Business Impact Analysis** (`sn_bia`) and its core app GRC: Business Continuity Management - Core. Neither is on a base instance; see [plugins/business-impact-analysis.md](../plugins/business-impact-analysis.md). The checked PDI had the tables but 0 analyses (no demo data), so the queries are checked against the schema only, not against data.

**TL;DR for models:** One `sn_bia_analysis` row is one BIA of one element. The element is a **document_id** (`applies_to` = sys_id, `applies_to_table` = table), usually a `cmdb_ci_business_app` or `cmdb_ci_business_process`; REST cannot dot-walk it, so read the CI in a second call or join on `sys_id`. Read the **finalized** RTO/RPO (`finalized_rto`, `finalized_rpo`): they hold the manual adjusted value when there is one, otherwise the calculated one. They and `maximum_tolerable_period_of_disruption` (MTPD) reference `sn_bcm_timeframe`. A timeframe's `name` ("4 Hours", "1 Week") is a label only. **Sort and compare on `sn_bcm_timeframe.starts_at`** (glide_duration). Dependencies are `sn_bia_dependency` rows with `impact_analysis` = the BIA. `configuration_item` is the CI. `required_recovery_timeframe` is what this BIA needs from the item. `recovery_time_objective` / `recovery_point_objective` / `recovery_tier` on the dependency are copies from the item's own BIA (`related_item_bia`).

| Output | Where it comes from | Notes |
|---|---|---|
| `task_sys_id`, `number`, `name` | `sn_bia_analysis` | No number prefix is registered for the table on the checked instance; `name` is the display field |
| state label | `sn_bia_analysis.state` with `sys_choice` name = `sn_bia_analysis` | 10 Draft, 20 In review, 30 Returned, 40 Pending approval, 50 Approved, 60 Archived. Do not map it with the `task` list |
| `ci_sys_id`, CI name, class | `sn_bia_analysis.applies_to` (document_id) + `applies_to_table` → `cmdb_ci` | Not a reference. A BIA of a location (`cmn_location`) has no CI |
| finalized RTO / RPO / MTPD | `finalized_rto`, `finalized_rpo`, `maximum_tolerable_period_of_disruption` → `sn_bcm_timeframe.name`, `.starts_at` | Also shown: calculated `recovery_time_objective` and manual `adjusted_rto` |
| recovery tier | `recovery_tier` → `sn_bcm_recovery_tier.name` | The tier holds a glide_list of timeframes (`recovery_time_objectives`) |
| BCM lead, BIA owner, owner group | `bcm_lead`, `assigned_to` (label "BIA Owner"), `owner_group` | Contributors are in `additional_assignee_list` (not used here) |
| dependent CIs | `sn_bia_dependency.impact_analysis` = BIA, `configuration_item` → `cmdb_ci` | `dep_ci_sys_id`; non-CI dependencies (locations) only have `depends_on` + `depends_on_table` |
| RTO gap | dependency's copied RTO `starts_at` > `required_recovery_timeframe.starts_at` | The item recovers more slowly than this BIA needs |

**Which BIA counts.** Take `state = 50` (Approved) whose `expires` is empty or in the future. Expired BIAs are archived (60) by a weekly job, per the docs. One element can have several BIAs over time (copies, re-assessments). Keep the newest approved one per `applies_to` (see SQL).

## REST Table API

### Step 1, the analyses

```text
state=50^applies_to_tableINcmdb_ci_business_app,cmdb_ci_business_process^expiresISEMPTY^ORexpires>=javascript:gs.beginningOfToday()^ORDERBYname
```

```http
GET https://<instance>.service-now.com/api/now/table/sn_bia_analysis?sysparm_query=state%3D50%5Eapplies_to_tableINcmdb_ci_business_app%2Ccmdb_ci_business_process%5EexpiresISEMPTY%5EORexpires%3E%3Djavascript%3Ags.beginningOfToday()%5EORDERBYname&sysparm_fields=sys_id,number,name,state,expires,template,template.name,applies_to_table,applies_to,finalized_rto,finalized_rto.starts_at,finalized_rpo,finalized_rpo.starts_at,recovery_time_objective,recovery_time_objective.starts_at,adjusted_rto,adjusted_rto.starts_at,maximum_tolerable_period_of_disruption,maximum_tolerable_period_of_disruption.starts_at,recovery_tier,recovery_tier.recovery_time_objectives,bcm_lead,assigned_to,owner_group&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=500
```

- `applies_to.value` is the CI sys_id (`ci_sys_id`), and `applies_to.display_value` is its name. `applies_to_table.display_value` is the table label (Business Application, Business Process).
- `finalized_rto.display_value` is the timeframe name. `finalized_rto.starts_at.value` is the duration as a date-time from the epoch (for example `1970-01-01 04:00:00` = 4 hours). With `display_value=all` the display value is the instance's duration format, for example `4 Hours`. Sort client-side on the `.value`.
- `recovery_tier.display_value` is the tier name. `recovery_tier.recovery_time_objectives.value` is the comma-separated list of timeframe sys_ids in that tier. Use it to check that `finalized_rto.value` is in the list.
- `assigned_to.display_value` is the BIA owner. `owner_group` and `bcm_lead` come back as names.
- Every BIA in all states: drop `state=50`. Map state labels with `sys_choice` (`name=sn_bia_analysis^element=state`).

### Step 2, the analysed CIs

Collect `applies_to.value` from step 1:

```http
GET https://<instance>.service-now.com/api/now/table/cmdb_ci?sysparm_query=sys_idIN<ci1>,<ci2>&sysparm_fields=sys_id,name,sys_class_name,operational_status&sysparm_display_value=true&sysparm_exclude_reference_link=true
```

Class-specific columns: call `cmdb_ci_business_app` (`sys_id,name,business_criticality,it_application_owner`) or `cmdb_ci_business_process` (`sys_id,name,owned_by`) with the same `sys_idIN` filter. `cmdb_ci_business_app.business_criticality` is the CMDB's own criticality. It is not synchronised with the BIA tier (inferred), so show both side by side.

### Step 3, dependencies of those analyses

One call for all of them, with a dot-walked filter on the owning BIA:

```text
impact_analysis.state=50^impact_analysis.applies_to_tableINcmdb_ci_business_app,cmdb_ci_business_process^ORDERBYimpact_analysis
```

```http
GET https://<instance>.service-now.com/api/now/table/sn_bia_dependency?sysparm_query=impact_analysis.state%3D50%5Eimpact_analysis.applies_to_tableINcmdb_ci_business_app%2Ccmdb_ci_business_process%5EORDERBYimpact_analysis&sysparm_fields=sys_id,impact_analysis,impact_analysis.number,impact_analysis.expires,depends_on,depends_on_table,configuration_item,configuration_item.name,configuration_item.sys_class_name,element_definition,required_recovery_timeframe,required_recovery_timeframe.starts_at,required_data_backup,required_data_backup.starts_at,recovery_time_objective,recovery_time_objective.starts_at,recovery_point_objective,recovery_point_objective.starts_at,recovery_tier,related_item_bia,related_item_bia.number,related_item_bia.state,status_in_source&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=2000
```

- `impact_analysis.value` = step 1 `sys_id`. Join client-side.
- `configuration_item.value` is `dep_ci_sys_id`. If it is empty, the dependency is not a CI (for example a location): use `depends_on.display_value` and `depends_on_table.value`.
- `element_definition.display_value` names the kind of dependency (the section of the dependency assessment).
- RTO gap: `recovery_time_objective.starts_at.value` > `required_recovery_timeframe.starts_at.value`. Both are epoch-based date-times, so compare them as timestamps. An empty copied RTO means the item has no BIA of its own (`related_item_bia` is empty).
- `status_in_source.value = invalid` means the CMDB relationship behind a synchronised dependency is gone.

### Optional step 4, lookup lists

All timeframes in order, and all tiers with their timeframes:

```http
GET https://<instance>.service-now.com/api/now/table/sn_bcm_timeframe?sysparm_query=ORDERBYstarts_at&sysparm_fields=sys_id,name,starts_at&sysparm_exclude_reference_link=true
GET https://<instance>.service-now.com/api/now/table/sn_bcm_recovery_tier?sysparm_fields=sys_id,name,recovery_time_objectives&sysparm_exclude_reference_link=true
```

Rank tiers by the smallest `starts_at` among their timeframes. There is no order column on the tier.

## Database view (sys_db_view)

View `u_bia_rto_dep_v`: one row per BIA × dependency. BIAs without dependencies still appear (left join).

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sn_bia_analysis` | `bia` | *(blank)* | — |
| 200 | `cmdb_ci` | `ci` | `ci_sys_id=bia_applies_to` | true |
| 300 | `sn_bcm_timeframe` | `rto` | `rto_sys_id=bia_finalized_rto` | true |
| 310 | `sn_bcm_timeframe` | `rpo` | `rpo_sys_id=bia_finalized_rpo` | true |
| 320 | `sn_bcm_timeframe` | `mtpd` | `mtpd_sys_id=bia_maximum_tolerable_period_of_disruption` | true |
| 400 | `sn_bcm_recovery_tier` | `tier` | `tier_sys_id=bia_recovery_tier` | true |
| 500 | `sys_user` | `lead` | `lead_sys_id=bia_bcm_lead` | true |
| 510 | `sys_user` | `own` | `own_sys_id=bia_assigned_to` | true |
| 520 | `sys_user_group` | `grp` | `grp_sys_id=bia_owner_group` | true |
| 600 | `sn_bia_dependency` | `dep` | `dep_impact_analysis=bia_sys_id` | true |
| 700 | `cmdb_ci` | `dci` | `dci_sys_id=dep_configuration_item` | true |
| 800 | `sn_bcm_timeframe` | `req` | `req_sys_id=dep_required_recovery_timeframe` | true |
| 810 | `sn_bcm_timeframe` | `drto` | `drto_sys_id=dep_recovery_time_objective` | true |

```text
bia_state=50^bia_applies_to_tableINcmdb_ci_business_app,cmdb_ci_business_process^ORDERBYbia_name^ORDERBYdci_name
```

```http
GET https://<instance>.service-now.com/api/now/table/u_bia_rto_dep_v?sysparm_query=bia_state%3D50%5Ebia_applies_to_tableINcmdb_ci_business_app%2Ccmdb_ci_business_process%5EORDERBYbia_name%5EORDERBYdci_name&sysparm_fields=bia_sys_id,bia_number,bia_name,bia_state,bia_expires,bia_applies_to_table,ci_sys_id,ci_name,ci_sys_class_name,rto_name,rto_starts_at,rpo_name,rpo_starts_at,mtpd_name,tier_name,lead_name,own_name,grp_name,dep_sys_id,dci_sys_id,dci_name,dci_sys_class_name,dep_depends_on_table,req_name,req_starts_at,drto_name,drto_starts_at,dep_related_item_bia&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

- The join `ci_sys_id=bia_applies_to` works because a view joins on raw values: a document_id stores the sys_id. A location BIA gets empty `ci_*` columns.
- `bia_state`, `bia_applies_to_table`, `ci_sys_class_name` are raw values in the view. `sysparm_display_value=true` labels them. `rto_starts_at` comes back as a duration label with `true`. Use `false` to sort on it.
- `bia_sys_id` is `task_sys_id`. `ci_sys_id` is the analysed CI and `dci_sys_id` the dependent CI.
- Upstream BIAs (other analyses that depend on this element): build a sibling view with order 600 replaced by `sn_bia_dependency` (`up`, `up_related_item_bia=bia_sys_id`, left join).

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/21-business-impact-analysis-rto-rpo.md](mssql/21-business-impact-analysis-rto-rpo.md), which has complete T-SQL statements.

`starts_at` is a glide_duration. Replicas usually store it as a timestamp, or as a `yyyy-mm-dd hh:mm:ss` string, counted from `1970-01-01 00:00:00`. Both sort in duration order as they are, so compare `starts_at` values directly. Only convert to seconds for display (dialect-specific, for example `EXTRACT(EPOCH FROM starts_at)` in PostgreSQL).

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
bia AS (                                   -- current approved BIAs of business apps / processes
  SELECT b.*,
         ROW_NUMBER() OVER (PARTITION BY b.applies_to ORDER BY b.expires DESC) AS rn
  FROM sn_bia_analysis b
  WHERE b.state = 50
    AND b.applies_to_table IN ('cmdb_ci_business_app', 'cmdb_ci_business_process')
    AND (b.expires IS NULL OR b.expires >= CURRENT_DATE)
)
SELECT
  b.sys_id                         AS task_sys_id,
  b.number,
  b.name                           AS bia_name,
  st.label                         AS bia_state,
  b.expires,
  tpl.name                         AS template_name,
  b.applies_to                     AS ci_sys_id,
  ci.name                          AS ci_name,
  cls.label                        AS ci_class,
  rto.name                         AS finalized_rto,
  rto.starts_at                    AS finalized_rto_starts_at,
  calc.name                        AS calculated_rto,
  adj.name                         AS adjusted_rto,
  rpo.name                         AS finalized_rpo,
  rpo.starts_at                    AS finalized_rpo_starts_at,
  mtpd.name                        AS mtpd,
  tier.name                        AS recovery_tier,
  CASE WHEN tier.sys_id IS NULL OR rto.sys_id IS NULL THEN NULL
       WHEN (',' || tier.recovery_time_objectives || ',') LIKE ('%,' || rto.sys_id || ',%') THEN 'yes'
       ELSE 'no' END               AS rto_in_tier,
  lead.name                        AS bcm_lead,
  own.name                         AS bia_owner,
  grp.name                         AS owner_group,
  ba.business_criticality          AS app_business_criticality,
  d.sys_id                         AS dep_sys_id,
  d.configuration_item             AS dep_ci_sys_id,
  dci.name                         AS dep_ci_name,
  dcls.label                       AS dep_ci_class,
  d.depends_on_table               AS dep_table,
  req.name                         AS dep_required_rto,
  rbk.name                         AS dep_required_rpo,
  drto.name                        AS dep_item_rto,
  drpo.name                        AS dep_item_rpo,
  dtier.name                       AS dep_item_tier,
  rel.number                       AS dep_item_bia_number,
  CASE WHEN drto.starts_at IS NULL OR req.starts_at IS NULL THEN NULL
       WHEN drto.starts_at > req.starts_at THEN 'gap' ELSE 'ok' END AS dep_rto_check,
  d.status_in_source               AS dep_status_in_source
FROM bia b
LEFT JOIN sn_bia_template tpl          ON tpl.sys_id  = b.template
LEFT JOIN cmdb_ci ci                   ON ci.sys_id   = b.applies_to
LEFT JOIN sys_db_object cls            ON cls.name    = ci.sys_class_name
LEFT JOIN cmdb_ci_business_app ba      ON ba.sys_id   = b.applies_to
LEFT JOIN sn_bcm_timeframe rto         ON rto.sys_id  = b.finalized_rto
LEFT JOIN sn_bcm_timeframe calc        ON calc.sys_id = b.recovery_time_objective
LEFT JOIN sn_bcm_timeframe adj         ON adj.sys_id  = b.adjusted_rto
LEFT JOIN sn_bcm_timeframe rpo         ON rpo.sys_id  = b.finalized_rpo
LEFT JOIN sn_bcm_timeframe mtpd        ON mtpd.sys_id = b.maximum_tolerable_period_of_disruption
LEFT JOIN sn_bcm_recovery_tier tier    ON tier.sys_id = b.recovery_tier
LEFT JOIN sys_user lead                ON lead.sys_id = b.bcm_lead
LEFT JOIN sys_user own                 ON own.sys_id  = b.assigned_to
LEFT JOIN sys_user_group grp           ON grp.sys_id  = b.owner_group
LEFT JOIN choice_en st                 ON st.name = 'sn_bia_analysis' AND st.element = 'state'
                                      AND st.value = CAST(b.state AS VARCHAR(40))
LEFT JOIN sn_bia_dependency d          ON d.impact_analysis = b.sys_id
LEFT JOIN cmdb_ci dci                  ON dci.sys_id  = d.configuration_item
LEFT JOIN sys_db_object dcls           ON dcls.name   = dci.sys_class_name
LEFT JOIN sn_bcm_timeframe req         ON req.sys_id  = d.required_recovery_timeframe
LEFT JOIN sn_bcm_timeframe rbk         ON rbk.sys_id  = d.required_data_backup
LEFT JOIN sn_bcm_timeframe drto        ON drto.sys_id = d.recovery_time_objective
LEFT JOIN sn_bcm_timeframe drpo        ON drpo.sys_id = d.recovery_point_objective
LEFT JOIN sn_bcm_recovery_tier dtier   ON dtier.sys_id = d.recovery_tier
LEFT JOIN sn_bia_analysis rel          ON rel.sys_id  = d.related_item_bia
WHERE b.rn = 1
ORDER BY rto.starts_at, b.name, dci.name;
```

- `ORDER BY rto.starts_at` lists the strictest (shortest) RTO first. Never order by `rto.name`.
- For a business process join `cmdb_ci_business_process` on `sys_id = b.applies_to` instead of `ba` and select `owned_by` (join `sys_user` for its name).
- Upstream view (who depends on this element): join `sn_bia_dependency up ON up.related_item_bia = b.sys_id`, then the owning BIA `up.impact_analysis`.
- Summary per BIA: group the query above by `task_sys_id` and add `COUNT(DISTINCT dep_ci_sys_id)` and `SUM(CASE WHEN dep_rto_check = 'gap' THEN 1 ELSE 0 END)`.

### Replicator notes

- **Per-class tables.** `sn_bia_analysis` extends `task`. If your replicator writes only `task`, read `task WHERE sys_class_name = 'sn_bia_analysis'` for `number`, `state`, `assigned_to`, and join `sn_bia_analysis` on `sys_id` for the BIA columns.
- **Durations.** If `starts_at` arrives as a number (seconds or milliseconds), compare numbers. If it arrives as text in another format, normalise it first.
- **`dv_` columns** (`dv_finalized_rto`, `dv_state`) can replace the lookup joins for labels. Keep the raw sys_ids for joins and the `starts_at` join for sorting.
- **Glide list.** `recovery_time_objectives` is a comma-separated sys_id string. The `LIKE` test above needs the delimiters on both sides.

## Notes / pitfalls

- **Finalized vs calculated vs adjusted.** `recovery_time_objective` / `recovery_point_objective` come from the assessment. `adjusted_rto` / `adjusted_rpo` are manual overrides with a reason. `finalized_*` is what the workspace lists and reports show. Report `finalized_*` and show the others only to explain a difference.
- **Timeframes are records, not numbers.** Two instances can have different timeframe sets. Compare across instances by `starts_at`, not by name or sys_id.
- **Tier vs RTO.** Per the docs the application assigns the tier from the RTO (the tier whose timeframe list contains it). `rto_in_tier = 'no'` points to a manual change or a changed tier configuration.
- **Dependency RTO columns are copies.** On `sn_bia_dependency`, `recovery_time_objective`, `recovery_point_objective` and `recovery_tier` (labels "Related item finalized RTO/RPO", "Related item recovery tier") belong to the dependency's own BIA. They are not this BIA's requirement. The requirement is `required_recovery_timeframe` / `required_data_backup`.
- **document_id.** `applies_to` and `depends_on` cannot be dot-walked in REST. In views and SQL, join them on `sys_id` and filter on the companion table column.

## Gaps

- No BIA data on the checked PDI. All columns are verified in `sys_dictionary`, but the queries have not been run against rows. The `starts_at` storage format in a replica is not verified.
- `sn_bia_dependency.state` and `relationship_source` choice values were not in the export.
- `cmdb_ci_business_app.business_criticality` vs BIA tier alignment is not documented. Treat them as independent.
- `sys_choice` and `sys_db_object` are platform metadata tables, not covered by schema/.
