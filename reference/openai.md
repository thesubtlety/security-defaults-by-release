# OpenAI security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/openai.json)

Compare personal ChatGPT accounts with Business (formerly Team) and Enterprise workspaces. Rules follow the active workspace. Regulated plans can differ. The developer API has separate projects, access rules and retention controls.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="openai-0-3"></a>

## Model training

**Default on** · Personal training use · Checked 2026-12-23 · `openai-0-3`

**Applies to** ChatGPT Free, Plus and Pro · Business and Enterprise workspaces

- **Personal** Users can opt out while keeping their chat history.
- **Business** Training is off unless the organization accepts terms to opt in.
- **Enterprise** Training is off unless a separate organizational agreement permits it.

**What happens by default?** Training is enabled by default for personal Free, Plus and Pro accounts. The active workspace determines which rules apply.

**What carries over after a change?** A personal opt-out covers new conversations. It leaves existing chat history in place.

**What remains when access ends?** Even after opting out, sending feedback can make the entire associated conversation eligible for training.

**What should I verify?** Confirm the active workspace and training choice before entering sensitive data. Check what a feedback report would include.

<details><summary>Sources</summary>

- [OpenAI · Personal data controls](<https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt>)
- [OpenAI · Model improvement terms](<https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance>)

</details>

<a name="openai-1-1"></a>

## Chat retention

**Retained** · Leaving keeps data · Checked 2026-12-23 · `openai-1-1`

**Applies to** Ordinary and archived chats · Workspace removal differs from deleting a conversation

- **Personal** Ordinary and archived chats stay until deleted.
- **Business** Removed members’ chats, files and canvas documents remain indefinitely.
- **Enterprise** The configured retention period applies after removal, including removal through SCIM.

**What happens by default?** Chats persist until deleted or an applicable retention policy removes them. Deletion normally schedules erasure within 30 days, subject to legal, security and de-identification exceptions.

**What carries over after a change?** Archiving preserves the chat. Reinstating a member restores access to content still retained.

**What remains when access ends?** Removal immediately ends workspace access. A workspace owner inherits projects and GPTs, without receiving the former member’s private chats.

**What should I verify?** Check a former member’s retained chats and project ownership before restoring access.

<details><summary>Sources</summary>

- [OpenAI · Chat deletion and archival](<https://help.openai.com/en/articles/8809935-how-chat-retention-works-in-chatgpt>)
- [OpenAI · Member removal](<https://help.openai.com/en/articles/8266418-data-retention-when-a-member-is-removed-from-a-workspace>)

</details>

<a name="openai-11-1"></a>

## Memory and history

**By workspace** · Can reuse earlier chats · Checked 2026-12-23 · `openai-11-1`

**Applies to** ChatGPT · Memory, stored chats and workspace migration

- **Personal** Check saved memories separately from chat history and training preferences.
- **Business** Copying eligible memories to Business leaves the originals in the personal workspace.
- **Enterprise** Improved memory starts off in Regulated Workspaces. Check role access elsewhere.

**What happens by default?** When enabled, memory can bring prior information into a new conversation. Its availability depends on the account, workspace policy and user settings.

**What carries over after a change?** Turning memory off leaves past chats in place. If re-enabled, ChatGPT can remember information from them again.

**What remains when access ends?** Deactivating a Business workspace restricts access to memories. Reactivating it can restore them.

**What should I verify?** Check the active workspace, saved memories and source conversations. Review both personal and work copies after a migration.

<details><summary>Sources</summary>

- [OpenAI · Memory and prior chats](<https://help.openai.com/en/articles/8590148-memory-in-chatgpt>)
- [OpenAI · Memory in Business](<https://help.openai.com/en/articles/9295112-memory-faq-business-version>)

</details>

<a name="openai-2-3"></a>

## Workspace SSO

**Conditional** · SSO scope varies · Checked 2026-12-23 · `openai-2-3`

**Applies to** ChatGPT workspaces · Linked API organizations can have distinct sign-in policies

- **Personal** Check whether employer domain controls affect a personal work-email account.
- **Business** Owners can exempt external members from required SSO for that workspace.
- **Enterprise** Review ChatGPT and API policies separately even with a shared identity provider.

**What happens by default?** Setting up single sign-on (SSO) does not itself require everyone to use it. Optional sign-in routes can fall outside the identity provider’s rules.

**What carries over after a change?** Some existing Business external members received exemptions at rollout. New external members have none by default.

**What remains when access ends?** Remove workspace and API memberships separately and review exempt accounts when disabling access at the identity provider.

**What should I verify?** Test an ordinary member, an external member and administrator recovery before enforcing SSO.

<details><summary>Sources</summary>

- [OpenAI · Product sign-in policies](<https://help.openai.com/en/articles/9534785-single-sign-on-sso-setup-for-openai-products>)
- [OpenAI · Business SSO exemptions](<https://help.openai.com/en/articles/11489188-setting-up-single-sign-on-sso-for-chatgpt-business>)

</details>

<a name="openai-3-0"></a>

## Workspace invites

**Members invite** · Business spare seats · Checked 2026-12-23 · `openai-3-0`

**Applies to** ChatGPT Business · Eligible invitations with available seats

- **Personal** A personal account has no organization roster to administer.
- **Business** Only admins and owners can invite external domains after the owner enables that option.
- **Enterprise** Admins and owners invite members. Only owners invite admins or owners.

**What happens by default?** Business members can invite people into available seats of the default type. Administrators cannot restrict this while those seats are available.

**What carries over after a change?** Enabling external-domain invitations affects new invitations only. It cannot coexist with required Business SSO.

**What remains when access ends?** Cancel outstanding invitations and remove anyone who already joined. Retained content can return on rejoining.

**What should I verify?** Compare pending invitations and spare seats with the approved roster and external-domain policy.

<details><summary>Sources</summary>

- [OpenAI · Business membership](<https://help.openai.com/en/articles/8542115-chatgpt-business-general-faq>)
- [OpenAI · Enterprise roles](<https://help.openai.com/en/articles/8266401-managing-members-workspace-roles-and-seats-in-chatgpt-enterprise-and-edu>)
- [OpenAI · Business invitation limits and SSO](<https://help.openai.com/en/articles/11489188-setting-up-single-sign-on-sso-for-chatgpt-business>)
- [OpenAI · Member removal](<https://help.openai.com/en/articles/8266418-data-retention-when-a-member-is-removed-from-a-workspace>)

</details>

<a name="openai-4-1"></a>

## Shared links

**Link access** · Personal URL holders · Checked 2026-12-23 · `openai-4-1`

**Applies to** ChatGPT · Conversation links created by users

- **Personal** Anyone with the link can view the snapshot.
- **Business** Internal links only. Business has no workspace-wide switch to turn sharing off.
- **Enterprise** Internal links only. Administrators can disable sharing across the workspace.

**What happens by default?** A personal link exposes a snapshot to anyone who gets the URL. Managed workspace links stay internal but can include later messages.

**What carries over after a change?** Locking an existing chat preserves its shared link. Messages added while locked stay out of the share.

**What remains when access ends?** Deleting the link blocks future access through it. Copies saved by recipients remain.

**What should I verify?** Review the audience and preview the shared content before continuing a linked chat.

<details><summary>Sources</summary>

- [OpenAI · Shared links](<https://help.openai.com/en/articles/7925741-sharing-conversations-and-scheduled-tasks-in-chatgpt>)
- [OpenAI · Workspace-wide sharing controls](<https://help.openai.com/en/articles/8798634-managing-data-sharing-and-privacy-in-chatgpt-business>)

</details>

<a name="openai-5-1"></a>

## Project sharing

**Conditional** · Full project context · Checked 2026-12-23 · `openai-5-1`

**Applies to** ChatGPT projects · Distinct from API projects and single-chat links

- **Personal** Individual invitations are available, including on Go.
- **Business** Workspace invitations can include groups with edit rights.
- **Enterprise** Check group visibility and effective access for SCIM-managed groups.

**What happens by default?** Joining a shared project exposes earlier chats and files. Where allowed, “Anyone with a link” lets any signed-in ChatGPT user with the link join.

**What carries over after a change?** Sharing switches memory to project-only. Removing all collaborators does not switch it back.

**What remains when access ends?** Previously copied material can survive project deletion. Removing the project owner from the workspace transfers ownership.

**What should I verify?** Review the audience, editors and group permissions. A broader group role can override a lower individual grant.

<details><summary>Sources</summary>

- [OpenAI · Project sharing](<https://help.openai.com/en/articles/10169521>)
- [OpenAI · Member removal](<https://help.openai.com/en/articles/8266418-data-retention-when-a-member-is-removed-from-a-workspace>)

</details>

<a name="openai-6-1"></a>

## Connected apps

**Plan defaults** · App access varies · Checked 2026-12-23 · `openai-6-1`

**Applies to** ChatGPT apps and plugins · Standard plans outside Healthcare

- **Personal** Review the provider account and requested permissions before connecting.
- **Business** Apps generally start enabled. Administrators can restrict workspace availability.
- **Enterprise** New workspaces start with selected apps on. Later additions generally start off.

**What happens by default?** Enabling an app makes it available. What users can read or change depends on the connected account, its provider permissions and the app’s policy.

**What carries over after a change?** Existing Enterprise settings carried over. New domain restrictions can leave earlier connections intact. Administrator-managed sync has ended.

**What remains when access ends?** Disconnecting one account leaves other connections active. Previously retrieved content can remain in saved chats.

**What should I verify?** Test access to one allowed and one restricted item with the intended provider account.

<details><summary>Sources</summary>

- [OpenAI · Workspace app defaults](<https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps>)
- [OpenAI · Connected apps](<https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt>)
- [OpenAI · Connected accounts](<https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt>)
- [OpenAI · Chat deletion and archival](<https://help.openai.com/en/articles/8809935-how-chat-retention-works-in-chatgpt>)

</details>

<a name="openai-7-1"></a>

## Action approvals

**Automatic** · Low-risk actions · Checked 2026-12-23 · `openai-7-1`

**Applies to** ChatGPT · Authorized apps, subject to workspace and connection overrides

- **Personal** Low-risk actions can proceed automatically unless you change permissions.
- **Business** Unified Google Drive actions start enabled, subject to provider authorization.
- **Enterprise** Unified Google Drive actions start disabled until an administrator enables them.

**What happens by default?** Without an override, ChatGPT automatically approves actions classified as low risk. Higher-risk actions can require confirmation or be denied.

**What carries over after a change?** Check app and connection overrides after changing the workspace default. Provider consent is separate.

**What remains when access ends?** Revoke unused provider grants and inspect changes already made in the connected service.

**What should I verify?** Check whether a connected app can make changes without a prompt and which account it uses.

<details><summary>Sources</summary>

- [OpenAI · App permissions](<https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt>)
- [OpenAI · Connected apps](<https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt>)
- [OpenAI · Workspace app defaults](<https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps>)

</details>

<a name="openai-12-0"></a>

## Local agent access

**Sandboxed** · In-scope edits allowed · Checked 2026-12-23 · `openai-12-0`

**Applies to** Local commands in ChatGPT desktop, Codex CLI and IDE · Client and operating system requirements apply

- **Personal** Check the chosen folder and permissions in the active client.
- **Business** Local execution can still send messages and task context to the cloud.
- **Enterprise** Check role grants for local computer access from Work Cloud separately.

**What happens by default?** Default permissions confine commands to a sandbox. Inside it, the agent can edit files and run commands without a prompt for every step.

**What carries over after a change?** A change to who reviews approval requests can leave the accessible files and network destinations unchanged.

**What remains when access ends?** Closing a session leaves prior edits on disk. Review repository changes and any credentials granted to connected tools.

**What should I verify?** Inspect the effective file and network boundaries in the actual client. Check who reviews actions outside those boundaries.

<details><summary>Sources</summary>

- [OpenAI · Sandbox and action approval](<https://learn.chatgpt.com/docs/sandboxing>)
- [OpenAI · Local access and workspace roles](<https://learn.chatgpt.com/docs/enterprise/cloud-local-access>)
- [OpenAI · ChatGPT tools and Codex](<https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt>)

</details>

<a name="openai-8-1"></a>

## API service keys

**Read and write** · All project resources · Checked 2026-12-23 · `openai-8-1`

**Applies to** OpenAI API · Newly created service account keys

Developer API · Separate from chat plans

**What happens by default?** A service account belongs to a project. Its new key can read and write all API resources in that project by default.

**What carries over after a change?** Permissions can be narrowed after creation. Review older keys separately when moving workloads into new projects.

**What remains when access ends?** Service accounts are independent of staff accounts. Revoke unused keys separately when a maintainer leaves.

**What should I verify?** Compare each service key’s effective permissions with its workload and responsible owner.

<details><summary>Sources</summary>

- [OpenAI · API project roles and keys](<https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform>)
- [OpenAI · API projects launch](<https://openai.com/index/more-enterprise-grade-features-for-api-customers/>)

</details>

<a name="openai-9-1"></a>

## API retention

**Retained** · Two retention periods · Checked 2026-12-23 · `openai-9-1`

**Applies to** OpenAI API · Standard retention, separate from ChatGPT plans

Developer API · Separate from chat plans

**What happens by default?** Training starts off. Standard abuse logs can include content for up to 30 days, subject to exceptions. The Responses API stores response data for at least 30 days by default.

**What carries over after a change?** Disabling response storage leaves standard abuse monitoring in place. Check existing stored objects separately.

**What remains when access ends?** When retiring API credentials, separately inventory and delete retained files, conversations and other application objects.

**What should I verify?** Check endpoint-specific storage and approved retention controls for the actual organization and project.

<details><summary>Sources</summary>

- [OpenAI · API data controls](<https://developers.openai.com/api/docs/guides/your-data>)
- [OpenAI · Model improvement terms](<https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance>)

</details>

<a name="openai-10-1"></a>

## API tool approvals

**Approval** · Ask before sharing · Checked 2026-12-23 · `openai-10-1`

**Applies to** OpenAI API · Responses connectors and remote MCP servers

Developer API · Separate from chat plans

**What happens by default?** The API requests approval before sending data to a connector or remote MCP server by default. Developers can waive approval for tools.

**What carries over after a change?** Review older client configurations for explicit approval exemptions when changing the permitted tools.

**What remains when access ends?** Revoke downstream access separately. Data already sent follows the external service’s retention rules.

**What should I verify?** Inspect an actual request and verify what the user sees before data leaves the application.

<details><summary>Sources</summary>

- [OpenAI · Remote MCP approvals](<https://developers.openai.com/api/docs/guides/tools-connectors-mcp>)
- [OpenAI · API data controls](<https://developers.openai.com/api/docs/guides/your-data>)

</details>
