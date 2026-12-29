# GitHub security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/github.json)

GitHub.com defaults vary by plan, repository ownership and organization age. Review inherited enterprise policy. Personal access tokens, repository deploy keys and the Actions workflow token have independent rules.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="github-4-1"></a>

## OAuth app grants

**Check setup** · Prior approvals can return · Checked 2026-12-23 · `github-4-1`

**Applies to** New organizations restrict OAuth apps · existing approvals can return

**What happens by default?** New organizations restrict OAuth apps by default. Owners generally approve access to private resources, with exceptions for privileged apps.

**What carries over after a change?** Re-enabling restrictions restores previous app approvals. The first rollout automatically allows apps owned by the organization.

**What remains when access ends?** Withdrawing approval stops delivery from the app’s existing webhooks. Those hooks can resume if access returns.

**What should I verify?** Review the approved OAuth apps and their business owners separately from installed GitHub Apps.

<details><summary>Sources</summary>

- [OAuth approval policy](<https://docs.github.com/en/organizations/managing-oauth-access-to-your-organizations-data/about-oauth-app-access-restrictions>)
- [GitHub incident review](<https://github.blog/news-insights/company-news/npm-security-update-oauth-tokens/>)

</details>

<a name="github-11-3"></a>

## Personal tokens

**Allowed** · Classic · no expiry rule · Checked 2026-12-23 · `github-11-3`

**Applies to** GitHub.com organizations · Earlier opt-outs and enterprise policies can change access

**What happens by default?** Organizations allow both types of personal access token (PAT) by default. Classic tokens require neither approval nor an expiry date. Fine-grained tokens have a 366-day limit and require approval unless an organization owner creates them.

**What carries over after a change?** A shorter lifetime rule can block older tokens against organization resources while they remain valid elsewhere.

**What remains when access ends?** Check which other organizations and personal repositories a departing user’s remaining tokens can still reach.

**What should I verify?** Compare lifetime, approval and access rules for both token types, including policies inherited from the enterprise.

<details><summary>Sources</summary>

- [GitHub · token policies](<https://docs.github.com/en/organizations/managing-programmatic-access-to-your-organization/setting-a-personal-access-token-policy-for-your-organization>)
- [GitHub · general availability](<https://github.blog/changelog/2025-03-18-fine-grained-pats-are-now-generally-available/>)
- [API Token Controls · vendor comparison](<https://www.thesubtlety.com/api-token-controls/>)

</details>

<a name="github-12-1"></a>

## Deploy keys

**By org age** · Off for new organizations · Checked 2026-12-23 · `github-12-1`

**Applies to** New organizations default to off · Older organizations kept access unless policy changed

**What happens by default?** A deploy key authenticates directly to one repository without a built-in expiry. Write access depends on the key’s grant.

**What carries over after a change?** The policy launched with deploy keys disabled for new organizations and enabled for existing ones.

**What remains when access ends?** Removing the person who created a deploy key leaves it usable. Disabling deploy keys for the organization blocks existing keys.

**What should I verify?** Match each active key to a live build server or vendor and identify any that permit writes.

<details><summary>Sources</summary>

- [GitHub · deployment key policy](<https://docs.github.com/en/organizations/managing-organization-settings/restricting-deploy-keys-in-your-organization>)
- [GitHub · deploy key ownership](<https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys>)
- [GitHub · new and existing organizations](<https://github.blog/changelog/2024-10-23-repository-deploy-keys-are-controlled-by-enterprise-and-organization-policy-ga/>)
- [API Token Controls · vendor comparison](<https://www.thesubtlety.com/api-token-controls/>)

</details>

<a name="github-13-1"></a>

## SSO offboarding

**Separate step** · SSO alone keeps tokens · Checked 2026-12-23 · `github-13-1`

**Applies to** GitHub Enterprise Cloud · Organizations using SAML with personal GitHub accounts

**What happens by default?** SAML single sign-on alone does not remove organization membership. Automatic offboarding requires a working provisioning integration such as SCIM.

**What carries over after a change?** Manual invitations can leave accounts unlinked to SCIM. Reconcile existing members when enabling directory provisioning.

**What remains when access ends?** Removing identity-provider access alone can leave authorized tokens working even after the SSO session expires.

**What should I verify?** Test a departed user’s membership and token access. Without SCIM, remove the user at both the identity provider and GitHub.

<details><summary>Sources</summary>

- [GitHub · SAML, provisioning and existing tokens](<https://docs.github.com/en/enterprise-cloud%40latest/organizations/managing-saml-single-sign-on-for-your-organization/about-scim-for-organizations>)

</details>

<a name="github-7-1"></a>

## Outside access

**Check setup** · SSO exceptions · Checked 2026-12-23 · `github-7-1`

**Applies to** Enterprise Cloud with personal accounts · outside collaborators

**What happens by default?** Outside collaborators can have direct access to an organization’s repositories. On GitHub Enterprise Cloud with personal accounts, organization SAML single sign-on does not apply to them.

**What carries over after a change?** Reinstatement can restore a former collaborator’s private repository privileges for three months after removal.

**What remains when access ends?** A former collaborator may retain local clones. Check whether any credentials in those copies need rotation.

**What should I verify?** Reconcile outside collaborators with active contracts and sponsors. Check access removal separately from employee offboarding.

<details><summary>Sources</summary>

- [GitHub outside access](<https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-outside-collaborators/adding-outside-collaborators-to-repositories-in-your-organization>)
- [GitHub SAML requirements](<https://docs.github.com/en/enterprise-cloud%40latest/organizations/managing-saml-single-sign-on-for-your-organization/enabling-and-testing-saml-single-sign-on-for-your-organization>)
- [GitHub · Reinstating outside collaborators](<https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-outside-collaborators/reinstating-a-former-outside-collaborators-access-to-your-organization>)
- [GitHub · Copies of sensitive data](<https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>)

</details>

<a name="github-8-1"></a>

## Deployment trust

**Check setup** · New IDs vs. older names · Checked 2026-12-23 · `github-8-1`

**Applies to** After July 15, 2026 · New, renamed or transferred repositories use IDs. Older repositories can retain names.

**What happens by default?** The cloud provider determines which GitHub workflows may assume a role. Short-lived credentials still carry that role’s permissions.

**What carries over after a change?** After July 15, 2026, new, renamed or transferred cloud repositories use immutable IDs. Older unchanged repositories can retain name-based subjects.

**What remains when access ends?** When removing workflow trust, check separately for live cloud sessions and other repositories permitted to assume that role.

**What should I verify?** Check that the cloud role trusts the intended repository, branch or deployment environment. Match its rule to the actual OIDC subject format.

<details><summary>Sources</summary>

- [GitHub cloud trust](<https://docs.github.com/en/enterprise-cloud%40latest/actions/concepts/security/openid-connect>)
- [Workflow identity claims](<https://docs.github.com/en/actions/reference/security/oidc>)
- [GitHub repository identity](<https://docs.github.com/en/actions/reference/security/oidc#immutable-subject-claims>)

</details>

<a name="github-10-2"></a>

## Self-hosted runners

**Check setup** · Untrusted builds · Checked 2026-12-23 · `github-10-2`

**Applies to** Self-hosted runners · groups default to private repositories

**What happens by default?** Runner groups default to private repositories. Untrusted workflow code on a reused machine can affect later jobs, even within a private organization.

**What carries over after a change?** After restricting a runner group, inspect reused machines for state left by previously permitted jobs.

**What remains when access ends?** Retiring runner access also requires checking the host for cached credentials, workspaces and mounted storage.

**What should I verify?** Check whether jobs from less trusted repositories share a persistent machine with release jobs.

<details><summary>Sources</summary>

- [GitHub · runner access](<https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/manage-access>)
- [GitHub · workflow security](<https://docs.github.com/en/actions/reference/security/secure-use>)

</details>

<a name="github-1-2"></a>

## GITHUB_TOKEN

**Check setup** · Older write grants persist · Checked 2026-12-23 · `github-1-2`

**Applies to** Existing settings carry over · job permissions can differ

**What happens by default?** New personal repositories start read-only. New organization repositories inherit their parent’s default, which can grant writes. Jobs can request different permissions.

**What carries over after a change?** Existing enterprises, organizations and repositories kept earlier permissions during the read-only rollout.

**What remains when access ends?** A job’s token expires by job completion or its lifetime limit. Review writes and releases it already made.

**What should I verify?** Confirm the effective default and any workflow or job overrides before assuming the token is read-only.

<details><summary>Sources</summary>

- [GitHub · New repositories and inheritance](<https://github.blog/changelog/2023-02-02-github-actions-updating-the-default-github_token-permissions-to-read-only/>)
- [Repository settings](<https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository>)
- [GitHub · Job token lifetime](<https://docs.github.com/en/actions/concepts/security/github_token>)

</details>

<a name="github-fork-current"></a>

## Fork workflows

**By visibility** · Forks and secrets · Checked 2026-12-23 · `github-fork-current`

**Applies to** GitHub.com · repository visibility, event policy and workflow trigger

**What happens by default?** Public repositories block pull_request_target by default. Ordinary pull_request runs from public forks get a read-only token and no repository secrets.

**What carries over after a change?** Private and internal repositories fall outside the default block. Where allowed, pull_request_target uses the base repository’s workflow and can access its secrets. It does not run fork code by default.

**What remains when access ends?** Blocking future runs leaves earlier changes in place. Rotate any credentials exposed to untrusted code.

**What should I verify?** Check policy insights and exceptions. Review whether privileged jobs execute code or artifacts from untrusted contributions.

<details><summary>Sources</summary>

- [GitHub · Pull request event permissions](<https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target>)
- [GitHub · Default block for public repositories](<https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/>)
- [GitHub · workflow security](<https://docs.github.com/en/actions/reference/security/secure-use>)

</details>

<a name="github-3-1"></a>

## Action dependencies

**Allowed** · Public actions allowed · Checked 2026-12-23 · `github-3-1`

**Applies to** Actions enabled · parent restrictions apply

**What happens by default?** By default, enabled workflows can call public actions and reusable workflows unless a parent policy restricts them. The action pinning policy still permits tags for reusable workflows.

**What carries over after a change?** When introducing commit pinning, inspect existing reusable workflow references that still use movable tags.

**What remains when access ends?** After removing a dependency, review earlier runs for access to secrets and artifacts shipped to downstream consumers.

**What should I verify?** Review allowed sources and confirm how each shared workflow revision is selected.

<details><summary>Sources</summary>

- [GitHub settings](<https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository>)
- [Pinning policy](<https://github.blog/changelog/2025-08-15-github-actions-policy-now-supports-blocking-and-sha-pinning-actions/>)

</details>

<a name="github-5-1"></a>

## Branch protection

**Exempt** · Classic rules · admins · Checked 2026-12-23 · `github-5-1`

**Applies to** Classic branch rules · bypass depends on role and rule

**What happens by default?** Classic branch protection rules normally exempt repository administrators and roles with permission to bypass protection. Requiring an approving review is optional.

**What carries over after a change?** After changing a ruleset, check older release branches against its target patterns and the existing classic rules.

**What remains when access ends?** Removing a bypass role leaves earlier merges in history. Review releases built from changes that skipped approval.

**What should I verify?** Check whether a single person can change release code without independent review, including exceptions in applicable rulesets.

<details><summary>Sources</summary>

- [GitHub branch protection](<https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches>)

</details>

<a name="github-2-2"></a>

## Repo push protection

**By owner** · Bypass rights vary · Checked 2026-12-23 · `github-2-2`

**Applies to** Repository owner, visibility, creation date and security policy

**What happens by default?** Repository push protection normally starts off. New personal public repositories default to on. With protection enabled, writers can normally bypass a block by giving a reason.

**What carries over after a change?** Older projects can retain earlier settings. Delegated bypass can require approval, and trusted actors can be exempt.

**What remains when access ends?** Blocking a later push cannot invalidate a previously exposed credential. Revoke it with the issuing service.

**What should I verify?** Check repository coverage, who can bypass without review and which bypasses produced alerts.

<details><summary>Sources</summary>

- [GitHub · push protection modes](<https://docs.github.com/en/code-security/concepts/secret-security/push-protection>)
- [GitHub · personal repository rollout](<https://github.blog/changelog/2024-03-11-secret-scanning-and-push-protection-are-enabled-by-default-on-new-public-repositories/>)
- [GitHub · Exposed credentials](<https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>)

</details>

<a name="github-9-1"></a>

## User push protection

**Default on** · Public repositories only · Checked 2026-12-23 · `github-9-1`

**Applies to** GitHub.com accounts · public destinations only

**What happens by default?** Personal push protection checks supported secrets by default. A bypass creates no repository alert unless that repository also has push protection enabled.

**What carries over after a change?** A contributor’s default protection can cover pushes even where the repository has never enabled its own protection.

**What remains when access ends?** After a bypass, revoke any real credential at its source even if the repository has no corresponding alert.

**What should I verify?** Check whether contributors and repositories each have protection enabled.

<details><summary>Sources</summary>

- [GitHub · push protection modes](<https://docs.github.com/en/code-security/concepts/secret-security/push-protection>)
- [GitHub · Exposed credentials](<https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>)

</details>

<a name="github-0-2"></a>

## Git passwords

**Removed** · Account passwords · Checked 2026-12-23 · `github-0-2`

**Applies to** GitHub.com · all authenticated Git operations over HTTPS

**What happens by default?** GitHub no longer accepts account passwords for Git over HTTPS. Tokens and SSH keys can still grant repository access.

**What carries over after a change?** Older HTTPS clients must replace saved account passwords with a supported credential, even for previously cloned repositories.

**What remains when access ends?** Removing an HTTPS token leaves independent SSH keys and copies of previously downloaded source code to review.

**What should I verify?** Review personal access tokens and repository deploy keys separately. Check write access and ownership before retiring an integration.

<details><summary>Sources</summary>

- [GitHub · Git authentication](<https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github>)

</details>

<a name="github-6-1"></a>

## Repository recovery

**Check setup** · 90 days with exceptions · Checked 2026-12-23 · `github-6-1`

**Applies to** Eligible deleted repositories · active fork networks have limits

**What happens by default?** GitHub normally offers 90 days for self-service restoration. A nonempty fork network can prevent the owner from restoring a repository directly.

**What carries over after a change?** Restoration omits team permissions. Rebuild them from current membership and responsibilities before returning a project to service.

**What remains when access ends?** Repository deletion cannot recall local clones. Review copied secrets separately even if the hosted project is gone.

**What should I verify?** Test restoration of a representative repository, including how to reconstruct team access and handle forked projects.

<details><summary>Sources</summary>

- [GitHub recovery limits](<https://docs.github.com/en/enterprise-cloud%40latest/repositories/creating-and-managing-repositories/restoring-a-deleted-repository>)
- [GitHub · Copies of sensitive data](<https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>)

</details>
