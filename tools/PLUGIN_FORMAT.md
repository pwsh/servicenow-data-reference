# Plugin definition format (`sources/plugins/<slug>.json`)

Each file describes one plugin install: what was installed on the instance, plus the packages that install brought in. `tools/build.py` turns it into `plugins/<slug>.md`. It combines the file with two other sources:
- `sources/plugins/inventory.json`, which records what each install added. `tools/plugin_inventory.py` writes it from the per-install exports.
- The `plugin` tags in `sources/tables/*.json`.

Write all text in our own words. Never copy ServiceNow documentation text. Short facts are fine: plugin IDs, labels, version numbers.

```json
{
  "slug": "security-incident-response-dependencies",
  "title": "Security Incident Response Dependencies",
  "install": {
    "name": "Security Incident Response Dependencies",
    "id": "com.snc.si_dep",
    "kind": "plugin | store_app",
    "version": "optional, as shown in the application manager",
    "export": "instance-sir",
    "installed_with": ["Other plugins or apps the installer activated, if known"]
  },
  "labels": ["Service Management Core", "Geolocation"],
  "summary": "Two or three sentences: what the plugin is for and who uses its data.",
  "what_it_adds": ["Bullet facts: capabilities and the data structures behind them."],
  "data": [
    {"table": "sm_task", "holds": "What a row represents.", "written_by": "Who or what creates or updates the rows: users on a form, a scheduled job, Discovery, an integration."}
  ],
  "dependencies": ["Plugins or apps it requires, with IDs when known."],
  "license": "Licensing or entitlement note: for example, a subscription is needed in production; free on a PDI.",
  "pdi_notes": ["What happened on the checked developer instance (PDI)."],
  "table_notes": {"sm_task": "Short description of a table this install added that is not curated."},
  "column_notes": {"sm_task.dispatch_group": "Short description of a column this install added, on a table that is not curated."},
  "doc_sources": ["https://www.servicenow.com/docs/r/..."],
  "confidence": "documented | inferred",
  "notes": ["Anything else a model needs: gotchas, how to query it, the main tables of the full application if only its dependencies were installed."]
}
```

Rules:
- **`labels`** are the `sys_package` display names this install brought in. They are the values used in `plugin` tags and in `inventory.json` `package` fields. Every plugin tag in `sources/tables/*.json` must be covered by exactly one plugin file's `labels`. `build.py` warns when a tag is not covered.
- **Curated columns:** descriptions of plugin columns on curated tables belong in that column's `description` in `sources/tables/<table>.json`, not in `column_notes`. `column_notes` and `table_notes` are only for tables that are not curated.
- **What `build.py` renders on `plugins/<slug>.md`:**
  - front matter: slug, title, plugin id, labels, export, release `brazil`;
  - summary, install and dependencies, license, PDI notes;
  - a "Data it stores" section built from `data`;
  - "Tables added": from the inventory steps of `install.export` whose `package` is in `labels`. Each row shows the table label, what it extends, whether it is curated, and its table note. A curated table links to `../tables/<t>.md`.
  - "Columns added to existing tables": inventory columns whose table is not new, plus curated `plugin`-tagged columns with a label in `labels`. Each row shows type, reference, and a description taken from the curated column or `column_notes`.
  - "Choices added".
  - Columns of new tables, when there are only a few new tables. When there are more than 40, it lists the tables only. If a new-table column section is long, it goes to `plugins/<slug>-tables.md`.
  - "All tables of the application": counts per package for tables found by a `--prefix` export (`app_tables` in the inventory), with a link to `plugins/<slug>-catalog.md`, which lists every such table with its reference columns and table note.
  - doc sources and notes.
- **`plugins/README.md`** is generated. It holds the index of all plugin files in install order, with counts. It also renders `sources/plugins/recommendations.json` (format below).

## `sources/plugins/recommendations.json`

```json
{
  "about": "One line: why these plugins are worth adding to the reference.",
  "items": [
    {
      "name": "Vulnerability Response",
      "id": "com.snc.vulnerability (or the store app scope, e.g. sn_vul)",
      "kind": "plugin | store_app",
      "area": "Security Operations",
      "why": "Why it is popular and why it fits this reference: which curated tables its data links to.",
      "key_tables": ["sn_vul_vulnerable_item"],
      "links_to": ["cmdb_ci", "sys_user_group"],
      "pdi": "Can it be installed on a PDI? Any notes.",
      "export_hint": "--prefix sn_vul_",
      "priority": "high | medium | low",
      "doc_sources": ["https://www.servicenow.com/docs/r/..."]
    }
  ]
}
```
