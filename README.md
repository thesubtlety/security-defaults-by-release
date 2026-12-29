# Security defaults by release

Check which security controls are on by default. Compare releases to see when a setting changed and which systems keep the old setting.

![Google Cloud timeline showing service account key limits, sign-in requirements and current defaults](docs/timeline.png)

## Use the timeline

Use Python 3.10 or later. The timeline works offline.

1. Run `python3 build.py` in the project directory. On Windows, use `py -3 build.py`.
2. Open `dist/security-defaults.html` in a browser.
3. Select a platform.
4. Select a milestone to see what changed. Select **Current** to check the default.

## Platforms

- **Operating systems and browsers** · [macOS](reference/mac.md) · [Windows](reference/win.md) · [Ubuntu](reference/linux.md) · [Chrome](reference/chrome.md)
- **Identity and cloud** · [Active Directory](reference/ad.md) · [AWS](reference/aws.md) · [Azure & Entra](reference/azure.md) · [Google Cloud](reference/gcp.md) · [Okta](reference/okta.md)
- **Collaboration and development** · [Microsoft 365](reference/office.md) · [Google Workspace](reference/workspace.md) · [GitHub](reference/github.md) · [Jira Cloud](reference/jira.md)
- **Device management** · [Jamf Pro](reference/jamf.md) · [Microsoft Intune](reference/intune.md)
- **AI platforms** · [ChatGPT & OpenAI API](reference/openai.md) · [Claude & Anthropic API](reference/anthropic.md)

<details>
<summary>Common questions</summary>

- [Is Credential Guard enabled by default on Windows 11?](reference/win.md#win-1-3)
- [Does Windows 11 24H2 require SMB signing by default?](reference/win.md#win-4-2)
- [Is FileVault enabled by default on macOS?](reference/mac.md#mac-5-1)
- How do [Microsoft Entra security defaults](reference/azure.md#azure-1-3) differ from [Conditional Access](reference/azure.md#azure-10-1)?
- [Does AWS CloudTrail log S3 downloads by default?](reference/aws.md#aws-4-1)
- [When did Amazon S3 start blocking public access by default?](reference/aws.md#aws-0-2)
- [What permissions does `GITHUB_TOKEN` have by default in GitHub Actions?](reference/github.md#github-1-2)
- [Does disabling a Microsoft Entra user revoke existing sessions?](reference/azure.md#azure-session-current)
- [Does ChatGPT train on my data by default?](reference/openai.md#openai-0-3)
- [Does Windows Server 2025 require LDAP signing by default?](reference/ad.md#ad-0-2)

</details>

## Documentation

- [Edit a control or check a source](docs/editing.md)
- [Configure automated reviews](docs/automation.md)
