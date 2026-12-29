# Google Cloud security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/gcp.json)

Organization creation dates determine many inherited policies. Project, bucket and VM settings can differ within the same organization. Cloud Build also uses the date of a project’s first build.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="gcp-0-2"></a>

## Account key limits

**Default on** · New orgs from May 3, 2024 · Checked 2026-12-23 · `gcp-0-2`

**Default set by** organization creation date and the policy inherited by the project

**What happens by default?** Organizations created from May 3, 2024 block service account key creation and upload by default. Older organizations and exempt projects can differ.

**What carries over after a change?** Applying a creation block to an older organization leaves previously issued keys usable until expiry or revocation.

**What remains when access ends?** When a deployment owner leaves, disable obsolete service keys and investigate any credentials they already issued.

**What should I verify?** Compare effective project policy with the inventory of active user-managed keys.

<details><summary>Sources</summary>

- [Google Cloud · security baseline](<https://docs.cloud.google.com/resource-manager/docs/manage-baseline-constraints>)
- [IAM · key creation and exemptions](<https://docs.cloud.google.com/iam/docs/keys-create-delete>)
- [Google Cloud · Disabling keys](<https://docs.cloud.google.com/iam/docs/keys-disable-enable>)

</details>

<a name="gcp-5-2"></a>

## Key lifetime

**No expiry** · Where allowed · Checked 2026-12-23 · `gcp-5-2`

**Default set by** the expiry policy when a user-managed key is created

**What happens by default?** User-managed service account keys have no default expiry where creation is allowed.

**What carries over after a change?** A new key lifetime policy limits newly created keys. Existing keys keep their original expiration terms.

**What remains when access ends?** Disabling a key stops future use of that key. Previously issued short-lived credentials can remain valid until expiry.

**What should I verify?** Check key age, owner and recent use, then assess whether federation can replace long-lived credentials.

<details><summary>Sources</summary>

- [Google Cloud · Key lifetime](<https://docs.cloud.google.com/iam/docs/service-account-creds>)
- [Key rotation](<https://docs.cloud.google.com/iam/docs/key-rotation>)
- [Google Cloud · Disabling keys](<https://docs.cloud.google.com/iam/docs/keys-disable-enable>)

</details>

<a name="gcp-7-1"></a>

## Workload trust

**By workload** · First build or override · Checked 2026-12-23 · `gcp-7-1`

**Default set by** the project’s first build date, identity overrides and impersonation grants

**What happens by default?** For Cloud Build API and CLI jobs, a first build before the May–June 2024 rollout keeps the legacy Cloud Build account. A later first build uses the Compute Engine default service account.

**What carries over after a change?** Even an older project can use the newer default. Check overrides and earlier Editor grants.

**What remains when access ends?** Disabling a federation provider stops new exchanges. Check active tokens and separate service account impersonation grants.

**What should I verify?** Review build and trigger identities. A shared provider can serve unrelated customers. Limit trust to the intended organization and workloads.

<details><summary>Sources</summary>

- [Service account impersonation](<https://docs.cloud.google.com/iam/docs/service-account-impersonation>)
- [Third-party deployment services](<https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-deployment-pipelines>)
- [Google Cloud · Token revocation](<https://docs.cloud.google.com/docs/security/compromised-credentials>)
- [Google Cloud · Cloud Build rollout by first build](<https://docs.cloud.google.com/build/docs/cloud-build-service-account-updates>)
- [Google Cloud · Organization creation date and baseline policies](<https://docs.cloud.google.com/resource-manager/docs/manage-baseline-constraints>)

</details>

<a name="gcp-9-1"></a>

## Console sign-in

**Check setup** · SSO and rollout cohort · Checked 2026-12-23 · `gcp-9-1`

**Default set by** account type, SSO and the organization’s creation date

**What happens by default?** For non-SSO Cloud Identity organizations created from August 3, 2026, console two-step verification starts after 30 days. Older organizations had an earliest deadline of October 20, 2026. Federated accounts have no listed deadline.

**What carries over after a change?** Non-SSO organizations can opt out. Existing two-step enrollment stays active. The console mandate excludes automated workloads and has no separate gcloud CLI deadline.

**What remains when access ends?** Suspending a user alone can leave command-line tokens usable after reactivation. Revoke outstanding credentials separately.

**What should I verify?** Check console enforcement and any opt-out for each organization, then verify MFA at the external identity provider for federated users.

<details><summary>Sources</summary>

- [Google Cloud 2SV rollout](<https://docs.cloud.google.com/docs/authentication/mfa-requirement>)
- [Google Cloud · Token revocation](<https://docs.cloud.google.com/docs/security/compromised-credentials>)

</details>

<a name="gcp-11-0"></a>

## Project creation

**Domain-wide** · Creator becomes Owner · Checked 2026-12-23 · `gcp-11-0`

**Default set by** organization IAM grants at setup and the identity that creates each project

**What happens by default?** At organization creation, all domain users get Project Creator and Billing Account Creator by default. Each project creator becomes Owner of the project they create.

**What carries over after a change?** Restricting who can create projects leaves earlier Owner grants in each project’s own IAM policy.

**What remains when access ends?** Removing a creator from an organization-level group can leave direct project ownership intact. Review and transfer access before departure.

**What should I verify?** Check domain-wide creation roles and direct Owners in existing projects. Review access to existing billing accounts separately.

<details><summary>Sources</summary>

- [Google Cloud · Initial organization grants](<https://docs.cloud.google.com/resource-manager/docs/default-access-control>)
- [Google Cloud · Owner granted to each project creator](<https://docs.cloud.google.com/iam/docs/allow-policies>)
- [Google Cloud · Project Creator permissions](<https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager>)

</details>

<a name="gcp-1-2"></a>

## Editor grant limits

**Default on** · New orgs from May 3, 2024 · Checked 2026-12-23 · `gcp-1-2`

**Default set by** organization age and the policy in force when the service account was created

**What happens by default?** Organizations created from May 3, 2024 start with automatic Editor grants blocked for default service accounts.

**What carries over after a change?** The automatic grant restriction leaves existing Editor assignments and separately authorized manual grants in place.

**What remains when access ends?** After removing Editor, check inherited and narrower grants before concluding the service account lost access.

**What should I verify?** Check existing project-level Editor bindings for default service accounts, including projects in older organizations.

<details><summary>Sources</summary>

- [Google Cloud · security baseline](<https://docs.cloud.google.com/resource-manager/docs/manage-baseline-constraints>)
- [IAM · service account types](<https://docs.cloud.google.com/iam/docs/service-account-types>)
- [Google Cloud · Inherited roles](<https://docs.cloud.google.com/iam/docs/manage-access-other-resources>)

</details>

<a name="gcp-10-1"></a>

## Domain restrictions

**Check setup** · Prior grants can remain · Checked 2026-12-23 · `gcp-10-1`

**Default set by** organization creation date and the sharing policy when IAM grants change

**What happens by default?** Organizations created from May 3, 2024 restrict new IAM grants by domain by default. Google checks a group’s domain without checking every member’s domain.

**What carries over after a change?** Applying domain restrictions leaves pre-existing external grants intact. Review groups created before the policy changed.

**What remains when access ends?** Removing a group member can take hours to propagate, especially through nested groups. Verify effective access afterward.

**What should I verify?** Review external IAM grants and external members of groups with access, especially in older organizations.

<details><summary>Sources</summary>

- [Google Cloud · domain restrictions](<https://docs.cloud.google.com/organization-policy/domain-restricted-sharing>)
- [Google Cloud · IAM propagation](<https://docs.cloud.google.com/iam/docs/access-change-propagation>)
- [Google Cloud · Organization creation date and baseline policies](<https://docs.cloud.google.com/resource-manager/docs/manage-baseline-constraints>)

</details>

<a name="gcp-8-1"></a>

## Storage recovery

**Check setup** · 7 days unless changed · Checked 2026-12-23 · `gcp-8-1`

**Default set by** the bucket’s soft-delete duration when data is deleted

**What happens by default?** Supported new Cloud Storage buckets default to seven days of soft-delete protection. The effective duration can be changed or protection disabled.

**What carries over after a change?** Soft-delete changes apply to later deletions. Previously deleted objects retain the deadline set when they were deleted.

**What remains when access ends?** If the project is removed, recovery depends on the shorter of the project recovery window and bucket retention.

**What should I verify?** Test restoration of critical objects and verify independent recovery arrangements if the project becomes unavailable.

<details><summary>Sources</summary>

- [Google Cloud · Soft-delete changes](<https://docs.cloud.google.com/storage/docs/soft-delete>)
- [Cloud Storage launch](<https://cloud.google.com/resources/storage/soft-delete-announce>)

</details>

<a name="gcp-6-2"></a>

## Bucket access

**By setup** · Older ACLs can persist · Checked 2026-12-23 · `gcp-6-2`

**Default set by** how the bucket was created, its access mode and inherited policy

**What happens by default?** The console defaults public access prevention on. The JSON API defaults to inherited policy. Organizations created from May 3, 2024 also require uniform bucket-level access by default.

**What carries over after a change?** Public access prevention covers existing buckets too. Requiring uniform access leaves older fine-grained buckets using IAM and object access control lists (ACLs) in parallel.

**What remains when access ends?** An object ACL can still grant access after IAM removal. Lifting public access prevention can reactivate old public grants.

**What should I verify?** Check public access prevention and uniform access separately. Review older object grants and signed URLs, which public access prevention does not block.

<details><summary>Sources</summary>

- [Google Cloud · Public grants and caches](<https://docs.cloud.google.com/storage/docs/public-access-prevention>)
- [Google Cloud · Cloud Storage release notes](<https://docs.cloud.google.com/storage/docs/release-notes>)
- [Google Cloud · JSON API bucket defaults](<https://docs.cloud.google.com/storage/docs/json_api/v1/buckets>)
- [Google Cloud · Policies for new and existing buckets](<https://docs.cloud.google.com/storage/docs/org-policy-constraints>)
- [Google Cloud · Uniform access and object ACLs](<https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access>)
- [Google Cloud · Organization creation date and baseline policies](<https://docs.cloud.google.com/resource-manager/docs/manage-baseline-constraints>)

</details>

<a name="gcp-2-1"></a>

## Default VPC

**Default on** · Broad remote access rules · Checked 2026-12-23 · `gcp-2-1`

**Default set by** the organization policy in force when the project was created

**What happens by default?** Unless organization policy prevents it, a new project gets a default VPC. Its firewall rules allow SSH and Remote Desktop from any IPv4 source.

**What carries over after a change?** Suppressing automatic network creation affects future projects. Older projects require a separate review of networks and firewall rules.

**What remains when access ends?** Removing an administrator leaves network rules to review. Retire obsolete source ranges and check which workloads remain reachable.

**What should I verify?** Identify workloads with a reachable network path. Check public addresses, effective firewall rules and which users can authenticate.

<details><summary>Sources</summary>

- [Google](<https://docs.cloud.google.com/architecture/blueprints/security-foundations/preventative-controls>)
- [Google Cloud · default networks](<https://docs.cloud.google.com/vpc/docs/vpc>)
- [Google Cloud · Network creation](<https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints>)
- [Google Cloud · Default firewall rules](<https://cloud.google.com/firewall/docs/firewalls>)
- [Google Cloud · New project networks](<https://cloud.google.com/vpc/docs/vpc>)

</details>

<a name="gcp-12-1"></a>

## VM sign-in

**OS Login off** · Keys can outlast users · Checked 2026-12-23 · `gcp-12-1`

**Default set by** the effective OS Login policy and project or VM settings on Linux

**What happens by default?** On supported Linux VMs, OS Login starts off. Compute Engine accepts SSH keys from VM metadata and, by default, project-wide keys.

**What carries over after a change?** Enabling OS Login on a supported VM stops it accepting metadata keys for new connections. Check for VM settings that override the project.

**What remains when access ends?** Suspending or deleting a user leaves their unexpired metadata keys usable. With OS Login, suspension blocks new sign-ins through that identity.

**What should I verify?** Compare the effective sign-in method on older and new VMs. Review both project-wide and instance keys for former users.

<details><summary>Sources</summary>

- [Google Cloud · Metadata keys and suspended users](<https://docs.cloud.google.com/compute/docs/connect/ssh-best-practices/login-access>)
- [Google Cloud · Project and instance SSH keys](<https://docs.cloud.google.com/compute/docs/connect/add-ssh-keys>)
- [Google Cloud · Enabling OS Login](<https://docs.cloud.google.com/compute/docs/oslogin/set-up-oslogin>)

</details>

<a name="gcp-3-1"></a>

## Admin Activity

**Enforced** · Always written · Checked 2026-12-23 · `gcp-3-1`

**Default set by** the audit log category · Admin Activity is mandatory for all projects

**What happens by default?** Google Cloud always records administrative changes. Customers cannot disable this audit log category.

**What carries over after a change?** Additional routing leaves the original Admin Activity entries in the source project’s required log bucket for 400 days.

**What remains when access ends?** When removing a log reader, check their permissions on both the original bucket and routed copies.

**What should I verify?** Distinguish administrative changes from operations that read or write user data.

<details><summary>Sources</summary>

- [Google Cloud · Required logging](<https://docs.cloud.google.com/logging/docs/audit>)
- [Google Cloud · Log retention](<https://docs.cloud.google.com/logging/quotas>)

</details>

<a name="gcp-4-1"></a>

## Data Access

**Default off** · Except BigQuery · Checked 2026-12-23 · `gcp-4-1`

**Default set by** the service, inherited audit settings and exemptions

**What happens by default?** Most services require explicit enablement of Data Access logs. BigQuery is the documented exception.

**What carries over after a change?** Broader audit settings and exemptions carry into child projects. A project cannot undo an inherited exemption.

**What remains when access ends?** When a service account is retired, remove obsolete logging exemptions and verify collection for its replacement.

**What should I verify?** Check coverage, cost and exemptions. Publicly accessible resources can leave anonymous reads unlogged even when Data Access logging is enabled.

<details><summary>Sources</summary>

- [Google Cloud · Public access and audit log coverage](<https://docs.cloud.google.com/logging/docs/audit>)
- [Google Cloud · Audit configuration](<https://docs.cloud.google.com/logging/docs/audit/configure-data-access>)

</details>
