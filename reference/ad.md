# Active Directory security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/ad.json)

Explicit policy, administrative rights and update coverage affect protection. Certificate issuance covers AD Certificate Services. Mapping covers certificate authentication on updated domain controllers.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="ad-3-1"></a>

## Admin accounts

**Check setup** · Admin sign-in locations · Checked 2026-12-23 · `ad-3-1`

**Applies to** All domains · Privileged accounts and the computers they use

**What happens by default?** By default, Domain Admins has administrator rights on every computer that joins the domain. Protected Users starts empty. Adding members limits credential exposure on supported systems while leaving their privileges intact.

**What carries over after a change?** After adding a privileged user to Protected Users, test a fresh sign-in on the workstations they actually use.

**What remains when access ends?** When removing an administrator, close privileged sessions and check for separate local accounts on their support machines.

**What should I verify?** Compare direct and nested Domain Admins membership with actual sign-in locations. Keep domain administration off ordinary workstations.

<details><summary>Sources</summary>

- [Microsoft privileged access](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-g--securing-administrators-groups-in-active-directory>)
- [Protected Users](<https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group>)
- [Microsoft privileged access model](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/tier-model>)
- [Microsoft · Default group memberships](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups>)

</details>

<a name="ad-8-1"></a>

## Delegated admin

**Check setup** · Inherited support rights · Checked 2026-12-23 · `ad-8-1`

**Applies to** Delegated groups · Inherited permissions and third-party support

**What happens by default?** A delegated support group can reset passwords across an organizational unit without Domain Admins membership. This also applies to third-party support staff.

**What carries over after a change?** An account removed from a protected group can still have inheritance disabled and miss delegated password resets.

**What remains when access ends?** After removing a support group, check for permissions assigned directly to former technicians or through other groups.

**What should I verify?** Review nested support groups, inherited permissions and vendor access. Confirm the scope excludes sensitive identities unless access is explicitly required.

<details><summary>Sources</summary>

- [Administrative delegation](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/delegating-administration-by-using-ou-objects>)
- [Delegation scope](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegation-control-wizard>)
- [Microsoft · Inheritance on formerly protected accounts](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/reducing-the-active-directory-attack-surface>)

</details>

<a name="ad-join-current"></a>

## Domain join

**Allowed** · Up to 10 by default · Checked 2026-12-23 · `ad-join-current`

**Applies to** AD domains · effective join rights, machine account quota and delegated permissions

**What happens by default?** By default, Authenticated Users can join up to ten workstations per user. Delegated permission to create computer objects in a container operates outside that quota.

**What carries over after a change?** Reducing the quota leaves delegated creation rights intact. Reusing an existing account also requires permission and a trusted ownership relationship on updated systems.

**What remains when access ends?** Computer accounts have their own identities. Review their access separately when the person who joined a device leaves.

**What should I verify?** Check the domain quota, join rights on domain controllers, delegated creation rights and owners of pre-created accounts.

<details><summary>Sources</summary>

- [Microsoft · Default join rights and quota](<https://learn.microsoft.com/en-us/windows/security/threat-protection/security-policy-settings/add-workstations-to-domain>)
- [Microsoft · Computer creation and reuse](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/active-directory-domain-join-permissions>)
- [Microsoft · Domain join hardening timeline](<https://support.microsoft.com/en-us/servicing/os/windows/2022/10/kb5020276-netjoin-domain-join-hardening-changes>)
- [Microsoft · User and computer identities](<https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/active-directory-accounts>)

</details>

<a name="ad-9-0"></a>

## Group Policy

**Check setup** · Edit and link rights · Checked 2026-12-23 · `ad-9-0`

**Applies to** Domains and organizational units · Inherited links and filters affect scope

**What happens by default?** A team that can edit a linked Group Policy Object (GPO) can change settings on the computers it reaches. Authority to link a GPO is a separate permission.

**What carries over after a change?** By default, Group Policy Preferences can leave settings behind when a computer moves out of scope.

**What remains when access ends?** Removing an editor leaves earlier changes in force. Review linked policies and scripts the former editor modified.

**What should I verify?** Check who can edit policies or change links affecting domain controllers, admin workstations and servers. Confirm the resulting policy on those systems.

<details><summary>Sources</summary>

- [Group Policy delegation](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console>)
- [Policy scope and filtering](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope>)
- [Microsoft · Group Policy Preferences after scope changes](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-preferences>)

</details>

<a name="ad-10-1"></a>

## Hybrid identity

**Check setup** · Sync server access · Checked 2026-12-23 · `ad-10-1`

**Applies to** Hybrid deployments using Entra Connect Sync · Active and staging servers

**What happens by default?** An Entra Connect Sync server can change identities across directories. Microsoft treats it as a Tier 0 system. The default scheduler runs a directory sync cycle every 30 minutes.

**What carries over after a change?** Changes to the active server’s sync rules need to be applied separately on the staging server before failover.

**What remains when access ends?** After disabling a domain user, confirm the change reached Entra and revoke active cloud and application sessions.

**What should I verify?** Review local administrators, service accounts, remote support and backup administrators on every sync server. Check who can change sync rules.

<details><summary>Sources</summary>

- [Microsoft privileged access model](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/tier-model>)
- [Securing the sync server](<https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-prerequisites>)
- [Microsoft · Connect Sync scheduling](<https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-feature-scheduler>)
- [Microsoft · Connect Sync staging servers](<https://learn.microsoft.com/entra/identity/hybrid/connect/how-to-connect-sync-staging-server>)
- [Microsoft · Revoking hybrid user access](<https://learn.microsoft.com/entra/identity/users/users-revoke-access>)

</details>

<a name="ad-4-2"></a>

## Service identities

**Check setup** · Old accounts persist · Checked 2026-12-23 · `ad-4-2`

**Applies to** New and upgraded domains · Service accounts stay in place until migrated

**What happens by default?** Traditional service accounts can retain long-lived passwords and broad privileges. Managed accounts require migration. Updated domain controllers assume AES for service tickets unless an explicit setting specifies otherwise.

**What carries over after a change?** The 2026 change to encryption defaults leaves explicit domain and account settings that permit RC4 in effect.

**What remains when access ends?** When retiring a server, remove its right to retrieve group managed service account passwords, including through host groups.

**What should I verify?** Identify each service owner, password rotation method and authorized host. Check which accounts still receive RC4 service tickets.

<details><summary>Sources</summary>

- [Managed service accounts](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-service-accounts>)
- [Joint AD guidance](<https://www.cyber.gov.au/sites/default/files/2025-03/Detecting%20and%20mitigating%20Active%20Directory%20compromises%20%28January%202025%29.pdf>)
- [Microsoft Kerberos defaults](<https://techcommunity.microsoft.com/blog/AskDS/what-is-going-on-with-rc4-in-kerberos/4489365>)
- [Microsoft · Service ticket encryption defaults](<https://support.microsoft.com/en-us/servicing/os/windows/2025/11/how-to-manage-kerberos-kdc-usage-of-rc4-for-service-account-ticket-issuance-changes-related-to-cve-2>)
- [Microsoft · Managed account password retrieval](<https://learn.microsoft.com/en-us/windows-server/security/group-managed-service-accounts/getting-started-with-group-managed-service-accounts>)

</details>

<a name="ad-7-1"></a>

## Forest trusts

**Check setup** · Partner domains · Checked 2026-12-23 · `ad-7-1`

**Applies to** Forests with trust relationships · Direction and resource permissions matter

**What happens by default?** A trust can let another domain’s identities authenticate. Resource permissions determine what those identities can use. Selective authentication narrows where they can authenticate.

**What carries over after a change?** The 2019 updates restricted unconstrained delegation across existing forest trusts while preserving the underlying trust relationship.

**What remains when access ends?** After ending a partnership, check for direct local accounts and remove obsolete partner group entries from resource permissions.

**What should I verify?** Check trust direction, allowed systems and actual permissions for partner or acquired domains. Confirm that every relationship still has an owner.

<details><summary>Sources</summary>

- [Selective authentication](<https://learn.microsoft.com/en-us/dotnet/api/system.directoryservices.activedirectory.forest.getselectiveauthenticationstatus>)
- [Trust direction](<https://learn.microsoft.com/en-us/dotnet/api/system.directoryservices.activedirectory.trustdirection>)
- [Microsoft · Delegation across existing trusts](<https://support.microsoft.com/en-us/servicing/os/windows-server/2019/08/updates-to-tgt-delegation-across-incoming-trusts-in-windows-server>)

</details>

<a name="ad-6-1"></a>

## Forest recovery

**Check setup** · Backups per domain · Checked 2026-12-23 · `ad-6-1`

**Applies to** Each domain in the forest · Requires working backups and recovery credentials

**What happens by default?** Recovering an entire forest requires a trusted backup for at least one domain controller in every domain. The AD Recycle Bin covers individual deleted objects.

**What carries over after a change?** A forest restore rolls each domain back to its own backup date. Reconcile changes made since each backup.

**What remains when access ends?** Before reconnecting a restored domain, reapply account disablements and privileged group removals made after the backup.

**What should I verify?** Rehearse recovery offline. Confirm the team can retrieve the domain administrator and Directory Services Restore Mode passwords for each backup.

<details><summary>Sources</summary>

- [Forest recovery planning](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-determine-how-to-recover>)
- [Testing forest recovery](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/ad-forest-recovery-faq>)

</details>

<a name="ad-2-1"></a>

## AD Recycle Bin

**Default off** · New and existing forests · Checked 2026-12-23 · `ad-2-1`

**Applies to** New and existing forests · A functional level upgrade alone does not enable recovery

**What happens by default?** New forests start with Active Directory Recycle Bin disabled. Once enabled, it preserves deleted objects and their attributes for recovery during the configured retention period.

**What carries over after a change?** Raising the forest functional level leaves the feature off. Enabling it cannot recover objects deleted earlier.

**What remains when access ends?** Restoring a user can restore former group memberships and privileges. Recheck those grants before allowing sign-in.

**What should I verify?** Verify whether the feature is enabled and test recovery procedures. Enabling it is irreversible and does not replace backups.

<details><summary>Sources</summary>

- [Microsoft recovery guide](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/active-directory-recycle-bin>)

</details>

<a name="ad-5-0"></a>

## Certificate issuance

**Check setup** · Issuance rights · Checked 2026-12-23 · `ad-5-0`

**Applies to** AD CS deployments · New and previously published templates

**What happens by default?** In environments that run AD CS, certificate templates and enrollment permissions help determine who can authenticate as whom. Overly broad issuance or editing rights can undermine account protections.

**What carries over after a change?** When replacing a certificate template, check every issuing authority for continued publication of the old version.

**What remains when access ends?** Deleting a template leaves earlier certificates valid. Identify and revoke any that should no longer authenticate.

**What should I verify?** Review who can publish or edit templates, approve requests and obtain authentication certificates. Check certificate mapping separately.

<details><summary>Sources</summary>

- [Microsoft certificate assessment](<https://learn.microsoft.com/en-us/defender-for-identity/security-assessment-edit-misconfigured-acl>)
- [Joint AD guidance](<https://www.cyber.gov.au/sites/default/files/2025-03/Detecting%20and%20mitigating%20Active%20Directory%20compromises%20%28January%202025%29.pdf>)
- [Microsoft · Template lifecycle and existing certificates](<https://learn.microsoft.com/windows-server/identity/ad-cs/manage-certificate-templates>)

</details>

<a name="ad-11-2"></a>

## Certificate mapping

**Enforced** · Sept 2025 updates onward · Checked 2026-12-23 · `ad-11-2`

**Applies to** Patched domain controllers · Includes certificates issued before enforcement

**What happens by default?** For domain certificate authentication, the controller must strongly associate a certificate with its account. A strong mapping does not restrict who can issue a certificate.

**What carries over after a change?** After the September 2025 update, older certificates lacking a strong mapping can fail at their next sign-in.

**What remains when access ends?** After revocation, check that domain controllers can retrieve a current revocation list from the issuing authority.

**What should I verify?** Check update coverage and certificate sign-in failures. Review enrollment rights separately under Certificate issuance.

<details><summary>Sources</summary>

- [Microsoft certificate mapping rollout](<https://support.microsoft.com/en-us/servicing/os/windows-server/2022/05/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers>)
- [Microsoft · Certificate revocation and publication](<https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/operate-certificate-revocation-crl-cdp>)

</details>

<a name="ad-0-2"></a>

## LDAP signing

**Default on** · Upgrades retain policy · Checked 2026-12-23 · `ad-0-2`

**Applies to** Windows Server 2025 · New deployments and upgrades without a signing policy

**What happens by default?** New Windows Server 2025 AD deployments require LDAP signing by default. Enforcement rejects simple binds without TLS and unsigned SASL binds on unencrypted connections.

**What carries over after a change?** Upgrades preserve existing signing policies. If no server signing policy exists, Server 2025 requires signing by default.

**What remains when access ends?** Requiring signed connections leaves directory permissions intact. Retire the old application’s bind account and review its group grants.

**What should I verify?** Check both server signing policies on each controller. Enabled enforcement takes precedence. Compare permitted and rejected unprotected binds in the directory logs.

<details><summary>Sources</summary>

- [Microsoft](<https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing>)
- [Microsoft · LDAP signing enforcement and upgrades](<https://learn.microsoft.com/en-us/windows-server/identity/manage-ldap-signing-group-policy>)

</details>

<a name="ad-1-3"></a>

## Kerberos PAC

**Enforced** · April 2025 updates onward · Checked 2026-12-23 · `ad-1-3`

**Applies to** April 2025 security updates or later · New and upgraded installations

**What happens by default?** Updated Windows systems enforce stronger validation of Kerberos privilege attribute certificates (PACs), which carry authorization information such as group membership.

**What carries over after a change?** The April 2025 updates ended compatibility overrides, including those administrators set during the earlier rollout.

**What remains when access ends?** Previously issued service tickets can remain usable after account disablement. Established connections can outlast ticket expiry.

**What should I verify?** Check update coverage on domain controllers, member servers and Windows clients. Investigate cross-domain authentication errors.

<details><summary>Sources</summary>

- [Microsoft](<https://support.microsoft.com/en-us/servicing/os/windows/2024/02/latest-windows-hardening-guidance-and-key-dates>)
- [Microsoft · Kerberos PAC enforcement timeline](<https://support.microsoft.com/en-us/servicing/os/windows/2024/04/how-to-manage-pac-validation-changes-related-to-cve-2024-26248-and-cve-2024-29056>)
- [Microsoft · Kerberos ticket and session lifetimes](<https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-service-ticket>)

</details>
