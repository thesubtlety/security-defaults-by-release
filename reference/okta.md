# Okta security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/okta.json)

Classic Engine and Identity Engine defaults differ. Check when the organization and each sign-in policy were created. Verify app enforcement, recovery, enrollment and logout independently.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="okta-0-3"></a>

## Admin Console MFA

**Enforced** · New and existing tenants · Checked 2026-12-23 · `okta-0-3`

**Applies to** New and existing tenants · Admin Console access

**What happens by default?** Okta requires multifactor authentication for Admin Console access. The policy determines which authenticators meet that requirement.

**What carries over after a change?** Older organizations came under MFA enforcement too. Earlier authenticator choices can still satisfy some rules.

**What remains when access ends?** Removing a console role leaves other assignments, app sessions and recovery methods to review.

**What should I verify?** Try administrator sign-in and recovery with a test account. Check whether both require phishing-resistant proof.

<details><summary>Sources</summary>

- [Okta · new tenant defaults](<https://sec.okta.com/articles/2025/05/oktas-secure-by-design-pledge-one-year-on/>)
- [Okta · console MFA](<https://help.okta.com/oie/en-us/content/topics/security/mfa/mfa-enable-admins.htm>)

</details>

<a name="okta-6-2"></a>

## Admin sessions

**Check setup** · On for new · IP exceptions · Checked 2026-12-23 · `okta-6-2`

**Applies to** New tenants default on · check older orgs and exempt addresses

**What happens by default?** New tenants start with IP binding for Admin Console sessions. Changing IP normally ends a bound session, subject to configured exceptions.

**What carries over after a change?** Older tenants can use network-based binding or other settings. Verify the organization’s effective configuration.

**What remains when access ends?** An address change within an exempt zone may leave the session active. Explicitly end departing administrators’ sessions.

**What should I verify?** Review exempt addresses, session timeouts and the result of moving between trusted and untrusted networks.

<details><summary>Sources</summary>

- [Admin session timeline](<https://sec.okta.com/articles/protectingadminsessions/>)
- [Identity Engine settings](<https://help.okta.com/oie/en-us/content/topics/security/security_general.htm>)

</details>

<a name="okta-2-1"></a>

## Admin policy edits

**Check setup** · On for new tenants · Checked 2026-12-23 · `okta-2-1`

**Applies to** New tenants default on · existing orgs can select protected actions

**What happens by default?** New tenants start with extra verification for protected policy changes. The chosen actions and time since authentication determine whether a prompt appears.

**What carries over after a change?** Existing organizations may have a different list of protected actions and a different prompt interval.

**What remains when access ends?** Revoking the editor’s access leaves their previous policy changes in place. Review the change log.

**What should I verify?** Check which policy changes trigger a prompt for local and federated admins.

<details><summary>Sources</summary>

- [Okta · new tenant defaults](<https://sec.okta.com/articles/2025/05/oktas-secure-by-design-pledge-one-year-on/>)
- [Okta · protected actions](<https://help.okta.com/oie/en-us/content/topics/security/admin-console-protected-actions.htm>)

</details>

<a name="okta-1-3"></a>

## App sign-in

**Check setup** · Existing app policies vary · Checked 2026-12-23 · `okta-1-3`

**Applies to** Existing and new apps · engine, policy and enrollment matter

**What happens by default?** New Identity Engine policies default to two factor types. The phishing-resistant requirement depends on eligible enrollment. Classic Engine uses different rules.

**What carries over after a change?** Existing app assignments and older rules can differ from the defaults for newly created policies.

**What remains when access ends?** Changing sign-in requirements leaves downstream sessions to review under the app’s own logout policy.

**What should I verify?** Test the same application with an enrolled user and one without phishing-resistant enrollment. Identify which rule each matches.

<details><summary>Sources</summary>

- [Okta · new tenant defaults](<https://sec.okta.com/articles/2025/05/oktas-secure-by-design-pledge-one-year-on/>)
- [Okta · app sign-in rules](<https://help.okta.com/oie/en-us/Content/topics/identity-engine/policies/about-app-sign-on-policies.htm>)

</details>

<a name="okta-12-1"></a>

## Passkey assurance

**Preferred** · Verification optional · Checked 2026-12-23 · `okta-12-1`

**Applies to** Identity Engine · WebAuthn passkeys and security keys

**What happens by default?** Preferred verification asks for a PIN or biometric where supported. A device without that capability can still enroll and sign in. New organizations default to passkeys.

**What carries over after a change?** Blocking known syncable passkeys targets new enrollments. It does not attest hardware or establish the properties of earlier registrations.

**What remains when access ends?** Retiring one device can leave a synced passkey usable elsewhere. Remove the affected registration in Okta.

**What should I verify?** Compare enrollment and sign-in rules. Check whether existing credentials meet both verification and device-binding requirements.

<details><summary>Sources</summary>

- [Okta · Passkey enrollment and verification](<https://help.okta.com/oie/en-us/Content/topics/identity-engine/authenticators/passkeys-access-controls.htm>)
- [Okta · Identity Engine 2026.05.0](<https://help.okta.com/OIE/en-us/content/topics/releasenotes/archive/oie-relnotes-2026.htm>)

</details>

<a name="okta-11-0"></a>

## Self-service recovery

**By policy** · Recovery can differ · Checked 2026-12-23 · `okta-11-0`

**Applies to** Okta Identity Engine · Account management, enrollment and password policies

**What happens by default?** The account management policy’s catch-all rule uses two factors for profile edits. Separate rules can govern adding or removing authenticators, password recovery and unlock.

**What carries over after a change?** A tenant can use account management for enrollment while keeping legacy password-policy recovery and unlock methods.

**What remains when access ends?** Replacing one factor can leave alternate recovery paths. Review all enrolled factors and end suspect sessions.

**What should I verify?** Test losing the strongest factor. Identify the proof required to enroll its replacement, reset a password and unlock the account.

<details><summary>Sources</summary>

- [Okta · Account management rules](<https://help.okta.com/oie/en-us/Content/topics/identity-engine/policies/oamp.htm>)
- [Okta · Legacy recovery methods](<https://help.okta.com/oie/en-us/Content/topics/identity-engine/policies/oamp-edit.htm>)

</details>

<a name="okta-5-1"></a>

## Help desk resets

**Check setup** · Reset authority · Checked 2026-12-23 · `okta-5-1`

**Applies to** Help desk roles · delegated user and group scope

**What happens by default?** The Help Desk role can reset factors for the users it covers. Okta reserves management of users and groups with administrator privileges for super admins.

**What carries over after a change?** Check whether older support groups gained a wider reset scope as teams or directory assignments changed.

**What remains when access ends?** Removing the support role leaves previous resets in effect. Review replacement factors on affected accounts.

**What should I verify?** Check how support verifies the caller and which groups and factors the help desk can reset.

<details><summary>Sources</summary>

- [Help Desk permissions](<https://help.okta.com/oie/en-us/Content/Topics/security/administrators-help-desk-admin.htm>)
- [Admin role boundaries](<https://help.okta.com/oie/en-us/content/topics/security/administrators-learn-about-admins.htm>)

</details>

<a name="okta-7-1"></a>

## Federation trust

**Check setup** · Account linking · Checked 2026-12-23 · `okta-7-1`

**Applies to** Inbound federation · per-provider matching rules

**What happens by default?** An inbound provider can authenticate users to Okta. Depending on policy, Okta may link external identities to existing accounts or create users at sign-in.

**What carries over after a change?** When tightening matching rules, review existing account links and users created through just-in-time provisioning.

**What remains when access ends?** Removing an upstream assignment can leave an Okta account with other sign-in methods.

**What should I verify?** Check who can authenticate through each provider, how identities match and whether administrators are excluded from linking.

<details><summary>Sources</summary>

- [Okta inbound federation](<https://help.okta.com/oie/en-us/content/topics/security/idp-inbound-saml-reference.htm>)
- [Cross-tenant incidents](<https://sec.okta.com/articles/2023/08/cross-tenant-impersonation-prevention-and-detection/>)

</details>

<a name="okta-10-1"></a>

## App offboarding

**Check setup** · Downstream sessions · Checked 2026-12-23 · `okta-10-1`

**Applies to** Per app · provisioning and logout support vary

**What happens by default?** Deactivation blocks access through Okta. Downstream account removal and session termination each depend on the integration and its configuration.

**What carries over after a change?** Adding provisioning or logout support to an app warrants checking accounts created before the integration.

**What remains when access ends?** Partial Universal Logout revokes refresh tokens. App sessions can last until access tokens expire or the user signs out.

**What should I verify?** Use a test leaver to check sign-in, app membership and an already-open session. Confirm full or partial logout support.

<details><summary>Sources</summary>

- [Okta · deactivation](<https://help.okta.com/oie/en-us/Content/topics/users-groups-profiles/usgp-deactivate-user-account.htm>)
- [Okta · Universal Logout](<https://help.okta.com/oie/en-us/content/topics/itp/universal-logout.htm>)
- [Okta · Full and partial Universal Logout](<https://help.okta.com/oie/en-us/Content/Topics/apps/oiw/universal-logout-settings.htm>)

</details>

<a name="okta-8-1"></a>

## Integration access

**Check setup** · 30 days since last use · Checked 2026-12-23 · `okta-8-1`

**Applies to** User API tokens and OAuth service apps · separate lifecycles

**What happens by default?** A standard Okta API token inherits its creator’s permissions. OAuth service apps use their own scopes and assigned admin roles.

**What carries over after a change?** Each use resets a standard token’s 30-day lifetime. Old integrations can keep tokens active indefinitely.

**What remains when access ends?** Deactivating the creator also deactivates their tokens. Separately revoke grants and keys for independent OAuth service apps.

**What should I verify?** Map active tokens and service apps to their owners. Check effective permissions and recent use before removing a vendor.

<details><summary>Sources</summary>

- [Okta API token lifecycle](<https://help.okta.com/oie/en-us/Content/topics/security/api.htm>)
- [Service app permissions](<https://developer.okta.com/docs/guides/implement-oauth-for-okta-serviceapp/main/>)
- [Okta · API token lifecycle](<https://developer.okta.com/docs/guides/create-an-api-token/main/>)
- [API Token Controls · vendor comparison](<https://www.thesubtlety.com/api-token-controls/>)

</details>

<a name="okta-9-1"></a>

## Emergency access

**Check setup** · Admin lockout · Checked 2026-12-23 · `okta-9-1`

**Applies to** All tenants · independent recovery access requires planning

**What happens by default?** Independent emergency access requires planning. An account that relies on the usual identity provider or network can fail during the same outage.

**What carries over after a change?** Check whether changes to federation or network restrictions also cut off the recovery account.

**What remains when access ends?** After a custodian leaves, replace shared recovery material and verify who can still retrieve it.

**What should I verify?** Test emergency access during a simulated outage, including independent MFA, restricted custody and monitoring of any use.

<details><summary>Sources</summary>

- [Okta emergency access](<https://sec.okta.com/articles/protectingadminsessions/>)

</details>

<a name="okta-3-0"></a>

## New sign-in alert

**Default off** · New organizations · Checked 2026-12-23 · `okta-3-0`

**Applies to** New organizations · inspect older notification settings

**What happens by default?** New organizations start with email alerts for sign-ins from new or unrecognized clients turned off.

**What carries over after a change?** Enabling the alert covers future recognized events. Use the System Log to investigate earlier sign-ins.

**What remains when access ends?** A notification cannot close an unexpected session. Check active sessions and end any unauthorized ones.

**What should I verify?** Check the active brand and delivery address. Test a genuinely new browser with a representative user.

<details><summary>Sources</summary>

- [Okta notification settings](<https://help.okta.com/oie/en-us/content/topics/security/security_general.htm>)

</details>

<a name="okta-4-0"></a>

## Enrollment alert

**Default on** · New organizations · Checked 2026-12-23 · `okta-4-0`

**Applies to** New organizations · inspect older notification settings

**What happens by default?** New organizations start with email confirmation of authenticator enrollment enabled. This is separate from new sign-in alerts.

**What carries over after a change?** Earlier enrollments remain valid when the alert changes. Confirm existing notification settings in older organizations.

**What remains when access ends?** Review and remove unexpected authenticators separately. Check whether they were already used to sign in.

**What should I verify?** Confirm notification delivery for user and administrator enrollment events.

<details><summary>Sources</summary>

- [Okta notification settings](<https://help.okta.com/oie/en-us/content/topics/security/security_general.htm>)

</details>
