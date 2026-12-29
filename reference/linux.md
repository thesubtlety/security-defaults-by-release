# Ubuntu security defaults

[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/linux.json)

Ubuntu Desktop, Ubuntu Server and prebuilt cloud images can start with different access and recovery settings. Docker and LXD entries apply to hosts running those services. The early update markers distinguish general guidance from explicit Desktop and Server coverage.

Generated from the platform data. Search the offline timeline by card ID for release history.

<a name="linux-5-1"></a>

## SSH access

**Check setup** · Installer vs. cloud keys · Checked 2026-12-23 · `linux-5-1`

**Applies to** Server autoinstall · cloud images and existing SSH policy differ

**What happens by default?** Ubuntu Server autoinstall leaves OpenSSH server installation optional. If selected, password sign-in defaults to allowed when no authorized keys are supplied and disabled when keys are supplied.

**What carries over after a change?** Cloud-init can import keys from deployment metadata. Changing a template leaves previously installed keys in place.

**What remains when access ends?** Locking a password can leave SSH keys usable. Deleting an EC2 key pair leaves public keys already installed on instances.

**What should I verify?** Compare deployed keys with approved users. Check who controls metadata, remove retired keys from each host and end old sessions.

<details><summary>Sources</summary>

- [Canonical autoinstall](<https://canonical-subiquity.readthedocs-hosted.com/en/latest/reference/autoinstall-reference.html#ssh>)
- [Canonical · Locking accounts and SSH access](<https://ubuntu.com/server/docs/how-to/security/user-management/>)
- [Cloud-init key handling](<https://docs.cloud-init.io/en/latest/reference/modules.html#ssh>)
- [Ubuntu image provisioning](<https://documentation.ubuntu.com/vmware/vmware-how-to/configure-your-vm/>)
- [AWS · Deleting EC2 key pairs](<https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/delete-key-pair.html>)

</details>

<a name="linux-12-0"></a>

## Offline sign-in

**If cached** · No offline expiry by default · Checked 2026-12-23 · `linux-12-0`

**Applies to** Ubuntu systems joined to Active Directory with SSSD · Password sign-in

**What happens by default?** SSSD leaves password caching off by default. Ubuntu’s documented Active Directory enrollment with realmd turns it on. Offline password sign-in then has no default time limit.

**What carries over after a change?** Compare existing domain joins with newly enrolled machines. Check the offline sign-in limit measured from the last successful online login.

**What remains when access ends?** A previously signed-in user may still enter an offline machine after their directory account is disabled.

**What should I verify?** Test a previously enrolled account with the directory unavailable. Check local access again after reconnection and account disablement.

<details><summary>Sources</summary>

- [Ubuntu · Active Directory enrollment with realmd](<https://ubuntu.com/server/docs/how-to/sssd/with-active-directory/>)
- [Ubuntu · SSSD credential caching and offline expiry](<https://manpages.ubuntu.com/manpages/noble/man5/sssd.conf.5.html>)

</details>

<a name="linux-10-2"></a>

## Admin privileges

**Admin rights** · Cloud sudo without prompt · Checked 2026-12-23 · `linux-10-2`

**Applies to** Standard installations and cloud images · Providers can override cloud-init defaults

**What happens by default?** The installer locks the root password and gives the first user full sudo rights. The standard Ubuntu cloud-init template grants its default user passwordless sudo.

**What carries over after a change?** Rebuilding a template leaves local grants on running instances intact. Older hosts can still grant sudo through the admin group.

**What remains when access ends?** End existing privileged shells when withdrawing sudo access and review jobs the user installed as root.

**What should I verify?** Identify who can sign in to the default cloud account and which users or automation can run privileged commands without a password.

<details><summary>Sources</summary>

- [Ubuntu · User management](<https://ubuntu.com/os/docs/latest/how-to/security/user-management/>)
- [Canonical · Cloud-init default account](<https://github.com/canonical/cloud-init/blob/main/config/cloud.cfg.tmpl>)

</details>

<a name="linux-8-1"></a>

## Container admins

**Check setup** · Docker and LXD groups · Checked 2026-12-23 · `linux-8-1`

**Applies to** Hosts running LXD or a rootful Docker Engine · Rootless Docker has a different privilege model

**What happens by default?** Membership in the docker group grants root-level access to a standard rootful Docker host. Control of the local LXD socket likewise confers host-level privileges.

**What carries over after a change?** Ubuntu Server 24.04 installs LXD on first use on fresh systems. Check upgrades for existing daemons and inherited group access.

**What remains when access ends?** Close old sessions and check for jobs, mounts or containers created while the operator had host access.

**What should I verify?** Review local group members and automation with access to either management socket as host administrators.

<details><summary>Sources</summary>

- [LXD local access](<https://canonical.com/lxd/docs/v5.21/explanation/security/>)
- [Docker · Local group privileges](<https://docs.docker.com/engine/install/linux-postinstall/>)
- [Ubuntu · 24.04 LTS release notes](<https://documentation.ubuntu.com/release-notes/24.04/>)

</details>

<a name="linux-1-1"></a>

## Host firewall

**Default off** · Docker can bypass UFW · Checked 2026-12-23 · `linux-1-1`

**Applies to** Ubuntu host firewall · Docker publishing applies only where Docker Engine is installed

**What happens by default?** Ubuntu’s host firewall (UFW) starts inactive. Docker publishes ports on all host addresses by default when no address is specified. Published traffic can bypass UFW even when it is on.

**What carries over after a change?** When enabling UFW on an existing host, review ports already published by running containers and any separate cloud firewall.

**What remains when access ends?** Removing an operator’s login leaves their published services and firewall rules in place.

**What should I verify?** Compare published host addresses with intended access. Test reachability from outside the host, including over IPv6 where available.

<details><summary>Sources</summary>

- [Ubuntu 26.04 overview](<https://ubuntu.com/server/docs/reference/security-architecture/>)
- [Ubuntu FAQ](<https://wiki.ubuntu.com/Security/FAQ>)
- [Docker · Interaction with UFW](<https://docs.docker.com/engine/network/packet-filtering-firewalls/>)
- [Docker · Default port publishing](<https://docs.docker.com/engine/network/port-publishing/>)

</details>

<a name="linux-4-0"></a>

## No open ports

**Default on** · Fresh installs · exceptions · Checked 2026-12-23 · `linux-4-0`

**Applies to** Fresh installations · added services and custom images can differ

**What happens by default?** Fresh Ubuntu installations normally have no network services listening for outside connections, with documented exceptions. Installing additional software can open ports.

**What carries over after a change?** A rebuilt host may restore network services from an older image or provisioning script after initial installation.

**What remains when access ends?** After an owner leaves, identify services that still start automatically and close any unneeded listeners.

**What should I verify?** Review added packages and services. Each can change which ports accept connections.

<details><summary>Sources</summary>

- [Ubuntu 26.04 overview](<https://ubuntu.com/server/docs/reference/security-architecture/>)
- [Ubuntu · No open ports policy](<https://documentation.ubuntu.com/security/security-features/network/open-ports/>)

</details>

<a name="linux-6-1"></a>

## Security updates

**Default on** · Services may restart · Checked 2026-12-23 · `linux-6-1`

**Applies to** Standard installations · custom images and upgrades may differ

**What happens by default?** Standard installs apply eligible security updates daily. On Ubuntu Server 24.04, eligible services restart automatically during package updates. Full system reboots remain off by default.

**What carries over after a change?** Check existing service restart exclusions after upgrading. Third-party repositories still need separate update rules.

**What remains when access ends?** When retiring an external patch service, confirm the host can still fetch updates without its credentials.

**What should I verify?** Check recent updates and service restarts. Compare the running kernel with the installed one on hosts awaiting a reboot.

<details><summary>Sources</summary>

- [Ubuntu automatic updates](<https://ubuntu.com/server/docs/how-to/software/automatic-updates/>)
- [Ubuntu · Security defaults by release](<https://documentation.ubuntu.com/security/security-features/security-features-overview/>)
- [Ubuntu · Service restarts in 24.04](<https://discourse.ubuntu.com/t/needrestart-changes-in-ubuntu-24-04-service-restarts/44671>)
- [Ubuntu · Unattended updates and reboots](<https://ubuntu.com/os/docs/latest/how-to/software/updates/automatic-updates/>)

</details>

<a name="linux-11-1"></a>

## Package coverage

**Conditional** · Repository and support · Checked 2026-12-23 · `linux-11-1`

**Applies to** Ubuntu LTS · package origin and subscription matter

**What happens by default?** Standard LTS maintenance covers Main for five years and offers best-effort fixes for Universe. Ubuntu Pro’s Expanded Security Maintenance covers Main and Universe for ten years in total.

**What carries over after a change?** A release upgrade changes the maintenance window. Reassess packages carried over from the previous release.

**What remains when access ends?** When a Pro entitlement ends, identify installed packages that relied on it for ongoing security fixes.

**What should I verify?** Compare installed packages with the release support window and active maintenance services.

<details><summary>Sources</summary>

- [Ubuntu · Release cycle](<https://ubuntu.com/about/release-cycle>)
- [Ubuntu · Expanded security maintenance](<https://ubuntu.com/pro-client/docs/en/v30/explanations/about_esm/>)

</details>

<a name="linux-9-1"></a>

## Package sources

**Check setup** · Publisher trust · Checked 2026-12-23 · `linux-9-1`

**Applies to** Third-party APT archives · inspect inherited trust

**What happens by default?** A valid signature identifies an APT publisher. It gives no isolation between that publisher’s packages and the rest of the system. Third-party software can affect other applications and the host.

**What carries over after a change?** A release upgrade can disable third-party archives while leaving their installed packages without that update source.

**What remains when access ends?** Removing a repository and its signing key leaves the vendor’s installed software on the machine.

**What should I verify?** Review which vendors supply packages, who approves new sources and whether each source still has an active maintainer.

<details><summary>Sources</summary>

- [Ubuntu repository trust](<https://ubuntu.com/server/docs/explanation/software/third-party-repository-usage/>)
- [Canonical · Third-party archives during upgrades](<https://ubuntu.com/os/docs/latest/how-to/system-management/releases-and-support/upgrade-ubuntu-desktop/>)

</details>

<a name="linux-2-1"></a>

## Disk encryption

**Default off** · Opt in during setup · Checked 2026-12-23 · `linux-2-1`

**Applies to** Standard Ubuntu installer · TPM-backed option on compatible Ubuntu Desktop systems

**What happens by default?** Disk encryption is optional. Ubuntu Desktop offers hardware-backed full-disk encryption on supported systems. The installer shows the recovery key after setup.

**What carries over after a change?** Upgrading to 26.04 LTS leaves older disks as they were. TPM-backed encryption requires selection during installation.

**What remains when access ends?** Deleting a user account leaves copies of the recovery key in circulation. Replace a key known to a former custodian.

**What should I verify?** Check encrypted volumes and recovery key custody. A signed-in user can replace a lost key for hardware-backed encryption but cannot redisplay the original.

<details><summary>Sources</summary>

- [Ubuntu 26.04 overview](<https://ubuntu.com/server/docs/reference/security-architecture/>)
- [Ubuntu · Hardware-backed encryption at installation](<https://ubuntu.com/os/docs/latest/how-to/installation/disk-encryption/encrypt-your-disk-with-tpm/>)
- [Ubuntu · Recovery key replacement](<https://ubuntu.com/os/docs/latest/how-to/installation/disk-encryption/configure-hardware-backed-disk-encryption/>)
- [Canonical · Ubuntu 26.04 LTS security changes](<https://ubuntu.com/blog/ubuntu-26-04-lts-security-updates>)

</details>

<a name="linux-7-1"></a>

## Backup recovery

**Check setup** · Restore without the host · Checked 2026-12-23 · `linux-7-1`

**Applies to** Ubuntu Server · Host files, applications and attached volumes

**What happens by default?** An independent backup requires setup. Local copies and LXD snapshots in the same storage pool can disappear with the original data.

**What carries over after a change?** After a move, check that earlier backups still open and that new backup jobs include the destination storage.

**What remains when access ends?** A former operator may still have backup credentials or decryption keys. Verify another custodian can restore the data.

**What should I verify?** Restore a sample application on a clean host using an independent backup. Include the database, configuration and attached volumes.

<details><summary>Sources</summary>

- [Ubuntu Server · Independent backup and recovery](<https://ubuntu.com/server/docs/how-to/backups/>)
- [Ubuntu restore testing](<https://ubuntu.com/server/docs/reference/backups/>)
- [LXD backup limits](<https://canonical.com/lxd/docs/latest/howto/instances_backup/>)

</details>

<a name="linux-0-1"></a>

## AppArmor

**Default on** · Per profile · Checked 2026-12-23 · `linux-0-1`

**Applies to** Standard installations · protection varies by profile

**What happens by default?** AppArmor limits what a program can access according to its profile.

**What carries over after a change?** When an update moves an executable, confirm the process still runs under the intended profile.

**What remains when access ends?** After restricting file access, locate earlier exports and check who can still read those copies.

**What should I verify?** Check that the application has a loaded profile in enforcement mode. System-wide availability alone cannot establish coverage.

<details><summary>Sources</summary>

- [Ubuntu 26.04 overview](<https://ubuntu.com/server/docs/reference/security-architecture/>)

</details>

<a name="linux-3-2"></a>

## User namespaces

**Default on** · Restricted since 24.04 · Checked 2026-12-23 · `linux-3-2`

**Applies to** Ubuntu 24.04 LTS and later · check custom kernels

**What happens by default?** AppArmor restricts capabilities in new user namespaces for unprivileged, unconfined programs. Application profiles can permit broader use.

**What carries over after a change?** After a kernel or profile upgrade, test a new process under each previously granted namespace exception.

**What remains when access ends?** When withdrawing an exception, restart affected workloads and confirm newly launched processes receive the intended restrictions.

**What should I verify?** Verify the running kernel, loaded profiles and exceptions for applications that use namespaces.

<details><summary>Sources</summary>

- [Ubuntu · 24.04 release notes](<https://documentation.ubuntu.com/release-notes/24.04/>)
- [Ubuntu · Security defaults by release](<https://documentation.ubuntu.com/security/security-features/security-features-overview/>)
- [Ubuntu · AppArmor restrictions](<https://documentation.ubuntu.com/security/security-features/privilege-restriction/apparmor/>)

</details>
