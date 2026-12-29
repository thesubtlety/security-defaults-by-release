# macOS security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/mac.json)

A fresh Mac, an upgraded Mac and a newly enrolled Mac can have different local accounts, profiles and Activation Lock states. Device Enrollment grants ongoing management authority. An ordinary configuration profile changes specific settings. Compare offline unlock, disk recovery and device reassignment separately.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="mac-0-3"></a>

## TCC

**Built in** · Per app and data type · Checked 2026-12-23 · `mac-0-3`

**Applies to** New and upgraded Macs · per app and data category

**What happens by default?** macOS restricts app access to protected data and sensors through TCC. Device management can set some permissions, while others still require user approval.

**What carries over after a change?** Compare an upgraded user’s earlier app approvals with the prompts a new account receives.

**What remains when access ends?** Withdrawing a grant cannot recall contacts or files the app already copied elsewhere.

**What should I verify?** Compare user grants for sensitive apps with the privacy profiles on the Mac.

<details><summary>Sources</summary>

- [Apple · App access](<https://support.apple.com/guide/security/controlling-app-access-to-files-secddd1d86a6/web>)
- [Apple · Privacy profiles](<https://support.apple.com/guide/deployment/privacy-preferences-policy-control-payload-dep38df53c2a/web>)

</details>

<a name="mac-1-4"></a>

## Gatekeeper

**Default on** · User exceptions possible · Checked 2026-12-23 · `mac-1-4`

**Applies to** Standard policy · managed Macs may restrict exceptions

**What happens by default?** Gatekeeper checks downloaded software for an approved source and notarization where required. Users can still grant exceptions unless device management restricts them.

**What carries over after a change?** An app a user explicitly opened as an exception can open again without the original warning.

**What remains when access ends?** After withdrawing approval, check for installed helpers or login items that still run independently.

**What should I verify?** Check the effective Gatekeeper policy and whether users can override it.

<details><summary>Sources</summary>

- [Apple · Gatekeeper](<https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web>)
- [Apple · Sequoia overrides](<https://developer.apple.com/news/?id=saqachfa>)
- [Apple · App security exceptions](<https://support.apple.com/en-us/102445>)

</details>

<a name="mac-13-1"></a>

## XProtect

**Default on** · Daily update checks · Checked 2026-12-23 · `mac-13-1`

**Applies to** Built into macOS · background updates matter

**What happens by default?** XProtect blocks known malware and periodically checks for infections it can remove. By default, macOS checks daily for XProtect updates independently of OS releases.

**What carries over after a change?** A restored Mac may have older malware definitions than a freshly updated Mac on the same OS release.

**What remains when access ends?** If malware accessed an account, invalidate its sessions separately even after XProtect removes the infection.

**What should I verify?** Compare recent XProtect updates with the fleet’s system data update policy.

<details><summary>Sources</summary>

- [Apple · XProtect](<https://support.apple.com/guide/security/protecting-against-malware-sec469d47bd8/web>)

</details>

<a name="mac-14-1"></a>

## System integrity

**Default on** · Since OS X 10.11 · Checked 2026-12-23 · `mac-14-1`

**Applies to** OS X 10.11+ · verify local security changes

**What happens by default?** SIP limits what privileged software can change. Its status is separate from the integrity checks on the signed system volume.

**What carries over after a change?** After maintenance that required disabling SIP, verify protection again on the next normal boot.

**What remains when access ends?** Reinstating SIP leaves software installed outside protected locations for the next owner to inherit.

**What should I verify?** Check SIP status on the running Mac and review any exceptions.

<details><summary>Sources</summary>

- [Apple · SIP](<https://support.apple.com/guide/security/system-integrity-protection-secb7ea06b49/web>)
- [Apple · Signed system volume](<https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web>)

</details>

<a name="mac-3-2"></a>

## System volume

**Default on** · New and upgraded Macs · Checked 2026-12-23 · `mac-3-2`

**Applies to** macOS 11+ · new installs and upgrades

**What happens by default?** The signed system volume verifies the integrity of operating system files. FileVault separately protects user data at rest.

**What carries over after a change?** Verify each startup volume separately. A Mac can still have an older bootable system on another volume.

**What remains when access ends?** The system seal covers operating system files. Erase the data volume as part of device handover.

**What should I verify?** Verify authenticated system volume protection on each startup volume.

<details><summary>Sources</summary>

- [Apple · Signed system volume](<https://support.apple.com/guide/security/signed-system-volume-security-secd698747c9/web>)
- [Apple · FileVault volume encryption](<https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/1/web/1>)

</details>

<a name="mac-8-1"></a>

## Local admin rights

**Admin rights** · First user at setup · Checked 2026-12-23 · `mac-8-1`

**Applies to** Ordinary first setup · managed enrollment can differ

**What happens by default?** During ordinary setup, the first local user becomes an administrator. Automated Device Enrollment can create a standard user and a separate managed administrator instead.

**What carries over after a change?** Changing enrollment settings for new Macs leaves earlier administrators in place. They may still be able to approve downloaded profiles.

**What remains when access ends?** Disabling a work identity can leave separate local admins with full privileges. Test their access independently.

**What should I verify?** Compare everyday users with actual administrators on managed and manually configured Macs. Check who can authorize device enrollment.

<details><summary>Sources</summary>

- [Apple user accounts](<https://support.apple.com/guide/mac-help/add-a-user-or-group-mchl3e281fc9/mac>)
- [Managed setup](<https://support.apple.com/guide/deployment/set-up-local-macos-accounts-depca092ad96/web>)
- [Jamf · Administrator and enrollment credentials](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-11.25.0/User-Initiated_Enrollment_Experience_for_Computers>)

</details>

<a name="mac-15-3"></a>

## Offline sign-in

**Local password** · Offline access can remain · Checked 2026-12-23 · `mac-15-3`

**Applies to** Managed Macs · Password-based Platform SSO, with separate rules for each unlock prompt

**What happens by default?** With password-based Platform SSO, a matching local password works by default for FileVault, the login window and the Lock Screen. Live identity checks require policy.

**What carries over after a change?** An upgrade can leave existing local accounts exempt. A policy that attempts online authentication still permits offline access. A policy that requires it can allow a grace period.

**What remains when access ends?** Disabling the work identity can leave local sign-in available to a former user, even without administrator rights.

**What should I verify?** Use a test account to check all three prompts offline and after reconnection. Review exempt accounts and any grace period.

<details><summary>Sources</summary>

- [Apple · Platform SSO requirements and offline login](<https://support.apple.com/guide/deployment/platform-sso-for-mac-dep7bbb05313/web>)
- [Apple · Platform SSO in macOS 27](<https://support.apple.com/en-us/148830>)

</details>

<a name="mac-16-2"></a>

## Profile installation

**Allowed** · User approval required · Checked 2026-12-23 · `mac-16-2`

**Applies to** Configuration profiles (.mobileconfig) · Email and web downloads on Macs without installation restrictions

**What happens by default?** Manual installation is allowed by default. Opening a file only stages it for review. An ordinary profile can change settings such as VPN. MDM enrollment requires approval and local administrator credentials. The service may also require sign-in.

**What carries over after a change?** Existing management alone does not block ordinary profiles. Since macOS 13, management can block manual installation. Lockdown Mode blocks new manual profiles and enrollment.

**What remains when access ends?** Removing admin rights leaves installed profiles in place. Lockdown Mode also preserves existing management.

**What should I verify?** In System Settings → General → Device Management, check the issuer, requested changes and active MDM. Confirm whether policy blocks manual installs.

<details><summary>Sources</summary>

- [Apple · Downloaded and emailed profiles](<https://support.apple.com/guide/mac-help/configuration-profiles-standardize-settings-mh35561/mac>)
- [Jamf · Administrator and enrollment credentials](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-11.25.0/User-Initiated_Enrollment_Experience_for_Computers>)
- [Apple · Interactive installation default and supported enrollment types](<https://raw.githubusercontent.com/apple/device-management/release/mdm/profiles/com.apple.applicationaccess.yaml>)
- [Apple · Configuration, enrollment and profile removal](<https://support.apple.com/guide/deployment/depc0aadd3fe/web>)
- [Apple · Lockdown Mode and existing management](<https://support.apple.com/en-us/105120>)

</details>

<a name="mac-11-1"></a>

## Device management

**By enrollment** · One MDM at a time · Checked 2026-12-23 · `mac-11-1`

**Applies to** Mac Device Enrollment · Manual and automated enrollment, distinct from ordinary settings profiles

**What happens by default?** Only one mobile device management (MDM) enrollment profile can be active. Device Enrollment lets the service send further profiles, install signed packages and erase the Mac.

**What carries over after a change?** A downloaded profile cannot add a second MDM service. Automated Device Enrollment can prevent even local admins from removing the first.

**What remains when access ends?** Unenrollment removes associated profiles and settings. Check separately for installed support tools, local accounts and access already granted.

**What should I verify?** Check the managing organization, who can send commands and whether users can remove management. Review ordinary profiles separately.

<details><summary>Sources</summary>

- [Apple Device Enrollment](<https://support.apple.com/guide/deployment/device-enrollment-and-device-management-depd1c27dfe6/web>)
- [Apple managed packages](<https://support.apple.com/guide/deployment/distribute-packages-to-mac-computers-dep873c25ac4/web>)
- [Apple · Device Enrollment and profile removal](<https://support.apple.com/guide/deployment/device-enrollment-and-device-management-depd1c27dfe6/1/web/1.0>)
- [Apple · Configuration, enrollment and profile removal](<https://support.apple.com/guide/deployment/depc0aadd3fe/web>)
- [Jamf · Administrator and enrollment credentials](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-11.25.0/User-Initiated_Enrollment_Experience_for_Computers>)

</details>

<a name="mac-5-1"></a>

## FileVault

**Default on** · 26.4+ · check upgrades · Checked 2026-12-23 · `mac-5-1`

**Applies to** macOS 26.4 and later · Setup choice, hardware and management policy matter

**What happens by default?** FileVault starts on by default in macOS 26.4 and later, with an opt-out. On Apple silicon and T2 Macs, internal storage is encrypted even with FileVault off.

**What carries over after a change?** An upgrade or an “encrypted” disk report alone cannot establish whether FileVault requires a user password at startup.

**What remains when access ends?** Before reassignment, remove previous unlock rights and confirm backup disks have their own encryption protection.

**What should I verify?** Confirm FileVault is on, identify who can unlock the disk at startup and match the recovery key to this Mac.

<details><summary>Sources</summary>

- [Apple · FileVault default](<https://support.apple.com/guide/security/data-protection-overview-secf6276da8a/web>)
- [Apple · Managed FileVault](<https://support.apple.com/guide/deployment/manage-filevault-with-device-management-dep0a2cb7686/web>)
- [FileVault and enrollment](<https://support.apple.com/guide/deployment/dep0a2cb7686/web>)
- [Apple · Protecting Time Machine backup disks](<https://support.apple.com/en-nz/guide/mac-help/mh21241/27/mac/27>)
- [Apple · Encrypted storage with FileVault off](<https://support.apple.com/guide/security/volume-encryption-with-filevault-sec4c6dc1b6e/1/web/1>)

</details>

<a name="mac-10-1"></a>

## Recovery

**Check setup** · Key escrow and recovery · Checked 2026-12-23 · `mac-10-1`

**Applies to** Existing FileVault keys · escrow and personal recovery differ

**What happens by default?** If device management holds the FileVault key in escrow, the user’s iCloud Keychain does not store it. A recovery key can unlock an intact disk. Local Time Machine snapshots can be lost with that disk.

**What carries over after a change?** When switching management services, prove the new service can recover a Mac encrypted before migration.

**What remains when access ends?** Rotate keys known to former staff. A FileVault key cannot clear Activation Lock when a Mac changes hands.

**What should I verify?** Test authorized key retrieval on a managed Mac and restore a sample file from a backup that survives loss of the device.

<details><summary>Sources</summary>

- [Apple FileVault management](<https://support.apple.com/guide/deployment/manage-filevault-with-device-management-dep0a2cb7686/web>)
- [Time Machine snapshots](<https://support.apple.com/guide/mac-help/about-time-machine-local-snapshots-mh35933/mac>)
- [Apple · Activation Lock and prior enrollment](<https://support.apple.com/guide/deployment/depf4ab94ef1/web>)

</details>

<a name="mac-17-2"></a>

## Activation Lock

**By supervision** · Prior locks can persist · Checked 2026-12-23 · `mac-17-2`

**Applies to** Eligible Macs with Apple silicon or the T2 chip · User-linked Activation Lock

**What happens by default?** On an unsupervised Mac, signing in with an Apple Account and enabling Find My turns on Activation Lock. Supervised Macs disallow it by default unless management permits it.

**What carries over after a change?** A personal lock enabled before supervision can survive enrollment. The new MDM service cannot clear that earlier lock.

**What remains when access ends?** Erasing a Mac can leave it locked to a former owner. A disk recovery key does not release the device.

**What should I verify?** Before wiping or releasing the Mac, verify a removal path. Check for an escrowed bypass code or eligible Apple Business or Apple School Manager records.

<details><summary>Sources</summary>

- [Apple · Activation Lock and prior enrollment](<https://support.apple.com/guide/deployment/depf4ab94ef1/web>)
- [Apple · Find My and supervision](<https://support.apple.com/guide/security/sec0f8dfd030/web>)

</details>

<a name="mac-9-1"></a>

## OS updates

**Automatic** · Background fixes · Checked 2026-12-23 · `mac-9-1`

**Applies to** macOS · Background security updates, full OS releases and managed deadlines have separate controls

**What happens by default?** Background security improvements, security configuration updates and system data files install automatically by default. Full OS updates have their own settings.

**What carries over after a change?** An older major release can miss security fixes even when fully updated. Managed deferrals of up to 90 days can further delay updates.

**What remains when access ends?** Before unenrolling a Mac, check which pending installations relied on managed deadlines and who will finish them.

**What should I verify?** Check actual OS versions, pending restarts and recent background updates. Compare deferrals with enforced deadlines, which can override them.

<details><summary>Sources</summary>

- [Apple deployment guide](<https://support.apple.com/guide/deployment/install-and-enforce-software-updates-depd30715cbb/web>)
- [Apple · Background security and data updates](<https://support.apple.com/en-us/101591>)
- [Apple · Security fixes on earlier OS releases](<https://support.apple.com/guide/deployment/about-software-updates-depc4c80847a/web>)
- [Apple · Software Update settings](<https://support.apple.com/guide/mac-help/mchla7037245/mac>)

</details>

<a name="mac-12-1"></a>

## App updates

**Check setup** · Pinned versions · Checked 2026-12-23 · `mac-12-1`

**Applies to** Managed apps · version pinning depends on policy

**What happens by default?** Pinning a version in declarative app management stops that app from updating automatically. A Mac running the latest operating system can still have older third-party software.

**What carries over after a change?** After lifting a version pin, check that existing installations actually advanced to the approved release.

**What remains when access ends?** When retiring a supplier, remove any independent updater and its access to private distribution channels.

**What should I verify?** Check who approves and deploys new versions, including apps that use a vendor updater or remain on a fixed version.

<details><summary>Sources</summary>

- [Apple managed app updates](<https://support.apple.com/guide/deployment/distribute-managed-apps-dep575bfed86/web>)
- [Apple managed packages](<https://support.apple.com/guide/deployment/distribute-packages-to-mac-computers-dep873c25ac4/web>)

</details>

<a name="mac-6-0"></a>

## Application firewall

**Default off** · Host filtering · Checked 2026-12-23 · `mac-6-0`

**Applies to** Standard installation · check existing and managed Macs

**What happens by default?** The macOS application firewall starts off on a standard installation. This matters most when added applications or sharing services listen for inbound connections.

**What carries over after a change?** Compare exceptions for previously approved apps with the rules on a newly enrolled Mac.

**What remains when access ends?** After removing the management profile, retest inbound access to sharing services that remain enabled.

**What should I verify?** Review the managed firewall setting, allowed applications and sharing services. The firewall status alone cannot establish network exposure.

<details><summary>Sources</summary>

- [Kolide default check](<https://help.kolide.com/features/checks/mac-firewall>)
- [Apple firewall guide](<https://support.apple.com/guide/mac-help/mh34041/mac>)
- [Apple · Device Enrollment and profile removal](<https://support.apple.com/guide/deployment/device-enrollment-and-device-management-depd1c27dfe6/1/web/1.0>)

</details>

<a name="mac-2-3"></a>

## Python 2.7

**Removed** · System copy · 12.3+ · Checked 2026-12-23 · `mac-2-3`

**Applies to** macOS 12.3+ · Apple’s bundled interpreter only

**What happens by default?** macOS no longer bundles Python 2.7. Third-party software may still include a private copy.

**What carries over after a change?** Older deployment scripts may still reference Apple’s former interpreter path after the OS upgrade.

**What remains when access ends?** When retiring a tool, check for scheduled jobs and bundled runtimes left in its installation directory.

**What should I verify?** Review installed runtimes and dependencies of older management tools.

<details><summary>Sources</summary>

- [Apple · macOS 12.3](<https://developer.apple.com/documentation/macos-release-notes/macos-12_3-release-notes/>)
- [Python · End of support](<https://www.python.org/doc/sunset-python-2/>)

</details>

<a name="mac-7-0"></a>

## iCloud protection

**Opt-in** · Personal accounts · Checked 2026-12-23 · `mac-7-0`

**Applies to** Eligible personal iCloud accounts · opt-in by account

**What happens by default?** Standard data protection is the iCloud default. Eligible personal accounts can extend end-to-end encryption to additional types of data with Advanced Data Protection.

**What carries over after a change?** Before enabling expanded protection, review trusted devices and recovery contacts added under the earlier account settings.

**What remains when access ends?** Signing out can leave local copies of iCloud data if the user chooses to keep them.

**What should I verify?** Check account and regional eligibility and recovery arrangements. Managed Apple Accounts and child accounts are excluded.

<details><summary>Sources</summary>

- [Apple security overview](<https://support.apple.com/en-us/102651>)
- [Eligibility and recovery](<https://support.apple.com/en-us/108756>)
- [Apple · Local copies after sign-out](<https://support.apple.com/guide/mac-help/sign-appleaccount-settings-mac-mh36825/mac>)

</details>
