# Jamf Pro security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/jamf.json)

Most dates refer to Jamf Pro releases. The September 2023 column records Apple’s macOS 14 enrollment behavior. Check whether the Mac enrolled successfully and which account or service holds recovery credentials.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="jamf-5-1"></a>

## Command privileges

**Check setup** · Combined roles · Checked 2026-12-23 · `jamf-5-1`

**Applies to** Administrator groups and API integrations · additive grants

**What happens by default?** Jamf Pro combines privileges from all groups a user belongs to. A separate API role can also grant an integration authority over sensitive device operations.

**What carries over after a change?** After narrowing one role, test the same operator’s access through other groups and any separate automation identities.

**What remains when access ends?** Review outstanding device commands and independently disable API credentials controlled by the departing operator.

**What should I verify?** Check who can erase devices or distribute policies across the fleet, including inherited privileges and automation.

<details><summary>Sources</summary>

- [Jamf management guidance](<https://concepts.jamf.com/en/guides/resource-access-control/protecting-your-mdm-management-plane/>)
- [Jamf group membership](<https://learn.jamf.com/r/en-US/jamf-100-course-current/Lesson_8>)

</details>

<a name="jamf-6-1"></a>

## Recovery keys

**Check setup** · Key escrow reporting · Checked 2026-12-23 · `jamf-6-1`

**Applies to** FileVault-enabled Macs · escrow requires successful reporting

**What happens by default?** A Mac can be encrypted without a usable recovery key in Jamf Pro. Escrow depends on policy and successful reporting. Anyone authorized to retrieve the key may be able to unlock the disk.

**What carries over after a change?** After moving Macs between Jamf instances, match previously encrypted devices to recovery keys in the destination.

**What remains when access ends?** Revoking an administrator’s access cannot recall downloaded keys. Rotate exposed keys and confirm fresh escrow.

**What should I verify?** Reconcile encrypted Macs with current recovery keys, test recovery on a sample and restrict who can view or download keys.

<details><summary>Sources</summary>

- [Jamf escrow reporting](<https://support.jamf.com/en/articles/11016684-enabling-filevault-via-configuration-profile-with-jamf-pro>)
- [Key access privileges](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-11.34.0/Viewing_the_FileVault_Recovery_Key_for_a_Computer>)

</details>

<a name="jamf-3-2"></a>

## MDM LAPS

**Default off** · PreStage admin only · Checked 2026-12-23 · `jamf-3-2`

**Applies to** PreStage local administrator · separate from framework accounts

**What happens by default?** MDM LAPS for the PreStage administrator account defaults to off. Automatic rotation for a different framework account does not cover this account.

**What carries over after a change?** When changing PreStage settings, test whether previously enrolled Macs have the same managed administrator as new devices.

**What remains when access ends?** If a technician knew the password, replace it safely and retest startup unlock and software updates.

**What should I verify?** Review account purpose before changing rotation. Jamf cautions against MDM rotation if this account must unlock FileVault or authorize updates on Apple silicon.

<details><summary>Sources</summary>

- [Jamf LAPS account types](<https://learn.jamf.com/r/en-US/technical-paper-laps-current/Types_of_LAPS>)
- [Jamf settings guide](<https://support.jamf.com/en/articles/11024472-utilize-the-api-and-gui-to-see-if-mdm-laps-is-enabled-for-a-jamf-pro-instance>)

</details>

<a name="jamf-2-2"></a>

## Framework LAPS

**Enforced** · Framework accounts only · Checked 2026-12-23 · `jamf-2-2`

**Applies to** Accounts created by the management framework only

**What happens by default?** For the account that the Jamf management framework creates, Jamf keeps LAPS password rotation and randomization enabled.

**What carries over after a change?** On upgraded deployments, identify any older local support accounts created outside the Jamf management framework.

**What remains when access ends?** After a provider leaves, verify a subsequent password rotation and remove its separate local administrator accounts.

**What should I verify?** Confirm account identity and rotation status. The separate MDM-managed PreStage account has a different default.

<details><summary>Sources</summary>

- [Jamf LAPS account types](<https://learn.jamf.com/r/en-US/technical-paper-laps-current/Types_of_LAPS>)

</details>

<a name="jamf-7-1"></a>

## Enrollment coverage

**Check setup** · Assigned vs. enrolled · Checked 2026-12-23 · `jamf-7-1`

**Applies to** Assigned devices · check existing and newly enrolled Macs

**What happens by default?** Assigning a Mac to Jamf enrollment does not establish that the Mac enrolled successfully or continues to report. Jamf recommends checking the last contact date.

**What carries over after a change?** After changing PreStage scope, reconcile already deployed Macs separately from those still awaiting initial setup.

**What remains when access ends?** Check the returned Mac for both the enrollment profile and management framework after ending management.

**What should I verify?** Compare device purchases and Apple assignments with Jamf PreStage coverage, completed enrollments and recent check-ins.

<details><summary>Sources</summary>

- [Jamf PreStage scope](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-11.28.0/Configuring_a_Computer_PreStage_Enrollment>)
- [Jamf inventory checks](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Jamf-Recommended_Advanced_Computer_Searches>)
- [Jamf · Removing computer management](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Unmanaging_Computers>)

</details>

<a name="jamf-9-1"></a>

## APNs continuity

**Check setup** · Renew with same account · Checked 2026-12-23 · `jamf-9-1`

**Applies to** All deployments · each active push certificate

**What happens by default?** An expired push certificate interrupts MDM commands. Renew the existing certificate annually with the Apple Account used to create it so enrolled devices keep communicating.

**What carries over after a change?** Test delivery to an already enrolled Mac after renewal. A new enrollment alone cannot validate continuity.

**What remains when access ends?** When the certificate owner leaves, transfer recovery access to the issuing Apple Account before removing their sign-in.

**What should I verify?** Confirm the certificate identity, expiry and access to the issuing Apple Account before the owner leaves.

<details><summary>Sources</summary>

- [Jamf · push certificates](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Push_Certificates>)
- [Jamf · renewal procedure](<https://support.jamf.com/en/articles/11016634-renew-your-mdm-push-notification-certificate-in-jamf-pro>)

</details>

<a name="jamf-8-1"></a>

## Remote support

**Check setup** · Session rights · Checked 2026-12-23 · `jamf-8-1`

**Applies to** Eligible Macs · unattended access depends on session state

**What happens by default?** On suitably configured Macs, Jamf Remote Assist supports unattended sessions when no user is signed in. An optional TeamViewer integration provides a separate screen-sharing route.

**What carries over after a change?** After changing consent requirements, test a signed-out Mac alongside one with an active user.

**What remains when access ends?** End ongoing sessions and withdraw the technician’s access in Jamf and any separate support service.

**What should I verify?** Check support privileges, device scope and session approval requirements across both internal and third-party support tools.

<details><summary>Sources</summary>

- [Jamf session requirements](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/Starting_a_Jamf_Remote_Assist_Session>)
- [TeamViewer integration](<https://learn.jamf.com/r/en-US/jamf-pro-documentation-current/TeamViewer_Integration>)

</details>

<a name="jamf-4-1"></a>

## Admin sign-in

**Check setup** · Emergency access · Checked 2026-12-23 · `jamf-4-1`

**Applies to** Configured administrator login · local emergency accounts

**What happens by default?** Administrators and end users can have different sign-in methods. Jamf recommends keeping a tightly controlled local account for emergencies if the identity provider fails.

**What carries over after a change?** During identity provider migration, test an existing administrator and the emergency login independently of new user provisioning.

**What remains when access ends?** Remove any local Jamf login held by the former administrator and rotate shared emergency credentials they knew.

**What should I verify?** Confirm routine administrators use strong authentication and independently protect and monitor emergency access.

<details><summary>Sources</summary>

- [Jamf management guidance](<https://concepts.jamf.com/en/guides/resource-access-control/protecting-your-mdm-management-plane/>)
- [Jamf sign-in options](<https://learn.jamf.com/r/en-US/jamf-pro-security-overview/Single_Sign-on_Authentication>)

</details>

<a name="jamf-0-4"></a>

## Classic API

**Removed** · 11.17+ · direct Basic auth · Checked 2026-12-23 · `jamf-0-4`

**Applies to** 11.17 and later · new and upgraded instances

**What happens by default?** Classic API requests require bearer tokens. Basic credentials can still obtain a token, so older integrations may still store account passwords.

**What carries over after a change?** During upgrades, distinguish clients that send passwords on every request from clients that exchange them for tokens.

**What remains when access ends?** Retire stored passwords and verify the expiry or invalidation of bearer tokens issued to the old integration.

**What should I verify?** Identify token requests that depend on a stored user password.

<details><summary>Sources</summary>

- [Jamf · Classic API authentication](<https://developer.jamf.com/jamf-pro/docs/classic-api-authentication-changes>)

</details>

<a name="jamf-1-1"></a>

## API clients

**Check setup** · Client and role changes · Checked 2026-12-23 · `jamf-1-1`

**Applies to** API clients · existing secrets after role changes

**What happens by default?** When an integration gains or loses an API role, the client secret must rotate for that change to take effect. Edits within a role apply to newly issued tokens.

**What carries over after a change?** Before editing a shared role, identify every existing API client that will inherit the revised privileges.

**What remains when access ends?** A departing developer’s sign-in is separate from the client secret. Replace any secret they retained.

**What should I verify?** Check who owns each integration and which roles it still needs. After a role change, test a fresh token and account for tokens that were issued earlier.

<details><summary>Sources</summary>

- [Jamf · client credentials](<https://developer.jamf.com/jamf-pro/docs/client-credentials>)
- [API Token Controls · vendor comparison](<https://www.thesubtlety.com/api-token-controls/>)

</details>
