# Microsoft Intune security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/intune.json)

Windows, Apple and Android devices can respond differently to management commands. Microsoft Entra device join, Intune enrollment and Conditional Access each have separate requirements.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="intune-0-1"></a>

## Device compliance

**Compliant** · No policy assigned · Checked 2026-12-23 · `intune-0-1`

**Applies to** New and existing enrollments · A tenant setting controls how unassigned devices are treated

**What happens by default?** Intune marks an enrolled device compliant by default if no compliance policy is assigned. That device can meet an Entra Conditional Access requirement for compliance without passing the checks the administrator intended.

**What carries over after a change?** Removing the last policy assignment can move a previously evaluated device into the tenant’s unassigned category.

**What remains when access ends?** For a lost device, block access directly and check active sessions before withdrawing assignments.

**What should I verify?** Check the unassigned-device report against Conditional Access coverage. For assigned devices, see Compliance timing for failed checks, errors and missing reports.

<details><summary>Sources</summary>

- [Microsoft · Device compliance](<https://learn.microsoft.com/en-us/intune/device-security/compliance/overview>)
- [Microsoft · Conditional Access](<https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-all-users-device-compliance>)

</details>

<a name="intune-1-0"></a>

## Compliance timing

**By outcome** · Immediate · 7 or 30 days · Checked 2026-12-23 · `intune-1-0`

**Applies to** Assigned policies · An evaluation error can preserve earlier access

**What happens by default?** By default, a failed check marks the device noncompliant immediately. An evaluation error preserves its last state for up to seven days before any grace period. A missing successful report has a separate 30-day default limit.

**What carries over after a change?** When tightening compliance rules, compare devices reporting fresh results with those still relying on an earlier successful evaluation.

**What remains when access ends?** For urgent offboarding, revoke sessions directly and verify app access before the normal reporting window expires.

**What should I verify?** Compare the last successful report, evaluation errors and configured grace periods. Check devices with no assigned policy separately under Device compliance.

<details><summary>Sources</summary>

- [Microsoft · Device compliance](<https://learn.microsoft.com/en-us/intune/device-security/compliance/overview>)
- [Microsoft · Noncompliance actions](<https://learn.microsoft.com/en-us/intune/device-security/compliance/configure-noncompliance-actions>)
- [Microsoft · Conditional Access](<https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-all-users-device-compliance>)
- [Microsoft · Errors and access decisions](<https://learn.microsoft.com/en-us/intune/device-security/compliance/monitor-policy>)

</details>

<a name="intune-2-1"></a>

## Windows enrollment

**Allowed** · Device join · all users · Checked 2026-12-23 · `intune-2-1`

**Applies to** User-driven Windows joins · Intune auto-enrollment also requires an applicable MDM scope and license

**What happens by default?** Entra allows all users to join devices by default. Its dedicated MFA requirement for join or registration defaults to off. Conditional Access can still require MFA and expects this separate setting to stay off.

**What carries over after a change?** Tightening who can join affects future requests. Inventory devices joined before the change separately.

**What remains when access ends?** After removing the owner’s access, check whether their old device identity remains enabled and managed.

**What should I verify?** Check who can join a device and whether MFA applies at that point. Match Entra registrations against Intune enrollment and the MDM user scope.

<details><summary>Sources</summary>

- [Microsoft · MDM enrollment](<https://learn.microsoft.com/en-us/intune/device-enrollment/windows/enable-automatic-mdm>)
- [Microsoft · Group Policy enrollment](<https://learn.microsoft.com/en-us/troubleshoot/mem/intune/device-enrollment/troubleshoot-windows-auto-enrollment>)
- [Microsoft · Entra join and MFA defaults](<https://learn.microsoft.com/en-us/entra/identity/devices/manage-device-identities>)

</details>

<a name="intune-3-1"></a>

## Personal devices

**Check setup** · At enrollment only · Checked 2026-12-23 · `intune-3-1`

**Applies to** New enrollments · A default rule applies unless a more specific assigned rule takes precedence

**What happens by default?** The default platform policy applies to enrollments without a higher-priority match. Ownership depends on the enrollment method and device identifiers. A compromised device can misrepresent itself.

**What carries over after a change?** A stricter enrollment rule can leave earlier personal devices enrolled under the previous ownership assessment.

**What remains when access ends?** For departing staff, confirm removal of managed work data on personal devices while preserving personal content.

**What should I verify?** Compare personal enrollment restrictions by platform and method. Require a separate compliance check for resource access.

<details><summary>Sources</summary>

- [Microsoft · Enrollment restrictions](<https://learn.microsoft.com/en-us/intune/device-enrollment/restrictions>)
- [Microsoft · Corporate identifiers](<https://learn.microsoft.com/en-us/intune/device-enrollment/add-corporate-identifiers>)
- [Microsoft · Selective wipe of corporate data](<https://learn.microsoft.com/en-us/mem/intune/apps/apps-selective-wipe>)
- [Microsoft · Default and assigned enrollment rules](<https://learn.microsoft.com/intune/device-enrollment/create-platform-restrictions>)

</details>

<a name="intune-11-1"></a>

## Assignment targeting

**Check setup** · Mixed exclusions · Checked 2026-12-23 · `intune-11-1`

**Applies to** New and existing app assignments · User groups and device groups are evaluated separately

**What happens by default?** An app assigned to All Users still reaches those users if the only exclusion is a group of personal devices. Intune ignores that mixed exclusion.

**What carries over after a change?** Correcting an exclusion changes future targeting. Inventory personal devices that received the app under the old assignment.

**What remains when access ends?** Removing an assignment can leave the app installed. Check whether a separate uninstall or data wipe is needed.

**What should I verify?** Use the same group type for inclusion and exclusion, or a supported device filter. Check delivery on both a personal and a corporate device.

<details><summary>Sources</summary>

- [Microsoft · App assignment exclusions](<https://learn.microsoft.com/en-us/intune/app-management/deployment/configure-assignment-scope>)
- [Microsoft · App assignment scope](<https://learn.microsoft.com/intune/app-management/deployment/configure-assignment-scope>)

</details>

<a name="intune-4-1"></a>

## App protection

**Check setup** · App and access policy · Checked 2026-12-23 · `intune-4-1`

**Applies to** Supported mobile apps · managed and unmanaged devices

**What happens by default?** Intune can protect work data in supported apps on enrolled and unenrolled devices. Requiring that protection for access depends on a separate Entra Conditional Access policy.

**What carries over after a change?** After widening policy scope, check previously signed-in mobile apps as well as newly configured accounts.

**What remains when access ends?** A selective wipe depends on the app contacting the service. Track pending requests on offline phones.

**What should I verify?** Compare targeted users and apps across both policies, including personal phones.

<details><summary>Sources</summary>

- [Microsoft · App-based access](<https://learn.microsoft.com/en-us/intune/device-security/conditional-access-integration/app-based-policies>)
- [Microsoft · Approved-client migration](<https://learn.microsoft.com/en-us/entra/identity/conditional-access/migrate-approved-client-app>)
- [Microsoft · Selective wipe of corporate data](<https://learn.microsoft.com/en-us/mem/intune/apps/apps-selective-wipe>)

</details>

<a name="intune-5-1"></a>

## Autopilot rights

**Check setup** · Existing PCs keep rights · Checked 2026-12-23 · `intune-5-1`

**Applies to** User-driven Windows setup · Profile changes apply after reset and re-enrollment

**What happens by default?** By default, a user who joins a PC to Entra becomes a local administrator. An Autopilot profile can assign a standard account. Editing that profile leaves already enrolled devices unchanged.

**What carries over after a change?** Compare PCs still on their original setup with those reset and enrolled under the revised profile.

**What remains when access ends?** At handover, remove prior local administrator grants and check for separate accounts created by the former owner.

**What should I verify?** Compare actual local administrator membership on existing PCs with the account type set for new deployments.

<details><summary>Sources</summary>

- [Microsoft · Autopilot profiles](<https://learn.microsoft.com/en-us/autopilot/profiles>)
- [Microsoft · Device preparation policy](<https://learn.microsoft.com/en-us/autopilot/device-preparation/tutorial/user-driven/entra-join-autopilot-policy>)
- [Microsoft · Local administrators at join](<https://learn.microsoft.com/en-us/entra/identity/devices/assign-local-admin>)

</details>

<a name="intune-6-2"></a>

## Security baselines

**Check setup** · Older profiles persist · Checked 2026-12-23 · `intune-6-2`

**Applies to** New template versions · existing assignments persist

**What happens by default?** Publishing a new baseline leaves the older profile in force where assigned. Updating a current-format profile creates a copy without the original group assignments or scope tags.

**What carries over after a change?** During rollout, compare actual settings on devices assigned the old profile, the replacement or both.

**What remains when access ends?** Some settings persist after profile removal. Test the resulting device state before releasing machines from management.

**What should I verify?** Confirm the replacement reaches the right devices and administrators before retiring the old profile.

<details><summary>Sources</summary>

- [Microsoft · Baseline updates](<https://learn.microsoft.com/en-us/intune/device-security/security-baselines/configure-baselines>)
- [Microsoft · Settings after profile removal](<https://learn.microsoft.com/intune/device-configuration/troubleshoot-device-profiles>)

</details>

<a name="intune-7-1"></a>

## BitLocker recovery

**Check setup** · Key backup and access · Checked 2026-12-23 · `intune-7-1`

**Applies to** Entra-backed keys · existing encrypted devices may lack a backup

**What happens by default?** Intune can display keys backed up to Entra ID to administrators with permission to read them. Users can retrieve their own keys by default unless the tenant restricts self-service.

**What carries over after a change?** After tenant migration, check whether drives encrypted beforehand have recovery records available in the destination tenant.

**What remains when access ends?** Disabling self-service cannot recall saved keys. Rotate exposed recovery passwords and verify that replacements reached Entra.

**What should I verify?** Match each drive to a current key and review retrievals. Before deleting an Intune record, check the BitLocker impact under Device offboarding.

<details><summary>Sources</summary>

- [Microsoft · BitLocker in Intune](<https://learn.microsoft.com/en-us/intune/device-configuration/endpoint-security/encrypt-bitlocker-windows>)

</details>

<a name="intune-8-2"></a>

## Delegated admins

**Default merge** · Across scope tags · Checked 2026-12-23 · `intune-8-2`

**Applies to** Overlapping roles · tenants without scoped permissions enabled

**What happens by default?** By default, Intune merges permissions in the same category across assignments with different tags, which can broaden access. Intune tags do not constrain Microsoft Entra administrative roles.

**What carries over after a change?** When changing scope tags, test an existing technician with overlapping assignments alongside a newly delegated administrator.

**What remains when access ends?** Remove partner and directory grants separately, then confirm the former administrator cannot act on a representative device.

**What should I verify?** Review effective permissions for support teams and partners, including their separate Entra roles.

<details><summary>Sources</summary>

- [Microsoft · Role and scope behavior](<https://learn.microsoft.com/en-us/intune/fundamentals/role-based-access-control/scope-tags>)
- [Microsoft · Delegated partner roles](<https://learn.microsoft.com/en-us/partner-center/customers/gdap-supported-workloads>)

</details>

<a name="intune-9-1"></a>

## Scripts and fixes

**User default** · System can be selected · Checked 2026-12-23 · `intune-9-1`

**Applies to** Managed Windows devices · Remediations licensing varies

**What happens by default?** The Intune console defaults new Windows platform scripts to the signed-in user’s credentials. An administrator can choose System. Remediations can repeat on a schedule.

**What carries over after a change?** Before replacing recurring fixes, compare devices that ran the old script with devices receiving only its replacement.

**What remains when access ends?** Removing the assignment leaves any files, local accounts or scheduled tasks the script already created.

**What should I verify?** Review who can change scripts, their execution context and the groups they reach.

<details><summary>Sources</summary>

- [Microsoft · Windows scripts](<https://learn.microsoft.com/en-us/intune/device-management/tools/run-powershell-scripts-windows>)
- [Microsoft · Windows Remediations](<https://learn.microsoft.com/en-us/intune/device-management/tools/deploy-remediations>)
- [Microsoft · Platform script defaults](<https://learn.microsoft.com/en-us/intune/intune-service/apps/powershell-scripts>)

</details>

<a name="intune-10-1"></a>

## Remote wipe

**Opt-in** · Second approval · Checked 2026-12-23 · `intune-10-1`

**Applies to** All tenants · approval is opt-in per workload

**What happens by default?** A remote wipe can factory-reset a device. Multi Admin Approval covers configured actions, including third-party Microsoft Graph requests, unless an approved exclusion applies to that application.

**What carries over after a change?** When adding approval requirements, test integrations already authorized to send device commands as well as interactive operators.

**What remains when access ends?** After withdrawing operator privileges, review pending wipe requests and confirm what offline devices eventually received.

**What should I verify?** Review who can wipe devices and which automation accounts are exempt from approval. See Device offboarding for how Delete differs across platforms.

<details><summary>Sources</summary>

- [Microsoft · Remote wipe](<https://learn.microsoft.com/en-us/intune/device-management/actions/wipe>)
- [Microsoft · Multi Admin Approval](<https://learn.microsoft.com/en-us/intune/fundamentals/role-based-access-control/multi-admin-approval>)
- [Microsoft · Approval for Graph](<https://learn.microsoft.com/en-us/intune/fundamentals/role-based-access-control/multi-admin-approval-graph-api>)
- [Microsoft · Delete behavior by platform](<https://learn.microsoft.com/en-us/intune/device-management/actions/delete>)
- [Microsoft · Troubleshooting device actions](<https://learn.microsoft.com/en-us/troubleshoot/mem/intune/device-management/troubleshoot-device-actions>)

</details>

<a name="intune-12-1"></a>

## Device offboarding

**Check setup** · Delete vs. wipe · Checked 2026-12-23 · `intune-12-1`

**Applies to** Managed devices · Delete behavior varies by platform and enrollment type

**What happens by default?** Cleanup only hides records. Delete triggers Retire on Windows and Apple devices, but can trigger a factory wipe on some Android enrollments. On an Entra-joined PC, deleting the Intune record can suspend BitLocker on the OS drive.

**What carries over after a change?** For previously enrolled devices, inspect the original enrollment type before applying a new bulk deletion procedure.

**What remains when access ends?** Check work-account sessions and access to cloud apps separately, especially while the device remains offline.

**What should I verify?** Before deletion, confirm the intended outcome. Retire preserves personal data. Check the action result and verify encryption on any returned PC.

<details><summary>Sources</summary>

- [Microsoft · Delete behavior by platform](<https://learn.microsoft.com/en-us/intune/device-management/actions/delete>)
- [Microsoft · BitLocker and device deletion](<https://learn.microsoft.com/en-us/intune/device-configuration/endpoint-security/encrypt-bitlocker-windows>)
- [Microsoft · Retire a device](<https://learn.microsoft.com/en-us/intune/device-management/actions/retire>)
- [Microsoft · Wipe a device](<https://learn.microsoft.com/en-us/intune/device-management/actions/wipe>)
- [Microsoft · Stale device cleanup](<https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/device-cleanup-rules>)
- [Microsoft · Troubleshooting device actions](<https://learn.microsoft.com/en-us/troubleshoot/mem/intune/device-management/troubleshoot-device-actions>)

</details>
