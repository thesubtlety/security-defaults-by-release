# Azure &amp; Entra security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/azure.json)

Entra sign-in defaults follow the tenant and its policies. Azure resource defaults can depend on the portal or deployment API used at creation. A version date identifies the API contract and can precede its release.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="azure-1-3"></a>

## Security defaults

**Default on** · New tenants after 24h · Checked 2026-12-23 · `azure-1-3`

**Default set by** tenant creation date and the tenant’s active sign-in policies

**What happens by default?** New tenants start with security defaults enabled and a 24-hour setup period. Existing tenants can use security defaults, custom Conditional Access or neither.

**What carries over after a change?** Users no longer have a 14-day MFA registration deferral. New tenants using security defaults block device code flow from July 1, 2026. Check older tenants separately.

**What remains when access ends?** Existing sign-ins can outlast activation. Revoke sessions so previously authenticated users must sign in and register.

**What should I verify?** Check the active tenant setting and confirm which policies require MFA and block legacy authentication.

<details><summary>Sources</summary>

- [Entra · security defaults](<https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults>)

</details>

<a name="azure-10-1"></a>

## Conditional Access

**By policy** · Managed rules can turn on · Checked 2026-12-23 · `azure-10-1`

**Default set by** policy owner, rollout schedule and assignments in eligible Entra tenants

**What happens by default?** Custom report-only policies record results without enforcing them. In eligible tenants, Microsoft-managed policies can start in report-only and turn on automatically.

**What carries over after a change?** Microsoft normally enables these policies after at least 30 days, sometimes sooner. Check the tenant notice and any exclusions, which override inclusion within a policy.

**What remains when access ends?** An application can keep its own session after Entra access ends. Check application sign-out separately.

**What should I verify?** Check policy owner, mode, exclusions and effective dates. For device requirements, verify Intune assignments. Devices without a compliance policy can count as compliant.

<details><summary>Sources</summary>

- [Entra · identity assignments](<https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-users-groups>)
- [Entra · report-only mode](<https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only>)
- [Entra · security defaults](<https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults>)
- [Intune compliance defaults](<https://learn.microsoft.com/en-us/intune/intune-service/protect/device-compliance-get-started>)
- [Microsoft · Session revocation](<https://learn.microsoft.com/entra/identity/users/users-revoke-access>)
- [Microsoft · Microsoft-managed policies and enforcement](<https://learn.microsoft.com/en-us/entra/identity/conditional-access/managed-policies>)

</details>

<a name="azure-session-current"></a>

## Session revocation

**By client** · Revocation coverage · Checked 2026-12-23 · `azure-session-current`

**Default set by** tenant policy, client and resource support, and who issued the session

**What happens by default?** Continuous access evaluation (CAE) starts on for new tenants. Supported services can reject tokens after account disablement or refresh token revocation. Critical events can take up to 15 minutes to propagate.

**What carries over after a change?** Tenants that limited or disabled CAE during preview can retain exclusions. Clients without coverage can keep using issued access tokens until expiry.

**What remains when access ends?** Entra cannot directly end a session cookie issued by an application. Check the app’s own sign-out and deprovisioning behavior.

**What should I verify?** Check the Is CAE Token filter in sign-in logs for each client and resource. Confirm that existing application sessions actually end.

<details><summary>Sources</summary>

- [Microsoft · Critical events, clients and migration](<https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation>)
- [Microsoft · Session revocation](<https://learn.microsoft.com/entra/identity/users/users-revoke-access>)
- [Microsoft · Check CAE in sign-in logs](<https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-continuous-access-evaluation-troubleshoot>)

</details>

<a name="azure-5-2"></a>

## Management MFA

**Check setup** · Workloads excluded · Checked 2026-12-23 · `azure-5-2`

**Default set by** the sign-in identity, management interface and operation

**What happens by default?** Azure management MFA covers human users. Portal enforcement includes reads. The second phase covers writes through tools such as Azure CLI and REST. Managed identities and service principals use separate credentials.

**What carries over after a change?** When portal or command-line MFA enforcement expands, separately inventory automation using certificates, secrets or managed identities.

**What remains when access ends?** Deactivating an app registration prevents new tokens. Existing tokens remain valid until expiry, and permissions are preserved.

**What should I verify?** Identify automation still using a human identity and review grants and credentials for application identities.

<details><summary>Sources</summary>

- [Microsoft MFA rollout](<https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication>)
- [Microsoft · App deactivation](<https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/deactivate-app-registration>)
- [API Token Controls · vendor comparison](<https://www.thesubtlety.com/api-token-controls/>)

</details>

<a name="azure-13-0"></a>

## App assignment

**Open to tenant** · Assignment optional · Checked 2026-12-23 · `azure-13-0`

**Default set by** whether the enterprise application requires user assignment

**What happens by default?** By default, any authenticated tenant user can sign in to the application. Consent and the application’s own permissions still determine which data they can use.

**What carries over after a change?** Requiring assignment can interrupt existing users who relied on broad access. Review prior user and group assignments.

**What remains when access ends?** Removing a direct assignment can leave access through a group. Check application sessions and local sign-in separately.

**What should I verify?** Use an unassigned test user. Check both sign-in and actual access inside the application, including any local account.

<details><summary>Sources</summary>

- [Microsoft · Restrict sign-in by assignment](<https://learn.microsoft.com/en-us/entra/identity-platform/howto-restrict-your-app-to-a-set-of-users>)

</details>

<a name="azure-6-1"></a>

## OAuth app consent

**Check setup** · Prior grants persist · Checked 2026-12-23 · `azure-6-1`

**Default set by** the tenant’s user consent policy when an app requests access

**What happens by default?** New tenants use Microsoft’s managed consent policy. It restricts user approval for sensitive permissions such as reading mail or all files, with a separate default exception for selected mail clients.

**What carries over after a change?** Policy changes affect future consent requests. Earlier permissions granted by users or administrators remain in place.

**What remains when access ends?** When an app owner leaves, review organization-wide permissions and revoke unused grants on the enterprise application.

**What should I verify?** Check which consent policies apply and compare sensitive permissions with each integration’s business purpose.

<details><summary>Sources</summary>

- [Microsoft · Consent changes](<https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent>)
- [Microsoft grant review](<https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/manage-consent-requests>)
- [Microsoft · Consent policy exceptions](<https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/manage-app-consent-policies>)

</details>

<a name="azure-12-1"></a>

## Guest invitations

**Allowed** · Guests can invite guests · Checked 2026-12-23 · `azure-12-1`

**Default set by** the tenant’s guest invitation policy and domain restrictions

**What happens by default?** All users, including B2B guests, can invite external users by default. Actual access depends on the resources shared with each guest.

**What carries over after a change?** A blocked domain prevents redemption of pending invitations. Guests who already accepted are outside that invitation rule.

**What remains when access ends?** Remove existing guest access and check active sessions in partner-facing applications after the contract ends.

**What should I verify?** Check who can invite guests, which domains are allowed and what a newly invited guest can access.

<details><summary>Sources</summary>

- [Microsoft · external collaboration settings](<https://learn.microsoft.com/en-us/entra/external-id/external-collaboration-settings-configure>)
- [Microsoft · B2B collaboration](<https://learn.microsoft.com/en-us/entra/external-id/what-is-b2b>)
- [Microsoft · Domain restrictions](<https://learn.microsoft.com/en-us/azure/active-directory/b2b/allow-deny-list>)
- [Microsoft · Session revocation](<https://learn.microsoft.com/entra/identity/users/users-revoke-access>)

</details>

<a name="azure-8-1"></a>

## Partner delegation

**Check setup** · Provider exits · Checked 2026-12-23 · `azure-8-1`

**Default set by** Azure Lighthouse roles and delegated subscriptions or resource groups

**What happens by default?** Azure Lighthouse lets a provider administer delegated scopes using identities from its own tenant. The assigned roles and scope determine its access.

**What carries over after a change?** When a provider changes its delegation, compare previous subscriptions and resource groups with those in the replacement agreement.

**What remains when access ends?** Removing the Lighthouse delegation ends that grant. Review independent partner relationships, guest accounts and application identities.

**What should I verify?** Identify each external provider and confirm the business owner, authorized roles and resource scope.

<details><summary>Sources</summary>

- [Removing provider access](<https://learn.microsoft.com/en-us/azure/lighthouse/how-to/remove-delegation>)
- [Microsoft provider trust review](<https://www.microsoft.com/en-us/security/blog/2021/11/22/how-to-investigate-service-provider-trust-chains-in-the-cloud/>)
- [Microsoft · Delegated provider access](<https://learn.microsoft.com/en-us/azure/lighthouse/how-to/view-manage-service-providers>)

</details>

<a name="azure-7-1"></a>

## Privileged roles

**By scope** · Elevation can persist · Checked 2026-12-23 · `azure-7-1`

**Default set by** role scope, inheritance and any explicit elevation to the Azure root

**What happens by default?** Entra Global Administrator alone grants no Azure resource role. Explicit elevation grants User Access Administrator at root scope, allowing role assignments across subscriptions.

**What carries over after a change?** Making one role eligible for temporary activation leaves separate group grants and inherited roles in place.

**What remains when access ends?** Deactivating Global Administrator in Privileged Identity Management (PIM) leaves the separate root assignment in place. Remove elevation before deactivating.

**What should I verify?** Review root and parent assignments alongside subscription roles. Confirm the elevated assignment is gone after a recovery or support task.

<details><summary>Sources</summary>

- [Azure role inheritance](<https://learn.microsoft.com/en-us/azure/role-based-access-control/scope-overview>)
- [Microsoft role guidance](<https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices>)
- [Microsoft · Removing inherited access](<https://learn.microsoft.com/en-us/azure/role-based-access-control/role-assignments-remove>)
- [Microsoft · Global Administrator elevation and removal](<https://learn.microsoft.com/en-us/azure/role-based-access-control/elevate-access-global-admin>)

</details>

<a name="azure-15-2"></a>

## Key Vault access

**By API** · Older vaults can differ · Checked 2026-12-23 · `azure-15-2`

**Default set by** the vault’s creation method, API version and saved permission model

**What happens by default?** The portal and API 2026-02-01 or later default new vaults to RBAC. Older templates can default to access policies, which let Contributors grant themselves access to secrets.

**What carries over after a change?** Updates preserve the existing model. Switching to RBAC invalidates access policy permissions. Assign equivalent roles first to avoid breaking workloads.

**What remains when access ends?** Removing one grant can leave inherited access. Under access policies, someone who can edit the vault can restore their own access.

**What should I verify?** Check the saved model on old and new vaults. Compare who can change permissions with who can read secrets.

<details><summary>Sources</summary>

- [Microsoft · Default access model by API version](<https://learn.microsoft.com/en-us/azure/key-vault/general/access-control-default>)
- [Microsoft · Earlier API defaults](<https://learn.microsoft.com/en-us/azure/templates/microsoft.keyvault/2025-05-01/vaults>)
- [Microsoft · Contributor rights under access policies](<https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-access-policy>)
- [Microsoft · Changing the permission model](<https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-guide>)

</details>

<a name="azure-9-1"></a>

## Backup recovery

**Enforced** · 14 days by default · Checked 2026-12-23 · `azure-9-1`

**Default set by** the vault’s region and retention policy when the backup is deleted

**What happens by default?** Azure Backup enforces soft delete on Recovery Services vaults and Backup vaults in public regions. The default recovery window is 14 days for protected data.

**What carries over after a change?** The soft-delete period in force at deletion governs that item, even after the vault setting changes.

**What remains when access ends?** After removing a backup operator, confirm another authorized identity can recover deleted items before their deadline.

**What should I verify?** Confirm the workload has recent restore points and test a restore within the retention window.

<details><summary>Sources</summary>

- [Azure Backup defaults](<https://learn.microsoft.com/en-us/azure/backup/secure-by-default>)
- [VM backup recovery](<https://learn.microsoft.com/en-us/azure/backup/soft-delete-virtual-machines>)
- [Microsoft · Soft-delete retention](<https://learn.microsoft.com/azure/backup/backup-azure-security-feature-cloud>)

</details>

<a name="azure-16-2"></a>

## Outbound access

**By network** · New VMs can inherit egress · Checked 2026-12-23 · `azure-16-2`

**Default set by** the subnet setting and the API used to create the virtual network

**What happens by default?** New virtual networks created in the portal or with Network API 2025-07-01 or later default to private subnets. Internet access requires an explicit outbound path.

**What carries over after a change?** Older templates can retain implicit outbound access. Even a new VM in an existing nonprivate subnet can receive it.

**What remains when access ends?** Removing a NAT gateway can restore implicit egress on a nonprivate subnet. Private subnets can still use explicitly configured routes.

**What should I verify?** Check the effective outbound path. Changing subnet privacy takes effect on existing VMs after they are stopped and deallocated. Plan for the interruption.

<details><summary>Sources</summary>

- [Microsoft · Default outbound access for new and existing networks](<https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/default-outbound-access>)
- [Microsoft · Portal rollout and Network API version](<https://techcommunity.microsoft.com/blog/azurenetworkingblog/private-subnets-by-default-in-azure-virtual-networks-what-changed-and-how-to-use/4513778>)

</details>

<a name="azure-0-2"></a>

## Secure transfer

**Default on** · New accounts · older vary · Checked 2026-12-23 · `azure-0-2`

**Default set by** the Storage API version and the account’s secure transfer policy

**What happens by default?** Storage API 2019-04-01 and later default new accounts to HTTPS for REST requests. Older accounts and deployments with an explicit override can allow HTTP.

**What carries over after a change?** Turning on secure transfer rejects HTTP requests from older REST clients. Update their endpoints before enforcement.

**What remains when access ends?** When retiring a client, review its credentials separately. Requiring HTTPS still allows authenticated requests over HTTPS.

**What should I verify?** Check the effective secure transfer requirement on deployed accounts, especially those created from older templates.

<details><summary>Sources</summary>

- [Microsoft · HTTPS requirement](<https://learn.microsoft.com/en-us/azure/storage/common/storage-require-secure-transfer>)
- [Microsoft](<https://learn.microsoft.com/azure/storage/common/storage-require-secure-transfer>)
- [API reference](<https://learn.microsoft.com/en-us/azure/templates/microsoft.storage/2019-04-01/storageaccounts>)

</details>

<a name="azure-14-0"></a>

## Storage keys

**Allowed** · Unset permits key access · Checked 2026-12-23 · `azure-14-0`

**Default set by** the storage account’s Shared Key policy and the request’s credentials

**What happens by default?** An unset Shared Key policy accepts account keys. Entra Conditional Access cannot govern requests authorized with those keys.

**What carries over after a change?** Disabling Shared Key blocks account and service shared access signatures (SAS). User delegation SAS for blobs remains supported.

**What remains when access ends?** Removing a user’s role leaves copied account keys and key-signed access URLs to address independently.

**What should I verify?** Check actual request authorization methods. Identify workloads that depend on keys or key-signed URLs before blocking them.

<details><summary>Sources</summary>

- [Microsoft · Shared Key, SAS and Conditional Access](<https://learn.microsoft.com/en-us/azure/storage/common/shared-key-authorization-prevent>)

</details>

<a name="azure-2-2"></a>

## Anonymous reads

**Default off** · New accounts · older vary · Checked 2026-12-23 · `azure-2-2`

**Default set by** account creation method and date, then account and container settings

**What happens by default?** Anonymous blob access defaults off for accounts created in the portal from September 2023 and through other tools from November 2023. Older accounts kept their settings.

**What carries over after a change?** Anonymous reads require permission at both the account and container. Reopening the account can expose containers that still allow public reads.

**What remains when access ends?** Removing a user’s credentials cannot close an anonymous read path. Restrict the container or account.

**What should I verify?** Review container access levels in any account that permits anonymous access, including older accounts.

<details><summary>Sources</summary>

- [Microsoft](<https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-overview>)
- [Microsoft rollout](<https://techcommunity.microsoft.com/blog/AzureStorageBlog/azure-storage-updating-some-default-security-settings-on-new-accounts---rollout-/3819554>)
- [Microsoft · Container overrides](<https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-configure>)

</details>

<a name="azure-11-1"></a>

## Entra log retention

**Retention** · 7 or 30 days by license · Checked 2026-12-23 · `azure-11-1`

**Default set by** the Entra license and whether logs were exported

**What happens by default?** Entra retains audit and sign-in logs for seven days on Free and 30 days on P1 or P2. Azure Activity Log records different events.

**What carries over after a change?** Upgrading retains only records still available on the old license. Already expired events cannot be recovered.

**What remains when access ends?** When an investigator leaves, check their separate access to exported sign-in records and archived audit data.

**What should I verify?** Find the oldest sign-in and audit record in the tenant and verify exports for any longer investigation window.

<details><summary>Sources</summary>

- [Microsoft · License changes](<https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention>)
- [Azure · Activity Log](<https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/activity-log>)

</details>

<a name="azure-3-0"></a>

## Activity Log

**Default on** · 90 days per subscription · Checked 2026-12-23 · `azure-3-0`

**Default set by** the event category and subscription where a change occurred

**What happens by default?** Azure records control-plane changes automatically and retains these events for 90 days.

**What carries over after a change?** Before moving subscriptions or centralizing exports, compare the earliest exported event with the built-in history.

**What remains when access ends?** Deleting a diagnostic setting leaves existing storage exports under their destination retention policy.

**What should I verify?** Check export settings if you need longer retention. This log typically omits reads and data-plane activity.

<details><summary>Sources</summary>

- [Microsoft](<https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/activity-log>)
- [Microsoft · Diagnostic retention](<https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/migrate-to-azure-storage-lifecycle-policy>)

</details>

<a name="azure-4-0"></a>

## Resource logs

**Default off** · Opt-in collection · Checked 2026-12-23 · `azure-4-0`

**Default set by** the service and diagnostic settings on each resource

**What happens by default?** Azure does not collect resource logs by default. These logs can include data operations such as reading a Key Vault secret.

**What carries over after a change?** A recreated resource can inherit an old diagnostic setting and resume sending logs to the previous destination.

**What remains when access ends?** Removing a diagnostic setting leaves existing storage logs in place. Check destination access and deletion rules.

**What should I verify?** Review diagnostic settings, categories and destinations on each resource that needs logging.

<details><summary>Sources</summary>

- [Microsoft](<https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/activity-log>)
- [Microsoft · Recreated resources](<https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings>)
- [Microsoft · Diagnostic retention](<https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/migrate-to-azure-storage-lifecycle-policy>)

</details>
