# Microsoft 365 security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/office.json)

Exchange Online, Teams, SharePoint and OneDrive use different controls for external access. Macro milestones concern internet-marked files in supported Windows apps. See Azure &amp; Entra for guest invitations and OAuth consent.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="office-9-2"></a>

## Mailbox delegation

**Check setup** · Read vs. send · Checked 2026-12-23 · `office-9-2`

**Applies to** Exchange Online · Direct and group-based grants on existing or new mailboxes

**What happens by default?** Full Access allows a delegate to read and manage a mailbox. Sending as that mailbox or on its behalf requires separate rights. Groups can also hold permissions.

**What carries over after a change?** New shared mailboxes block direct sign-in by default. Converting a user mailbox preserves inbox rules and can leave the original password usable if sign-in remains allowed.

**What remains when access ends?** Removing Full Access can leave independent sending permissions or a second grant through a group.

**What should I verify?** Check direct sign-in, password reset and inbox rules after conversion. Review effective readers and senders, including group membership.

<details><summary>Sources</summary>

- [Exchange permissions](<https://learn.microsoft.com/en-us/exchange/recipients-in-exchange-online/manage-permissions-for-recipients>)
- [Microsoft · Shared mailbox defaults](<https://learn.microsoft.com/en-us/microsoft-365/admin/email/remove-license-from-shared-mailbox>)
- [Microsoft · Converting an existing mailbox](<https://learn.microsoft.com/en-us/microsoft-365/admin/email/convert-user-mailbox-to-shared-mailbox>)

</details>

<a name="office-12-1"></a>

## Mailbox apps

**Check setup** · Grants add together · Checked 2026-12-23 · `office-12-1`

**Applies to** New and existing grants · Entra application permissions and Exchange roles add together

**What happens by default?** Application access can come from Exchange role assignments and Entra permissions together. A tenant-wide grant can extend access beyond a scoped mailbox role.

**What carries over after a change?** Adding a scoped Exchange role leaves broader Entra grants in force. Migrate the earlier grants explicitly.

**What remains when access ends?** Active apps can cache Exchange permissions for up to two hours. The authorization test bypasses this cache.

**What should I verify?** Review both sets of grants and test the running application against a permitted mailbox and one outside the approved scope.

<details><summary>Sources</summary>

- [Exchange application permissions](<https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac>)
- [API Token Controls · vendor comparison](<https://www.thesubtlety.com/api-token-controls/>)

</details>

<a name="office-5-1"></a>

## Mail forwarding

**Check setup** · New off · older may allow · Checked 2026-12-23 · `office-5-1`

**Applies to** New tenants default to blocking · Earlier active tenants can differ

**What happens by default?** The default system-controlled policy can still allow external forwarding in older tenants. Explicit outbound exceptions and destination restrictions also affect delivery.

**What carries over after a change?** In 2021, new tenants and those without active use moved to blocking. Active forwarding could continue under the previous policy.

**What remains when access ends?** Blocking future forwards cannot recall delivered copies. Check the recipient and the period during which mail was forwarded.

**What should I verify?** Review effective forwarding policies and the external destinations of mailbox and inbox rules. Confirm a business owner for each exception.

<details><summary>Sources</summary>

- [Microsoft forwarding policy](<https://learn.microsoft.com/en-us/defender-office-365/outbound-spam-policies-external-email-forwarding>)
- [Microsoft incident analysis](<https://www.microsoft.com/en-us/security/blog/2021/06/14/behind-the-scenes-of-business-email-compromise-using-cross-domain-threat-data-to-disrupt-a-large-bec-infrastructure/>)

</details>

<a name="office-14-1"></a>

## Teams federation

**Allowed** · All domains by default · Checked 2026-12-23 · `office-14-1`

**Applies to** Work and school accounts · Both organizations must allow external communication

**What happens by default?** Teams allows external chat and calls with all domains by default. Someone claiming to be support can contact a user without guest membership. Federation alone grants no team or file access.

**What carries over after a change?** Adding a specific external user to the Teams blocklist removes that person from existing chats.

**What remains when access ends?** Blocking federation leaves guest membership and separately shared files to check in Teams and SharePoint.

**What should I verify?** Compare organization and user policies, including unmanaged accounts. Confirm support requests through a known internal channel before accepting remote help.

<details><summary>Sources</summary>

- [Microsoft · external chat and meetings](<https://learn.microsoft.com/en-us/microsoftteams/trusted-organizations-external-meetings-chat>)
- [Microsoft · guest and external access](<https://learn.microsoft.com/en-us/microsoftteams/communicate-with-users-from-other-organizations>)
- [Microsoft · support impersonation](<https://www.microsoft.com/en-us/security/blog/2024/05/15/threat-actors-misusing-quick-assist-in-social-engineering-attacks-leading-to-ransomware/>)

</details>

<a name="office-10-1"></a>

## Partner access

**Check setup** · Partner auto-renewal · Checked 2026-12-23 · `office-10-1`

**Applies to** Existing partner relationships · Renewal depends on roles and settings

**What happens by default?** With automatic extension enabled, eligible granular delegated admin privileges (GDAP) renew for six months at a time. Relationships with Global Administrator are excluded.

**What carries over after a change?** An eligible active relationship can gain automatic renewal without another customer approval, even if originally time-limited.

**What remains when access ends?** Termination removes administrative rights through the mapped partner group. Check separate applications, accounts and other partner relationships.

**What should I verify?** Confirm which providers can administer the tenant, the scope of their roles and whether renewal is still justified. Remove access when a contract ends.

<details><summary>Sources</summary>

- [Partner renewals](<https://learn.microsoft.com/en-us/partner-center/customers/expiring-gdap-relationships-and-auto-extend-gdap>)
- [Partner access defaults](<https://learn.microsoft.com/en-us/partner-center/customers/gdap-faq>)
- [Microsoft · Ending delegated access](<https://learn.microsoft.com/en-us/partner-center/gdap-partner-terminate>)

</details>

<a name="office-6-0"></a>

## External sharing

**Allowed** · Site limits can differ · Checked 2026-12-23 · `office-6-0`

**Applies to** Organization default · Individual sites and OneDrive can be stricter

**What happens by default?** The organization permits external sharing by default. Site rules can be more restrictive. A file still needs a grant or shared link before an outsider can read it.

**What carries over after a change?** Turning tenant sharing back on can restore earlier guest access. Review old grants before reopening it.

**What remains when access ends?** Removing a named guest leaves anonymous links usable by anyone holding them until restricted, revoked or expired.

**What should I verify?** Compare tenant and site limits with actual guest access and anonymous links to sensitive material.

<details><summary>Sources</summary>

- [SharePoint and OneDrive](<https://learn.microsoft.com/en-us/sharepoint/external-sharing-overview>)
- [Microsoft link types](<https://learn.microsoft.com/en-us/microsoft-365/solutions/collaborate-on-documents>)
- [Microsoft · Re-enabling external sharing](<https://learn.microsoft.com/en-ca/sharepoint/turn-external-sharing-on-or-off>)

</details>

<a name="office-8-1"></a>

## Data recovery

**Check setup** · New workload coverage · Checked 2026-12-23 · `office-8-1`

**Applies to** Enrolled workloads · Newly created content needs matching policy coverage

**What happens by default?** Microsoft 365 Backup requires activation and backup policies. Newly created mailboxes, sites and drives can fall outside the selected scope.

**What carries over after a change?** Dynamic policy membership can lag by a day. New restore points begin once the resource enters coverage.

**What remains when access ends?** Removing someone from the only matching backup group stops new backups after policy refresh. Earlier restore points remain until expiry.

**What should I verify?** Check newly created mailboxes, sites and drives against backup coverage. Test recovery of representative content, including access to the restored data.

<details><summary>Sources</summary>

- [Backup policies](<https://learn.microsoft.com/en-us/microsoft-365/backup/backup-view-edit-policies>)
- [Backup activation](<https://learn.microsoft.com/en-us/microsoft-365/backup/backup-setup>)

</details>

<a name="office-11-0"></a>

## Impersonation

**Default off** · Named senders · Checked 2026-12-23 · `office-11-0`

**Applies to** Defender for Office 365 · Default anti-phishing policy

**What happens by default?** The default Defender for Office 365 policy includes spoof protection and mailbox intelligence. It has no named senders configured for targeted impersonation protection.

**What carries over after a change?** When changing recipient groups, confirm the policy that now applies still covers existing executive and supplier identities.

**What remains when access ends?** After an executive leaves, review aliases and shared addresses before removing that identity from impersonation protection.

**What should I verify?** Check the effective policy for finance, executives and key suppliers. Verify both the senders protected against impersonation and the recipients covered.

<details><summary>Sources</summary>

- [Anti-phishing coverage](<https://learn.microsoft.com/en-us/defender-office-365/anti-phishing-policies-about>)

</details>

<a name="office-7-2"></a>

## Mail sign-in

**Removed** · Basic · excludes SMTP · Checked 2026-12-23 · `office-7-2`

**Applies to** Exchange Online · Basic authentication for IMAP, POP and EWS, plus tenant policy for EWS itself

**What happens by default?** Basic authentication is gone for these protocols. EWS defaults off for new tenants starting in December 2026. Microsoft scheduled permanent EWS shutdown for April 1, 2027.

**What carries over after a change?** Older tenants can still allow EWS. Switching a client to OAuth does not remove its dependency on EWS.

**What remains when access ends?** After retiring a mail client, check any remaining application grants and copies already synchronized to devices.

**What should I verify?** Review EWSEnabled, allowed application IDs and actual EWS use. Check SMTP AUTH separately.

<details><summary>Sources</summary>

- [Protocol scope](<https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/deprecation-of-basic-authentication-exchange-online/>)
- [Microsoft service timeline](<https://learn.microsoft.com/en-us/microsoft-365-apps/end-of-support/microsoft-365-services-connectivity>)
- [Separate EWS schedule](<https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/deprecation-of-ews-exchange-online>)
- [Microsoft · EWS tenant defaults and shutdown](<https://techcommunity.microsoft.com/blog/exchange/exchange-online-ews-your-time-is-almost-up/4492361>)

</details>

<a name="office-13-1"></a>

## SMTP AUTH

**Check setup** · Jan 2027 rollout pending · Checked 2026-12-23 · `office-13-1`

**Applies to** Exchange Online disabled SMTP AUTH in tenants where it was unused. Mailbox settings can differ.

**What happens by default?** Basic sign-in for SMTP AUTH still depends on tenant and mailbox settings, security defaults and authentication policies. Microsoft plans gradual enforcement starting in late January 2027.

**What carries over after a change?** Mailbox settings can override the tenant’s SMTP AUTH setting. Microsoft offers temporary Basic authentication exemptions for up to 50 mailboxes through March 31, 2027.

**What remains when access ends?** After retiring a scanner, remove its mailbox exception and credentials, then check for other applications sharing that identity.

**What should I verify?** Compare the SMTP AUTH submission report with approved exceptions. Check security defaults and authentication policies for each remaining sender.

<details><summary>Sources</summary>

- [SMTP AUTH settings](<https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/authenticated-client-smtp-submission>)
- [December service update](<https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078>)
- [Protocol scope](<https://learn.microsoft.com/en-us/exchange/clients-and-mobile-in-exchange-online/deprecation-of-basic-authentication-exchange-online/>)
- [Microsoft service timeline](<https://learn.microsoft.com/en-us/microsoft-365-apps/end-of-support/microsoft-365-services-connectivity>)

</details>

<a name="office-0-4"></a>

## VBA macro block

**Default on** · Internet-marked files · Checked 2026-12-23 · `office-0-4`

**Applies to** Updated Office for Windows · Access, Excel, PowerPoint, Visio and Word

**What happens by default?** Supported builds block VBA macros by default in files marked as coming from the internet. Local files, trusted locations and trusted publishers can follow different rules.

**What carries over after a change?** Files trusted through Enable Content before the default changed can keep running macros after the upgrade.

**What remains when access ends?** Removing one trusted file leaves publisher and folder trust to review on each affected device.

**What should I verify?** Check the installed build, channel, trust settings and whether downloaded files retain their internet origin mark.

<details><summary>Sources</summary>

- [Microsoft](<https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked>)

</details>

<a name="office-4-0"></a>

## Trusted Locations

**Allowed** · User-defined local folders · Checked 2026-12-23 · `office-4-0`

**Applies to** Office for Windows · Local folders unless restricted by policy

**What happens by default?** Users can normally define local Trusted Locations, which bypass active content checks. Network trust starts off but users can enable it unless policy blocks it.

**What carries over after a change?** A policy explicitly disabling network Trusted Locations overrides previously approved network paths, including paths configured by administrators.

**What remains when access ends?** Revoking folder trust leaves the underlying files in place. Review write access before reusing that location.

**What should I verify?** Check who can create trusted folders and who can write to them. Keep exceptions narrow, particularly for macro-enabled documents.

<details><summary>Sources</summary>

- [Microsoft Trusted Locations](<https://learn.microsoft.com/en-us/microsoft-365-apps/security/trusted-locations>)

</details>

<a name="office-3-1"></a>

## Safe Documents

**Default off** · Tenant setting · Checked 2026-12-23 · `office-3-1`

**Applies to** Eligible licenses · New or existing tenants must enable Safe Documents

**What happens by default?** Even with an eligible license, Safe Documents defaults to off. This is an additional scanning control for Protected View.

**What carries over after a change?** Assigning an eligible license leaves activation separate. Check whether users may override a malicious verdict in Protected View.

**What remains when access ends?** Defender retains submitted file information only through analysis, typically less than 24 hours. Check existing local copies separately.

**What should I verify?** Review the tenant setting and supported clients. The service submits files to Defender for scanning, so include data handling in the assessment.

<details><summary>Sources</summary>

- [Microsoft setting reference](<https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-atppolicyforo365#-enablesafedocs>)
- [Safe Documents](<https://learn.microsoft.com/en-us/defender-office-365/safe-documents-in-e5-plus-security-about>)

</details>

<a name="office-1-2"></a>

## Publisher

**Retired** · Old copies unsupported · Checked 2026-12-23 · `office-1-2`

**Applies to** Microsoft 365 no longer includes Publisher · Perpetual installations can remain

**What happens by default?** Publisher has reached end of support. Organizations may still have active documents and unsupported installations that need migration.

**What carries over after a change?** Microsoft 365 lost Publisher access in October 2026. Perpetual copies can still run without support.

**What remains when access ends?** After removing Publisher, locate remaining source files and confirm that converted copies open under supported software.

**What should I verify?** Inventory remaining installations and migrate documents that depend on them.

<details><summary>Sources</summary>

- [Publisher retirement](<https://support.microsoft.com/en-us/publisher/microsoft-publisher-will-no-longer-be-supported-after-october-2026>)
- [Microsoft](<https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked>)

</details>

<a name="office-2-1"></a>

## Project

**Default on** · Internet-marked files · Checked 2026-12-23 · `office-2-1`

**Applies to** Project on Windows · Supported builds by update channel

**What happens by default?** The default blocks VBA macros in internet-marked Project files on supported builds. Older installations and trusted files can behave differently.

**What carries over after a change?** Project followed a separate release schedule. Older files already marked trusted can still run macros after the update.

**What remains when access ends?** When retiring a project template, review local trusted copies and shared locations that may still distribute it.

**What should I verify?** Check the Project build and channel separately from Word or Excel, then review trusted locations and policy.

<details><summary>Sources</summary>

- [Microsoft](<https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked>)

</details>
