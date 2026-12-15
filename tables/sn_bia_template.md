---
table: sn_bia_template
label: "BIA template"
extends: sys_metadata
ancestors: [sys_metadata]
group: grc
display_field: null
release: brazil
kind: table
availability: plugin (GRC: Business Impact Analysis)
sources:
  - https://www.servicenow.com/docs/r/governance-risk-compliance/bia-template-new-record-form.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/configure-bia-template-uib-ws.html
  - https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
---

# BIA template [`sn_bia_template`]

> **Plugin table:** created by the **[GRC: Business Impact Analysis](../plugins/business-impact-analysis.md)** plugin; not on a base instance.

**TL;DR:** Configuration record that defines a kind of business impact analysis: which element type is analysed, which impact categories are rated, which dependency assessments are asked, whether CIA is included and how long a BIA stays valid. Every sn_bia_analysis references one.

- Table name: `sn_bia_template`  |  Label: BIA template  |  Release: Brazil
- Class chain: `sn_bia_template` → `sys_metadata`
- Display field: `None` (reference fields pointing here show this value) — inferred
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_bia_template`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `assessment_type` | Assessment type | string (choice) |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Legacy assessment (built-in grid) or smart assessment (Smart Assessment Engine); default legacy. |
| `dependency_assessments` | Dependency assessments | glide_list | `sn_bcm_element_definition` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Ordered list of element definitions whose dependencies are assessed (for example applications, locations, servers). |
| `description` | Description | string |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | What the template is for. |
| `expires_in_days` | Expires in (Days) | integer |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Validity of a BIA in days; sets sn_bia_analysis.expires. Default 365. |
| `impact_assessment_template` | Impact assessment templates | glide_list | `sn_smart_asmt_template` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Smart Assessment templates used for impact questions when the type is smart assessment. |
| `impact_categories` | Impact categories | glide_list | `sn_bcm_impact_category` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Ordered list of impact categories (revenue, legal, reputation ...) rated in the BIA. |
| `include_cia` | Include CIA | string (choice) |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | yes or no: whether the BIA also rates confidentiality, integrity and availability. Default no; only offered when the primary element needs data backup. |
| `name` | Name | string |  | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Template name. |
| `primary_element_assessed` | Primary element assessed | reference | `sn_bcm_element_definition` | instance, plugin: [GRC: Business Impact Analysis](../plugins/business-impact-analysis.md) | Element definition of the thing analysed; its source table becomes the BIA's applies-to table. Mandatory. |

## Inherited columns available on `sn_bia_template`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_bia_template`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_name` | string |  | `sys_metadata` |
| `sys_package` | reference | `sys_package` | `sys_metadata` |
| `sys_policy` | string |  | `sys_metadata` |
| `sys_scope` | reference | `sys_scope` | `sys_metadata` |
| `sys_update_name` | string |  | `sys_metadata` |
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

### Choice values for `sn_bia_template.assessment_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `legacy_assessment` | Legacy assessment |
| `smart_assessment` | Smart assessment |

### Choice values for `sn_bia_template.include_cia`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `yes` | Yes |
| `no` | No |

## Outgoing references from `sn_bia_template` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `dependency_assessments` | `sn_bcm_element_definition` | comma-separated sys_ids; split then join |
| `impact_assessment_template` | `sn_smart_asmt_template` | comma-separated sys_ids; split then join |
| `impact_categories` | `sn_bcm_impact_category` | comma-separated sys_ids; split then join |
| `primary_element_assessed` | `sn_bcm_element_definition` | `primary_element_assessed.?` |
| `sys_package` | `sys_package` | `sys_package.?` |
| `sys_scope` | `sys_scope` | `sys_scope.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_bia_template` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_bia_analysis` | `template` | `sn_bia_template` |

## Related tables and join paths

- `sn_bia_analysis` — via sn_bia_analysis.template -> sn_bia_template. Analyses created from this template
- `sn_bcm_element_definition` — via sn_bia_template.primary_element_assessed -> sn_bcm_element_definition; sn_bia_template.dependency_assessments (glide_list) -> sn_bcm_element_definition. Analysed element type and dependency element types
- `sn_bcm_impact_category` — via sn_bia_template.impact_categories (glide_list) -> sn_bcm_impact_category. Impact categories rated in the BIA
- `sn_bia_score_timeframe_mapping` — via sn_bia_score_timeframe_mapping.template -> sn_bia_template. Score-to-timeframe bands for RPO

## Notes for models

- Extends sys_metadata, so templates are application files captured in update sets and moved between instances like code; they are not transactional data.
- primary_element_assessed -> sn_bcm_element_definition decides what a BIA from this template analyses: the element definition's source_table becomes sn_bia_analysis.applies_to_table (for example a business process or business application class).
- impact_categories (glide_list of sn_bcm_impact_category) and dependency_assessments (glide_list of sn_bcm_element_definition) are comma-separated sys_id lists in the order shown to users; a new BIA gets one sn_bia_category_result per category and one sn_bia_dependency_group per dependency element definition (inferred from the table shapes).
- For smart assessments, impact_assessment_template lists Smart Assessment Engine templates (sn_smart_asmt_template); sn_bia_m2m_asmt_template_field maps their answers to BIA fields, and sn_bia_score_timeframe_mapping (template -> this) maps score ranges to timeframes for the RPO calculation.
- No column is marked as display field in the dictionary; the platform falls back to name (inferred).
- The checked PDI had 0 templates: demo data was not loaded.
- Instance check: plugin: Not on a base instance; created by the GRC: Business Impact Analysis plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/governance-risk-compliance/bia-template-new-record-form.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/configure-bia-template-uib-ws.html
- https://www.servicenow.com/docs/r/governance-risk-compliance/installed-with-bcm.html
