# Roadmap

## Done (Brazil)

### Phase 1: CIs, people, groups, cost centers
- The core `cmdb_ci` tree, applications, services and load balancers.
- `sys_user`, groups and membership, cost centers, and org tables.
- Assets and models.
- Label and metadata tables.
- Example queries 01–09.

### Phase 2: tasks and worklogs
- `task`, `incident`, `change_request`, `change_task`.
- `sc_request` → `sc_req_item` → `sc_task`, and `sc_cat_item`.
- Task-to-CI link tables: `task_ci`, `task_cmdb_ci_service`, `task_service_offering`, `task_cmdb_ci_business_app`.
- `sys_journal_field`, `sys_audit`, `sys_attachment`, `sysapproval_approver`, `task_sla`, `contract_sla`.
- Concepts: task model, task-to-CI links, journals and history, text search, approvals and SLAs.
- Queries 10–14:
  - task with its related CIs
  - CI to tasks (reverse)
  - worklog timeline
  - keyword search across descriptions, worklogs and CI names
  - approvals and SLAs

### Phase 3: problem management
- Tables: `problem`, `problem_task`, `incident_task`, `kb_knowledge` (known-error articles).
- Concept: [concepts/problem-management.md](concepts/problem-management.md).
- Queries 16–18:
  - a problem with its incidents, changes, tasks, CIs and known error
  - CI to problems and known errors
  - the incident → problem → change chain

## Candidates for later
- `sys_history_set` / `sys_history_line` structure, once a source documents it.
- Catalog variables: `sc_item_option`, `sc_item_option_mtom`, `item_option_new`. These let search cover the answers on request forms.
- An instance-validated pass. Exporting `sys_dictionary` / `sys_choice` from a Brazil instance would turn `inferred` columns and choice values into `documented`.
- Next release: a new branch from `brazil`. Set `RELEASE` in `tools/fetch_docs.py` and `tools/build.py`, re-fetch, and diff.
