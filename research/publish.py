"""Reapply reviewed data against the clean checkout and produce a short PR body."""
import json
import os
from datetime import datetime, timezone

import build
from .changes import save
from .review import short


def description(changes, run_url):
    names = {c["platform"] for c in changes}
    count = len(changes)
    lines = [f"{count} control{'s' if count != 1 else ''} · {', '.join(sorted(names))}", ""]
    lines += [f"- {c['platform']} — {short(c['summary'])}" for c in changes[:5]]
    if count > 5:
        lines.append(f"- {count - 5} more in the review log")
    lines += ["", f"[Automated evidence review and checks]({run_url})"]
    return "\n".join(lines)


def main():
    batch = json.loads(os.environ["BATCH"], object_pairs_hook=build.unique_object)
    today = datetime.now(timezone.utc).date().isoformat()
    build.require(batch["day"] == today and batch["changes"], "Empty or stale review")
    save(batch["changes"], batch["day"])
    run = f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
    print(description(batch["changes"], run))


if __name__ == "__main__":
    main()
