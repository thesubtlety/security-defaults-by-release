# Windows security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/win.json)

Windows client and server defaults vary by edition, hardware, join type and update history. Check the running protection on an upgraded PC alongside a clean install. Legacy bands mark availability of NTLMv1 and PowerShell 2.0 without assuming they ran.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="win-0-2"></a>

## WDigest

**Default off** · Policy can enable caching · Checked 2026-12-23 · `win-0-2`

**Applies to** Windows 8.1 / Server 2012 R2 and later

**What happens by default?** Windows leaves WDigest credential caching off by default. A policy inherited from an older image can enable caching. The WDigest protocol itself remains available.

**What carries over after a change?** After retiring an older domain policy, verify that its replacement reaches PCs built from legacy images.

**What remains when access ends?** If passwords were exposed while caching was enabled, disabling it leaves those passwords valid until changed.

**What should I verify?** Check effective credential caching policy on both new builds and upgraded systems.

<details><summary>Sources</summary>

- [Microsoft · Credential protection](<https://support.microsoft.com/en-us/security/microsoft-security-advisory-update-to-improve-credentials-protection-and-management-may-13-2014>)

</details>

<a name="win-1-3"></a>

## Credential Guard

**Conditional** · Edition and prior policy · Checked 2026-12-23 · `win-1-3`

**Applies to** Windows 11 22H2+ or Server 2025+ · edition, device role, hardware and prior policy

**What happens by default?** Eligible Windows 11 Enterprise and Education PCs and Server 2025 domain members automatically isolate domain secrets such as Kerberos ticket-granting tickets. Domain controllers are excluded.

**What carries over after a change?** Explicit disablement survives upgrades. A PC downgraded to Pro can retain protection from its earlier edition.

**What remains when access ends?** If enabled with UEFI lock, withdrawing the policy alone cannot disable protection on a reassigned device.

**What should I verify?** Confirm Credential Guard is running in System Information. It does not protect the local SAM database. Check machine account password protection separately.

<details><summary>Sources</summary>

- [Microsoft · Credential Guard](<https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/>)
- [Microsoft · Credential Guard and UEFI lock](<https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/configure?tabs=intune>)

</details>

<a name="win-3-1"></a>

## LSA protection

**Default on** · Upgrades after a restart · Checked 2026-12-23 · `win-3-1`

**Applies to** Windows 11 · Enterprise policy can override the upgrade default

**What happens by default?** Windows 11 enables LSA protection immediately on a clean install. Upgrades require five days of evaluation and a restart under current Microsoft guidance. Enterprise policy takes precedence.

**What carries over after a change?** Earlier guidance limited automatic enforcement to eligible clean installs. Check inherited policies and older authentication plug-ins after an upgrade.

**What remains when access ends?** A UEFI lock can keep LSA protection active after administrators remove the setting from policy.

**What should I verify?** Confirm Windows records LSASS starting as a protected process. Compatibility auditing alone does not establish enforcement.

<details><summary>Sources</summary>

- [Microsoft · LSA protection](<https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection>)
- [Microsoft · LSA protection and UEFI lock](<https://learn.microsoft.com/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection>)
- [Microsoft · LSA protection on Windows 11](<https://learn.microsoft.com/en-us/windows/security/identity-protection/lsa-protection>)
- [Microsoft · Device security and LSA activation](<https://support.microsoft.com/en-us/windows/security/windows-security/device-security-in-the-windows-security-app>)

</details>

<a name="win-17-2"></a>

## Memory integrity

**Conditional** · Clean installs and rollout · Checked 2026-12-23 · `win-17-2`

**Applies to** Windows 11 · Hardware, drivers, policy and rollout status

**What happens by default?** Memory integrity (HVCI) isolates kernel code checks. Compatible Windows 11 clean installs start with it on. A separate rollout includes eligible existing 25H2 and 26H2 PCs.

**What carries over after a change?** An upgrade alone does not ensure activation. The rollout honors earlier user and administrator decisions to disable protection.

**What remains when access ends?** With a UEFI lock, removing management policy can leave protection in force on the reassigned PC.

**What should I verify?** Check that memory integrity itself is running. Virtualization-based security or Credential Guard can be active independently. Review incompatible drivers.

<details><summary>Sources</summary>

- [Microsoft · Memory integrity on clean installs](<https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/oem-hvci-enablement>)
- [Microsoft · Existing devices and effective HVCI status](<https://learn.microsoft.com/en-us/windows/security/hardware-security/enable-virtualization-based-protection-of-code-integrity>)
- [Microsoft · HVCI rollout and earlier settings](<https://techcommunity.microsoft.com/blog/windows-itpro-blog/expanding-memory-integrity-protection-across-windows-devices/4551984>)
- [Microsoft · Staged rollout to existing PCs](<https://techcommunity.microsoft.com/blog/winhec-online-blog/driver-quality-initiative-end-of-year-update/4584202>)

</details>

<a name="win-16-0"></a>

## Offline sign-in

**Cached** · Offline desktop access · Checked 2026-12-23 · `win-16-0`

**Applies to** Windows PCs joined to Active Directory or Microsoft Entra · Users who signed in previously

**What happens by default?** Active Directory PCs normally cache ten previous domain sign-ins. Entra-joined PCs also allow previous users to sign in offline. A new user has no cached sign-in.

**What carries over after a change?** A password reset in the cloud can leave the earlier password usable offline until the local sign-in cache updates.

**What remains when access ends?** Disabling an Entra device can leave desktop access intact. Disabling the user blocks desktop access once the PC learns of it, typically within four hours online.

**What should I verify?** Compare a previous user with a new user offline, then reconnect. Test desktop access separately from services protected by device-based Conditional Access.

<details><summary>Sources</summary>

- [Microsoft · Entra device and user disablement](<https://learn.microsoft.com/en-us/entra/identity/devices/faq>)
- [Microsoft · Cached domain sign-in](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/user-profiles-and-logon/cached-domain-logon-information>)

</details>

<a name="win-8-1"></a>

## Windows LAPS

**Default off** · Check legacy policy · Checked 2026-12-23 · `win-8-1`

**Applies to** No policy on new devices · check legacy policy on upgrades

**What happens by default?** Without policy, Windows LAPS leaves local password management off. During migration, legacy emulation mode can apply an existing LAPS Group Policy on eligible devices.

**What carries over after a change?** During migration, confirm newly rotated passwords reach the intended directory before retiring the old recovery process.

**What remains when access ends?** Revoking directory access leaves a previously retrieved local password usable until it rotates.

**What should I verify?** Verify the active policy, a recent password rotation and who can retrieve the stored password.

<details><summary>Sources</summary>

- [Microsoft policy defaults](<https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-management-policy-settings>)
- [Windows LAPS overview](<https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview>)
- [Microsoft · LAPS migration](<https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-scenarios-migration>)
- [Microsoft · Legacy emulation](<https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-scenarios-legacy>)
- [Microsoft · Managing Windows LAPS with Intune](<https://learn.microsoft.com/intune/intune-service/protect/windows-laps-policy>)

</details>

<a name="win-13-1"></a>

## Defender Antivirus

**Conditional** · Active, passive or off · Checked 2026-12-23 · `win-13-1`

**Applies to** Windows clients and servers · provider and onboarding matter

**What happens by default?** Defender runs actively as primary antivirus. With a third-party product it can become passive or disabled on clients, while servers have separate coexistence rules.

**What carries over after a change?** Test a client and a server through the vendor transition, including any interval between active providers.

**What remains when access ends?** After a support contract ends, check for remaining vendor agents and access through their management console.

**What should I verify?** Compare the active antivirus provider and Defender mode after changing vendors or onboarding endpoints.

<details><summary>Sources</summary>

- [Microsoft · Antivirus modes](<https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-compatibility>)

</details>

<a name="win-14-1"></a>

## Tamper protection

**Default on** · New deployments · Checked 2026-12-23 · `win-14-1`

**Applies to** New Defender deployments · existing policy can differ

**What happens by default?** Defender for Endpoint includes tamper protection by default in new deployments. An Intune policy takes precedence over the portal setting.

**What carries over after a change?** When moving device groups between policies, check whether an older Intune assignment still overrides the tenant setting.

**What remains when access ends?** After endpoint offboarding, confirm locally which antivirus settings remain protected from changes by administrators.

**What should I verify?** Check effective tamper protection on older device groups and review policy conflicts.

<details><summary>Sources</summary>

- [Microsoft · Tamper protection](<https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-windows-configure>)

</details>

<a name="win-15-1"></a>

## ASR rules

**Policy** · Audit or block by rule · Checked 2026-12-23 · `win-15-1`

**Applies to** Defender Antivirus · new and inherited rule policies

**What happens by default?** ASR enforcement depends on each rule’s mode and applicable exclusions. Audit mode records activity without blocking it.

**What carries over after a change?** When moving from audit to blocking, retest software that earlier policies excluded from enforcement.

**What remains when access ends?** Blocking future launches leaves files and tasks created by earlier runs to investigate separately.

**What should I verify?** Review effective rule modes and exclusions on a representative set of endpoints.

<details><summary>Sources</summary>

- [Microsoft · ASR deployment](<https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-deployment>)
- [Microsoft · ASR reference](<https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference>)

</details>

<a name="win-7-1"></a>

## Folder protection

**Default off** · Ransomware control · Checked 2026-12-23 · `win-7-1`

**Applies to** Defender Antivirus · unmanaged default

**What happens by default?** Microsoft Defender’s controlled folder access is disabled by default. A device can run Defender Antivirus without this additional layer of protection.

**What carries over after a change?** When adding protected folders, review which previously allowed applications can still write to them.

**What remains when access ends?** Removing an app’s write permission cannot restore files damaged before enforcement. Test an earlier backup.

**What should I verify?** Check the effective mode and covered folders. Audit mode can help identify legitimate applications that need access before enforcement.

<details><summary>Sources</summary>

- [Microsoft Defender](<https://learn.microsoft.com/en-us/defender-endpoint/controlled-folder-access-overview>)
- [Policy reference](<https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-defender#enablecontrolledfolderaccess>)

</details>

<a name="win-12-1"></a>

## App control

**Check setup** · Installer trust · Checked 2026-12-23 · `win-12-1`

**Applies to** Managed devices · enforcing policy and trusted installers

**What happens by default?** Trusting a managed installer requires an App Control policy. When enabled, software can be allowed solely because of which installer delivered it, subject to deny rules.

**What carries over after a change?** Test apps installed before managed installer tracking began alongside copies deployed after the change.

**What remains when access ends?** Withdrawing deployment rights leaves earlier installations in place. Check which binaries can still run.

**What should I verify?** Review who can publish software through trusted installers and verify that updated applications remain subject to the intended policy.

<details><summary>Sources</summary>

- [Microsoft · Managed installer tracking](<https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/configure-authorized-apps-deployed-with-a-managed-installer>)
- [Microsoft App Control](<https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/appcontrol-and-applocker-overview>)
- [Microsoft · Managed installer trust](<https://learn.microsoft.com/windows/security/application-security/application-control/app-control-for-business/design/configure-authorized-apps-deployed-with-a-managed-installer>)

</details>

<a name="win-11-1"></a>

## Remote support

**Check setup** · Helper trust · Checked 2026-12-23 · `win-11-1`

**Applies to** Quick Assist · user-approved sessions

**What happens by default?** Quick Assist permits a user to authorize someone outside the organization to view or control a session. Remote Desktop has separate standing permissions for remote sign-in.

**What carries over after a change?** When restricting Quick Assist, include older devices with separately installed remote support tools in the review.

**What remains when access ends?** End active support sessions and remove any standing Remote Desktop access held by the departing provider.

**What should I verify?** Verify how users confirm a helper’s identity, which vendors retain remote access and who can sign in through Remote Desktop.

<details><summary>Sources</summary>

- [Quick Assist access](<https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist>)
- [Remote Desktop permissions](<https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access>)

</details>

<a name="win-9-1"></a>

## Device encryption

**Check setup** · Account and hardware · Checked 2026-12-23 · `win-9-1`

**Applies to** Automatic setup · account type and hardware matter

**What happens by default?** During automatic setup Windows can encrypt a drive before activating protection. A standalone PC using only local accounts can remain unprotected unless someone completes BitLocker setup.

**What carries over after a change?** After converting a local setup to an organizational one, check each existing drive for suspended or incomplete protection.

**What remains when access ends?** Before transferring a PC, review who can unlock each encrypted volume, including any secondary data drives.

**What should I verify?** Verify that protection is active and that the organization can retrieve the correct recovery key for a lost or locked device.

<details><summary>Sources</summary>

- [Microsoft device encryption](<https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/>)

</details>

<a name="win-10-1"></a>

## BitLocker recovery

**Check setup** · Owner access by default · Checked 2026-12-23 · `win-10-1`

**Applies to** BitLocker · Personal accounts or directory escrow, depending on setup

**What happens by default?** When keys are backed up to Microsoft Entra, even non-admin users can retrieve their own devices’ keys by default. Tenant restrictions and Conditional Access can limit retrieval.

**What carries over after a change?** A PC’s original owner can hold the only copy. After a transfer, match the active key ID to the new directory.

**What remains when access ends?** Restricting future retrieval cannot recall a saved recovery key. Replace any key a former custodian retained.

**What should I verify?** Test retrieval as the owner and as support. Confirm the requester’s identity and key ID. Microsoft cannot recreate a lost key.

<details><summary>Sources</summary>

- [Microsoft recovery key guide](<https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key>)
- [Microsoft help desk process](<https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-process>)
- [Microsoft recovery planning](<https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview>)
- [Microsoft · BitLocker self-service and tenant restrictions](<https://learn.microsoft.com/en-us/intune/device-configuration/endpoint-security/encrypt-bitlocker-windows>)

</details>

<a name="win-4-2"></a>

## SMB signing

**Conditional** · Home and Server differ · Checked 2026-12-23 · `win-4-2`

**Applies to** Windows 11 24H2 / Server 2025 · policy can override

**What happens by default?** Windows 11 24H2 Pro, Enterprise and Education require signing in both directions by default. Home requires neither, while Server 2025 generally requires outbound signing only.

**What carries over after a change?** When upgrading file servers and clients separately, test both directions against older network storage appliances.

**What remains when access ends?** Signed connections still carry authorized file requests. Close former users’ sessions and remove their share permissions.

**What should I verify?** Compare effective inbound and outbound requirements with each machine’s role.

<details><summary>Sources</summary>

- [Microsoft · SMB signing](<https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing>)

</details>

<a name="win-5-4"></a>

## NTLMv1

**Removed** · 11 24H2+ and Server 2025+ · Checked 2026-12-23 · `win-5-4`

**Applies to** Windows 11 24H2+ and Server 2025 · Network sign-in also depends on servicing and policy

**What happens by default?** Windows removed the NTLMv1 protocol. The October 2026 updates separately block use of NTLMv1-derived credentials for network single sign-on by default.

**What carries over after a change?** The update changes the default only where Credential Guard is off and no explicit override applies. Older audit settings can persist.

**What remains when access ends?** After retiring NTLMv1, disable obsolete accounts that could still authenticate to other services.

**What should I verify?** Check enterprise Wi-Fi, wired and VPN sign-in that relies on MS-CHAPv2. Review NTLMv2 and older hosts separately.

<details><summary>Sources</summary>

- [Microsoft · Removed features](<https://learn.microsoft.com/en-us/windows/whats-new/removed-features>)
- [Microsoft · NTLMv1-derived credentials and October enforcement](<https://support.microsoft.com/en-us/servicing/os/windows/docs/2025/08/upcoming-changes-to-ntlmv1-in-windows-11-version-24h2-and-windows-server-2025>)

</details>

<a name="win-6-3"></a>

## PowerShell 2.0

**Removed** · After servicing updates · Checked 2026-12-23 · `win-6-3`

**Applies to** Windows 11 24H2 / Server 2025 · 2025 servicing updates

**What happens by default?** Serviced Windows 11 24H2 and Server 2025 builds no longer include the Windows PowerShell 2.0 engine. Modern PowerShell versions remain available.

**What carries over after a change?** Check updated task definitions for explicit engine versions, especially on hosts rebuilt from older installation media.

**What remains when access ends?** Removing the engine leaves scheduled tasks and their run-as accounts available to invoke other installed versions.

**What should I verify?** Check the installed update level and older scripts that require version 2.

<details><summary>Sources</summary>

- [Microsoft · Removed features](<https://learn.microsoft.com/en-us/windows/whats-new/removed-features>)

</details>
