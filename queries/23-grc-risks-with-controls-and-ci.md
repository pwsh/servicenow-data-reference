---
title: "Risks with their controls and the affected CI (GRC: Risk Management)"
kind: query
release: brazil
base_table: sn_risk_risk
tags: [grc, risk, sn_risk_risk, sn_risk_m2m_risk_control, sn_compliance_control, sn_grc_profile, cmdb_ci, residual-risk, inherent-risk, ALE, control, store-app]
uses:
  - sn_risk_risk.sys_id
  - sn_risk_risk.number
  - sn_risk_risk.name
  - sn_risk_risk.state
  - sn_risk_risk.response
  - sn_risk_risk.owner
  - sn_risk_risk.owning_group
  - sn_risk_risk.statement
  - sn_risk_risk.profile
  - sn_risk_risk.score
  - sn_risk_risk.residual_score
  - sn_risk_risk.calculated_score
  - sn_risk_risk.inherent_ale
  - sn_risk_risk.residual_ale
  - sn_risk_definition.sys_id
  - sn_risk_definition.name
  - sn_risk_m2m_risk_control.sn_risk_risk
  - sn_risk_m2m_risk_control.sn_compliance_control
  - sn_compliance_control.sys_id
  - sn_compliance_control.number
  - sn_compliance_control.name
  - sn_compliance_control.state
  - sn_compliance_control.status
  - sn_compliance_control.owner
  - sn_grc_profile.sys_id
  - sn_grc_profile.name
  - sn_grc_profile.cmdb_ci
  - cmdb_ci.sys_id
  - cmdb_ci.name
  - cmdb_ci.sys_class_name
  - cmdb_ci.owned_by
  - cmdb_ci.support_group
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
rest_paths:
  - sn_risk_risk:profile.name
  - sn_risk_risk:profile.cmdb_ci
  - sn_risk_risk:profile.cmdb_ci.name
  - sn_risk_risk:profile.cmdb_ci.sys_class_name
  - sn_risk_risk:profile.cmdb_ci.owned_by.name
  - sn_risk_risk:profile.cmdb_ci.support_group.name
  - sn_risk_risk:statement.name
  - sn_risk_risk:owner.name
  - sn_risk_risk:owning_group.name
  - sn_risk_m2m_risk_control:sn_compliance_control.number
  - sn_risk_m2m_risk_control:sn_compliance_control.name
  - sn_risk_m2m_risk_control:sn_compliance_control.state
  - sn_risk_m2m_risk_control:sn_compliance_control.status
  - sn_risk_m2m_risk_control:sn_compliance_control.owner.name
---

# Risks with their controls and the affected CI

> **Store app.** `sn_risk_*` comes from GRC: Risk Management, `sn_compliance_control` from GRC: Policy and Compliance Management and `sn_grc_*` from GRC: Profiles. None is on a base instance; see [plugins/grc-risk-management.md](../plugins/grc-risk-management.md). The columns and choice values were checked on a Brazil instance with demo data loaded. The queries themselves have not been run.

**TL;DR for models:** One `sn_risk_risk` row is one risk statement applied to one entity. The CI is reached through the entity: `sn_risk_risk.profile` → `sn_grc_profile.cmdb_ci` → `cmdb_ci`. The controls that reduce the risk are in the many-to-many table `sn_risk_m2m_risk_control`. The three scores (`score` inherent, `residual_score`, `calculated_score`) are **references** to `sn_risk_criteria`, not numbers, so never sort or average the column itself. The currency columns `inherent_ale` and `residual_ale` are amounts. Keys: `risk_sys_id`, `control_sys_id`, `ci_sys_id`.

## Join map

| From | Column | To | Note |
|---|---|---|---|
| `sn_risk_risk` | `profile` (from `sn_grc_item`) | `sn_grc_profile` | The entity that carries the risk |
| `sn_grc_profile` | `cmdb_ci` | `cmdb_ci` | Empty for entities that are not CIs. The SQL keeps those risks with a left join |
| `sn_risk_risk` | `statement` | `sn_risk_definition` | The risk statement, shared by many risks |
| `sn_risk_m2m_risk_control` | `sn_risk_risk`, `sn_compliance_control` | risk, control | Zero, one or many controls per risk |
| `sn_risk_risk` | `score`, `residual_score`, `calculated_score` | `sn_risk_criteria` | Score label is in `display_value`. The table is not in schema/ |
| `sn_risk_risk` | `owner`, `owning_group` | `sys_user`, `sys_user_group` | Risk owner |

## Values to map

| Column | Values (`sys_choice`) |
|---|---|
| `sn_risk_risk.state` | `draft`, `assess`, `review`, `respond`, `monitor`, `retired` |
| `sn_risk_risk.response` | `Accept`, `Avoid`, `Mitigate`, `Transfer` (stored with a capital letter) |
| `sn_compliance_control.status` | `compliant`, `non_compliant`, `not_applicable` |

## REST Table API

### Step 1: current risks with CI and owner

```text
state!=retired^profile.cmdb_ciISNOTEMPTY^ORDERBYnumber
```

```http
GET https://<instance>.service-now.com/api/now/table/sn_risk_risk?sysparm_query=state%21%3Dretired%5Eprofile.cmdb_ciISNOTEMPTY%5EORDERBYnumber&sysparm_fields=sys_id,number,name,state,response,statement,statement.name,score,residual_score,calculated_score,inherent_ale,residual_ale,owner.name,owning_group.name,profile,profile.name,profile.cmdb_ci,profile.cmdb_ci.name,profile.cmdb_ci.sys_class_name,profile.cmdb_ci.owned_by.name,profile.cmdb_ci.support_group.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

- `sys_id.value` is `risk_sys_id` and `profile.cmdb_ci.value` is `ci_sys_id`.
- `score.display_value` and `residual_score.display_value` give the label of the criteria record.
- One CI: replace the second condition with `profile.cmdb_ci=<ci sys_id>`.

### Step 2: controls of those risks

```http
GET https://<instance>.service-now.com/api/now/table/sn_risk_m2m_risk_control?sysparm_query=sn_risk_riskIN<risk_ids>&sysparm_fields=sn_risk_risk,sn_compliance_control,sn_compliance_control.number,sn_compliance_control.name,sn_compliance_control.state,sn_compliance_control.status,sn_compliance_control.owner.name&sysparm_display_value=all&sysparm_exclude_reference_link=true&sysparm_limit=10000
```

Join on `sn_risk_risk.value`. A risk that is missing from this answer has no control.

## Database view (sys_db_view)

View `u_grc_risk_ctl_ci_v`: one row per risk × control.

| Order | Table | Variable prefix | Where clause | Left join |
|---|---|---|---|---|
| 100 | `sn_risk_risk` | `rsk` | *(blank)* | — |
| 200 | `sn_grc_profile` | `ent` | `ent_sys_id=rsk_profile` | true |
| 300 | `cmdb_ci` | `ci` | `ci_sys_id=ent_cmdb_ci` | true |
| 400 | `sys_user` | `own` | `own_sys_id=rsk_owner` | true |
| 500 | `sys_user_group` | `sg` | `sg_sys_id=ci_support_group` | true |
| 600 | `sn_risk_m2m_risk_control` | `rc` | `rc_sn_risk_risk=rsk_sys_id` | true |
| 700 | `sn_compliance_control` | `ctl` | `ctl_sys_id=rc_sn_compliance_control` | true |

```http
GET https://<instance>.service-now.com/api/now/table/u_grc_risk_ctl_ci_v?sysparm_query=rsk_state%21%3Dretired%5EORDERBYrsk_number&sysparm_fields=rsk_sys_id,rsk_number,rsk_name,rsk_state,rsk_response,rsk_score,rsk_residual_score,own_name,ent_name,ci_sys_id,ci_name,ci_sys_class_name,sg_name,ctl_sys_id,ctl_number,ctl_name,ctl_status&sysparm_display_value=true&sysparm_exclude_reference_link=true&sysparm_limit=1000
```

## Warehouse SQL (ANSI)

**Microsoft SQL Server:** use [mssql/23-grc-risks-with-controls-and-ci.md](mssql/23-grc-risks-with-controls-and-ci.md), which has complete T-SQL statements.

### Risks with every control

One row per risk and control. Risks without a control and risks without a CI stay in the result.

```sql
WITH choice_en AS (
  SELECT name, element, value, MIN(label) AS label
  FROM sys_choice
  WHERE language = 'en' AND inactive = false
  GROUP BY name, element, value
),
risk_control AS (                          -- current controls only
  SELECT m.sn_risk_risk AS risk_sys_id, c.sys_id, c.number, c.name, c.status, c.owner
  FROM sn_risk_m2m_risk_control m
  JOIN sn_compliance_control c ON c.sys_id = m.sn_compliance_control
  WHERE c.state <> 'retired'
)
SELECT
  r.sys_id               AS risk_sys_id,
  r.number               AS risk_number,
  r.name                 AS risk_name,
  st.name                AS risk_statement,
  rs.label               AS risk_state,
  rr.label               AS risk_response,
  r.score                AS inherent_score_sys_id,
  r.residual_score       AS residual_score_sys_id,
  r.inherent_ale,
  r.residual_ale,
  ro.name                AS risk_owner,
  rg.name                AS risk_owning_group,
  e.name                 AS entity_name,
  ci.sys_id              AS ci_sys_id,
  ci.name                AS ci_name,
  ci.sys_class_name      AS ci_class,
  cio.name               AS ci_owner,
  sg.name                AS ci_support_group,
  rc.sys_id              AS control_sys_id,
  rc.number              AS control_number,
  rc.name                AS control_name,
  cs.label               AS control_status,
  cow.name               AS control_owner
FROM sn_risk_risk r
LEFT JOIN sn_risk_definition st  ON st.sys_id  = r.statement
LEFT JOIN sn_grc_profile e       ON e.sys_id   = r.profile
LEFT JOIN cmdb_ci ci             ON ci.sys_id  = e.cmdb_ci
LEFT JOIN sys_user ro            ON ro.sys_id  = r.owner
LEFT JOIN sys_user_group rg      ON rg.sys_id  = r.owning_group
LEFT JOIN sys_user cio           ON cio.sys_id = ci.owned_by
LEFT JOIN sys_user_group sg      ON sg.sys_id  = ci.support_group
LEFT JOIN risk_control rc        ON rc.risk_sys_id = r.sys_id
LEFT JOIN sys_user cow           ON cow.sys_id = rc.owner
LEFT JOIN choice_en rs           ON rs.name = 'sn_risk_risk' AND rs.element = 'state' AND rs.value = r.state
LEFT JOIN choice_en rr           ON rr.name = 'sn_risk_risk' AND rr.element = 'response' AND rr.value = r.response
LEFT JOIN choice_en cs           ON cs.name = 'sn_compliance_control' AND cs.element = 'status' AND cs.value = rc.status
WHERE r.state <> 'retired'
ORDER BY ci.name, r.number, rc.number;
```

For score labels, join `sn_risk_criteria` once per score on `sys_id = r.score` (and `r.residual_score`) and select its `display_value` column.

### One row per risk, with control counts

```sql
SELECT
  r.sys_id               AS risk_sys_id,
  r.number               AS risk_number,
  r.name                 AS risk_name,
  ci.sys_id              AS ci_sys_id,
  ci.name                AS ci_name,
  r.residual_ale,
  COUNT(DISTINCT c.sys_id) AS controls,
  COUNT(DISTINCT CASE WHEN c.status = 'non_compliant' THEN c.sys_id END) AS controls_non_compliant
FROM sn_risk_risk r
LEFT JOIN sn_grc_profile e           ON e.sys_id  = r.profile
LEFT JOIN cmdb_ci ci                 ON ci.sys_id = e.cmdb_ci
LEFT JOIN sn_risk_m2m_risk_control m ON m.sn_risk_risk = r.sys_id
LEFT JOIN sn_compliance_control c    ON c.sys_id  = m.sn_compliance_control AND c.state <> 'retired'
WHERE r.state <> 'retired'
GROUP BY r.sys_id, r.number, r.name, ci.sys_id, ci.name, r.residual_ale
ORDER BY controls_non_compliant DESC, r.number;
```

`controls = 0` lists risks that nothing reduces. `controls_non_compliant > 0` lists risks whose controls are failing.

### Replicator notes

- **Per-class tables.** `number`, `name`, `state`, `owner` and `profile` of a risk are defined on `sn_grc_item`. If your replica keeps only a class's own columns in `sn_risk_risk`, join `sn_grc_item` on `sys_id` for them.
- **Currency.** `inherent_ale` and `residual_ale` are currency columns. Replicas differ in whether they store the plain amount or an amount with a currency code.

## Notes / pitfalls

- **Never sum money over the detail rows.** A risk with four controls repeats its ALE four times. Use the second statement.
- **The control's entity can differ from the risk's entity.** The CI shown here is the CI of the risk.
- **Not every risk table.** Third-party (vendor) risk assessments are in `sn_vdr_risk_asmt_assessment`. `change_request.risk` and vulnerability risk scores are unrelated.

## Gaps

- The queries have not been run on rows.
- `sn_risk_criteria` is described only here, not in schema/. `sys_choice` is a platform table, also not in schema/.
