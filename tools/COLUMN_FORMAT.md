# Curated table definition format (`sources/tables/<table_name>.json`)

One file per in-scope table. It lists **only the columns the table itself defines**, not the ones it inherits. `tools/build.py` resolves inheritance through `extends` and generates `schema/*.json`, `tables/*.md` and `graph/*`.

```json
{
  "table": "cmdb_ci_server",
  "label": "Server",
  "extends": "cmdb_ci_computer",
  "group": "cmdb-hardware",
  "description": "One or two sentences in OUR OWN WORDS: what a row represents and when to use this table.",
  "display_field": "name",
  "display_field_confidence": "documented | inferred",
  "doc_sources": ["https://www.servicenow.com/docs/r/..."],
  "identification": "Optional: the identification rule (identifier entries) in our own words.",
  "notes": ["Gotchas an LLM needs, e.g. 'Do not store MAC/IP on the server; use cmdb_ci_network_adapter.'"],
  "related_tables": [
    {"table": "cmdb_serial_number", "via": "cmdb_serial_number.cmdb_ci -> this", "why": "Serial numbers by type"}
  ],
  "columns": [
    {
      "name": "classification",
      "label": "Classification",
      "type": "string",
      "choice": true,
      "choices": [{"value": "Production", "label": "Production"}],
      "reference": null,
      "description": "Our own words.",
      "confidence": "documented",
      "sources": ["https://www.servicenow.com/docs/r/..."],
      "name_basis": "docs | crosscheck | inferred"
    }
  ]
}
```

## Fields written by `tools/merge_instance.py`
- Table: `source: "instance"` marks a stub table created from the export (no docs page). `instance_status: "absent"` means the class is not on a base instance (plugin or Store app). `label_de` is optional.
- Column: `confidence: "instance"` means the column was verified in `sys_dictionary`. The other fields:
  - `doc_confidence` keeps the earlier level.
  - `instance_status: "absent"` means a base instance lacks it.
  - `inactive: true` means the dictionary entry is inactive.
  - `former_name` is the docs name before a rename.
  - `label_de` is the German label.
  - `max_length` is the column length.
  - `choices_note` is used when a choice list is too long to inline.
  - Choice items may carry `label_de`.
- `plugin` (table, column, or choice item): set when merging a plugin export with `--base-dir`. It names the plugin (from `sys_package`) that adds the structure; a base instance lacks it.
- Hand edits survive a re-merge. Facts the instance holds (type, reference, label, choices) are overwritten from it; descriptions, notes and sources are kept.

## Field rules
- `type`: a ServiceNow **internal** type name, such as `string`, `integer`, `decimal`, `float`, `currency`, `price`, `boolean`, `glide_date`, `glide_date_time`, `due_date`, `glide_duration`, `reference`, `glide_list`, `journal`, `journal_input`, `html`, `url`, `email`, `ip_addr`, `sys_class_name`, `GUID`, `document_id`, `table_name`, `domain_id`, `translated_text`, `translated_field`, `glide_encrypted`, `user_image`, `conditions`, `script`, `phone_number_e164`. Use `"unknown"` if no source supports a type.
- Choice fields are `type: "string"` (or `integer`) with `choice: true`. Add `choices` only when a source lists the values.
- `reference` is the **target table name** for `reference` and `glide_list` (for example `sys_user`). Otherwise it is null.
- `confidence` describes how sure we are that the column exists with this name and meaning:
  - `instance`: verified in `sys_dictionary` of a Brazil instance (set by `tools/merge_instance.py`, not by hand).
  - `documented`: a Brazil docs page in `sources/raw/` names it. Cite the page URL in `sources`.
  - `crosscheck`: only a third-party schema listing confirms it (CData or Fivetran). Cite that URL.
  - `inferred`: general ServiceNow platform knowledge with no source. Keep these few, and only for well-known columns.
- `name_basis`: docs class pages often give only the **label** (for example "CD Speed"). If you derived the column name (`cd_speed`) from the label, set `name_basis: "inferred"` unless a source shows the real name.
- `description`: write it in your own words and keep it short. **Never copy third-party text** (CData or Fivetran descriptions are copyrighted). Paraphrase ServiceNow docs, don't paste them.
- Do not list the system fields (`sys_id`, `sys_created_on`, `sys_created_by`, `sys_updated_on`, `sys_updated_by`, `sys_mod_count`, `sys_tags`, `sys_class_name`, `sys_domain`, `sys_domain_path`). The build adds them to every root table.
- `group` is one of: `platform`, `cmdb-core`, `cmdb-hardware`, `cmdb-network`, `cmdb-lb`, `cmdb-virtual`, `cmdb-app`, `cmdb-service`, `cmdb-rel`, `people`, `org`, `asset`, `task` (task and its extensions), `task-link` (task↔CI/service link tables), `oncall` (on-call shifts, rosters and escalations), `portfolio` (enterprise architecture, projects, demand and time), `devops` (pipelines, commits and artifacts), `survey` (surveys and assessments), `security` (Security Operations: vulnerability, security incident, threat intelligence), `grc` (governance, risk, compliance and business continuity), `journal` (journal/audit/history), `catalog` (catalog item definitions).
- JSON must be valid. Keep files UTF-8.
