---
table: sn_vul_solution
label: "Vulnerability Solution"
extends: null
ancestors: []
group: security
display_field: number
release: brazil
kind: table
availability: plugin (Vulnerability Response)
sources:
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerable-item-fields.html
  - https://www.servicenow.com/docs/r/security-management/vulnerability-response/installed-with-vr.html
---

# Vulnerability Solution [`sn_vul_solution`]

> **Plugin table:** created by the **[Vulnerability Response](../plugins/vulnerability-response.md)** plugin; not on a base instance.

**TL;DR:** A remediation solution: a patch, vendor fix, workaround or mitigation that fixes one or more vulnerabilities, imported from scanners or vendor advisories (Microsoft, Red Hat) or entered by users. Query it to plan patching: which fix removes the most risk and on how many CIs.

- Table name: `sn_vul_solution`  |  Label: Vulnerability Solution  |  Release: Brazil
- Class chain: `sn_vul_solution`
- Display field: `number` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_vul_solution`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `active_nd_pot_vis` | Vulnerable items | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Open, non-deferred VIs for which this is a potential solution. |
| `active_nd_pref_vis` | Vulnerable items | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Open, non-deferred VIs for which this is the preferred solution. |
| `active_pot_vis` | Vulnerable items | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Open VIs for which this is a potential solution. |
| `active_pref_vis` | Vulnerable items | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Open VIs for which this is the preferred solution. |
| `affected_products` | Products | glide_list | `sn_vul_software` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Software products (sn_vul_software) the solution applies to (list). |
| `affected_products_text` | Products | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Affected products as plain text. |
| `bulletin` | Bulletin | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Security bulletin the solution belongs to (for example a vendor advisory ID). |
| `category` | Category | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Where the solution came from: SOLUTION (solution integration), SCANNER (scanner integration), SCANNER_BULLETIN (scanner bulletin). |
| `date_published` | Date published | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the solution was published. |
| `description` | Description | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Full description of the solution (HTML). |
| `integration_instance` | Integration Instance | reference | `sn_sec_int_impl` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Integration instance that imported the solution. |
| `internal_note` | Internal notes | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Internal notes about the solution. |
| `is_highest_supersedence` | Highest supersedence | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True when no other solution supersedes this one. |
| `is_preferred` | Preferred | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether any active vulnerable item currently has this solution set as its preferred_solution. |
| `is_user_entry` | User entry | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | True when a user created the solution manually. |
| `last_modified` | Last modified | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the source last changed the solution. |
| `metrics_status` | Metrics status | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | State of the roll-up calculation: 0 Queued, 2 Processing, 1 Complete. |
| `number` | Number | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Solution number, the display value. |
| `percent_nd_pref_cis_remediated` | % CIs remediated | percent_complete |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Share of CIs remediated among non-deferred VIs that prefer this solution. |
| `percent_nd_pref_vis_remediated` | % VIs remediated | percent_complete |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Share of non-deferred VIs remediated that prefer this solution. |
| `percent_pref_cis_remediated` | % CIs remediated | percent_complete |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Share of CIs remediated among VIs that prefer this solution. |
| `percent_pref_vis_remediated` | % VIs remediated | percent_complete |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Share of VIs remediated that prefer this solution. |
| `product_category` | Product categories | glide_list | `sn_vul_product_category` | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Product categories (sn_vul_product_category) of the solution (list). |
| `remaining_nd_pot_cis` | Remaining CIs | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CIs with open, non-deferred VIs for which this is a potential solution. |
| `remaining_nd_pref_cis` | Remaining CIs | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CIs with open, non-deferred VIs for which this is the preferred solution. |
| `remaining_pot_cis` | Remaining CIs | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CIs with open VIs for which this is a potential solution. |
| `remaining_pref_cis` | Remaining CIs | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CIs with open VIs for which this is the preferred solution. |
| `requires_restart` | Requires restart | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Whether applying the solution needs a restart: YES, NO, MAYBE. |
| `risk_rating` | Risk rating | integer (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Bucket of the solution risk score: 1 Critical .. 5 None. |
| `risk_score` | Risk score | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Solution-level score weighted by the risk and number of VIs that prefer this solution. |
| `solution_type` | Solution type | string (choice) |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Kind of solution: workaround, mitigation, vendor fix, patch, rollup, entitlement, will not fix, none available, no fix planned. |
| `source` | Source | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Source that supplied the solution. |
| `source_id` | Source ID | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Identifier of the solution in its source. |
| `status_invalidated_on` | Metrics invalidated on | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the roll-up values were last marked stale. |
| `status_updated_on` | Metrics updated on | glide_date_time |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | When the roll-up values were last recalculated. |
| `summary` | Summary | string |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Short summary of the solution. |
| `total_nd_pref_cis` | Total CIs | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CIs with open or closed, non-deferred VIs that prefer this solution. |
| `total_nd_pref_vis` | Total VIs | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Open and closed, non-deferred VIs that prefer this solution. |
| `total_pref_cis` | Total CIs | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | CIs with open or closed VIs that prefer this solution. |
| `total_pref_vis` | Total VIs | integer |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Open and closed VIs that prefer this solution. |
| `update_status` | Update status | boolean |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Marked when the solution's remediation status needs updating. |
| `urls` | Links | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Links to vendor pages (HTML). |
| `vulnerability_notes` | Vulnerability notes | html |  | instance, plugin: [Vulnerability Response](../plugins/vulnerability-response.md) | Notes on the vulnerabilities this solution addresses (HTML). |

## Inherited columns available on `sn_vul_solution`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_vul_solution`.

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

### Choice values for `sn_vul_solution.category`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `SOLUTION` | Solution Integration |
| `SCANNER` | Scanner Integration |
| `SCANNER_BULLETIN` | Scanner Bulletin |

### Choice values for `sn_vul_solution.metrics_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `0` | Queued |
| `2` | Processing |
| `1` | Complete |

### Choice values for `sn_vul_solution.requires_restart`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `YES` | Yes |
| `NO` | No |
| `MAYBE` | Maybe |

### Choice values for `sn_vul_solution.risk_rating`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `1` | 1 - Critical |
| `2` | 2 - High |
| `3` | 3 - Medium |
| `4` | 4 - Low |
| `5` | 5 - None |

### Choice values for `sn_vul_solution.solution_type`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `WORKAROUND` | Workaround |
| `MITIGATION` | Mitigation |
| `VENDOR_FIX` | Vendor Fix |
| `PATCH` | Patch |
| `ROLLUP` | Rollup |
| `ENTITLEMENT` | Entitlement |
| `WILL_NOT_FIX` | Will Not Fix |
| `NONE_AVAILABLE` | None Available |
| `NO_FIX_PLANNED` | No Fix Planned |

## Outgoing references from `sn_vul_solution` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `affected_products` | `sn_vul_software` | comma-separated sys_ids; split then join |
| `integration_instance` | `sn_sec_int_impl` | `integration_instance.?` |
| `product_category` | `sn_vul_product_category` | comma-separated sys_ids; split then join |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_vul_solution` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_vul_detection` | `solution` | `sn_vul_solution` |
| `sn_vul_entry` | `preferred_solution` | `sn_vul_solution` |
| `sn_vul_vulnerable_item` | `preferred_solution` | `sn_vul_solution` |

## Related tables and join paths

- `sn_vul_vulnerable_item` — via sn_vul_vulnerable_item.preferred_solution -> sn_vul_solution. VIs this solution fixes
- `sn_vul_entry` — via sn_vul_entry.preferred_solution -> sn_vul_solution; sn_vul_m2m_vulnerability_solution.sn_vul_solution -> sn_vul_solution. Vulnerabilities this solution addresses
- `sn_vul_detection` — via sn_vul_detection.solution -> sn_vul_solution. Detections where the scanner proposed this solution

## Notes for models

- Instance check: plugin: Not on a base instance; created by the Vulnerability Response plugin.
- Links: sn_vul_entry.preferred_solution and sn_vul_vulnerable_item.preferred_solution point at the best solution; sn_vul_m2m_vulnerability_solution lists all solutions per vulnerability (with exclusion flags); sn_vul_m2m_solution_supersedence and sn_vul_m2m_solution_prerequisite model which solution replaces or needs another.
- Two parallel sets of roll-ups: *_pref_* count VIs for which this is the preferred solution, *_pot_* count VIs for which it is one potential solution; *_nd_* variants leave out deferred VIs. Stored values refreshed by a job (metrics_status, status_updated_on).
- risk_score / risk_rating here are solution-level values weighted by the VIs that prefer this solution; they are not the VI risk score.
- Per the docs the remediation section on the VI is only available with Vulnerability Solution Management.
- Checked instance (Brazil Patch 2 PDI): 15 rows after the Vulnerability Response demo data was loaded (2026-12-15).

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/security-management/vulnerability-response/vulnerable-item-fields.html
- https://www.servicenow.com/docs/r/security-management/vulnerability-response/installed-with-vr.html
