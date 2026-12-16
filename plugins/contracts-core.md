---
plugin: contracts-core
title: "Contracts Core"
plugin_id: "sn_cm_core"
kind: store_app
labels: ["Contracts Core", "Legal and Contracts Common Utilities"]
export: instance-planning
release: brazil
doc_type: plugin
---

# Contracts Core

The base layer for writing, reviewing, approving and signing contracts, used by Contract Management Pro. It handles the work up to the signature; the contract itself is a record in ast_contract.

## What it adds

- Contract requests, a child of task, for new contracts, amendments and renewals.
- Contract documents with revisions, review tasks and signing tasks.
- A library of clauses, template rules and contract types.
- Connections to outside document storage and electronic signature services.
- Tables for scoring the risk of legal and contract records.
- The column ast_contract.ongoing_contract_event, which shows an open amendment or renewal.

## Install and dependencies

- Name: Contracts Core (`sn_cm_core`)
- Kind: store_app, version 3.6.4
- Checked in export `instance-planning`.
- Installed with it: Legal and Contracts Common Utilities (sn_lco_cmn) 1.2.4
- Packages (`sys_package` names used in `plugin` tags): Contracts Core, Legal and Contracts Common Utilities
- Requires:
  - Legal and Contracts Common Utilities (sn_lco_cmn), installed at the same time. Other dependencies were not checked.

## License

Not checked for Contracts Core itself. The docs describe Contract Management Pro for Legal Service Delivery, which builds on it, as separately licensed.

## On the developer instance (PDI)

- Installed with demo data on 2026-12-16, but almost empty: 10 contract types, 1 link between a contract type and a contract model, and 1 application property. The other tables have no rows.
- Table and column names could be checked, but not how real rows look.

## Data it stores

| Table | What a row is | Written by |
|---|---|---|
| [`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md) | One request for a new, changed or renewed contract. | Employees who need a contract, and the contracts team. |
| `sn_cm_core_contract_request_m2m_contract_repository` | Link between a request and its record in ast_contract. | The application (inferred). |
| `sn_cm_core_contract_execution` | The process that builds a contract and gets it signed, with its status. | The application (inferred). |
| `sn_cm_core_signer_task` | One signature that is needed. | The application creates it and the signer completes it (inferred). |
| `sn_cm_core_contract_type` | A kind of contract. | Contract administrators; some come with the application (inferred). |

## Tables added

| Table | Label | Extends | Curated | Note |
|---|---|---|---|---|
| [`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md) | Contract Request | [`task`](../tables/task.md) | yes | A request to create, amend or renew a contract, followed from draft to signature. |

## All tables of the application

A `--prefix` export listed every table of these packages, whenever it was installed. Full list with each table's reference columns: [contracts-core-catalog.md](contracts-core-catalog.md).

| Package | Tables | Own columns | Curated here |
|---|---|---|---|
| Contracts Core | 29 | 295 | [`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md) |
| Legal and Contracts Common Utilities | 7 | 68 |  |

## Columns added to existing tables

| Table | Column | Label | Type | References | Note |
|---|---|---|---|---|---|
| [`ast_contract`](../tables/ast_contract.md) | `ongoing_contract_event` | Ongoing contract event | string |  | Amendment or renewal now in progress, added by Contracts Core. Empty when none is open. |

## Choices added

_None found._

## Columns of the new tables

### [`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md) Contract Request

Extends [`task`](../tables/task.md). Inherited columns are not repeated here.

| Column | Label | Type | References | Note |
|---|---|---|---|---|
| `amendment_effective_date` | Amendment effective date | glide_date |  | Day from which the amendment applies. |
| `amendment_number` | Amendment number | string |  | Number of the amendment, as text. |
| `changes_requested` | Changes requested | string |  | Whether the requester asked for changes to the document, and whether they are done. |
| `contract_configuration` | Contract configuration | reference | `sn_cm_core_contract_configuration` | Setup record that decides how this request is processed. |
| `contract_status` | Contract status | string |  | Progress of the contract document. Read it with state, which shows progress of the request. |
| `contract_type` | Contract type | glide_list | `sn_cm_core_contract_type` | Types of contract requested. A list, so use a contains filter. |
| `document_type` | Type of paper | string |  | Whether our own template or the other party's paper is used. |
| `end_date` | End date | glide_date |  | Planned last day of the contract. Once signed, use ends on ast_contract. |
| `folder_id` | Folder id | string |  | Technical ID of the storage folder for the documents. |
| `is_agreement_prepared` | Is agreement prepared | boolean |  | True when the agreement has been prepared. |
| `is_signed_document_uploaded` | Is signed document uploaded | boolean |  | True when the signed document has been uploaded. |
| `is_standalone` | Is standalone | boolean |  | True when the request does not come from another record (inferred). |
| `lock_token` | Lock token | string |  | Technical token, by its name for preventing parallel changes. |
| `parent_contract` | Parent contract record | reference | [`ast_contract`](../tables/ast_contract.md) | Existing contract above the requested one. |
| `parent_contract_request` | Parent contract request | reference | [`sn_cm_core_contract_request`](../tables/sn_cm_core_contract_request.md) | Request above this one. Amendments sit under the original request. |
| `perpetual` | Perpetual | boolean |  | True when the contract has no end. Expect end_date to be empty. |
| `previous_contract` | Previous contract | reference | [`ast_contract`](../tables/ast_contract.md) | Contract that came before this one, for example the one being renewed. |
| `renewal_end_date` | Renewal end date | glide_date |  | Last day of the renewed term. |
| `renewal_start_date` | Renewal start date | glide_date |  | First day of the renewed term. |
| `request_source` | Request source | string |  | Whether the request came from a parent record or was raised directly. |
| `request_type` | Request type | string |  | Whether a new contract, an amendment or a renewal is wanted. |
| `requested_for` | Requested for | reference | [`sys_user`](../tables/sys_user.md) | Person who needs the contract. Join here for department and cost center. |
| `scope_application` | Scope application | reference | `sys_scope` | Technical link to the application the request belongs to. |
| `self_served` | Self served | boolean |  | True when the requester completes the contract without the contracts team (inferred). |
| `signature_form_url` | Signature form url | url |  | Technical link to the signature form. |
| `signature_paused` | Signature paused | boolean |  | True while signing is stopped, for example to change the signers. |
| `signature_type` | Signature type | string |  | How the contract is signed. |
| `signer_rule` | Signer rule | reference | `sn_cm_core_signer_rule` | Rule that picks who signs for our company. |
| `start_date` | Start date | glide_date |  | Planned first day of the contract. |
| `status_message` | Status message | string |  | System message about the current status. |
| `table_name` | Table name | table_name |  | Table of the record in target_record (inferred). |
| `target_record` | Initial request | document_id |  | Record from which the request was raised, from any table. |
| `template` | Template | reference | `sn_doc_word_template` | Word template used to build the document. |
| `template_rule` | Template rule | reference | `sn_cm_core_contract_template_rule` | Rule that picked the template. |
| `type` | Type | string |  | Whether the request covers one contract or several. |
| `widget_flow_context` | Widget flow context | string |  | Technical link to a running flow. |

## Notes for models

- Do not confuse this with Contract Management (com.snc.contract_management), an older and separate plugin from IT asset management. That plugin owns ast_contract and its links to assets and users. Contracts Core adds the request, document and signature steps, and points to ast_contract for the contract itself.
- For expiry dates, renewal, vendor and value, query ast_contract. For how long drafting or signing takes, query sn_cm_core_contract_request.
- Contracts entered straight into ast_contract have no request here. Do not count requests to get the number of contracts.
- The docs describe Contract Management Pro, a larger application on top of this one. Some of its statuses and features may be missing when only Contracts Core is installed.
- Table notes are based mostly on table and column names, because the docs pages used here do not describe each table.
- By default a reminder about an expiring contract goes out 30 days before the end (property sn_cm_core.contract_expiring_days).

## Sources

- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-cml-feature-compare.html
- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cncore-cr-state-status.html
- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-linking-parent-child.html
- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cncore-properties-installed.html
- https://www.servicenow.com/docs/r/employee-service-management/contract-management-pro/cmpro-install-mcp-app.html
- Confidence of the descriptions: documented
- Tables, columns and choices: `sources/plugins/inventory.json` (exports of one Brazil developer instance) and the `plugin` tags in `sources/tables/`.

**How to use this in queries:** the tables and columns above exist only on instances where this plugin is installed. Check `sys_db_object` and `sys_dictionary` on the target instance before you query them; `sys_dictionary` is the final word.
