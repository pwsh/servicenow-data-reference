---
table: change_risk_details
label: "Change Risk Details"
extends: null
ancestors: []
group: task
display_field: change_request
release: brazil
kind: table
sources:
  - https://www.servicenow.com/docs/r/it-service-management/change-management/change-risk-conflict-analysis.html
  - https://www.servicenow.com/docs/r/it-service-management/change-management/t_DefineARiskAssessment.html
---

# Change Risk Details [`change_risk_details`]

**TL;DR:** Technical record of the latest risk calculation of a change: what the questionnaire and the risk conditions each returned.

- Table name: `change_risk_details`  |  Label: Change Risk Details  |  Release: Brazil
- Class chain: `change_risk_details`
- Display field: `change_request` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `change_risk_details`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `asmt_assessment_instance` | Change Risk Assessment Instance | reference | `asmt_assessment_instance` | instance, plugin: [Change Management - Risk Assessment](../plugins/change-risk-assessment.md) | The questionnaire that was filled in for the change. |
| `change_request` | Change request | reference | `change_request` | instance | Change that the calculation is about. |
| `change_risk_asmt` | Change Risk Assessment | reference | `change_risk_asmt` | instance, plugin: [Change Management - Risk Assessment](../plugins/change-risk-assessment.md) | Risk questionnaire definition that was used. |
| `impact_changed` | Impact changed | boolean |  | instance | Whether the calculation changed the impact. |
| `risk_assessment` | Risk assessment | string (choice) |  | instance, plugin: [Change Management - Risk Assessment](../plugins/change-risk-assessment.md) | Risk that came from the questionnaire. |
| `risk_assessment_has_run` | Risk assessment has run | boolean |  | instance, plugin: [Change Management - Risk Assessment](../plugins/change-risk-assessment.md) | Whether the questionnaire result was evaluated. |
| `risk_assessment_prev` | Risk assessment prev | string (choice) |  | instance, plugin: [Change Management - Risk Assessment](../plugins/change-risk-assessment.md) | Previous risk from the questionnaire. |
| `risk_changed` | Risk changed | boolean |  | instance | Whether the calculation changed the risk. |
| `risk_condition` | Risk condition | reference | `risk_conditions` | instance | Risk condition that matched the change. |
| `risk_condition_has_run` | Risk condition has run | boolean |  | instance | Whether the risk conditions were evaluated. |
| `risk_condition_impact` | Risk condition impact | string (choice) |  | instance | Impact set by the matching condition. |
| `risk_condition_impact_prev` | Risk condition impact prev | string (choice) |  | instance | Previous impact from the conditions. |
| `risk_condition_match_all` | Match All Risk Conditions | boolean |  | instance | Whether the option to match every risk condition was on. |
| `risk_condition_risk` | Risk condition risk | string (choice) |  | instance | Risk set by the matching condition. |
| `risk_condition_risk_prev` | Risk condition risk prev | string (choice) |  | instance | Previous risk from the conditions. |

## Inherited columns available on `change_risk_details`

These come from parent classes (or are platform system fields) and can be queried directly on `change_risk_details`.

| Column | Type | References | Defined on |
|---|---|---|---|
| `sys_id` | GUID |  | `(system)` |
| `sys_class_name` | sys_class_name |  | `(system)` |
| `sys_created_on` | glide_date_time |  | `(system)` |
| `sys_created_by` | string |  | `(system)` |
| `sys_updated_on` | glide_date_time |  | `(system)` |
| `sys_updated_by` | string |  | `(system)` |
| `sys_mod_count` | integer |  | `(system)` |
| `sys_tags` | glide_list | `label` | `(system)` |
| `sys_domain` | domain_id | `domain` | `(system)` |

## Outgoing references from `change_risk_details` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `asmt_assessment_instance` | `asmt_assessment_instance` | `asmt_assessment_instance.number` |
| `change_request` | `change_request` | `change_request.number` |
| `change_risk_asmt` | `change_risk_asmt` | `change_risk_asmt.name` |
| `risk_condition` | `risk_conditions` | `risk_condition.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Related tables and join paths

- `change_request` — via change_risk_details.change_request -> change_request. The change.
- `asmt_assessment_instance` — via change_risk_details.asmt_assessment_instance -> asmt_assessment_instance. Filled-in questionnaire.
- `change_risk_asmt` — via change_risk_details.change_risk_asmt -> change_risk_asmt. Questionnaire definition.

## Notes for models

- The checked instance has no rows.
- For normal reports read change_request.risk and change_request.risk_value. Use this table to explain why the risk is what it is.
- A risk condition can override the risk of the questionnaire, so the two risk columns may differ.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/change-management/change-risk-conflict-analysis.html
- https://www.servicenow.com/docs/r/it-service-management/change-management/t_DefineARiskAssessment.html
