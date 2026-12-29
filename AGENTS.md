# Editing the security defaults timeline

Start with the requested platform in `data/platforms/`. Read `README.md` and `docs/editing.md` for the format. Run `python3 build.py --sources <key>` to see the evidence behind that platform. Treat `dist/` and `reference/` as generated output. For content updates, edit JSON, rebuild and include the refreshed Markdown in the same change.

## Editorial decisions

- Prefer dated vendor release notes for milestones and current vendor documentation for the effective default. Check the actual contents of a source. Preserve historical sources when guidance changes.
- Distinguish announcement, availability, staged rollout, default on or off, enforcement and removal. Use a Current-only row if an introduction date is uncertain. Never infer one from a page’s last edit.
- Identify what sets the default. Check creation date, new versus existing deployments, policy inheritance, provisioning path, plan, account type or first use as relevant. Explain any meaningful exceptions in the Current card.
- Keep the existing level of detail. Favor changes affecting access, exposure, recovery or offboarding. Prefer expanding a relevant row. Leave individual vulnerabilities, low-level switches and lengthy incident summaries out of the chart.
- Preserve all four Current answers and distinguish a risky starting state from a condition that requires checking the setup. Keep the cell label short. Cite every new or corrected claim.
- Keep card IDs stable. For a consolidation, preserve earlier deep links through `data/index.json`. Leave unrelated platform content and review dates alone. Advance a platform’s review date when its review supports that date.
- Use the same source ID for a moved document. Check every place that uses it before changing its meaning. If research access is unavailable, flag the evidence gap and avoid claiming a fresh review.

## Finish

Run `python3 build.py --check`, `python3 -m unittest`, `python3 build.py` and `python3 build.py --verify`. Review the changed platform and the source diff. If you change the UI, also check narrow and wide views, search, tab icons, deep links, keyboard navigation and source drawers. Summarize substantive changes, the cohorts affected, validation and any uncertainty. Keep the single-file HTML usable offline.
