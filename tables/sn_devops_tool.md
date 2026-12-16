---
table: sn_devops_tool
label: "DevOps Tool"
extends: null
ancestors: []
group: devops
display_field: name
release: brazil
kind: table
availability: plugin (DevOps Data Model)
sources:
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
  - https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-overview.html
---

# DevOps Tool [`sn_devops_tool`]

> **Plugin table:** created by the **[DevOps Data Model](../plugins/devops-change-velocity.md)** plugin; not on a base instance.

**TL;DR:** One connection to an outside DevOps tool, such as Jenkins, GitHub or Jira. Use it to check whether the data in the other DevOps tables is complete.

- Table name: `sn_devops_tool`  |  Label: DevOps Tool  |  Release: Brazil
- Class chain: `sn_devops_tool`
- Display field: `name` (reference fields pointing here show this value) — instance
- Primary key: `sys_id` (32-char GUID).

## Columns defined on `sn_devops_tool`

| Column | Label | Type | References | Confidence | Description |
|---|---|---|---|---|---|
| `allow_access_to_app_owners` | All App Owners can view and associate tool objects to applications | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if every app owner may see the tool's plans, repositories and pipelines and link them to an app. |
| `configuration_status` | Configuration status | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Whether the webhook that sends data from the tool has been set up. |
| `connected_date` | Connected date | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the tool was connected. |
| `connection_alias` | Connection alias | reference | `sys_alias` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Connection and credential alias used to call the tool. |
| `connection_credential_template` | Connection and credential template | reference | `sys_alias_templates` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Template used to create the connection and its credentials. |
| `connection_state` | Connection state | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Whether the tool is connected. For a broader health view use overall_status. |
| `creation_source` | Creation source | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | How the tool record came to exist. The values are not documented here. |
| `credential_expiry` | Credentials expiration | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the stored credentials stop working. Useful for finding connections about to break. |
| `external_url` | External URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Address of the tool for outside access. |
| `feed_connection_alias` | Feed connection alias | reference | `sys_alias` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Connection alias used for the tool's package feeds (inferred). |
| `last_discovery` | Last discovery | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When plans, repositories and pipelines were last discovered from the tool. |
| `last_event_received` | Last webhook activity | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the tool last sent a webhook message. An old date can mean missing data. |
| `last_permission_check` | Last permission check | glide_date_time |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | When the rights of the stored credentials were last tested. |
| `last_permission_check_result` | Permission check result | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Outcome of the last test of the credentials' rights. |
| `managed_by_group` | Maintained by | glide_list | `sys_user_group` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Groups that maintain the tool. Empty means access depends on roles alone. |
| `manual_configuration` | Manual configuration | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if the webhook was set up by hand (inferred). |
| `name` | Name | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Name given to the tool connection. |
| `overall_status` | Overall status | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Combined health of the connection. Best column for finding tools that need work. |
| `project_count` | Projects | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Number of projects in the tool. Stored as text, so convert it before doing maths. |
| `record_type` | Record type | string |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Technical type marker of the record. |
| `release_connection_alias` | Release connection alias | reference | `sys_alias` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Connection alias used for the tool's release service (inferred). |
| `secure_token` | Secure Token | reference | `token_verification` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Token that verifies calls coming from the tool. Sensitive, leave out of reports. |
| `tool_integration` | Tool integration | reference | `sn_devops_tool_integration` | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Kind of product, such as Jenkins or GitHub. Group tools by this. |
| `tool_url` | Tool URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Address of the tool itself. |
| `track_specific_pipeline` | Track Specific Pipeline | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if only chosen pipelines are followed (inferred from the label). |
| `valid_credentials` | Tool credentials | boolean |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | True if the stored credentials work. |
| `webhook` | Webhook | string (choice) |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | State of the webhook that delivers the tool's events. |
| `webhook_url` | Webhook URL | url |  | instance, plugin: [DevOps Data Model](../plugins/devops-change-velocity.md) | Address to which the tool sends its events. |

## Inherited columns available on `sn_devops_tool`

These come from parent classes (or are platform system fields) and can be queried directly on `sn_devops_tool`.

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

### Choice values for `sn_devops_tool.configuration_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `unconfigured` | Unconfigured |
| `configured` | Configured |

### Choice values for `sn_devops_tool.connection_state`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `disconnected` | Disconnected |
| `connected` | Connected |

### Choice values for `sn_devops_tool.last_permission_check_result`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `not_checked` | Not checked |
| `no_permissions` | No permissions |
| `partial_permissions` | Partial permissions |
| `full_permissions` | Full permissions |
| `expired_credentials` | Expired Credentials |
| `connection_error` | Connection error |

### Choice values for `sn_devops_tool.overall_status`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `disconnected` | Disconnected |
| `connected` | Connected |
| `needs_attention` | Needs attention |
| `throttled` | Throttled |

### Choice values for `sn_devops_tool.webhook`

Filter on the value; the label is translated (see concepts/localization-notes.md).

| Value | Label |
|---|---|
| `configured` | Configured |
| `not_configured` | Not configured |
| `needs_attention` | Needs attention |
| `not_determined` | Configured (unverified) |
| `dash` | - |

## Outgoing references from `sn_devops_tool` (resolve these to display values)

| Column | → Table | Display with |
|---|---|---|
| `connection_alias` | `sys_alias` | `connection_alias.?` |
| `connection_credential_template` | `sys_alias_templates` | `connection_credential_template.?` |
| `feed_connection_alias` | `sys_alias` | `feed_connection_alias.?` |
| `managed_by_group` | `sys_user_group` | comma-separated sys_ids; split then join |
| `release_connection_alias` | `sys_alias` | `release_connection_alias.?` |
| `secure_token` | `token_verification` | `secure_token.?` |
| `tool_integration` | `sn_devops_tool_integration` | `tool_integration.?` |
| `sys_tags` | `label` | comma-separated sys_ids; split then join |

## Incoming references (tables that point at `sn_devops_tool` or its parents)

| From table | Column | Points at |
|---|---|---|
| `sn_devops_base_planning_item` | `tool` | `sn_devops_tool` |
| `sn_devops_pipeline` | `tool` | `sn_devops_tool` |
| `sn_devops_repository` | `tool` | `sn_devops_tool` |
| `sn_devops_test_summary` | `tool` | `sn_devops_tool` |

## Related tables and join paths

- `sn_devops_pipeline` — via sn_devops_pipeline.tool -> sn_devops_tool. Pipelines in the tool
- `sn_devops_repository` — via sn_devops_repository.tool -> sn_devops_tool. Repositories in the tool
- `sn_devops_base_planning_item` — via sn_devops_base_planning_item.tool -> sn_devops_tool. Plans and work items
- `sn_devops_test_summary` — via sn_devops_test_summary.tool -> sn_devops_tool. Test results

## Notes for models

- overall_status is the quickest health check. last_event_received and credential_expiry help to explain gaps in the data.
- The product is in tool_integration, the name of this one connection is in name.
- Do not export secure_token.
- Instance check: plugin: Not on a base instance; created by the DevOps Data Model plugin.

## Confidence legend

instance = verified in `sys_dictionary` of a Brazil instance (Patch 2 developer instance); documented = named in Brazil docs; crosscheck = only a third-party schema listing; inferred = general platform knowledge. "NOT on base instance" = docs/third-party name that a base instance lacks (plugin-provided or renamed). Customised instances may differ: `sys_dictionary` is the final word.

## Sources

- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/installed-with-dev-ops.html
- https://www.servicenow.com/docs/r/it-service-management/devops-change-velocity/dev-ops-overview.html
