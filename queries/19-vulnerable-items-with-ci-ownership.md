---
title: "Open vulnerable items with vulnerability, CI ownership and remediation task (Vulnerability Response)"
kind: query
release: brazil
base_table: sn_vul_vulnerable_item
tags: [vulnerability-response, sn_vul_vulnerable_item, sn_vul_entry, sn_vul_vulnerability, sn_vul_m2m_vul_group_item, cmdb_ci, ownership, support_group, assignment_group, cvss, severity, risk-score, remediation-task, store-app]
uses:
  - sn_vul_m2m_vul_group_item.sn_vul_vulnerable_item
  - sn_vul_m2m_vul_group_item.sn_vul_vulnerability
  - sn_vul_m2m_vul_group_item.sn_vul_is_manual
  - sn_vul_vulnerable_item.sys_id
  - sn_vul_vulnerable_item.number
  - sn_vul_vulnerable_item.state
  - sn_vul_vulnerable_item.substate
  - sn_vul_vulnerable_item.active
  - sn_vul_vulnerable_item.risk_score
  - sn_vul_vulnerable_item.risk_rating
  - sn_vul_vulnerable_item.vulnerability
  - sn_vul_vulnerable_item.cmdb_ci
  - sn_vul_vulnerable_item.src_ci
  - sn_vul_vulnerable_item.assignment_group
  - sn_vul_vulnerable_item.assigned_to
  - sn_vul_vulnerable_item.first_found_dt_tm
  - sn_vul_vulnerable_item.last_found_dt_tm
  - sn_vul_vulnerable_item.ttr_target_date
  - sn_vul_vulnerable_item.ttr_status
  - sn_vul_vulnerable_item.is_in_group
  - sn_vul_vulnerable_item.source
  - sn_vul_entry.sys_id
  - sn_vul_entry.id
  - sn_vul_entry.summary
  - sn_vul_entry.normalized_severity
  - sn_vul_entry.score
  - sn_vul_entry.v3_base_score
  - sn_vul_entry.v3_base_severity
  - sn_vul_entry.cisa_exists
  - sn_vul_entry.sys_class_name
  - sn_vul_vulnerability.sys_id
  - sn_vul_vulnerability.number
  - sn_vul_vulnerability.short_description
  - sn_vul_vulnerability.state
  - sn_vul_vulnerability.active
  - sn_vul_vulnerability.assignment_group
  - sn_vul_vulnerability.assigned_to
  - sn_vul_vulnerability.ttr_target_date
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.owned_by
  - cmdb_ci.managed_by
  - cmdb_ci.support_group
  - cmdb_ci.assignment_group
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
  - sn_vul_vulnerable_item:vulnerability.id
  - sn_vul_vulnerable_item:vulnerability.summary
  - sn_vul_vulnerable_item:vulnerability.normalized_severity
  - sn_vul_vulnerable_item:vulnerability.score
  - sn_vul_vulnerable_item:vulnerability.v3_base_score
  - sn_vul_vulnerable_item:vulnerability.v3_base_severity
  - sn_vul_vulnerable_item:vulnerability.cisa_exists
  - sn_vul_vulnerable_item:vulnerability.sys_class_name
  - sn_vul_vulnerable_item:cmdb_ci.name
  - sn_vul_vulnerable_item:cmdb_ci.sys_class_name
  - sn_vul_vulnerable_item:cmdb_ci.owned_by.name
  - sn_vul_vulnerable_item:cmdb_ci.managed_by.name
  - sn_vul_vulnerable_item:cmdb_ci.support_group.name
  - sn_vul_vulnerable_item:cmdb_ci.assignment_group.name
  - sn_vul_vulnerable_item:assignment_group.name
  - sn_vul_vulnerable_item:assigned_to.name
  - sn_vul_vulnerability:assignment_group.name
  - sn_vul_vulnerability:assigned_to.name
---

# Open vulnerable items with vulnerability, CI ownership and remediation task

> **Store app.** All `sn_vul_*` tables come from the Vulnerability Response store app (scope `sn_vul`, checked with version 30.10.4 on a Brazil Patch 2 PDI). They do not exist on an instance without it. These queries were checked against the schema only. Demo data was loaded on the checked PDI later (10,015 vulnerable items), but the queries have not been run on it. See [plugins/vulnerability-response.md](../plugins/vulnerability-response.md).

**TL;DR for models:** One output row per open vulnerable item (VI) and remediation task. Start from `sn_vul_vulnerable_item` with `active = true`. Dot-walk `vulnerability` to `sn_vul_entry` for the ID (CVE, QID ...), severity and CVSS. Dot-walk `cmdb_ci` to the CI for class, owner and support group. The VI's own `assignment_group` / `assigned_to` is the **remediation owner**, which is a different thing from the CI's `support_group`. The remediation task (`sn_vul_vulnerability`, extends `task`) is **not** a column on the VI. It is linked through the M2M table `sn_vul_m2m_vul_group_item`, so it takes an extra REST call, an extra view table or an extra SQL join. Keys: `task_sys_id` is the VI's `sys_id`, `number` is the VI number, `ci_sys_id` is the VI's `cmdb_ci`.

## Join map

| From | Column | To | Note |
|---|---|---|---|
| `sn_vul_vulnerable_item` | `vulnerability` | `sn_vul_entry` | Includes the subclasses `sn_vul_nvd_entry` (CVE) and `sn_vul_third_party_entry` (scanner ID). Show `id`, not the reference display value (see Notes). |
| `sn_vul_vulnerable_item` | `cmdb_ci` | `cmdb_ci` | The matched CMDB CI. May be an Unmatched CI placeholder (`sn_sec_cmn_unmatched_ci`) when the scanner host was not matched. |
| `sn_vul_vulnerable_item` | `src_ci` | `sn_sec_cmn_src_ci` | Discovered item, the scanner's host record. Not in schema/; read it only when `cmdb_ci` is empty or suspicious. |
| `sn_vul_vulnerable_item` | `assignment_group`, `assigned_to` | `sys_user_group`, `sys_user` | Remediation owner of the VI. |
| `cmdb_ci` | `owned_by`, `managed_by` | `sys_user` | CI owner and manager. |
| `cmdb_ci` | `support_group`, `assignment_group` | `sys_user_group` | CI support group and CI change/assignment group. |
| `sn_vul_m2m_vul_group_item` | `sn_vul_vulnerable_item` → VI, `sn_vul_vulnerability` → task | `sn_vul_vulnerability` | Only path from a VI to its remediation task(s). A VI can be in zero, one or several tasks. `sn_vul_vulnerable_item.is_in_group` says whether one exists. |
| `sn_vul_vulnerability` | `assignment_group`, `assigned_to` (from `task`) | `sys_user_group`, `sys_user` | Team that owns the remediation task. |

## Values to map

| Column | Values (`sys_choice`) |
|---|---|
| `sn_vul_vulnerable_item.state` | 1 Open, 2 Under Investigation, 10 Awaiting Implementation, 11 In Review, 12 Deferred, 101 Resolved, 3 Closed (name = `sn_vul_vulnerable_item`) |
| `sn_vul_vulnerable_item.substate` | Depends on state, for example 4 Fixed, 22 False Positive, 2 Risk Accepted, 6 Stale, 8 CI Decommissioned (full list in [tables/sn_vul_vulnerable_item.md](../tables/sn_vul_vulnerable_item.md)) |
| `sn_vul_vulnerable_item.risk_rating`, `sn_vul_entry.normalized_severity` | 1 Critical, 2 High, 3 Medium, 4 Low, 5 None |
| `sn_vul_vulnerability.state` | Same scale as the VI. The values are stored under name = `sn_vul_vulnerability`, element = `state` (the column itself is inherited from `task`). |
| `sn_vul_entry.v3_base_severity` | String: NONE, LOW, MEDIUM, HIGH, CRITICAL |

Use `active` to tell open from closed. Every state except Closed counts as active, so Resolved (101) and Deferred (12) VIs are most likely still `active` (from the dictionary hints that define active as non-closed; not checked in data).

## REST Table API

### Step 1: open VIs with vulnerability and CI ownership

```text
active=true^ORDERBYDESCrisk_score
```

Add `^assignment_group=<group sys_id>` for one remediation team, `^cmdb_ci=<ci sys_id>` for one CI, or `^cmdb_ci.support_group=<group sys_id>` for every CI that one group supports.

```http
GET https://<instance>.service-now.com/api/now/table/sn_vul_vulnerable_item?sysparm_query=active%3Dtrue%5EORDERBYDESCrisk_score&sysparm_fields=sys_id,number,state,substate,risk_score,risk_rating,source,first_found_dt_tm,last_found_dt_tm,ttr_target_date,ttr_status,is_in_group,vulnerability,vulnerability.id,vulnerability.summary,vulnerability.normalized_severity,vulnerability.score,vulnerability.v3_base_score,vulnerability.v3_base_severity,vulnerability.cisa_exists,vulnerability.sys_class_name,cmdb_ci,cmdb_ci.name,cmdb_ci.sys_class_name,cmdb_ci.owned_by.name,cmdb_ci.managed_by.name,cmdb_ci.support_group.name,cmdb_ci.assignment_group.name,src_ci,assignment_group,assignment_group.name,assigned_to.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

- `sys_id.value` is `task_sys_id`. `cmdb_ci.value` is `ci_sys_id`, so rename it client-side.
- Use `vulnerability.id.value` for the vulnerability ID. `vulnerability.display_value` may show a classification value instead (see Notes).
- `vulnerability.sys_class_name.value` is `sn_vul_nvd_entry` for a CVE and `sn_vul_third_party_entry` for a scanner ID.
- With `display_value=all`, `state` and `risk_rating` return `{display_value, value}`. Filter on the values.

### Step 2: remediation task links for those VIs

Collect the VI sys_ids that have `is_in_group.value = true`:

```text
sn_vul_vulnerable_itemIN<vi1>,<vi2>,...
```

```http
GET https://<instance>.service-now.com/api/now/table/sn_vul_m2m_vul_group_item?sysparm_query=sn_vul_vulnerable_itemIN<vi_ids>&sysparm_fields=sn_vul_vulnerable_item,sn_vul_vulnerability,sn_vul_is_manual&sysparm_display_value=false&sysparm_exclude_reference_link=true&sysparm_limit=10000
```

### Step 3: the remediation tasks

```http
GET https://<instance>.service-now.com/api/now/table/sn_vul_vulnerability?sysparm_query=sys_idIN<task_ids from step 2>&sysparm_fields=sys_id,number,short_description,state,active,assignment_group,assignment_group.name,assigned_to.name,ttr_target_date&sysparm_display_value=all&sysparm_exclude_reference_link=true
```

On the client, join step 1 to step 2 on the VI sys_id, then step 2 to step 3 on the task sys_id. Keep VIs with no task (`is_in_group = false`) and leave their task columns empty.

### Counts per CI support group (Aggregate API)

```http
GET https://<instance>.service-now.com/api/now/stats/sn_vul_vulnerable_item?sysparm_query=active%3Dtrue&sysparm_count=true&sysparm_group_by=cmdb_ci.support_group,risk_rating&sysparm_display_value=true
```

## Database view (sys_db_view)

View `u_vul_vi_owner_v`: one row per open VI × remediation task. VIs without a task still appear because every join is a left join.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sn_vul_vulnerable_item` | `vi` | *(blank)* | — |
| 200 | `sn_vul_entry` | `ve` | `ve_sys_id=vi_vulnerability` | true |
| 300 | `cmdb_ci` | `ci` | `ci_sys_id=vi_cmdb_ci` | true |
| 400 | `sys_user` | `own` | `own_sys_id=ci_owned_by` | true |
| 500 | `sys_user_group` | `sg` | `sg_sys_id=ci_support_group` | true |
| 600 | `sys_user_group` | `ag` | `ag_sys_id=vi_assignment_group` | true |
| 700 | `sn_vul_m2m_vul_group_item` | `vgi` | `vgi_sn_vul_vulnerable_item=vi_sys_id` | true |
| 800 | `sn_vul_vulnerability` | `rt` | `rt_sys_id=vgi_sn_vul_vulnerability` | true |
| 900 | `sys_user_group` | `rtg` | `rtg_sys_id=rt_assignment_group` | true |

```text
vi_active=true^ORDERBYDESCvi_risk_score
```

```http
GET https://<instance>.service-now.com/api/now/table/u_vul_vi_owner_v?sysparm_query=vi_active%3Dtrue%5EORDERBYDESCvi_risk_score&sysparm_fields=vi_sys_id,vi_number,vi_state,vi_risk_score,vi_risk_rating,ve_id,ve_normalized_severity,ve_v3_base_score,ve_score,ci_sys_id,ci_name,ci_sys_class_name,own_name,sg_name,ag_name,rt_number,rt_state,rtg_name&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

- `vi_sys_id` is `task_sys_id`, and `ci_sys_id` is exposed because the CI table has prefix `ci`.
- `vi_state`, `vi_risk_rating`, `ve_normalized_severity`, `rt_state` and `ci_sys_class_name` are raw values in the view. `sysparm_display_value=true` turns them into labels.
- A VI in two remediation tasks gives two rows. Count with `COUNT(DISTINCT vi_sys_id)`.
- The tables are in the `sn_vul` application scope. If the view is created in global scope and returns no rows for `sn_vul_*` tables, check the cross-scope access settings and read ACLs. This is likely the cause but was not tested (no data on the checked instance).

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/19-vulnerable-items-with-ci-ownership.md](mssql/19-vulnerable-items-with-ci-ownership.md), which has complete T-SQL statements.

### Detail: one row per open VI × remediation task

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
vi_task AS (
  SELECT m.sn_vul_vulnerable_item AS vi_sys_id,
         rt.sys_id                AS rt_sys_id,
         rt.number                AS rt_number,
         rt.short_description     AS rt_short_description,
         rt.state                 AS rt_state,
         rt.active                AS rt_active,
         rt.assignment_group      AS rt_assignment_group,
         rt.assigned_to           AS rt_assigned_to,
         rt.ttr_target_date       AS rt_target
  FROM sn_vul_m2m_vul_group_item m
  JOIN sn_vul_vulnerability rt ON rt.sys_id = m.sn_vul_vulnerability
)
SELECT
  vi.sys_id                 AS task_sys_id,
  vi.number                 AS number,
  COALESCE(vst.label, CAST(vi.state AS VARCHAR(40)))   AS vi_state,
  vss.label                 AS vi_substate,
  vi.risk_score,
  vrr.label                 AS vi_risk_rating,
  vi.source                 AS scanner_source,
  vi.first_found_dt_tm,
  vi.last_found_dt_tm,
  vi.ttr_target_date        AS vi_remediation_target,
  vi.ttr_status             AS vi_remediation_status,
  ve.id                     AS vulnerability_id,
  vcls.label                AS vulnerability_kind,
  ve.summary                AS vulnerability_summary,
  sev.label                 AS severity,
  ve.v3_base_score          AS cvss_v3,
  ve.v3_base_severity       AS cvss_v3_severity,
  ve.score                  AS cvss_v2,
  ve.cisa_exists            AS cisa_kev,
  vi.cmdb_ci                AS ci_sys_id,
  ci.name                   AS ci_name,
  cls.label                 AS ci_class,
  own.name                  AS ci_owned_by,
  mgr.name                  AS ci_managed_by,
  sg.name                   AS ci_support_group,
  cag.name                  AS ci_assignment_group,
  ag.name                   AS vi_assignment_group,
  asg.name                  AS vi_assigned_to,
  t.rt_number               AS remediation_task,
  t.rt_short_description    AS remediation_task_title,
  rst.label                 AS remediation_task_state,
  rtg.name                  AS remediation_task_group,
  rta.name                  AS remediation_task_assigned_to,
  t.rt_target               AS remediation_task_target
FROM sn_vul_vulnerable_item vi
LEFT JOIN sn_vul_entry   ve   ON ve.sys_id   = vi.vulnerability
LEFT JOIN cmdb_ci        ci   ON ci.sys_id   = vi.cmdb_ci
LEFT JOIN sys_user       own  ON own.sys_id  = ci.owned_by
LEFT JOIN sys_user       mgr  ON mgr.sys_id  = ci.managed_by
LEFT JOIN sys_user_group sg   ON sg.sys_id   = ci.support_group
LEFT JOIN sys_user_group cag  ON cag.sys_id  = ci.assignment_group
LEFT JOIN sys_user_group ag   ON ag.sys_id   = vi.assignment_group
LEFT JOIN sys_user       asg  ON asg.sys_id  = vi.assigned_to
LEFT JOIN vi_task        t    ON t.vi_sys_id = vi.sys_id
LEFT JOIN sys_user_group rtg  ON rtg.sys_id  = t.rt_assignment_group
LEFT JOIN sys_user       rta  ON rta.sys_id  = t.rt_assigned_to
LEFT JOIN sys_db_object  cls  ON cls.name    = ci.sys_class_name
LEFT JOIN sys_db_object  vcls ON vcls.name   = ve.sys_class_name
LEFT JOIN choice_en vst ON vst.name = 'sn_vul_vulnerable_item' AND vst.element = 'state'
                       AND vst.value = CAST(vi.state AS VARCHAR(40))
LEFT JOIN choice_en vss ON vss.name = 'sn_vul_vulnerable_item' AND vss.element = 'substate'
                       AND vss.value = CAST(vi.substate AS VARCHAR(40))
LEFT JOIN choice_en vrr ON vrr.name = 'sn_vul_vulnerable_item' AND vrr.element = 'risk_rating'
                       AND vrr.value = CAST(vi.risk_rating AS VARCHAR(40))
LEFT JOIN choice_en sev ON sev.name = 'sn_vul_entry' AND sev.element = 'normalized_severity'
                       AND sev.value = CAST(ve.normalized_severity AS VARCHAR(40))
LEFT JOIN choice_en rst ON rst.name = 'sn_vul_vulnerability' AND rst.element = 'state'
                       AND rst.value = CAST(t.rt_state AS VARCHAR(40))
WHERE vi.active = true
ORDER BY vi.risk_score DESC, vi.number, t.rt_number;
```

- To keep only remediation tasks that are still open, put `AND rt.active = true` in the `vi_task` CTE (closed tasks then drop out, but the VI row stays).
- The severity choices are stored under `name = 'sn_vul_entry'`. Subclass rows (`sn_vul_nvd_entry`, `sn_vul_third_party_entry`) normally use the base list. If your instance overrides the list per class, add a second join on `name = ve.sys_class_name` and wrap the two in `COALESCE`, as in query 01.

### Summary: open VIs per CI support group and severity

```sql
SELECT
  COALESCE(sg.name, '(no CI support group)') AS ci_support_group,
  sev.label                                  AS severity,
  COUNT(*)                                   AS open_vis,
  COUNT(DISTINCT vi.cmdb_ci)                 AS cis,
  SUM(CASE WHEN vi.ttr_status = 'past_due' THEN 1 ELSE 0 END) AS past_target,
  MAX(vi.risk_score)                         AS max_risk_score
FROM sn_vul_vulnerable_item vi
LEFT JOIN sn_vul_entry   ve ON ve.sys_id = vi.vulnerability
LEFT JOIN cmdb_ci        ci ON ci.sys_id = vi.cmdb_ci
LEFT JOIN sys_user_group sg ON sg.sys_id = ci.support_group
LEFT JOIN (SELECT value, MIN(label) AS label FROM sys_choice
           WHERE name = 'sn_vul_entry' AND element = 'normalized_severity'
             AND language = 'en' AND inactive = false
           GROUP BY value) sev ON sev.value = CAST(ve.normalized_severity AS VARCHAR(40))
WHERE vi.active = true
GROUP BY COALESCE(sg.name, '(no CI support group)'), sev.label, ve.normalized_severity
ORDER BY ci_support_group, ve.normalized_severity;
```

Replace `sg` with the VI's own `assignment_group` to count by remediation owner instead of CI support group. The two often differ.

### Replicator notes

- The VR tables are **not** task extensions, apart from `sn_vul_vulnerability`. A replicator that writes only `task` has the remediation tasks (`sys_class_name = 'sn_vul_vulnerability'`) but no VIs, detections or vulnerability entries. Replicate `sn_vul_vulnerable_item`, `sn_vul_entry` and `sn_vul_m2m_vul_group_item` explicitly.
- `sn_vul_entry` is a hierarchy. If your replicator writes per-class tables only, take the union of `sn_vul_nvd_entry`, `sn_vul_third_party_entry` and `sn_vul_app_vul_entry` (plus the base table) before joining on `vi.vulnerability`.
- `dv_` columns (`dv_state`, `dv_vulnerability`) replace the choice joins. Do not trust `dv_vulnerability` for the vulnerability ID; join `sn_vul_entry.id` instead.
- JSON references `{"link","value"}`: extract `value` first.

## Notes / pitfalls

- **Three owners, three columns.** `cmdb_ci.owned_by` / `support_group` describe the CI. `sn_vul_vulnerable_item.assignment_group` is the team that must fix this finding (normally set by VR assignment rules, often from the CI's support group, but it can differ). `sn_vul_vulnerability.assignment_group` is the team on the grouped remediation task. Report the one the question asks for.
- **Display value of `vulnerability`.** `sys_dictionary` flags three columns of `sn_vul_entry` as display fields (`id`, `classification`, `classification_type`). It is not verified which one the platform shows, so select `vulnerability.id` explicitly.
- **Severity is not risk.** Severity and CVSS belong to the vulnerability and are the same on every CI. `risk_score` / `risk_rating` are per VI and include asset criticality and exploit factors. Sort work by `risk_score`.
- **Deferred VIs** (state 12) are still `active`. Exclude them with `state!=12` if you only want actionable items.
- **Unmatched hosts.** `cmdb_ci` can point at an `sn_sec_cmn_unmatched_ci` placeholder (class label "Unmatched CI"). Such a CI usually has no owner or support group. Filter on `cmdb_ci.sys_class_name!=sn_sec_cmn_unmatched_ci` or list these rows separately for CMDB clean-up. Reading `src_ci` (the discovered item) shows the scanner's host data.
- **Application findings** live in `sn_vul_app_vulnerable_item` (an own table with `application_release` and `cmdb_ci`). Their tasks live in `sn_vul_app_vulnerability`, linked by `sn_vul_app_m2m_vul_group_item`. Apply the same pattern with those names. None of them is curated.

## Gaps

- No row-level test: the checked PDI has 0 VIs, 0 vulnerability entries and 0 remediation tasks.
- `sn_sec_cmn_src_ci` and `sn_sec_cmn_unmatched_ci` are not curated. They are described in [plugins/vulnerability-response.md](../plugins/vulnerability-response.md).
