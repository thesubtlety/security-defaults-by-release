# Automated reviews on GitHub

The [review workflow](../.github/workflows/review.yml) runs at 06:23 UTC on the third of each month. January, April, July and October replace the monthly pass with a deeper review. The workflow checks all registered platforms unless you select one for a manual run.

## Set up Actions

1. Put the project, including `.github/workflows/review.yml`, on the default branch. Under [Settings → Actions → General](https://github.com/thesubtlety/security-defaults-by-release/settings/actions), allow the GitHub-owned checkout and artifact actions.
2. Open [Actions secrets](https://github.com/thesubtlety/security-defaults-by-release/settings/secrets/actions). Use **New repository secret** twice. Add `EXA_API_KEY` for search and page text, and `OPENROUTER_API_KEY` for [OpenRouter](https://openrouter.ai/keys). Store the keys only in secrets.
3. Optionally add `OPENROUTER_MODEL` under [Actions variables](https://github.com/thesubtlety/security-defaults-by-release/settings/variables/actions). It defaults to [`moonshotai/kimi-k3.1-pro`](https://openrouter.ai/moonshotai/kimi-k3.1-pro). To switch all model calls, enter a [model ID](https://openrouter.ai/models) in `provider/model` form with JSON output and enough context for the evidence.
4. Under **Settings → Actions → General → Workflow permissions**, enable **Allow GitHub Actions to create and approve pull requests**. The workflow requests write access only for the verification job. It never approves its own PR.
5. Under [Settings → General → Pull Requests](https://github.com/thesubtlety/security-defaults-by-release/settings), enable **Allow squash merging**. **Allow auto-merge** is optional. If it is unavailable or off, the workflow requests a normal squash merge immediately after verification. If enabled, [GitHub can wait for required checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/automatically-merging-a-pull-request). Both paths respect branch rules. If a normal merge is blocked, the PR stays open and the run reports the failure.

## Preview and publish

1. Open [Actions → Security defaults review](https://github.com/thesubtlety/security-defaults-by-release/actions/workflows/review.yml) and choose **Run workflow**. Select the default branch, `monthly` and platform `mac`. Leave **Open and merge the verified PR** unchecked. A preview uses paid APIs.
2. Inspect the run summary for leads, conflicts, failed reads, selected model, tokens and reported costs. If changes qualify, download the verified HTML from **Artifacts**. With no accepted changes, the verification job is skipped.
3. To publish, start a new run with the checkbox selected. Leave the platform blank for all platforms. Scheduled runs already publish qualifying changes automatically.

The workflow validates the proposed JSON and runs the tests. It rebuilds the HTML and Markdown references and checks both against the sources. It verifies the base branch before pushing and again before requesting a squash merge of the reviewed commit.

For a local research-only run with the two keys in the environment, use `python3 -m research.review --platform mac --mode monthly`.

## GitHub Pages

The [Pages workflow](../.github/workflows/pages.yml) builds the [live timeline](https://www.thesubtlety.com/security-defaults-by-release/) from `main` after a push. It also checks for changes to `main` when an automated review succeeds. This covers merges made with `GITHUB_TOKEN`, which do not start a push workflow.

The workflow runs the tests and verifies the generated files. It publishes only the self-contained HTML. To redeploy, select **Actions → Publish timeline → Run workflow** on `main`.

## Research scope and cost

[research/platforms.json](../research/platforms.json) lists search topics, allowed first-party hosts and optional watch pages. Keep the keys in sync with `data/index.json`. Add independent reporting to `watch`. These URLs are read directly through Exa and their sites are searched for recent articles. Examples include [Eclectic Light](https://eclecticlight.co/), its [System Updates chronology](https://eclecticlight.co/system-updates/) and [Thurrott’s Microsoft coverage](https://www.thurrott.com/category/microsoft).

- Each platform gets a recent vendor search, an open research search and a rotating existing citation check. The search windows overlap by using the last 62 days, or 105 days on deeper runs. Deep runs also search without a date filter and compare all four Current answers. An overdue `recheck` takes precedence over new leads.
- For the current 17 platforms, a monthly pass starts with 36 searches and a quarterly pass with 53. Page reads and model calls are additional. Up to two leads per platform get a targeted search and up to five vendor page reads each. The second reviewer runs only on concrete proposals that pass local checks. This is a sampling strategy and can miss unannounced changes.
- A proposed edit needs a matching excerpt from each cited vendor document retrieved fresh through [Exa Contents](https://exa.ai/docs/reference/get-contents). [OpenRouter](https://openrouter.ai/docs/quickstart) routes relevant public page text and timeline entries to the selected model provider. The model has no shell or repository tools. Monthly discovery and drafting request low reasoning effort. Quarterly runs and the separate verification call for every proposal request high effort on the same model, where supported. Only a high-confidence decision qualifies. Public reports without confirmation stay in the Actions summary, outside the timeline. No qualifying changes means no PR.
- The automation may add a new control, amend Current answers and reminders, or add or correct a milestone. It preserves prior IDs, dates of existing milestones and citations. Consolidations, shared source replacements, changes to platform scope and full review dates remain separate editorial tasks.
