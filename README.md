# Security defaults by release

Which security controls are on by default, when did that change, and what survives an upgrade? Compare operating systems, identity providers, cloud services and applications by release. Each control covers the default, what carries over, what remains after access ends and how to verify the effective setting.

[Browse platforms](#platforms) · [Open the offline timeline](#offline-timeline) · [Set up GitHub Actions](#set-up-actions)

## Common questions

Follow a question to its current answer and sources. To open the same card in the interactive timeline, paste its ID into search or append `#` and the ID to the timeline URL.

| Question | Timeline ID |
| --- | --- |
| [Is Credential Guard enabled by default on Windows 11?](reference/win.md#win-1-3) | `win-1-3` |
| [Does Windows 11 24H2 require SMB signing by default?](reference/win.md#win-4-2) | `win-4-2` |
| [Is FileVault enabled by default on macOS?](reference/mac.md#mac-5-1) | `mac-5-1` |
| [How do Microsoft Entra security defaults](reference/azure.md#azure-1-3) compare with [Conditional Access](reference/azure.md#azure-10-1)? | `azure-1-3` · `azure-10-1` |
| [Does AWS CloudTrail log S3 downloads by default?](reference/aws.md#aws-4-1) | `aws-4-1` |
| [When did Amazon S3 start blocking public access by default?](reference/aws.md#aws-0-2) | `aws-0-2` |
| [What permissions does GITHUB_TOKEN have by default in GitHub Actions?](reference/github.md#github-1-2) | `github-1-2` |
| [Does disabling a Microsoft Entra user revoke existing sessions?](reference/azure.md#azure-session-current) | `azure-session-current` |
| [Does ChatGPT train on my data by default?](reference/openai.md#openai-0-3) | `openai-0-3` |
| [Does Windows Server 2025 require LDAP signing by default?](reference/ad.md#ad-0-2) | `ad-0-2` |

## Platforms

- **Operating systems and browsers** · [macOS](reference/mac.md) · [Windows](reference/win.md) · [Ubuntu](reference/linux.md) · [Chrome](reference/chrome.md)
- **Identity and cloud** · [Active Directory](reference/ad.md) · [AWS](reference/aws.md) · [Azure & Entra](reference/azure.md) · [Google Cloud](reference/gcp.md) · [Okta](reference/okta.md)
- **Collaboration and development** · [Microsoft 365](reference/office.md) · [Google Workspace](reference/workspace.md) · [GitHub](reference/github.md) · [Jira Cloud](reference/jira.md)
- **Device management** · [Jamf Pro](reference/jamf.md) · [Microsoft Intune](reference/intune.md)
- **AI platforms** · [ChatGPT & OpenAI API](reference/openai.md) · [Claude & Anthropic API](reference/anthropic.md)

## Offline timeline

Run `python3 build.py` from the project directory and open `dist/security-defaults.html` in a browser. The single file works offline. For example, opening `dist/security-defaults.html#win-1-3` selects Credential Guard.

The [platform JSON](data/platforms/) contains the complete timeline, including historical milestones. The [source catalog](data/sources.json) maps citation IDs to their titles and URLs. The Markdown references above are generated from the same data.

Use Python 3.10 or newer. The build has no package dependencies, browser driver, web service or network requests. On Windows, `py -3` can stand in for `python3`.

## Start with one platform

1. Open `data/platforms/aws.json`. Find `aws-11-1` for an example of a Current card. Its answers and references live together, alongside the history of that control.
2. Run `python3 build.py --sources aws` to list the URLs and the cards using each one. Open the relevant vendor pages and verify the affected accounts, timing and exceptions.
3. Edit the affected card. For a dated change, also add a historical entry as described below. Add any new sources to `data/sources.json`.
4. Run the following commands from this directory.

```sh
python3 build.py --check
python3 -m unittest
python3 build.py
python3 build.py --verify
```

The first command validates and renders in memory. The tests exercise the links and a sample change. The build writes the offline HTML and the Markdown references after a successful render. The last command compares both with a fresh build. Commit the updated `reference/` files alongside the JSON.

## Where edits go

| File | What belongs here |
| --- | --- |
| `data/platforms/<key>.json` | One platform’s controls, dates, releases, Current answers, supporting source IDs and background reading |
| `data/sources.json` | One canonical title and HTTPS URL per source, shared across platforms |
| `data/index.json` | Tab order and redirects for retired deep links |
| `ui/` | Page and panel templates, styles, JavaScript, offline SVG icons and text measurement data |
| `reference/<key>.md` | Generated Current answers and citations for readers on GitHub |
| `build.py` | Validation, source inventory and CLI |
| `render.py` and `chart.py` | Cards, navigation, citations and SVG generation |
| `dist/security-defaults.html` | Generated deliverable for the browser |

The platform key is the filename without the extension. Examples include `mac`, `win`, `linux`, `aws`, `azure`, `gcp` and `office`. The index lists all keys. To add a platform, add its data file, list its key in the index and include a matching SVG in `ui/icons/`.

## How to make a change

**Correct a fact.** Edit the relevant answer or milestone in place. Keep its `id` stable. Existing bookmarks and the jumps between history and Current depend on IDs. The order of the controls array sets the row order. IDs do not determine positions.

**Record a new default.** Add a key to `periods` if the date is new. Use `YYYY`, `YYYY-MM` or `YYYY-MM-DD` according to the evidence, with a short `release` and `context`. A phased rollout can have an optional display `label` and use the beginning of the period for sorting. An undated predecessor uses `before`. Put a new history entry in chronological order, point `when` at its period key, and revise the same row’s `current` answers. The compiler calculates the column positions. Multiple rows can share a period. A single row has one milestone per period. Use `until` for an optional band ending at a later period or `current`.

**Add a control.** Use an existing control as a model. Set `name`, `subtitle`, `history` and `current`. An empty history is valid when only today’s behavior is documented. Give each new event a unique permanent ID beginning with the platform key and a hyphen. For example, `aws-example-current` and `aws-example-2025` would be valid IDs. Set `initial` to the card selected when the platform opens. If a genuine consolidation removes an ID, map the old ID to its surviving target in `redirects`.

**Update a source.** Give each source a stable descriptive key. Search for the URL before adding it. If a document moves, edit its URL once in the catalog. If the vendor replaces it with guidance for a different release, keep the historical record and cite the new document separately. A citation normally uses the source key alone. An optional object such as `{"id":"aws-iam-guidance","title":"IAM guidance"}` overrides the link text in one place. Use the platform source list or search all platform files for a key to see its impact.

**Keep the dates honest.** Advance `reviewed` after a platform review. A targeted update can instead set `checked` on the affected Current card to the date its evidence was checked (`YYYY-MM-DD`). Each row uses the later of these dates. The Current column and page header reflect the latest applicable check. The source drawer retains the platform review date. Running the compiler does not advance dates. A document’s update date alone does not establish when a product changed.

## Repeat a review

Run `python3 build.py --reviews` to see upcoming evidence checks and the oldest platform reviews. Follow up with `python3 build.py --sources <key>` and the listed card ID. Both commands work offline. Open the source itself before editing.

- For an announced rollout or deadline, set the Current card’s optional `recheck` to the next month worth investigating, such as `"2027-01"`. This editorial reminder stays visible even when overdue. It never advances the review date or changes the page.
- Check whether enforcement actually started, which deployments retained an exception, and what remains usable through other credentials or existing sessions. Record any confirmed change and remove or reschedule the reminder. Keep the platform date unchanged for a targeted correction.
- Keep a separate row when a change materially affects a distinct access, exposure or recovery boundary. Expand an existing row for changes to its scope. Keep incident context in the source drawer.

## Automated reviews on GitHub

The [review workflow](.github/workflows/review.yml) runs at 06:23 UTC on the third of each month. January, April, July and October replace the monthly pass with a deeper review. The workflow checks all registered platforms unless you select one for a manual run.

### Set up Actions

1. Put the project, including `.github/workflows/review.yml`, on the default branch. Under [Settings → Actions → General](https://github.com/thesubtlety/security-defaults-by-release/settings/actions), allow the GitHub-owned checkout and artifact actions.
2. Open [Actions secrets](https://github.com/thesubtlety/security-defaults-by-release/settings/secrets/actions). Use **New repository secret** twice. Add `EXA_API_KEY` for search and page text, and `OPENROUTER_API_KEY` for [OpenRouter](https://openrouter.ai/keys). Keep credentials out of the repository and ordinary variables.
3. Optionally add `OPENROUTER_MODEL` under [Actions variables](https://github.com/thesubtlety/security-defaults-by-release/settings/variables/actions). It defaults to [`moonshotai/kimi-k3.1-pro`](https://openrouter.ai/moonshotai/kimi-k3.1-pro). To switch all model calls, enter a [model ID](https://openrouter.ai/models) in `provider/model` form with JSON output and enough context for the evidence.
4. Under **Settings → Actions → General → Workflow permissions**, enable **Allow GitHub Actions to create and approve pull requests**. The workflow requests write access only for the verification job. It never approves its own PR.
5. Under [Settings → General → Pull Requests](https://github.com/thesubtlety/security-defaults-by-release/settings), enable **Allow squash merging**. **Allow auto-merge** is optional. If it is unavailable or off, the workflow requests a normal squash merge immediately after verification. If enabled, [GitHub can wait for required checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/automatically-merging-a-pull-request). Both paths respect branch rules. If a normal merge is blocked, the PR stays open and the run reports the failure.

### Preview and publish

1. Open [Actions → Security defaults review](https://github.com/thesubtlety/security-defaults-by-release/actions/workflows/review.yml) and choose **Run workflow**. Select the default branch, `monthly` and platform `mac`. Leave **Open and merge the verified PR** unchecked. A preview uses paid APIs.
2. Inspect the run summary for leads, conflicts, failed reads, selected model, tokens and reported costs. If changes qualify, download the verified HTML from **Artifacts**. With no accepted changes, the verification job is skipped.
3. For an immediate publishing run, rerun with the checkbox selected. Leave the platform blank for all platforms. Scheduled runs already publish qualifying changes automatically.

The workflow validates the proposed JSON, runs the tests, rebuilds the HTML and checks it against the sources. It verifies the base branch before pushing and again before requesting a squash merge of the reviewed commit. Publishing here means merging a data PR. It does not deploy a web server.

For a local research-only run with the two keys in the environment, use `python3 -m research.review --platform mac --mode monthly`.

### Research scope and cost

[research/platforms.json](research/platforms.json) lists search topics, allowed first-party hosts and optional watch pages. Keep the keys in sync with `data/index.json`. Add independent reporting to `watch`. These URLs are read directly through Exa and their sites are searched for recent articles. Examples include [Eclectic Light](https://eclecticlight.co/), its [System Updates chronology](https://eclecticlight.co/system-updates/) and [Thurrott’s Microsoft coverage](https://www.thurrott.com/category/microsoft).

- Each platform gets a recent vendor search, an open research search and a rotating existing citation check. The search windows overlap by using the last 62 days, or 105 days on deeper runs. Deep runs also search without a date filter and compare all four Current answers. An overdue `recheck` takes precedence over new leads.
- For the current 17 platforms, a monthly pass starts with 36 searches and a quarterly pass with 53. Page reads and model calls are additional. Up to two leads per platform get a targeted search and up to five vendor page reads each. The second reviewer runs only on concrete proposals that pass local checks. This is a sampling strategy and can miss unannounced changes.
- A proposed edit needs a matching excerpt from each cited vendor document retrieved fresh through [Exa Contents](https://exa.ai/docs/reference/get-contents). [OpenRouter](https://openrouter.ai/docs/quickstart) routes relevant public page text and timeline entries to the selected model provider. The model has no shell or repository tools. Monthly discovery and drafting request low reasoning effort. Quarterly runs and the separate verification call for every proposal request high effort on the same model, where supported. Only a high-confidence decision qualifies. Public reports without confirmation stay in the Actions summary, outside the timeline. No qualifying changes means no PR.
- The automation may add a new control, amend Current answers and reminders, or add or correct a milestone. It preserves prior IDs, dates of existing milestones and citations. Consolidations, shared source replacements, changes to platform scope and full review dates remain separate editorial tasks.

## Card fields

| Field | Purpose |
| --- | --- |
| `kind`, `note` | Two short lines in the cell, such as “By origin” and “Created vs. invited” |
| `effect` | `gain` for hardening or removal of an exposure, `risk` for a risky starting state, `check` for conditional exposure, `legacy` for an earlier posture, `info` for availability or rollout |
| `scope` | What determines the default or whom a milestone affects. Required for Current. The platform’s `current_label` supplies the label. |
| `what`, `verify` | Documented behavior and how to verify it |
| `change`, `revoke` | Current only. What carries over, and what remains after access ends |
| `sources` | One or more source IDs supporting this card |
| `plans` or `api` | Optional Current variants for AI plans or the separate developer API |

Keep copy as plain text. The renderer escapes it for HTML. The offline checks validate references and structure. Reviewing the vendor evidence and checking whether links still resolve remain separate tasks.

## Example request for Codex

> Read AGENTS.md. Review AWS service controls against current AWS documentation. Compare new console-created organizations with older and API-created ones. Update the data and citations only where the evidence supports a change. Keep IDs stable, rebuild, run the tests and summarize the factual changes and any remaining uncertainty.
