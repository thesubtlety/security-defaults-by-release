# AWS security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/aws.json)

Check how each organization and account was created. An invited account can keep its previous access paths. Regional EC2 settings, account controls and the creation date of an S3 bucket or object can all lead to different results.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="aws-6-1"></a>

## Workload identity

**No expiry** · IAM user keys · Checked 2026-12-23 · `aws-6-1`

**Default set by** credential type · IAM user key or temporary role session

**What happens by default?** IAM user access keys have no built-in expiry. Moving a workload to temporary role credentials leaves old keys untouched.

**What carries over after a change?** Creating a replacement key leaves the original active until someone deactivates or deletes it.

**What remains when access ends?** Disable the retired key and review role sessions previously issued to the workload.

**What should I verify?** Identify keys still used by applications and build systems, then verify ownership, scope and whether temporary access can replace them.

<details><summary>Sources</summary>

- [AWS access keys](<https://docs.aws.amazon.com/IAM/latest/UserGuide/securing_access-keys.html>)
- [AWS IAM guidance](<https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html>)
- [AWS · Key rotation](<https://docs.aws.amazon.com/IAM/latest/UserGuide/id-credentials-access-keys-update.html>)
- [AWS · Active role sessions](<https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html>)

</details>

<a name="aws-12-3"></a>

## EC2 metadata

**Check setup** · Launch settings and Region · Checked 2026-12-23 · `aws-12-3`

**Default set by** launch settings, regional account policy and the EC2 image

**What happens by default?** EC2 supplies temporary role credentials through instance metadata. Launch options, regional defaults and the machine image determine whether IMDSv2 is required.

**What carries over after a change?** Regional enforcement can reject a new launch while an older running instance still accepts IMDSv1.

**What remains when access ends?** After removing an instance role, check the remaining lifetime of credentials the workload already received.

**What should I verify?** Check the actual token requirement on existing instances, including older images. Compare launch templates with each Region’s enforcement and review attached roles.

<details><summary>Sources</summary>

- [AWS · instance metadata precedence](<https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html>)
- [AWS · regional defaults and enforcement](<https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html>)
- [AWS · role credentials on EC2](<https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-metadata-security-credentials.html>)
- [AWS · Active role sessions](<https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html>)

</details>

<a name="aws-9-1"></a>

## Cross-account roles

**By origin** · Created vs. invited · Checked 2026-12-23 · `aws-9-1`

**Default set by** how the account joined the organization and whom its roles trust

**What happens by default?** New members created through AWS Organizations get an admin role that trusts the management account. Invited members and AWS Settings project accounts do not receive it automatically.

**What carries over after a change?** Leaving the organization keeps the role in place. A former management account or vendor may still have access.

**What remains when access ends?** Remove obsolete trust to stop new sessions. Revoke existing role sessions separately if access must end immediately.

**What should I verify?** Review OrganizationAccountAccessRole, custom admin roles and partner roles. Check who can assume each one and whether vendor trust is limited to your customer account.

<details><summary>Sources</summary>

- [AWS third-party access](<https://docs.aws.amazon.com/wellarchitected/latest/framework/sec03-bp05.html>)
- [Reviewing external access](<https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings.html>)
- [AWS · Active role sessions](<https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html>)
- [AWS · Created, invited and project accounts](<https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access-cross-account-role.html>)
- [AWS · Roles retained after leaving an organization](<https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_leave-as-member.html>)

</details>

<a name="aws-11-1"></a>

## Service controls

**By origin** · Creation date and method · Checked 2026-12-23 · `aws-11-1`

**Default set by** when and how the organization was created, plus inherited policies

**What happens by default?** FullAWSAccess imposes no limits. Organizations created in the console after July 10, 2026 also get a service control policy (SCP) blocking members from leaving or closing their accounts.

**What carries over after a change?** Older organizations and those created by API, CLI, SDK or CloudFormation need a separate policy. Moving a member changes its inherited restrictions.

**What remains when access ends?** Lifting a restriction can restore access through existing IAM grants. Management account identities and service-linked roles are exempt from SCPs.

**What should I verify?** Check the policies attached to the root and the member’s full parent chain. Include delegated administrators in the review.

<details><summary>Sources</summary>

- [AWS · SCP effects](<https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html>)
- [AWS · Default controls for console-created organizations](<https://docs.aws.amazon.com/organizations/latest/userguide/orgs_security_default_controls.html>)

</details>

<a name="aws-7-2"></a>

## Sign-in MFA

**Check setup** · Root vs. other sign-ins · Checked 2026-12-23 · `aws-7-2`

**Default set by** identity type and whether the account was created in or invited to AWS Organizations

**What happens by default?** When root sign-in is available, its MFA requirement covers only the root user. IAM users have separate settings, and federated sign-ins rely on the identity provider.

**What carries over after a change?** New member accounts created through AWS Organizations start without root credentials. Invited or older accounts can retain theirs.

**What remains when access ends?** After a privileged departure, review who controls root recovery and which delegated administrators can perform privileged tasks.

**What should I verify?** Check which member accounts retain root credentials and who can recover access. Verify MFA for ordinary and privileged identities, including local IAM users.

<details><summary>Sources</summary>

- [AWS MFA scope](<https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html>)
- [AWS IAM guidance](<https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html>)
- [AWS · Root access to member accounts](<https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html>)
- [AWS · Centralized root access](<https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-enable-root-access.html>)

</details>

<a name="aws-13-1"></a>

## Identity Center

**One hour** · Existing sessions persist · Checked 2026-12-23 · `aws-13-1`

**Default set by** the permission set used to start the AWS account session

**What happens by default?** New IAM Identity Center permission sets default to one-hour role sessions. Administrators can extend them to 12 hours.

**What carries over after a change?** Each role session keeps the lifetime it received at sign-in. A shorter duration applies to future sessions.

**What remains when access ends?** Removing assignments and ending portal access can leave existing console and CLI role sessions usable until they expire.

**What should I verify?** Check direct and group assignments and the longest session duration. For urgent offboarding, verify that active role sessions are denied access too.

<details><summary>Sources</summary>

- [AWS · Permission set session length](<https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosessionduration.html>)
- [AWS · Portal and account sessions](<https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html>)
- [AWS · Revoking workforce access](<https://docs.aws.amazon.com/singlesignon/latest/userguide/revoke-user-permissions.html>)

</details>

<a name="aws-10-1"></a>

## Backup isolation

**Check setup** · Separate restore access · Checked 2026-12-23 · `aws-10-1`

**Default set by** the backup plan, destination vault and cross-account restore permissions

**What happens by default?** A logically air-gapped vault protects recovery points sent to it. Restoring from another account requires separate authorization and can also require access to a customer-managed encryption key.

**What carries over after a change?** When vaults or keys change, identify the encryption key protecting each older recovery point.

**What remains when access ends?** Before retiring a key or role, confirm a separate recovery identity can restore the oldest required copy.

**What should I verify?** Test a recovery without the production administrator account. Confirm access to the backup and any required keys.

<details><summary>Sources</summary>

- [Vault isolation and recovery](<https://docs.aws.amazon.com/aws-backup/latest/devguide/logicallyairgappedvault.html>)
- [AWS · Backup copy encryption](<https://docs.aws.amazon.com/aws-backup/latest/devguide/encryption.html>)

</details>

<a name="aws-14-2"></a>

## AMI sharing

**By history** · Public AMIs can remain · Checked 2026-12-23 · `aws-14-2`

**Default set by** account sharing history and the effective policy in each Region

**What happens by default?** New accounts block public AMI sharing. Existing accounts with a public AMI on or after July 15, 2023 defaulted to allowing it, even if the image later became private.

**What carries over after a change?** The block stops new public shares. Images already public stay public until their permissions change.

**What remains when access ends?** Removing a publisher’s access leaves existing image permissions intact. Withdraw public and account-specific sharing separately.

**What should I verify?** Compare the regional block with the list of public AMIs and named accounts allowed to use each image.

<details><summary>Sources</summary>

- [AWS · AMI public sharing and account history](<https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-public-access-to-amis.html>)
- [AWS · EC2 release history](<https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/DocumentHistory.html>)
- [AWS · Sharing with specific accounts](<https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html>)

</details>

<a name="aws-8-1"></a>

## S3 versioning

**Default off** · New buckets · Checked 2026-12-23 · `aws-8-1`

**Default set by** the versioning state of each general purpose bucket

**What happens by default?** S3 Versioning starts off for general purpose buckets. Without version history or a separate backup, overwriting an object can destroy the only copy.

**What carries over after a change?** Enabling versioning preserves existing objects unchanged. It cannot recover content overwritten before activation.

**What remains when access ends?** After removing a storage administrator, check who can still change lifecycle rules or permanently delete versions.

**What should I verify?** Test an object restore and check how long lifecycle rules retain old versions. Review who can permanently delete them.

<details><summary>Sources</summary>

- [S3 Versioning defaults](<https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html>)
- [AWS ransomware guidance](<https://aws.amazon.com/blogs/security/anatomy-of-a-ransomware-event-targeting-data-in-amazon-s3/>)
- [AWS · Existing versions](<https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html>)

</details>

<a name="aws-0-2"></a>

## S3 public access

**Default on** · New buckets since Apr 2023 · Checked 2026-12-23 · `aws-0-2`

**Default set by** bucket creation date and stricter account or organization controls

**What happens by default?** By April 27, 2023, Block Public Access was on for new buckets across all creation methods. Older buckets kept their settings, subject to stricter account or organization controls.

**What carries over after a change?** Stricter public access settings can block older grants without rewriting the underlying bucket policy or ACLs.

**What remains when access ends?** Before relaxing an account-wide block, remove public grants that could expose the bucket again.

**What should I verify?** Check effective public access across the bucket, access points and parent account.

<details><summary>Sources</summary>

- [AWS · Public access policy effects](<https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html>)
- [AWS](<https://aws.amazon.com/blogs/aws/heads-up-amazon-s3-security-changes-are-coming-in-april-of-2023/>)

</details>

<a name="aws-1-2"></a>

## S3 ACLs

**Default off** · New buckets since Apr 2023 · Checked 2026-12-23 · `aws-1-2`

**Default set by** the bucket’s creation date and Object Ownership setting

**What happens by default?** Since the April 2023 rollout, new general purpose buckets use Bucket owner enforced by default. Object ACLs are disabled. Older buckets can still honor them.

**What carries over after a change?** Disabling ACLs stops S3 from evaluating them. Re-enabling ACLs restores earlier bucket and object grants.

**What remains when access ends?** When a partner leaves, check old object grants as well as current bucket policies.

**What should I verify?** Check Object Ownership on older buckets and review grants where ACLs still apply.

<details><summary>Sources</summary>

- [AWS · Restoring old ACLs](<https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html>)
- [AWS](<https://aws.amazon.com/blogs/aws/heads-up-amazon-s3-security-changes-are-coming-in-april-of-2023/>)

</details>

<a name="aws-2-1"></a>

## S3 encryption

**Default on** · New uploads, all buckets · Checked 2026-12-23 · `aws-2-1`

**Default set by** when each object version was written, regardless of bucket age

**What happens by default?** S3 automatically encrypts new uploads to all buckets. Objects written before January 5, 2023 can still be unencrypted.

**What carries over after a change?** Changing the bucket default covers new writes. Check older object versions individually when migrating encryption keys.

**What remains when access ends?** Before retiring a customer-managed key, identify retained versions and recovery copies that still depend on it.

**What should I verify?** Use S3 Inventory to check the encryption status of objects written before January 5, 2023.

<details><summary>Sources</summary>

- [AWS](<https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-encryption-faq.html>)

</details>

<a name="aws-5-0"></a>

## VPC security group

**Allowed** · Same-group peers · Checked 2026-12-23 · `aws-5-0`

**Default set by** the rules on the VPC’s default security group and which resources use it

**What happens by default?** The default security group permits inbound traffic on all ports from other members of the same group. It also permits all outbound IPv4 traffic and, where configured, IPv6. Network routing and other controls still apply.

**What carries over after a change?** Editing the default group changes the rules for attached workloads. Test new connections separately from established ones.

**What remains when access ends?** Removing an allow rule can leave tracked connections open until they time out.

**What should I verify?** Check membership and egress against workload needs. The inbound rule alone does not allow arbitrary internet sources.

<details><summary>Sources</summary>

- [AWS](<https://docs.aws.amazon.com/vpc/latest/userguide/default-security-group.html>)
- [AWS · Connection tracking](<https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html>)

</details>

<a name="aws-3-3"></a>

## CloudTrail history

**Default on** · 90 days per Region · Checked 2026-12-23 · `aws-3-3`

**Default set by** event type, AWS account and Region

**What happens by default?** Each account gets 90 days of management events per Region. Event history has no organization-wide view and excludes data events.

**What carries over after a change?** Creating a trail starts delivery going forward. Preserve earlier regional history before the rolling window closes.

**What remains when access ends?** Deleting the trail leaves delivered files in S3. Review access to the destination bucket separately.

**What should I verify?** Confirm an organization trail covers the intended accounts and Regions and delivers to storage with adequate retention.

<details><summary>Sources</summary>

- [CloudTrail · history limits](<https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html>)
- [AWS · Trail deletion](<https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-delete-trails-console.html>)

</details>

<a name="aws-4-1"></a>

## CloudTrail data

**Default off** · Opt-in per data source · Checked 2026-12-23 · `aws-4-1`

**Default set by** the data events selected for each CloudTrail trail

**What happens by default?** The default configuration omits resource-level data events such as S3 object operations.

**What carries over after a change?** Adding a resource to an event selector cannot reconstruct previously unrecorded object operations.

**What remains when access ends?** After narrowing collection, inspect retention and reader access for data events already delivered to storage.

**What should I verify?** Review event selectors for the resources that need an audit trail. Additional charges can apply.

<details><summary>Sources</summary>

- [AWS](<https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html>)
- [AWS · Trail deletion](<https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-delete-trails-console.html>)

</details>
