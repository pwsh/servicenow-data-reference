---
plugin: business-impact-analysis
title: "GRC: Business Impact Analysis"
plugin_id: "sn_bia"
kind: store_app
labels: ["GRC: Business Impact Analysis", "GRC: Business Continuity Management - Core", "Document Templates", "GRC: Approver Configurator", "GRC: Common Workspace Elements", "GRC: Risk Shared Common Components"]
export: instance-bia
release: brazil
doc_type: plugin
---

# GRC: Business Impact Analysis

The Business Continuity Management (BCM) application that records business impact analyses: for each critical business process, business application or location it rates how a disruption would hurt the organisation over time, derives how fast it must be restored (RTO) and how much data may be lost (RPO), assigns a recovery tier and lists what it depends on. BCM leads and business or IT owners fill it in through the BCM workspace; continuity plans, crisis management and Operational Resilience read the approved results.

## What it adds

- sn_bia_analysis (extends task): one BIA per analysed element. applies_to / applies_to_table (document_id) name the business process, business application or other record; owner is task.assigned_to (relabelled 'BIA Owner'), plus owner_group and bcm_lead. Own state list 10 Draft, 20 In review, 30 Returned, 40 Pending approval, 50 Approved, 60 Archived.
- Recovery objectives as references to timeframe records (sn_bcm_timeframe): calculated RTO/RPO, manual adjusted RTO/RPO with a reason, finalized RTO/RPO (adjusted if set, else calculated) and MTPD. Recovery tier (sn_bcm_recovery_tier) groups RTO timeframes into criticality classes. Optional confidentiality, integrity and availability ratings.
- Impact assessment: per impact category (revenue, legal, reputation ...) a category result (sn_bia_category_result) with score and tolerable downtime, and per category and disruption duration a result row (sn_bia_result) holding the impact rating. Smart-assessment questionnaires (Smart Assessment Engine) can replace the built-in grid; their answers map to BIA fields.
- Dependency assessment: sn_bia_dependency rows list the CIs, locations and other elements the analysed element needs, with the required recovery timeframe and data backup, and, when the item has its own BIA (related_item_bia), that BIA's finalized RTO/RPO and tier. Dependencies can be refreshed from the CMDB relationship graph through dependency update configurations and snapshots.
- Configuration as application files (extend sys_metadata, travel in update sets): BIA templates (sn_bia_template), timeframes, recovery tiers, impact categories, ratings and questions, element definitions, score-to-timeframe mappings.
- Multi-level approvals through GRC: Approver Configurator; adds sysapproval_approver.sn_grc_appr_approval so each approver row points at its approval level.
- Document Templates (sn_doc) for generating PDF or Word reports of a BIA and routing them for fill, review or signature as document tasks (sn_doc_task).
- Shared GRC workspace configuration (sn_grc_workspace_*) used by the BCM Configurable Workspace.
- Per the store listing and docs: the app is meant to rank critical business functions and their dependencies, calculate RTO, RPO and recovery tier from configurable templates and impact categories, map dependencies, and link to CMDB business processes and applications.

## Install and dependencies

- Name: GRC: Business Impact Analysis (`sn_bia`)
- Kind: store_app
- Checked in export `instance-bia`. The installer recorded: GRC: Business Impact Analysis (store app sn_bia).
- Installed with it: GRC: Business Continuity Management - Core (sn_bcm); GRC: Approver Configurator (sn_grc_appr); Document Templates (sn_doc); GRC: Common Workspace Elements; GRC: Risk Shared Common Components
- Packages (`sys_package` names used in `plugin` tags): GRC: Business Impact Analysis, GRC: Business Continuity Management - Core, Document Templates, GRC: Approver Configurator, GRC: Common Workspace Elements, GRC: Risk Shared Common Components
- Requires:
  - Installing GRC: Business Impact Analysis also installs GRC: Business Continuity Management - Core, GRC: Business Continuity Management - Components and GRC: Approver Configurator (per the BCM and Store docs page). Document Templates, GRC: Common Workspace Elements and GRC: Risk Shared Common Components came with it on the PDI.
  - GRC Profile Dependencies (com.snc.grc_profile_dep) was installed earlier on the same instance (see grc-profile-dependencies); whether sn_bia strictly requires it is not verified.
  - RTO/RPO calculation for smart assessments needs the Smart Assessment Engine apps (sn_smart_asmt_*), referenced by sn_bia_template.impact_assessment_template; per the docs their version must match the BCM version.

## License

Part of the Business Continuity Management offering within Integrated Risk Management (IRM); a BCM subscription and store entitlement are needed in production. It could be installed from the store on a PDI.

## On the developer instance (PDI)

- Installed from the store on the Brazil Patch 2 PDI after the Security Incident Response install (export instance-bia compared with instance-sir).
- On curated tables the install added 2 tables (sn_bia_analysis, sn_doc_task, both extending task), 41 columns and 28 choices, including sysapproval_approver.sn_grc_appr_approval. The prefix export (sn_bia_, sn_bcm_, sn_doc_, sn_grc_) found 14 sn_bia_*, 32 sn_bcm_*, 13 sn_doc_*, 5 sn_grc_appr_* and 30 sn_grc_workspace_* tables plus sn_grc_choice.
- Row counts right after the install: 9 sn_bcm_timeframe, 13 sn_bcm_element_definition, 6 sn_bcm_phase, 1 sn_bia_dependency_update_config, 1 sn_doc_template; 0 BIAs, templates, recovery tiers, impact categories and ratings. The BCM demo data was not loaded, so tiers, categories, ratings and a template must be created before a BIA can be calculated.
- GRC: Business Continuity Planning (sn_bcp_*) and Crisis Management (sn_recovery_*) were not installed, so plan and event tables that reuse BIA results are absent.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_bia_analysis`](../tables/sn_bia_analysis.md) | One business impact analysis of a business process, business application, location or other element, with its RTO, RPO, MTPD, recovery tier, CIA ratings, owners and approval state. | BIA owners and owner groups create it in the BCM workspace from a template; contributors answer the assessments; the application calculates RTO, RPO and tier; BCM leads and managers review and approve; a weekly job archives expired ones. |
| [`sn_bia_dependency`](../tables/sn_bia_dependency.md) | One item the analysed element depends on, with required recovery timeframe and data backup and the related item's own BIA values. | Contributors in the dependency assessment, or the Update dependencies action and scheduled job that pull relationships from the CMDB. |
| `sn_bia_category_result` | One impact category of one BIA, with category score, tolerable downtime and completion state. | Created from the template when the BIA is built; updated by the application as ratings are entered. |
| [`sn_bia_result`](../tables/sn_bia_result.md) | Impact rating for one category at one disruption duration. | Business owners and contributors filling in the impact grid (legacy assessment). |
| `sn_bia_impact_analysis_response` | Answer to one impact analysis question in a category. | Contributors answering impact questions; read by the application to score the category. |
| `sn_bia_dependency_group` | One dependency assessment section (element definition) of a BIA and its completion state. | Created from the template's dependency assessments; state set as contributors complete the section. |
| [`sn_bia_template`](../tables/sn_bia_template.md) | Definition of a kind of BIA: primary element, impact categories, dependency assessments, CIA option, validity. | BCM administrators (sn_bcm.admin / sn_bia.bia_admin). |
| [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Named recovery timeframe with its start duration. | BCM administrators; 9 rows were present after the install on the PDI. |
| [`sn_bcm_recovery_tier`](../tables/sn_bcm_recovery_tier.md) | Recovery tier and the RTO timeframes it covers. | BCM administrators. |
| [`sn_doc_task`](../tables/sn_doc_task.md) | Task for one participant to fill, review or sign a generated document. | Document Templates flows when a document is sent out; participants work the task. |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_bcm_recovery_tier`](../tables/sn_bcm_recovery_tier.md) | Recovery Tier | [`sys_metadata`](../tables/sys_metadata.md) | yes | A recovery tier (criticality class such as Mission Critical, Business Critical, Essential, Non-essential) defined by the set of RTO timeframes that fall into it. |
| [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Recovery Timeframe | [`sys_metadata`](../tables/sys_metadata.md) | yes | A named recovery timeframe (for example Immediately, 4 Hours, 1 Week) with the duration at which it starts. |
| [`sn_bia_analysis`](../tables/sn_bia_analysis.md) | Impact analysis | [`task`](../tables/task.md) | yes | One business impact analysis (BIA): an assessment of how badly a disruption of one business process, business application, location or other element would hurt the organisation, and how fast it must be recovered (RTO, RPO, MTPD, recovery tier). |
| [`sn_bia_dependency`](../tables/sn_bia_dependency.md) | Dependency |  | yes | One dependency of a business impact analysis: an item (usually a CI, location or other element) that the analysed process or application needs, with the recovery time and data backup it requires from that item and, when the item has its own BIA, that BIA's RTO, RPO and tier. |
| [`sn_bia_result`](../tables/sn_bia_result.md) | Result |  | yes | One cell of a BIA's impact grid: for one impact category of one analysis and one disruption duration, the impact rating chosen (for example 'after 24 hours the revenue impact is High'). |
| [`sn_bia_template`](../tables/sn_bia_template.md) | BIA template | [`sys_metadata`](../tables/sys_metadata.md) | yes | Configuration record that defines a kind of business impact analysis: which element type is analysed, which impact categories are rated, which dependency assessments are asked, whether CIA is included and how long a BIA stays valid. |
| [`sn_doc_task`](../tables/sn_doc_task.md) | Document Task | [`task`](../tables/task.md) | yes | A task asking one participant to fill in, review or sign a document generated from a Document Templates template (for example a BIA or plan report). |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [business-impact-analysis-catalog.md](business-impact-analysis-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Document Templates | 13 | 150 | [`sn_doc_task`](../tables/sn_doc_task.md) |
| GRC: Approver Configurator | 5 | 82 |  |
| GRC: Business Continuity Management - Core | 32 | 314 | [`sn_bcm_recovery_tier`](../tables/sn_bcm_recovery_tier.md), [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) |
| GRC: Business Impact Analysis | 14 | 138 | [`sn_bia_analysis`](../tables/sn_bia_analysis.md), [`sn_bia_dependency`](../tables/sn_bia_dependency.md), [`sn_bia_result`](../tables/sn_bia_result.md), [`sn_bia_template`](../tables/sn_bia_template.md) |
| GRC: Common Workspace Elements | 31 | 269 |  |
| GRC: Risk Shared Common Components | 21 | 227 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`sysapproval_approver`](../tables/sysapproval_approver.md) | `sn_grc_appr_approval` | GRC approval level | reference | `sn_grc_appr_approval` | Approval level row of GRC: Approver Configurator (sn_grc_appr_approval, or a child such as sn_bia_approval for a BIA) that produced this approver record; read-only. Groups the approvals of a GRC or BCM document by level. Empty for other approvals. |

## Choices added

### `sn_bia_analysis.assessment_type`

| Value | Label |
|---|---|
| `legacy_assessment` | Legacy assessment |
| `smart_assessment` | Smart assessment |

### `sn_bia_analysis.availability`

| Value | Label |
|---|---|
| `critical` | Critical |
| `low` | Low |
| `medium` | Medium |

### `sn_bia_analysis.confidentiality`

| Value | Label |
|---|---|
| `critical` | Critical |
| `low` | Low |
| `medium` | Medium |

### `sn_bia_analysis.integrity`

| Value | Label |
|---|---|
| `critical` | Critical |
| `low` | Low |
| `medium` | Medium |

### `sn_bia_analysis.state`

| Value | Label |
|---|---|
| `10` | Draft |
| `20` | In review |
| `30` | Returned |
| `40` | Pending approval |
| `50` | Approved |
| `60` | Archived |

### `sn_doc_task.document_task_type`

| Value | Label |
|---|---|
| `default` | Default |
| `dynamic_url` | Dynamic URL |
| `url` | URL |

### `sn_doc_task.state`

| Value | Label |
|---|---|
| `1` | Ready |
| `10` | Draft |
| `18` | Work in progress |
| `19` | Expired |
| `21` | Canceled |
| `3` | Closed |
| `4` | Closed Approved |
| `7` | Closed Rejected |

## Columns of the new tables

### [`sn_bcm_recovery_tier`](../tables/sn_bcm_recovery_tier.md) Recovery Tier

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `name` | Name | string |  | Tier name, for example Mission Critical; display field. |
| `recovery_time_objectives` | Recovery time objectives | glide_list | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Timeframes (sn_bcm_timeframe) whose RTO falls into this tier; comma-separated sys_ids. Mandatory. |

### [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) Recovery Timeframe

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `name` | Name | string |  | Label of the timeframe, for example '4 Hours'; display field. Free text, not sortable. |
| `starts_at` | Starts at | glide_duration |  | Duration from the disruption at which this timeframe starts; the sort key for comparing RTOs and RPOs. Mandatory. |

### [`sn_bia_analysis`](../tables/sn_bia_analysis.md) Impact analysis

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `actions_blocked` | Actions blocked | boolean |  | System flag, true while form actions on the BIA are locked (for example during a background update); read-only (inferred). |
| `actions_blocked_on` | Actions blocked on | glide_date_time |  | When the actions were locked; read-only (inferred). |
| `adjusted_rpo` | Adjusted RPO | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Manual override of the calculated RPO (timeframe). When set, finalized_rpo takes this value. |
| `adjusted_rto` | Adjusted RTO | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Manual override of the calculated RTO (timeframe). When set, finalized_rto takes this value. |
| `applies_to` | Applies to | document_id |  | The record being analysed (document_id): usually a business process or business application CI, or a location. Pair with applies_to_table. Mandatory. |
| `applies_to_table` | Applies to table | table_name |  | Table of the analysed record, filled from the template's primary element definition; read-only. |
| `assessment_type` | Assessment type | string |  | Legacy (built-in impact grid) or smart assessment (Smart Assessment Engine questionnaires), copied from the template; read-only. |
| `availability` | Availability | string |  | CIA rating for availability of the data in the analysed element: low, medium or critical. Only used when the template includes CIA. |
| `bcm_lead` | BCM Lead | reference | [`sys_user`](../tables/sys_user.md) | Business continuity lead who reviews the analysis. |
| `business_unit` | Business unit | reference | [`business_unit`](../tables/business_unit.md) | Business unit the analysed element belongs to. |
| `confidentiality` | Confidentiality | string |  | CIA rating for confidentiality: low, medium or critical. Only used when the template includes CIA. |
| `department` | Department | reference | [`cmn_department`](../tables/cmn_department.md) | Department that uses the analysed process, usually within the chosen business unit. |
| `expires` | Expires | glide_date |  | Date after which the analysis is out of date; set from the template's expires_in_days. Expired BIAs are archived by a weekly job. |
| `finalized_rpo` | Finalized RPO | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | RPO to report on: the adjusted RPO if set, otherwise the calculated one. Read-only, maintained by the application. |
| `finalized_rto` | Finalized RTO | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | RTO to report on: the adjusted RTO if set, otherwise the calculated one. Read-only, maintained by the application. |
| `integrity` | Integrity | string |  | CIA rating for integrity: low, medium or critical. Only used when the template includes CIA. |
| `maximum_tolerable_period_of_disruption` | Maximum tolerable period of disruption | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | MTPD: the longest the analysed function can be down before the harm becomes unacceptable (timeframe). |
| `name` | Name | string |  | Name of the analysis; display field. |
| `owner_group` | BIA Owner group | reference | [`sys_user_group`](../tables/sys_user_group.md) | BIA owner group; its members may edit the BIA. Picker is limited to groups holding a BIA planner or manager role. |
| `reason_for_adjusted_rpo` | Reason for adjusted RPO | string |  | Why the RPO was overridden. |
| `reason_for_adjusted_rto` | Reason for adjusted RTO | string |  | Why the RTO was overridden. |
| `recovery_point_objective` | Recovery point objective | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Calculated RPO (timeframe): acceptable data loss measured back in time from the failure. |
| `recovery_tier` | Recovery tier | reference | [`sn_bcm_recovery_tier`](../tables/sn_bcm_recovery_tier.md) | Criticality tier (for example Mission Critical) that matches the RTO. |
| `recovery_time_objective` | Recovery time objective | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Calculated RTO (timeframe): how long until normal operation must be back. |
| `template` | Template | reference | [`sn_bia_template`](../tables/sn_bia_template.md) | BIA template used; drives applies-to table, impact categories, dependency assessments and expiry. Mandatory. |

### [`sn_bia_dependency`](../tables/sn_bia_dependency.md) Dependency

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `additional_details` | Additional details | glide_var |  | Extra answers for this dependency, defined per element definition as element variables (sn_bcm_element_variable). |
| `comment` | Comment | string |  | Free-text comment on the dependency. |
| `configuration_item` | Configuration item | reference | [`cmdb_ci`](../tables/cmdb_ci.md) | The depended-on item as a CI reference, when it is a CI; read-only. |
| `dependency_group` | Dependency Group | reference | `sn_bia_dependency_group` | Dependency group (assessment section) of the owning BIA this row belongs to. |
| `depends_on` | Depends on | document_id |  | The depended-on record (document_id); display field. Pair with depends_on_table. |
| `depends_on_table` | Depends on table | table_name |  | Table of the depended-on record, set from the group's element definition. |
| `description_of_use` | Description of Use | string |  | How the analysed process uses this item. |
| `element_definition` | Element definition | reference | `sn_bcm_element_definition` | Element definition (kind of item) of the row; read-only, taken from the group. |
| `impact_analysis` | Impact analysis | reference | [`sn_bia_analysis`](../tables/sn_bia_analysis.md) | BIA that owns this dependency; read-only. |
| `recovery_point_objective` | Related item finalized RPO | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Finalized RPO of the related item's BIA (copy); read-only. |
| `recovery_tier` | Related item recovery tier | reference | [`sn_bcm_recovery_tier`](../tables/sn_bcm_recovery_tier.md) | Recovery tier of the related item's BIA (copy); read-only. |
| `recovery_time_objective` | Related item finalized RTO | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Finalized RTO of the related item's BIA (copy); read-only. |
| `related_item_bia` | Related item BIA | reference | [`sn_bia_analysis`](../tables/sn_bia_analysis.md) | The depended-on item's own BIA, if any; read-only. |
| `relationship_source` | Primary source | string |  | Where the dependency came from; default manual, otherwise a synchronisation source such as the CMDB (values inferred). |
| `required_data_backup` | Required Data Backup | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | Data-loss window the owning process can accept for this item (required RPO). |
| `required_recovery_timeframe` | Required Recovery Timeframe | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | How soon the owning process needs this item back (required RTO). |
| `state` | State | string |  | Assessment state of the dependency row; default pending (other values not exported). |
| `status_in_source` | Status in source | string |  | Whether the relationship still exists in its source, such as the CMDB: valid or invalid. |
| `synchronized_on` | Synchronized on | glide_date_time |  | When the row was last synchronised with its source. |

### [`sn_bia_result`](../tables/sn_bia_result.md) Result

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `additional_note` | Additional note | string |  | Optional note explaining the chosen rating. |
| `category_result` | Category Result | reference | `sn_bia_category_result` | Category result this cell belongs to (one per impact category per BIA); read-only. |
| `disruption_duration` | Disruption Duration | reference | [`sn_bcm_timeframe`](../tables/sn_bcm_timeframe.md) | How long the disruption lasts in this cell (timeframe); display field. |
| `impact_analysis` | Impact analysis | reference | [`sn_bia_analysis`](../tables/sn_bia_analysis.md) | BIA the result belongs to; read-only. |
| `impact_rating` | Impact Rating | reference | `sn_bcm_impact_rating` | Rating given for this category at this duration; carries value and tolerable flag. |

### [`sn_bia_template`](../tables/sn_bia_template.md) BIA template

Extends [`sys_metadata`](../tables/sys_metadata.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `assessment_type` | Assessment type | string |  | Legacy assessment (built-in grid) or smart assessment (Smart Assessment Engine); default legacy. |
| `dependency_assessments` | Dependency assessments | glide_list | `sn_bcm_element_definition` | Ordered list of element definitions whose dependencies are assessed (for example applications, locations, servers). |
| `description` | Description | string |  | What the template is for. |
| `expires_in_days` | Expires in (Days) | integer |  | Validity of a BIA in days; sets sn_bia_analysis.expires. Default 365. |
| `impact_assessment_template` | Impact assessment templates | glide_list | `sn_smart_asmt_template` | Smart Assessment templates used for impact questions when the type is smart assessment. |
| `impact_categories` | Impact categories | glide_list | `sn_bcm_impact_category` | Ordered list of impact categories (revenue, legal, reputation ...) rated in the BIA. |
| `include_cia` | Include CIA | string |  | yes or no: whether the BIA also rates confidentiality, integrity and availability. Default no; only offered when the primary element needs data backup. |
| `name` | Name | string |  | Template name. |
| `primary_element_assessed` | Primary element assessed | reference | `sn_bcm_element_definition` | Element definition of the thing analysed; its source table becomes the BIA's applies-to table. Mandatory. |

### [`sn_doc_task`](../tables/sn_doc_task.md) Document Task

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `body` | Body | string |  | Message text shown to the participant (inferred). |
| `checked_notes` | Checked notes | glide_list | `sn_doc_task_note` | Review notes (sn_doc_task_note) the participant has checked off. |
| `decline_reason` | Rejected reason | string |  | Why the participant rejected the document (label 'Rejected reason'). |
| `document_task_execution` | Document task execution | reference | `sn_doc_task_execution` | Run of the document flow this task belongs to; read-only. |
| `document_task_type` | Document task type | choice |  | How the participant works on the document: default (in the platform), url or dynamic_url (external link) (inferred). |
| `document_template` | Document template | reference | `sn_doc_template` | Document template the task is based on. |
| `filled_fields` | Filled fields | json |  | JSON of the field values the participant entered. |
| `last_filled_task` | Last filled task | reference | [`sn_doc_task`](../tables/sn_doc_task.md) | Most recent earlier task whose filled values this one builds on (inferred). |
| `participant` | Participant | reference | `sn_doc_participant` | Participant definition this task was created for. |
| `participant_email` | Participant email | string |  | Email address of the participant. |
| `participant_name` | Participant name | string |  | Name of the participant. |
| `pdf_document` | PDF document | reference | [`sys_attachment`](../tables/sys_attachment.md) | Attachment holding the generated or signed PDF. |
| `previous_task` | Previous task | reference | [`sn_doc_task`](../tables/sn_doc_task.md) | Preceding task in the signing or review order (inferred). |
| `signing_url` | Signing URL | url |  | Link the participant uses to sign or open the document. |
| `task_retriggered_by` | Task retriggered by | reference | [`sn_doc_task`](../tables/sn_doc_task.md) | Task that caused this one to be created again, for example after a rejection (inferred). |

## Notes for models

- Query entry point: sn_bia_analysis with state = 50 (Approved) and expires in the future is the current BIA of an element. Read finalized_rto / finalized_rpo (not the calculated or adjusted ones) and sort or compare them by sn_bcm_timeframe.starts_at, never by timeframe name. See queries/21-business-impact-analysis-rto-rpo.md.
- The analysed element is a document_id (applies_to + applies_to_table), not a reference: join it to cmdb_ci_business_process / cmdb_ci_business_app (or cmn_location) on sys_id; REST cannot dot-walk it.
- Dependencies point two ways: sn_bia_dependency.impact_analysis is the BIA that needs the item; related_item_bia is the item's own BIA. Its recovery_time_objective / recovery_point_objective / recovery_tier are copies of that related BIA's values; required_recovery_timeframe is what the owning BIA needs. A gap is related RTO starts_at > required starts_at.
- Recovery tier membership is a glide_list on the tier (recovery_time_objectives); there is no tier reference on the timeframe.
- Configuration tables (templates, timeframes, tiers, impact categories and ratings, element definitions) extend sys_metadata: they are captured in update sets and should be promoted, not re-keyed, between instances.
- BIA results feed Business Continuity Planning (plan assets with RTO/RPO gap) and Operational Resilience (dependencies of approved, unexpired BIAs whose applies-to is a business process); neither was installed on the checked PDI.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/bcm-and-store.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/bia-uib.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-recovery-tiers.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/rto-rpo-calculation.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/states-ui-actions-bia.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/create-new-impact-analysis-reference-form-bcm-uib-ws.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/bia-impact-categories.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/configure-element-definition-bia-uib-ws.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/configure-recovery-timeframe-bia-uib-ws.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/bia-template-new-record-form.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/add-dependencies-automatically.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/entitle-bcm-product.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
