# Google Workspace security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/workspace.json)

Managed Google Workspace accounts. The sign-in profile, licensed edition and reseller relationship can change effective access. Google Cloud covers cloud IAM roles and console access.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="workspace-0-1"></a>

## Administrator 2SV

**Rollout** · Phased for existing admins · Checked 2026-12-23 · `workspace-0-1`

**Applies to** Admin accounts · New admins face immediate enforcement once the organization is covered

**What happens by default?** Google phases in two-step verification for existing administrators. Enterprise admins who usually use single sign-on still need Google verification for direct sign-in.

**What carries over after a change?** Once an organization is covered, promotion triggers immediate enforcement even while previously assigned administrators follow a rollout schedule.

**What remains when access ends?** Removing an admin role leaves the underlying account to review for active sessions, recovery methods and delegated access.

**What should I verify?** Check both enrollment and enforcement for super admins and delegated admins, including any who normally use single sign-on.

<details><summary>Sources</summary>

- [Google · admin enforcement](<https://knowledge.workspace.google.com/admin/security/about-2sv-enforcement-for-admins>)
- [Google · sign-in cookie reset](<https://knowledge.workspace.google.com/admin/security/manage-a-users-security-settings>)

</details>

<a name="workspace-10-2"></a>

## Workforce SSO

**By profile** · Legacy skips Google 2SV · Checked 2026-12-23 · `workspace-10-2`

**Applies to** SAML users · Legacy organization profile and other SSO profiles have different defaults

**What happens by default?** The legacy profile skips Google’s additional challenges and 2SV by default. Other SAML profiles apply risk-based challenges and configured Google 2SV by default.

**What carries over after a change?** Moving a user from the legacy profile can introduce Google challenges even if the identity provider is unchanged.

**What remains when access ends?** End upstream sessions and reset Google sign-in cookies. Check direct Google sign-in separately for accounts with that option.

**What should I verify?** Compare the profile assigned to each user group with the identity provider’s MFA requirements and Google’s post-login checks.

<details><summary>Sources</summary>

- [Google · post-SSO verification](<https://knowledge.workspace.google.com/admin/security/protect-google-workspace-accounts-with-security-challenges>)
- [Google · administrator sign-in](<https://knowledge.workspace.google.com/admin/security/about-2sv-enforcement-for-admins>)
- [Google · sign-in cookie reset](<https://knowledge.workspace.google.com/admin/security/manage-a-users-security-settings>)

</details>

<a name="workspace-11-1"></a>

## Web sessions

**14-day default** · Admin console · one hour · Checked 2026-12-23 · `workspace-11-1`

**Applies to** Google web services · Native mobile and OAuth app sessions follow separate rules

**What happens by default?** Web sessions normally last 14 days. The Google Admin console uses a fixed one-hour session, while native mobile apps follow different rules.

**What carries over after a change?** Existing sessions keep their old duration until the user signs out and back in.

**What remains when access ends?** A live identity-provider session can recreate Google access after a cookie reset. Native mobile sessions have separate reauthentication rules.

**What should I verify?** Compare Google and identity-provider session durations, then test browser, mobile and OAuth access after sign-out.

<details><summary>Sources</summary>

- [Google · session limits and exceptions](<https://knowledge.workspace.google.com/admin/security/set-session-length-for-google-services>)
- [Google · sign-in cookie reset](<https://knowledge.workspace.google.com/admin/security/manage-a-users-security-settings>)

</details>

<a name="workspace-1-1"></a>

## Admin recovery

**Check setup** · Defaults vary by edition · Checked 2026-12-23 · `workspace-1-1`

**Applies to** Super admins · In mixed-edition tenants, the administrators’ editions determine the default

**What happens by default?** Super admin self-recovery defaults to off for Business Plus and to on for Business Standard. If self-recovery is off, a locked-out admin needs another super admin or Google Support.

**What carries over after a change?** Without an explicit setting, super admins’ editions determine the default. Recheck after changing their licenses.

**What remains when access ends?** Before an administrator leaves, transfer recovery contacts and confirm another super admin can restore access.

**What should I verify?** Compare effective recovery settings for two administrators on different editions. Check who can access each recovery address.

<details><summary>Sources</summary>

- [Google · super admin recovery](<https://knowledge.workspace.google.com/admin/users/allow-super-administrators-to-recover-their-password>)

</details>

<a name="workspace-12-0"></a>

## Reseller access

**Default on** · Reseller-managed tenants · Checked 2026-12-23 · `workspace-12-0`

**Applies to** Customers added by resellers · Existing customers can revoke access

**What happens by default?** A subscription reseller normally receives access to supported Admin console services when it adds a customer. A customer can withdraw that access.

**What carries over after a change?** Adding a second subscription reseller can extend console access to both providers. Review the complete list after a transfer.

**What remains when access ends?** Disabling access affects all subscription resellers and can take 24 hours. Check separate support-only grants.

**What should I verify?** Match every subscription reseller and support partner to a current contract and an accountable owner.

<details><summary>Sources</summary>

- [Google · new customer defaults](<https://knowledge.workspace.google.com/reseller/workspace/customers/add-a-customer>)
- [Google · reseller access and revocation](<https://knowledge.workspace.google.com/admin/billing/change-a-resellers-access-to-your-admin-console>)

</details>

<a name="workspace-2-1"></a>

## OAuth app access

**Allowed** · Unconfigured apps · Checked 2026-12-23 · `workspace-2-1`

**Applies to** Unconfigured apps · Education can restrict by age

**What happens by default?** By default, users can sign in to unconfigured third-party apps and grant them access to unrestricted data. Service restrictions and app-specific permissions narrow that access.

**What carries over after a change?** Restricting a service revokes affected untrusted apps’ existing tokens. Trusted and specifically permitted access need separate review.

**What remains when access ends?** Revocation can take 48 hours to appear in the app list. Check data already copied to the provider.

**What should I verify?** Review requested scopes and approved exceptions, then confirm that a restricted service rejects the previously authorized app.

<details><summary>Sources</summary>

- [Google · app access and revocation](<https://knowledge.workspace.google.com/admin/apps/control-which-apps-access-google-workspace-data>)

</details>

<a name="workspace-3-1"></a>

## Domain delegation

**Check setup** · Service and OAuth clients · Checked 2026-12-23 · `workspace-3-1`

**Applies to** Domain-wide delegation · Explicit grants to service accounts or OAuth clients

**What happens by default?** A service account can act for users across the domain within its granted scopes. Administrators can also authorize an OAuth client so users skip individual consent for the approved scopes.

**What carries over after a change?** Scope edits can take up to 24 hours. Review the original client’s permissions during a vendor migration.

**What remains when access ends?** Deleting the client authorization immediately stops dependent apps. Check other authorized client IDs belonging to the same vendor.

**What should I verify?** Check both types of client ID, the scopes each holds and who controls the client. Remove grants for retired integrations and former vendors.

<details><summary>Sources</summary>

- [Google · domain-wide delegation](<https://knowledge.workspace.google.com/admin/apps/control-api-access-with-domain-wide-delegation>)
- [Google · delegation safeguards](<https://knowledge.workspace.google.com/admin/apps/domain-wide-delegation-best-practices>)
- [API Token Controls · vendor comparison](<https://www.thesubtlety.com/api-token-controls/>)

</details>

<a name="workspace-13-1"></a>

## Google Groups

**Check setup** · API and directory sync · Checked 2026-12-23 · `workspace-13-1`

**Applies to** Internal groups · Admin API changes and directory sync can change membership rules

**What happens by default?** Internal groups exclude external users. Adding an outsider through a supported admin API or a directory sync can automatically change the group to allow external members.

**What carries over after a change?** The classification rollout preserved existing outsiders by reclassifying affected groups as external, including some previously marked internal.

**What remains when access ends?** Removing a direct member can leave another membership path through a nested group or a synchronized directory.

**What should I verify?** Review effective members after synchronization, including nested groups. Check which Drive files and cloud resources those groups can access.

<details><summary>Sources</summary>

- [Google · Groups rollout and API changes](<https://workspaceupdates.googleblog.com/2026/06/stricter-classifications-for-google-groups-to-enhance-data-security-and-privacy.html>)
- [Google · existing group membership](<https://knowledge.workspace.google.com/admin/groups/changes-to-internal-and-external-classifications-in-google-groups>)

</details>

<a name="workspace-4-2"></a>

## Gmail legacy access

**Removed** · Account passwords · Checked 2026-12-23 · `workspace-4-2`

**Applies to** Workspace Gmail · app passwords are separate

**What happens by default?** Third-party mail clients can no longer use the regular account password. OAuth is the standard path, and eligible devices such as scanners can still use a separate app password.

**What carries over after a change?** Previously configured clients also lost ordinary password access. Changing the Google Account password revokes existing app passwords.

**What remains when access ends?** When disposing of a device, revoke its app password and check for a separate OAuth authorization.

**What should I verify?** Inventory app passwords issued for mail devices and confirm that each still has an owner and a purpose.

<details><summary>Sources</summary>

- [Google · password-only access](<https://knowledge.workspace.google.com/admin/apps/control-access-to-less-secure-apps>)
- [Google · Revoking app passwords](<https://support.google.com/accounts/answer/185833>)

</details>

<a name="workspace-5-1"></a>

## Gmail forwarding

**Allowed** · User forwarding enabled · Checked 2026-12-23 · `workspace-5-1`

**Applies to** User-controlled forwarding · admin routing is separate

**What happens by default?** Gmail allows users to set up automatic forwarding by default, including to personal addresses. The user must configure a destination before any mail is forwarded.

**What carries over after a change?** After restricting user forwarding, inspect existing filters and separately configured administrator routing for the same destination.

**What remains when access ends?** Ending forwarding cannot recall mail already delivered to a personal account. Review when the rule was active.

**What should I verify?** Review active forwarding destinations and forwarding filters, including external addresses for privileged mailboxes.

<details><summary>Sources</summary>

- [Google · automatic forwarding](<https://knowledge.workspace.google.com/admin/gmail/let-users-automatically-forward-their-own-gmail-emails>)
- [Google · administrator routing](<https://knowledge.workspace.google.com/admin/gmail/advanced/redirect-or-forward-gmail-messages-to-another-user>)
- [Google · Gmail identity checks](<https://workspaceupdates.googleblog.com/2023/08/stronger-protections-for-sensitive-gmail-actions.html>)

</details>

<a name="workspace-6-1"></a>

## Drive sharing

**Restricted** · General link access only · Checked 2026-12-23 · `workspace-6-1`

**Applies to** New My Drive items · Individual grants and folder access apply separately

**What happens by default?** General link access defaults to Restricted. A new file in a shared folder can still inherit access, and users can grant access to outsiders where policy permits.

**What carries over after a change?** Turning external sharing off also cuts off external users’ access to items already shared with them.

**What remains when access ends?** Removing an individual grant may leave access through a parent folder or group. Downloaded copies remain outside Drive.

**What should I verify?** Compare the current external sharing policy with actual access on new and older files. Include parent folders, groups, links and limited-access exceptions.

<details><summary>Sources</summary>

- [Google · general access defaults](<https://knowledge.workspace.google.com/admin/drive/set-general-access-sharing-options-for-your-organization>)
- [Google · external sharing](<https://knowledge.workspace.google.com/admin/drive/manage-external-sharing-for-your-organization>)
- [Google · Drive migration](<https://workspaceupdates.googleblog.com/2026/04/migration-update-on-restricted-access-items.html>)
- [Google · folder inheritance](<https://support.google.com/drive/answer/7166529?hl=en>)

</details>

<a name="workspace-7-1"></a>

## Shared drives

**Check setup** · Older drives unchanged · Checked 2026-12-23 · `workspace-7-1`

**Applies to** Existing drives · controls vary by edition

**What happens by default?** A shared drive has its own sharing settings within organization limits. Depending on the effective policy, members can share individual items with nonmembers.

**What carries over after a change?** A changed default affects newly created shared drives. Existing drives can keep earlier sharing rules.

**What remains when access ends?** After removing a drive member, check separate group memberships and direct access to individual files or folders.

**What should I verify?** Compare a newly created drive with an older one and test whether an outside account can open a directly shared file.

<details><summary>Sources</summary>

- [Google · shared drive controls](<https://knowledge.workspace.google.com/admin/drive/manage-shared-drives-as-an-admin>)

</details>

<a name="workspace-8-1"></a>

## Drive recovery

**Retention** · File vs. account deletion · Checked 2026-12-23 · `workspace-8-1`

**Applies to** My Drive · File recovery and account deletion have separate deadlines

**What happens by default?** Files normally stay in trash for up to 30 days. After removal from trash, administrators have up to 25 days to recover eligible files.

**What carries over after a change?** An administrator’s restore returns eligible files across the selected dates. Users must reshare restored files.

**What remains when access ends?** If the whole account is deleted, admins have up to 20 days to restore that user and recover their Drive files.

**What should I verify?** Confirm whether the file or the entire account was removed, then test which other files return with the selected period.

<details><summary>Sources</summary>

- [Google · restoring Drive files](<https://knowledge.workspace.google.com/admin/drive/recover-deleted-files-and-folders-for-drive-users>)

</details>

<a name="workspace-9-1"></a>

## Vault retention

**Rules needed** · License alone adds none · Checked 2026-12-23 · `workspace-9-1`

**Applies to** Additional Vault retention · Licensed users need an applicable rule or hold

**What happens by default?** A Vault license alone adds no extra retention. Vault can export preserved Drive items but cannot restore them directly to Drive.

**What carries over after a change?** Shortening a rule can purge existing data immediately. Releasing a hold immediately subjects the data to applicable retention rules.

**What remains when access ends?** Deleting an account can remove even held data. Verify preservation and licensing before offboarding a custodian.

**What should I verify?** Confirm rule and hold coverage by service and test how to retrieve a departing user’s data with an Archived User license.

<details><summary>Sources</summary>

- [Google · restoring Drive files](<https://knowledge.workspace.google.com/admin/drive/recover-deleted-files-and-folders-for-drive-users>)
- [Google · preserving departing users’ data](<https://knowledge.workspace.google.com/admin/vault/preserve-data-for-users-who-leave-your-organization>)
- [Google · setting up Vault](<https://knowledge.workspace.google.com/admin/vault/set-up-vault-for-your-organization>)
- [Google · retention rules and holds](<https://knowledge.workspace.google.com/vault/retention/how-retention-works>)

</details>
