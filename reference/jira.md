# Jira Cloud security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/jira.json)

Jira Cloud and Jira Service Management use different models for licensed users, customers and participants. Older sources use the term project for what Atlassian now calls a space.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="jira-0-2"></a>

## REST passwords

**Removed** · Account passwords · Checked 2026-12-23 · `jira-0-2`

**Applies to** Jira Cloud REST API · account passwords

**What happens by default?** Jira Cloud REST clients can still use Basic authentication with an email address and an API token. The password phase-out removed the account password option.

**What carries over after a change?** Older REST clients could keep the Basic authentication scheme only by replacing the account password with an API token.

**What remains when access ends?** Revoke the integration’s token explicitly and check other clients using that account for distinct credentials.

**What should I verify?** Check the identity, token and permissions used by each integration.

<details><summary>Sources</summary>

- [Atlassian · REST authentication](<https://developer.atlassian.com/cloud/jira/platform/basic-auth-for-rest-apis/>)
- [Atlassian · token lifetimes](<https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/>)

</details>

<a name="jira-1-3"></a>

## API token lifetime

**Default expiry** · One year for new tokens · Checked 2026-12-23 · `jira-1-3`

**Applies to** Atlassian account API tokens · new and replacement tokens

**What happens by default?** New user tokens normally expire in one year. Users can choose shorter lifetimes, and managed authentication policies can specify a different expiry rule.

**What carries over after a change?** Atlassian assigned older, previously indefinite tokens expiry dates from March 14 through May 12, 2026.

**What remains when access ends?** Revocation permanently removes that token. Check replacement credentials separately before retiring an integration.

**What should I verify?** Check the expiry, owner and scopes of live tokens. See API token access for restrictions on members and external users.

<details><summary>Sources</summary>

- [Atlassian · token lifetimes](<https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/>)
- [Atlassian · member authentication policies](<https://support.atlassian.com/security-and-access-policies/docs/authentication-policy-settings-for-your-organizations/>)

</details>

<a name="jira-11-1"></a>

## API token access

**Allowed** · External users included · Checked 2026-12-23 · `jira-11-1`

**Applies to** Members and external users · External token restrictions require Guard Standard

**What happens by default?** Members can create and use API tokens by default. External users can also use tokens for data they have permission to access.

**What carries over after a change?** Member policy changes cover existing tokens as well as new issuance and can take up to ten minutes to apply.

**What remains when access ends?** Blocking members leaves external users under their own policy. Revoke individual tokens separately when ending an integration.

**What should I verify?** Test a current member and an external collaborator against the same app data after the policy has taken effect.

<details><summary>Sources</summary>

- [Atlassian · member authentication policies](<https://support.atlassian.com/security-and-access-policies/docs/authentication-policy-settings-for-your-organizations/>)
- [Atlassian · external user policy](<https://support.atlassian.com/security-and-access-policies/docs/set-api-token-access/>)
- [API Token Controls · vendor comparison](<https://www.thesubtlety.com/api-token-controls/>)

</details>

<a name="jira-5-1"></a>

## Public sharing

**Check setup** · Check older public links · Checked 2026-12-23 · `jira-5-1`

**Applies to** Site sharing settings · existing public objects need review

**What happens by default?** On eligible paid sites, people with a public link may see a dashboard or filter. Underlying work items have separate access permissions.

**What carries over after a change?** Stopping new public shares leaves earlier dashboards and filters to review, including those carried through migration.

**What remains when access ends?** A deactivated owner’s shared filters can remain. Administrators can transfer or delete them from shared items.

**What should I verify?** Check existing public dashboards and filters alongside anonymous access to the issues they reference.

<details><summary>Sources</summary>

- [Existing public shares](<https://support.atlassian.com/jira-cloud-administration/docs/allow-dashboards-and-filters-in-your-site-to-be-shared-publicly/>)
- [Anonymous access rules](<https://support.atlassian.com/security-and-access-policies/docs/prevent-anonymous-access/>)
- [Atlassian migration warning](<https://support.atlassian.com/migration/kb/public-dashboard-and-filter-warnings-in-jira-pre-flight-checks/>)
- [Atlassian · Former owners’ filters](<https://support.atlassian.com/jira/kb/cannot-change-or-delete-filters-owned-by-deactivated-or-deleted-users-in-jira-cloud/>)

</details>

<a name="jira-10-1"></a>

## Internal visibility

**Check setup** · Space and item access · Checked 2026-12-23 · `jira-10-1`

**Applies to** Company-managed spaces · shared schemes and item security

**What happens by default?** Group or role membership can grant Browse spaces through a shared permission scheme. Members can see a work item unless its security level restricts them.

**What carries over after a change?** Editing a shared permission scheme changes access across every space using it, including previously configured spaces.

**What remains when access ends?** After removing a role assignment, test whether another group or scheme still grants the person access.

**What should I verify?** Check a typical group member’s access to a sensitive item, including after a move to another space.

<details><summary>Sources</summary>

- [Atlassian · space permissions](<https://support.atlassian.com/jira-cloud-administration/docs/permissions-for-company-managed-projects/>)
- [Atlassian · work item security](<https://support.atlassian.com/jira-cloud-administration/docs/what-are-work-item-security-schemes/>)
- [Atlassian · shared schemes](<https://support.atlassian.com/jira-cloud-administration/docs/what-are-permission-schemes-in-jira/>)

</details>

<a name="jira-8-0"></a>

## Request sharing

**Default on** · Customer organization · Checked 2026-12-23 · `jira-8-0`

**Applies to** Jira Service Management · reporters in a customer organization

**What happens by default?** By default, Jira Service Management shares new requests with the reporter’s customer organization where applicable. Changing the default still lets customers choose to share where permitted.

**What carries over after a change?** After switching the default to private, inspect older requests for existing customer organizations and named participants.

**What remains when access ends?** Removing a customer from one organization leaves their site account and possible access through other customer organizations.

**What should I verify?** Submit a test request as an organization member and check who can see it by default and after explicit sharing.

<details><summary>Sources</summary>

- [Atlassian sharing default](<https://support.atlassian.com/jira/kb/requests-automatically-shared-with-organization/>)
- [Portal visibility](<https://support.atlassian.com/jira/kb/understand-share-options-in-jira-service-management-cloud-portal/>)
- [Request participants](<https://support.atlassian.com/jira-service-management-cloud/docs/what-are-request-participants/>)
- [Atlassian · Removing customers](<https://support.atlassian.com/jira-service-management-cloud/docs/remove-a-customer-from-an-organization/>)

</details>

<a name="jira-6-1"></a>

## App data access

**Allowed** · App and content scope · Checked 2026-12-23 · `jira-6-1`

**Applies to** Installed apps · allowed within grants unless policy restricts them

**What happens by default?** Installed apps can use granted access by default. Even where an app access rule blocks work item content, shared configuration such as workflows and permission schemes remains outside that block.

**What carries over after a change?** After extending an app restriction, check older spaces and newly created spaces against the policy’s actual coverage.

**What remains when access ends?** Ask the vendor which previously copied records remain after access ends and how to confirm their deletion.

**What should I verify?** Compare the app’s granted permissions with the data categories the policy actually blocks, including shared configuration.

<details><summary>Sources</summary>

- [App policy coverage](<https://support.atlassian.com/security-and-access-policies/docs/block-app-access/>)
- [Atlassian · app access coverage](<https://support.atlassian.com/security-and-access-policies/docs/app-access-rule-coverage-summary-for-jira-cloud/>)

</details>

<a name="jira-9-1"></a>

## Automation rights

**Check setup** · Actor rights · Checked 2026-12-23 · `jira-9-1`

**Applies to** Each automation flow · actor and permissions can change

**What happens by default?** Jira runs automated actions as the configured flow actor. The default identity is Automation for Jira, and app administrators can select other accounts.

**What carries over after a change?** Transferring rule ownership changes the error contact. Check the separate actor setting before assuming execution permissions changed.

**What remains when access ends?** When an actor leaves, test dependent flows and review outgoing actions already completed under that identity.

**What should I verify?** Check who can edit or trigger important flows and what the chosen actor can read, change or share.

<details><summary>Sources</summary>

- [Flow actor permissions](<https://support.atlassian.com/cloud-automation/docs/what-is-a-rule-actor/>)
- [Automation access checks](<https://support.atlassian.com/jira/kb/automation-error-actor-does-not-have-permission-to-view/>)
- [Atlassian · Rule actor and owner](<https://support.atlassian.com/automation/kb/automation-rule-actor-vs-automation-rule-owner/>)

</details>

<a name="jira-7-2"></a>

## Data recovery

**Check setup** · Space vs. single item · Checked 2026-12-23 · `jira-7-2`

**Applies to** Deleted spaces · individual work items have different recovery options

**What happens by default?** A deleted Jira space can stay in the trash for 60 days. An individual work item deleted from an active space has no equivalent recovery window. Restoring its contents requires a copy that predates deletion.

**What carries over after a change?** A new export can protect work that still exists. Recovery of earlier deletions depends on a pre-deletion copy.

**What remains when access ends?** After restoring a space, validate permissions against current membership before reopening sensitive requests.

**What should I verify?** Confirm that backups or exports cover individual work items and test how much history and attachment data can be recovered.

<details><summary>Sources</summary>

- [Space recovery limits](<https://support.atlassian.com/jira-cloud-administration/docs/trash-for-jira-cloud-projects/>)
- [Work item recovery](<https://support.atlassian.com/jira/kb/restore-deleted-work-items-in-jira-cloud-using-local-backup-files/>)

</details>

<a name="jira-2-0"></a>

## Space creation

**Allowed** · All Jira users · Checked 2026-12-23 · `jira-2-0`

**Applies to** Team-managed software spaces · creation permission is configurable

**What happens by default?** By default, anyone with Jira product access can create a team-managed software space. Each space can have independent settings.

**What carries over after a change?** When restricting creation, inventory older team-managed spaces for independent permissions and local administrators.

**What remains when access ends?** After a creator leaves, confirm another active administrator can manage each space and remove stale memberships.

**What should I verify?** Review the global permission to create team-managed spaces and the governance of independently configured spaces.

<details><summary>Sources</summary>

- [Atlassian permissions](<https://support.atlassian.com/jira-software-cloud/docs/manage-and-administer-team-managed-projects/>)

</details>

<a name="jira-3-0"></a>

## Space admins

**Plan limit** · Always on Free plan · Checked 2026-12-23 · `jira-3-0`

**Applies to** Always-Free sites · downgrades can retain prior permissions

**What happens by default?** On a site that has always used Free, everyone with Jira access administers all Jira spaces. Site administration is separate.

**What carries over after a change?** Migration or downgrade to Free preserves previous space permissions, removes anonymous access and limits further customization.

**What remains when access ends?** On an always-Free site, anyone who retains Jira access still has space administration rights.

**What should I verify?** Trace the site’s plan history and check which ordinary Jira users can change space settings.

<details><summary>Sources</summary>

- [Jira Free plan](<https://support.atlassian.com/jira-cloud-administration/docs/what-is-the-free-jira-cloud-plan>)

</details>

<a name="jira-4-0"></a>

## Jira audit logs

**Plan limit** · Free-only sites · Checked 2026-12-23 · `jira-4-0`

**Applies to** Sites with only Free Jira apps · site audit log

**What happens by default?** When all Jira Cloud apps on a site are on the Free plan, the site lacks access to Jira audit logs. This is a plan restriction.

**What carries over after a change?** Upgrading any Jira app to Standard or higher enables site audit logs. Verify the earliest event actually available.

**What remains when access ends?** Removing administrative access cannot recall earlier CSV exports. These can include events outside the selected on-screen filters.

**What should I verify?** Verify the subscription mix and whether your audit requirements call for Jira event coverage.

<details><summary>Sources</summary>

- [Jira Free plan](<https://support.atlassian.com/jira-cloud-administration/docs/what-is-the-free-jira-cloud-plan>)
- [Atlassian · Export coverage](<https://support.atlassian.com/jira-cloud-administration/docs/audit-activities-in-jira-applications/>)

</details>
