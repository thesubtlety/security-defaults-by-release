# Chrome security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/chrome.json)

Desktop Chrome on Windows, macOS and Linux. Dates mark announcements or Stable rollouts. Check the running version and operating system. Work profiles, browser enrollment and website session controls cover different things.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="chrome-0-3"></a>

## Extension installs

**Allowed** · No admin approval needed · Checked 2026-12-23 · `chrome-0-3`

**Applies to** Desktop Chrome · Web Store installs unless administrator policy limits them

**What happens by default?** Users can install Chrome Web Store extensions without administrator approval by default.

**What carries over after a change?** Blocking an installed extension disables it. Lifting the block can turn it back on.

**What remains when access ends?** Removing an extension cannot recall data it sent to a publisher. Review any linked accounts.

**What should I verify?** Compare allowed publishers and forced installs with the extensions actually present. Test what happens when a block expires.

<details><summary>Sources</summary>

- [Chrome · Installation defaults](<https://chromeenterprise.google/intl/en_ca/policies/extension-install-blocklist/>)
- [Google · App and extension management](<https://support.google.com/chrome/a/answer/6177431?hl=en>)
- [Chrome · Manifest V2 timeline](<https://developer.chrome.com/docs/extensions/develop/migrate/mv2-deprecation-timeline>)

</details>

<a name="chrome-1-1"></a>

## Extension access

**Check setup** · Forced installs and grants · Checked 2026-12-23 · `chrome-1-1`

**Applies to** Desktop · Installed extensions with access to page content

**What happens by default?** Site permissions determine what an extension can read or change. Administrator-forced installs get permissions silently and users cannot disable them.

**What carries over after a change?** The force-install URL normally controls the initial install. Later updates follow the extension manifest unless overridden.

**What remains when access ends?** Check for remaining grants to the publisher’s service and copies of data already shared.

**What should I verify?** Identify extensions that can read sign-in or admin pages. Check who supplies their updates and who controls proxy settings.

<details><summary>Sources</summary>

- [Chrome · Manage extension access](<https://support.google.com/chrome/answer/2664769?hl=en>)
- [Chromium · Extension site permissions](<https://blog.chromium.org/2018/10/trustworthy-chrome-extensions-by-default.html>)
- [Chromium · Forced installs, permissions and updates](<https://chromium.googlesource.com/chromium/src/%2B/HEAD/components/policy/resources/templates/policy_definitions/Extensions/ExtensionInstallForcelist.yaml>)

</details>

<a name="chrome-2-2"></a>

## Management scope

**Fails open** · Can start unmanaged · Checked 2026-12-23 · `chrome-2-2`

**Applies to** Desktop Chrome · Cloud enrollment attempted without mandatory enrollment

**What happens by default?** If cloud enrollment fails, Chrome starts unmanaged by default. An invalid or revoked enrollment token can leave an installation outside browser-wide cloud policy.

**What carries over after a change?** An existing work profile can receive policy even if the browser never enrolled. Personal profiles fall outside that policy.

**What remains when access ends?** Removing the work account leaves browser management and personal profiles to check separately.

**What should I verify?** Match deployed devices to enrolled browsers. Test a failed enrollment and inspect effective policy in both work and personal profiles.

<details><summary>Sources</summary>

- [Google · Managed profiles and browsers](<https://support.google.com/chrome/a/answer/15591684?hl=en>)
- [Google · Windows management detection](<https://chromeenterprise.google/intl/en_us/resources/release-notes/?featId=5148353408139264&ver=152>)
- [Google · Browser enrollment and startup behavior](<https://support.google.com/chrome/a/answer/9301891?hl=en>)

</details>

<a name="chrome-11-0"></a>

## Profile separation

**Suggested** · Users can decline · Checked 2026-12-23 · `chrome-11-0`

**Applies to** Desktop Chrome · Managed Google sign-in outside Incognito

**What happens by default?** Chrome suggests a separate managed profile by default. A user who declines can continue browsing in an unmanaged profile.

**What carries over after a change?** Bringing prior data into work converts the existing profile. Starting clean leaves the old profile accessible.

**What remains when access ends?** Deleting a work profile leaves separate personal profiles and their saved data to check.

**What should I verify?** Test declining the prompt. Then check where prior bookmarks and passwords end up when a user accepts.

<details><summary>Sources</summary>

- [Google · Profile separation and data migration](<https://support.google.com/chrome/a/answer/2657289?hl=en>)

</details>

<a name="chrome-3-2"></a>

## Sign-in and sync

**Check setup** · Personal vs. work account · Checked 2026-12-23 · `chrome-3-2`

**Applies to** Desktop · Web sign-in, Chrome sign-in and selected data types are distinct

**What happens by default?** Signing in to Gmail and signing in to Chrome are separate choices. Signed-in Chrome users can save data to their account. History and tabs have a separate choice.

**What carries over after a change?** Check the account and data types an older profile already syncs before changing the sign-in policy.

**What remains when access ends?** A work-account sign-out cannot remove copies saved to a separate personal account.

**What should I verify?** Test whether a user can choose a personal account for work data on both corporate and personal devices.

<details><summary>Sources</summary>

- [Chrome · Browser and web sign-in](<https://support.google.com/chrome/answer/13948160?hl=en>)
- [Google · Desktop sign-in rollout](<https://support.google.com/chrome/a/answer/10314655?hl=en>)
- [Google · Chrome account policies](<https://support.google.com/chrome/a/answer/2657289?hl=en>)

</details>

<a name="chrome-4-1"></a>

## Saved passwords

**Default on** · Save prompt · prior entries · Checked 2026-12-23 · `chrome-4-1`

**Applies to** Desktop · A user must accept the offer to save a password

**What happens by default?** Chrome offers to save passwords by default. A signed-in user can store them in a Google Account.

**What carries over after a change?** Turning off password saving leaves previously saved passwords usable.

**What remains when access ends?** Removing a managed profile cannot invalidate a saved password. Rotate shared credentials at the service.

**What should I verify?** Check where an existing work password is stored and whether it still fills after new saves are blocked.

<details><summary>Sources</summary>

- [Google · Password storage](<https://support.google.com/chrome/answer/6197437?hl=en>)
- [Chrome · Existing passwords](<https://chromeenterprise.google/intl/en_ca/policies/password-manager-enabled/>)

</details>

<a name="chrome-12-1"></a>

## Passkey storage

**By provider** · Sync or device-bound · Checked 2026-12-23 · `chrome-12-1`

**Applies to** Passkeys · Google Password Manager and other credential providers

**What happens by default?** Passkeys in Google Password Manager can sync across eligible devices. A phishing-resistant sign-in alone does not establish that the key stays on one device.

**What carries over after a change?** A new provider or device policy does not identify where earlier passkeys were saved.

**What remains when access ends?** Wiping one laptop can leave synced passkeys elsewhere. Remove the registration at the service when access ends.

**What should I verify?** Check the credential provider, who controls account recovery and whether the service requires a device-bound key.

<details><summary>Sources</summary>

- [Chrome · Desktop passkey synchronization](<https://developer.chrome.com/blog/passkeys-gpm-desktop?hl=en>)

</details>

<a name="chrome-5-1"></a>

## Cookie protection

**Local default** · Site binding varies · Checked 2026-12-23 · `chrome-5-1`

**Applies to** Eligible Windows installations · Device Bound Session Credentials also available on supported macOS devices

**What happens by default?** On eligible Windows systems, Chrome ties local cookie encryption to the app by default. Device Bound Session Credentials (DBSC) separately tie a participating site’s session to supported hardware.

**What carries over after a change?** Existing sites need to implement session binding. Updating Chrome alone leaves ordinary sessions in use.

**What remains when access ends?** A protected cookie can still represent a valid session. End that session at the service.

**What should I verify?** Check roaming profiles and encryption exceptions. Confirm that sensitive sites register and refresh device-bound sessions and honor revocation.

<details><summary>Sources</summary>

- [Google · Windows cookie protection](<https://security.googleblog.com/2024/07/improving-security-of-chrome-cookies-on.html>)
- [Chromium · App-bound encryption default](<https://chromium.googlesource.com/chromium/src/+/main/components/policy/resources/templates/policy_definitions/Miscellaneous/ApplicationBoundEncryptionEnabled.yaml>)
- [Chrome Enterprise · DBSC rollout by OS](<https://support.google.com/chrome/a/answer/10314655?hl=en>)
- [Google · Windows availability and site requirements](<https://blog.google/security/protecting-cookies-with-device-bound-session-credentials/>)

</details>

<a name="chrome-13-1"></a>

## Gemini in Chrome

**Tab shared** · When Gemini opens · Checked 2026-12-23 · `chrome-13-1`

**Applies to** Eligible desktop users with Gemini in Chrome available · Auto browse setting applies to managed users

**What happens by default?** Opening Gemini in Chrome shares the current tab by default. Auto browse, which lets Gemini act on websites, starts off for managed users.

**What carries over after a change?** Earlier service restrictions can block availability. Check inherited browser policy and the user’s tab-sharing preference.

**What remains when access ends?** Stopping tab sharing prevents further sharing from that tab. Check retention of content already sent to Gemini.

**What should I verify?** Open Gemini on a harmless test page. Check shared tabs, the active account and whether it can take actions.

<details><summary>Sources</summary>

- [Chrome Enterprise · Managed availability and auto browse](<https://support.google.com/chrome/a/answer/16291696?hl=en>)
- [Google · How Gemini uses shared tabs](<https://support.google.com/gemini/answer/16283624?hl=en>)
- [Workspace · Gemini in Chrome rollout](<https://workspaceupdates.googleblog.com/2025/10/use-gemini-in-chrome-ai-browsing-assistant.html>)

</details>

<a name="chrome-6-1"></a>

## Safe Browsing

**Default on** · Standard protection · Checked 2026-12-23 · `chrome-6-1`

**Applies to** Desktop · Enhanced protection is a separate choice

**What happens by default?** Standard protection is the default. It warns about known dangerous sites, extensions and downloads. Enhanced protection adds checks and sends more information to Google.

**What carries over after a change?** A newer build does not establish which protection level an existing profile uses.

**What remains when access ends?** A later warning cannot recall a submitted password. Reset exposed credentials and end affected sessions.

**What should I verify?** Compare effective protection in managed and unmanaged profiles. Check what information leaves the device.

<details><summary>Sources</summary>

- [Chrome · Protection levels](<https://support.google.com/chrome/answer/9890866?hl=en>)
- [Google · Real-time Safe Browsing](<https://blog.google/products-and-platforms/products/chrome/google-chrome-safe-browsing-real-time/>)

</details>

<a name="chrome-7-1"></a>

## Downloads

**Check setup** · Warnings vs. blocks · Checked 2026-12-23 · `chrome-7-1`

**Applies to** Desktop · User decisions and organization-wide download restrictions

**What happens by default?** Chrome blocks dangerous downloads by default. Some warnings still let the user keep a file. Managed restrictions can remove that choice.

**What carries over after a change?** Tighter rules govern later download decisions. They do not clean up files already saved.

**What remains when access ends?** Downloads outside the browser profile can remain on a reassigned computer after the account is removed.

**What should I verify?** Confirm which files users can keep after a warning and which downloads policy blocks outright.

<details><summary>Sources</summary>

- [Chrome · Download decisions](<https://support.google.com/chrome/answer/6261569?hl=en>)
- [Google · Enterprise download controls](<https://support.google.com/chrome/a/answer/7579271?hl=en>)

</details>

<a name="chrome-8-1"></a>

## HTTPS warnings

**Default on** · Public sites only · Checked 2026-12-23 · `chrome-8-1`

**Applies to** Chrome 155+ · Default warning scope unless policy or user settings differ

**What happens by default?** Chrome asks before the first insecure visit to a public site. Private network addresses and single-label internal names fall outside the default. Users can approve exceptions.

**What carries over after a change?** Check previously approved sites and inherited HTTP exceptions when rolling out stricter warnings.

**What remains when access ends?** A later HTTPS requirement cannot protect credentials already sent over an insecure connection.

**What should I verify?** Test a first visit to public and internal HTTP services using a clean profile and a returning one.

<details><summary>Sources</summary>

- [Google · Chrome 155 enterprise release notes](<https://chromeenterprise.google/resources/release-notes/?featId=6217730430730240&ver=155>)

</details>

<a name="chrome-9-1"></a>

## Site isolation

**Default on** · Separate site processes · Checked 2026-12-23 · `chrome-9-1`

**Applies to** Windows, macOS and Linux · Includes upgraded browsers

**What happens by default?** Desktop Chrome isolates pages from different sites in separate processes by default.

**What carries over after a change?** Existing extensions can retain permission to read multiple sites despite stronger process isolation.

**What remains when access ends?** Separate processes do not end web sessions. Check signed-in profiles before handing a device to another user.

**What should I verify?** Confirm isolation is active. Review which extensions can read data across sites independently of that protection.

<details><summary>Sources</summary>

- [Chromium · Site isolation scope](<https://www.chromium.org/Home/chromium-security/site-isolation/>)
- [Chrome · Manage extension access](<https://support.google.com/chrome/answer/2664769?hl=en>)

</details>

<a name="chrome-10-2"></a>

## Browser updates

**No deadline** · Relaunch left to user · Checked 2026-12-23 · `chrome-10-2`

**Applies to** Desktop Chrome · No managed relaunch requirement

**What happens by default?** Chrome signals a pending update by default. Without a managed deadline, the user decides when to relaunch.

**What carries over after a change?** A downloaded update takes effect at relaunch. Pinned versions can keep older builds in service.

**What remains when access ends?** Signing out of a work account leaves the installed build in place for the next user.

**What should I verify?** Compare running versions with pending updates on long-running devices. Check restart deadlines, pinned versions and update channels.

<details><summary>Sources</summary>

- [Chrome · Update installation](<https://support.google.com/chrome/answer/95414?hl=en>)
- [Google · Managed restarts](<https://support.google.com/chrome/a/answer/7679871?hl=en>)
- [Chrome · Release cycle](<https://developer.chrome.com/blog/chrome-two-week-release>)

</details>
