# Anthropic security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/anthropic.json)

Compare personal Claude accounts with Team and Enterprise organizations. Verify which account a Claude or Claude Code session uses. The developer Console and API have separate memberships, workspace keys and retention rules.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="anthropic-0-2"></a>

## Model training

**By plan** · Feedback can be used · Checked 2026-12-23 · `anthropic-0-2`

**Applies to** Claude and Claude Code · The signed-in account determines the terms

- **Personal** Opt-in for ordinary use. Separate rules cover feedback and safety reviews.
- **Team** Training excluded by default. Owners can disable feedback submissions.
- **Enterprise** Same commercial exclusion. Check whether owners permit members to submit feedback.

**What happens by default?** Personal users choose whether to contribute chats and coding sessions. The commercial default excludes these, but submitted feedback can include an entire conversation and be used for training.

**What carries over after a change?** Joining a work organization can leave the personal account selectable with its own training preference.

**What remains when access ends?** Opting out excludes stored chats from future training runs but cannot reverse training already underway or completed.

**What should I verify?** Check the active account, its training choice and whether members can submit conversation feedback.

<details><summary>Sources</summary>

- [Anthropic · Consumer training choices](<https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training>)
- [Anthropic · Changing training consent](<https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings>)
- [Anthropic · Commercial model training](<https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training>)
- [Anthropic · Existing accounts and SSO](<https://support.claude.com/en/articles/10276682-important-considerations-before-enabling-single-sign-on-sso-and-jit-scim-provisioning>)

</details>

<a name="anthropic-1-2"></a>

## Chat retention

**Indefinite** · Enterprise project chats · Checked 2026-12-23 · `anthropic-1-2`

**Applies to** Saved conversations · Custom retention available on Enterprise

- **Personal** Deleting a chat removes it from history. Backend deletion normally takes up to 30 days.
- **Team** Saved history persists. Incognito chats still have a safety retention period.
- **Enterprise** Set project expiry separately. Check whether an all-data rule also applies.

**What happens by default?** Saved chats generally stay until deleted. Enterprise projects default to indefinite retention, so setting a chat expiry alone leaves conversations inside projects untouched.

**What carries over after a change?** Shortening an Enterprise period immediately schedules older qualifying data for deletion. Opening an ordinary chat restarts its inactivity period.

**What remains when access ends?** Removing a member leaves organization data in place. Even Incognito chats can appear in Enterprise compliance exports.

**What should I verify?** Compare a project conversation and a standalone chat against the actual retention periods for each.

<details><summary>Sources</summary>

- [Anthropic · Commercial data retention](<https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data>)
- [Anthropic · Personal data retention](<https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data>)
- [Anthropic · Enterprise retention rules](<https://support.claude.com/en/articles/10440198-configure-custom-data-retention-controls-for-enterprise-plans>)
- [Anthropic · Former members’ data](<https://support.claude.com/en/articles/12053672-what-happens-to-a-user-s-data-when-they-are-removed-from-a-team-or-enterprise-organization>)
- [Anthropic · Incognito chats](<https://support.claude.com/en/articles/12260368-use-incognito-chats>)

</details>

<a name="anthropic-2-3"></a>

## Memory and search

**Varies** · By org creation date · Checked 2026-12-23 · `anthropic-2-3`

**Applies to** Claude · Organization creation dates in Pacific Time, subject to eligibility

- **Personal** Memory starts on. Sensitive topics require a separate choice.
- **Team** Owners can disable memory. The member default depends on organization creation date.
- **Enterprise** Check creation date, custom roles and eligibility. HIPAA-enabled organizations start with memory off.

**What happens by default?** In most Team and Enterprise organizations, the creation date determines what starts on. Memory defaults on from October 31, 2026 and prior-chat search from December 8, 2026.

**What carries over after a change?** Upgrading keeps the original creation date. Member memory starts off in older organizations. Earlier opt-outs carry over.

**What remains when access ends?** Turning memory off can preserve entries. Enterprise custom retention does not cover memories of removed members.

**What should I verify?** Inspect both settings as a member and check project memory before handling material intended to stay in one project.

<details><summary>Sources</summary>

- [Anthropic · Memory defaults by creation date](<https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context>)
- [Anthropic · Former members’ memories](<https://support.claude.com/en/articles/12053672-what-happens-to-a-user-s-data-when-they-are-removed-from-a-team-or-enterprise-organization>)

</details>

<a name="anthropic-3-1"></a>

## SSO enforcement

**Check setup** · SSO can be optional · Checked 2026-12-23 · `anthropic-3-1`

**Applies to** Verified domains · Claude and developer Console have separate enforcement settings

- **Personal** An existing personal account on a work domain can be subject to enforced SSO.
- **Team** Owners can require SSO and choose invitation or just-in-time provisioning.
- **Enterprise** SSO enforcement and directory synchronization are separate choices. Check both.

**What happens by default?** Verifying a domain alone leaves sign-in unchanged. Owners can require SSO separately for Claude and Console, and provisioning starts invite-only.

**What carries over after a change?** Assigned users can retain earlier personal accounts alongside work accounts. Enforcing SSO can lock out unassigned users on verified domains.

**What remains when access ends?** If SSO remains optional, removing identity-provider access can leave email sign-in available for existing accounts.

**What should I verify?** Test both products with a verified-domain account and document how owners recover access if the SSO certificate expires.

<details><summary>Sources</summary>

- [Anthropic · SSO enforcement](<https://support.claude.com/en/articles/13132885-set-up-single-sign-on-sso>)
- [Anthropic · Existing accounts and SSO](<https://support.claude.com/en/articles/10276682-important-considerations-before-enabling-single-sign-on-sso-and-jit-scim-provisioning>)
- [Anthropic · JIT and SCIM](<https://support.claude.com/en/articles/13133195-set-up-jit-or-scim-provisioning>)

</details>

<a name="anthropic-4-1"></a>

## Member removal

**Check setup** · SSO can leave seats · Checked 2026-12-23 · `anthropic-4-1`

**Applies to** Team and Enterprise · Invitation, just-in-time provisioning or SCIM

- **Personal** Separate personal data can survive work membership removal. Permanent account deletion can reach it.
- **Team** Remove the member directly, including accounts originally added through just-in-time provisioning.
- **Enterprise** SCIM can automate removal except for the Primary Owner. Signing out leaves membership intact.

**What happens by default?** With invitations or ordinary just-in-time (JIT) provisioning, removal is manual. Unassigning someone at the identity provider blocks SSO but leaves the seat occupied.

**What carries over after a change?** With JIT group mapping, still-assigned members who lose all mapped groups can be removed at next SSO. The Primary Owner is excepted.

**What remains when access ends?** Removal immediately ends organization access. Adding the same email again restores account history, and organization content remains after removal.

**What should I verify?** Test access and seat removal. Reconcile directory assignments and transfer Primary Owner responsibilities before departure.

<details><summary>Sources</summary>

- [Anthropic · JIT and SCIM](<https://support.claude.com/en/articles/13133195-set-up-jit-or-scim-provisioning>)
- [Anthropic · Member removal and return](<https://support.claude.com/en/articles/13133750-manage-members-on-team-and-enterprise-plans>)
- [Anthropic · Former members’ data](<https://support.claude.com/en/articles/12053672-what-happens-to-a-user-s-data-when-they-are-removed-from-a-team-or-enterprise-organization>)
- [Anthropic · Claude Platform releases](<https://platform.claude.com/docs/en/release-notes/overview>)

</details>

<a name="anthropic-5-1"></a>

## Chat sharing

**Private** · Org links available · Checked 2026-12-23 · `anthropic-5-1`

**Applies to** Chat snapshots · Personal public links and organization invitations

- **Personal** Anyone with a public link can view the snapshot without signing in.
- **Team** Sharing starts inside the team. Owners can permit named external recipients.
- **Enterprise** Same internal default. External invitations are unavailable with HIPAA-ready or customer-managed encryption configurations.

**What happens by default?** Chats start private. Team and Enterprise allow organization-wide sharing by default, with public links unavailable and named external invitations off by default.

**What carries over after a change?** New messages stay private until shared again. Restricting organization-wide links preserves specific invitations and can be reversed.

**What remains when access ends?** Disabling external sharing removes outside access. Turning it back on requires fresh invitations.

**What should I verify?** Review shared snapshots, including older links and artifacts, from both a colleague’s and an external recipient’s perspective.

<details><summary>Sources</summary>

- [Anthropic · Chat snapshots](<https://support.claude.com/en/articles/10593882-share-and-unshare-chats>)
- [Anthropic · External invitations](<https://support.claude.com/en/articles/16762496-share-a-chat-with-specific-people>)
- [Anthropic · Public chat links](<https://support.claude.com/en/articles/16762437-public-links-for-shared-chats>)

</details>

<a name="anthropic-6-1"></a>

## Connectors and MCP

**Check setup** · Shared key widens access · Checked 2026-12-23 · `anthropic-6-1`

**Applies to** Remote MCP · Includes custom services outside Anthropic’s verification process

- **Personal** Individuals can add custom connectors. Free accounts are limited to one.
- **Team** Owners add custom connectors. Members can request connectors by default.
- **Enterprise** Owners can delegate setup through custom roles. Member requests start off.

**What happens by default?** Members normally connect their own accounts after a custom connector is added. A shared key instead gives everyone using that connector the key’s permissions.

**What carries over after a change?** Adding a connector makes it available. Check existing shared credentials before expanding the group that can use it.

**What remains when access ends?** Disconnecting leaves the outside account intact. Check grants at the provider and rotate shared credentials known to former members.

**What should I verify?** Compare the access of a limited member through the connector with that person’s permissions directly in the service.

<details><summary>Sources</summary>

- [Anthropic · Custom MCP connectors](<https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp>)
- [Anthropic · Connecting services](<https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities>)

</details>

<a name="anthropic-7-1"></a>

## Agent approvals

**By plan** · Auto can approve actions · Checked 2026-12-23 · `anthropic-7-1`

**Applies to** New Claude experience · Interactive tasks and scheduled runs

- **Personal** Auto is rolling out as the default on Pro, Max and Ultra.
- **Team** Auto rollout applies to Team. Persistent Cowork write approvals start restricted.
- **Enterprise** Manual starts by default except in the Chrome Cowork side panel.

**What happens by default?** Auto can run connector actions marked as needing approval after automated checks. Manual prompts for new tools, but saved permissions can still allow actions.

**What carries over after a change?** A prior Manual choice can persist in that browser or app during the Auto rollout. Check each surface separately.

**What remains when access ends?** Scheduled tasks can still use saved approvals when the organization blocks persistent write approvals for interactive Cowork tasks.

**What should I verify?** Review the mode and approval behavior of one interactive task and one scheduled task using the same connector.

<details><summary>Sources</summary>

- [Anthropic · Chat and Cowork actions](<https://claude.com/docs/cowork/overview>)
- [Anthropic · Cowork permission modes](<https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork>)
- [Anthropic · Cowork in organizations](<https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans>)

</details>

<a name="anthropic-8-1"></a>

## Claude Code

**Auto mode** · Can push without asking · Checked 2026-12-23 · `anthropic-8-1`

**Applies to** Claude Code 2.1.283+ · Eligible interactive terminal and VS Code sessions

- **Personal** Eligible paid sessions can start in Auto unless the user chose another mode.
- **Team** Check managed rules and the actual starting mode for developers.
- **Enterprise** Interactive sessions now also default to Auto when eligible. Managed policy can disable it.

**What happens by default?** Auto is the built-in starting mode. Where repository permissions permit it, Claude can push to the current repository’s default branch without asking the user.

**What carries over after a change?** Explicit starting modes can persist after updates. Earlier versions vary by plan, platform and rollout eligibility.

**What remains when access ends?** Changing approval mode cannot undo a push. Review repository history and separately revoke any credentials available to the session.

**What should I verify?** Check the active mode in a fresh session and whether branch protections require review before changes reach the default branch.

<details><summary>Sources</summary>

- [Anthropic · Claude Code starting modes](<https://code.claude.com/docs/en/permission-modes>)
- [Anthropic · Repository permissions](<https://code.claude.com/docs/en/auto-mode-config>)
- [Anthropic · Auto mode rollout](<https://claude.com/resources/articles/auto-mode-default-in-claude-code>)

</details>

<a name="anthropic-9-3"></a>

## API key scope

**Check setup** · Unlinked keys can persist · Checked 2026-12-23 · `anthropic-9-3`

**Applies to** Developer Console · API access is managed separately from chat seats

Developer API · Separate from chat plans

**What happens by default?** Personal and service account keys follow the linked identity. The default workspace inherits organization roles. Users can still create unlinked workspace keys that act independently.

**What carries over after a change?** Earlier keys gained no automatic expiry. Replace unlinked workspace keys explicitly to bind access to a person or service.

**What remains when access ends?** Removal disables the member’s personal keys. Service account and unlinked workspace keys can continue working independently.

**What should I verify?** Audit each key’s owner, reach and expiry. Check which users and services can read files in the default workspace.

<details><summary>Sources</summary>

- [Anthropic · API key types and expiry](<https://platform.claude.com/docs/en/manage-claude/api-keys>)
- [Anthropic · Console workspaces](<https://platform.claude.com/docs/en/manage-claude/workspaces>)
- [Anthropic · Claude Platform releases](<https://platform.claude.com/docs/en/release-notes/overview>)

</details>

<a name="anthropic-10-1"></a>

## API data retention

**No file expiry** · Set expiry at upload · Checked 2026-12-23 · `anthropic-10-1`

**Applies to** Direct Claude API · Standard requests versus workspace files

Developer API · Separate from chat plans

**What happens by default?** Standard request and response content is normally deleted within 30 days, subject to policy, legal and contractual exceptions. Files API uploads are workspace-wide and stay until deleted unless expiry was set.

**What carries over after a change?** File expiry is fixed at upload. Check older files separately and recheck zero-retention eligibility when changing models or features.

**What remains when access ends?** Revoking an uploader’s key leaves stored files accessible to other keys with workspace access until deletion or expiry.

**What should I verify?** Check for files without an expiry and confirm that the selected model and endpoint qualify under the actual retention agreement.

<details><summary>Sources</summary>

- [Anthropic · Commercial data retention](<https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data>)
- [Anthropic · Files API lifecycle](<https://platform.claude.com/docs/en/build-with-claude/files>)
- [Anthropic · Zero retention by feature](<https://platform.claude.com/docs/en/manage-claude/api-and-data-retention>)
- [Anthropic · Covered model exceptions](<https://privacy.claude.com/en/articles/15425996-data-retention-practices-for-covered-models>)

</details>
