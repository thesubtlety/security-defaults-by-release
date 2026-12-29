# Edit the timeline

Use the [platform files](../data/platforms/) to change the timeline. The build generates the HTML file and the [Markdown references](../reference/). Edit the JSON to keep both outputs in sync.

## Check the evidence

1. Run `python3 build.py --reviews` to list pending checks and the oldest platform reviews.
2. Select a platform. Use its filename without the extension as the key. For example, use `aws` for [AWS](../data/platforms/aws.json).
3. Run `python3 build.py --sources aws` to list the sources and the cards that use them.
4. Open the source for the card. Check the date, the affected deployments and the exceptions.

Use current vendor documentation for the effective default. Use dated release notes for a milestone. A document's revision date does not establish when the product changed.

Check whether the change applies to new installations, upgrades or both. Check what happens to existing accounts, resources, credentials and sessions. Distinguish an announcement from availability, default enablement, enforcement and removal.

## Change a control

- To correct a fact, edit the answer or milestone in place. Keep its `id`.
- To record a change to an existing security boundary, update that row. Add a milestone if the evidence establishes a date.
- To add a distinct boundary, copy the structure of an existing row. Set `name`, `subtitle`, `history` and `current`. Use an empty `history` if you can verify only the current behavior.
- To combine two rows, map retired card IDs to the surviving cards in [redirects](../data/index.json). Update links to those cards in the [README](../README.md).

Start each new ID with the platform key and a hyphen. For example, use `aws-example-current` and `aws-example-2025`. The order of the controls sets the row order. The platform's `initial` field selects the first card to display.

### Add a milestone

1. Find the date in `periods`. If necessary, add a period with a short `release` and `context`. Use `YYYY`, `YYYY-MM` or `YYYY-MM-DD` to match the evidence.
2. For a phased rollout, use the start date as the key. Use the optional `label` to show the range. Use `before` for an undated earlier state.
3. Add the event to `history` in date order. Set `when` to the period key. A row can have one event per period. Several rows can use the same period.
4. To show a band, set `until` to a later period or `current`.
5. Update the four Current answers. Check the scope and the classification.

### Card fields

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

## Update a source

Search the [source catalog](../data/sources.json) for the URL before you add a source. Give each new source a permanent key. Use the key in the card's `sources` list. To change the link text on one card, use an object such as `{"id":"aws-iam-guidance","title":"IAM guidance"}`.

If a document moves, update its URL in the catalog. Check all cards that use it. If new guidance applies to a different release, keep the historical source and add the new one separately.

## Record the review date

| Field | When to set it |
| --- | --- |
| `reviewed` | After a full platform review. Use `YYYY-MM-DD`. |
| `checked` | After a check of one control. Set this field on its Current card. Use `YYYY-MM-DD`. |
| `recheck` | When a rollout or deadline needs a follow-up. Set the month on the Current card. Use `YYYY-MM`. |

Each card shows the later of its check date and the platform review date. The Current column and page header show the latest applicable check. The source drawer retains the platform review date.

A reminder remains in the review queue until you change or remove it. Confirm whether enforcement started before you update the card. The build does not advance dates.

## Build and test

Use Python 3.10 or later. The build uses the standard library and runs offline. On Windows, replace `python3` with `py -3`.

```sh
python3 build.py --check
python3 -m unittest
python3 build.py
python3 build.py --verify
```

The first command validates and renders in memory. The tests check links and sample changes. The build writes the HTML and Markdown files. The last command compares the saved output with a fresh build.

Open `dist/security-defaults.html` in a browser to use the timeline offline.

Check the changes to the platform, the sources and the generated references. Commit the updated `reference/` files with the JSON.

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

To add a platform, add the JSON file, its key in [the index](../data/index.json) and a matching SVG in [ui/icons/](../ui/icons/). Add the search configuration to [research/platforms.json](../research/platforms.json) and the reference link to the [platform list](../README.md#platforms).
