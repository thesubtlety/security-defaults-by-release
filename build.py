#!/usr/bin/env python3
"""Build the standalone security timeline. Uses only the Python standard library."""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

import render

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUTPUT = ROOT / "dist" / "security-defaults.html"
EFFECTS = {"gain", "risk", "check", "legacy", "info"}


def require(condition, problem):
    if not condition:
        raise ValueError(problem)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def read(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    except ValueError as exc:
        raise ValueError(f"{path.name} — {exc}") from exc


def fields(record, required, where, optional=""):
    """Fail early on missing fields, typos and blank values."""
    require(isinstance(record, dict), f"{where} — expected an object")
    missing = set(required.split()) - record.keys()
    unknown = record.keys() - set(required.split()) - set(optional.split())
    require(not missing, f"{where} — missing {sorted(missing)}")
    require(not unknown, f"{where} — unknown fields {sorted(unknown)}")
    for name, value in record.items():
        if name not in {"controls", "periods", "history", "current", "api", "plans",
                        "sources", "further_reading", "platforms", "redirects"}:
            require(isinstance(value, str) and value.strip(), f"{where} — empty or invalid {name}")


def period_start(value):
    if value == "before":
        return date.min
    require(re.fullmatch(r"\d{4}(-\d\d(-\d\d)?)?", value), f"invalid period {value}")
    return date.fromisoformat(value + "-01" * (2 - value.count("-")))


def citation_id(entry):
    return entry if isinstance(entry, str) else entry["id"]


def validate_sources(refs, catalog, where, used):
    require(isinstance(refs, list) and refs, f"{where} — at least one source is required")
    seen = set()
    for entry in refs:
        if not isinstance(entry, str):
            fields(entry, "id title", where)
        ref = citation_id(entry)
        require(ref in catalog, f"{where} — unknown source {ref}")
        require(ref not in seen, f"{where} — repeated source {ref}")
        used.setdefault(ref, []).append(where)
        seen.add(ref)


def validate_platform(key, platform, catalog, used):
    p = platform
    require(isinstance(p.get("context"), list), f"{key} — context must be a list")
    fields({k: v for k, v in p.items() if k != "context"},
           "name reviewed scope current_label initial periods controls further_reading", key)
    require(re.fullmatch(r"\d{4}-\d\d-\d\d", p["reviewed"]), f"{key} — use YYYY-MM-DD")
    reviewed = date.fromisoformat(p["reviewed"])
    periods = p["periods"]
    require(isinstance(periods, dict), f"{key} — periods must be an object")
    order = sorted(periods, key=lambda k: (period_start(k), len(k)))
    for stamp in order:
        fields(periods[stamp], "release context", f"{key}/{stamp}", "label")
    order.append("current")
    identifiers, seen_periods, names = set(), set(), set()
    require(isinstance(p["controls"], list) and p["controls"], f"{key} — no controls")
    for control in p["controls"]:
        fields(control, "name subtitle history current", key)
        name = control["name"]
        require(name not in names, f"{key} — repeated control {name}")
        names.add(name)
        history = control["history"]
        require(isinstance(history, list), f"{name} — history must be a list")
        # A targeted update can establish a later milestone for this row only.
        checked = control["current"].get("checked", p["reviewed"])
        require(isinstance(checked, str) and re.fullmatch(r"\d{4}-\d\d-\d\d", checked),
                f"{name} — use YYYY-MM-DD for checked")
        through = max(reviewed, date.fromisoformat(checked))
        previous = -1
        for i, event in enumerate([*history, control["current"]]):
            now = i == len(history)
            where = f"{key}/{name} item {i+1}"
            required = "id kind note effect what verify sources "
            fields(event, required + ("scope change revoke" if now else "when"),
                   where, "plans api recheck checked" if now else "scope until")
            ref = event["id"]
            require(re.fullmatch(key + r"-[a-z0-9]+(?:-[a-z0-9]+)*", ref), f"{where} — invalid ID {ref}")
            require(ref not in identifiers, f"{key} — duplicate ID {ref}")
            identifiers.add(ref)
            require(event["effect"] in EFFECTS, f"{ref} — invalid effect")
            if event["kind"] == "Removed":
                require(event["effect"] == "gain", f"{ref} — removal should be gain")
            validate_sources(event["sources"], catalog, ref, used)
            if now:
                if "recheck" in event:
                    require(re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", event["recheck"])
                            and not event["recheck"].startswith("0000"),
                            f"{ref} — recheck must be YYYY-MM")
                if "plans" in event:
                    fields(event["plans"], "personal team enterprise", ref)
                if "api" in event:
                    require(event["api"] is True and "plans" not in event, f"{ref} — invalid API/plan mix")
                continue
            stamp = event["when"]
            require(stamp in periods, f"{ref} — missing period {stamp}")
            require(period_start(stamp) <= through, f"{ref} — later than review date")
            column = order.index(stamp)
            require(column > previous, f"{ref} — out of order or repeated period")
            previous = column
            seen_periods.add(stamp)
            if "until" in event:
                end = event["until"]
                require(end in order and order.index(end) > column, f"{ref} — invalid band end")
    require(seen_periods == set(periods), f"{key} — unused periods {set(periods)-seen_periods}")
    require(p["initial"] in identifiers, f"{key} — initial card does not exist")
    for i, note in enumerate(p["context"]):
        fields(note, "text sources", f"{key}/context")
        validate_sources(note["sources"], catalog, f"{key}/context/{i}", used)
    validate_sources(p["further_reading"], catalog, f"{key}/reading", used)
    return identifiers, order[:-1]


def load(folder=DATA):
    index = read(folder / "index.json")
    fields(index, "platforms redirects", "index")
    catalog = read(folder / "sources.json")
    urls = {}
    for ref, source in catalog.items():
        fields(source, "title url", ref)
        url = source["url"]
        parts = urlsplit(url)
        require(parts.scheme == "https" and parts.hostname and not re.search(r"\s", url),
                f"{ref} — invalid HTTPS URL")
        require(url not in urls, f"{ref} — same URL as {urls.get(url)}")
        urls[url] = ref
    platforms, all_ids, uses = {}, set(), {}
    for key in index["platforms"]:
        require(re.fullmatch(r"[a-z][a-z0-9]*", key) and key not in platforms, f"invalid platform {key}")
        p = read(folder / "platforms" / f"{key}.json")
        uses[key] = {}
        ids, order = validate_platform(key, p, catalog, uses[key])
        p["periods"] = {stamp: p["periods"][stamp] for stamp in order}
        all_ids.update(ids)
        platforms[key] = p
    files = {path.stem for path in (folder / "platforms").glob("*.json")}
    require(platforms and files == platforms.keys(), "platform files must match data/index.json")
    for old, target in index["redirects"].items():
        require(re.fullmatch("[a-z0-9-]+", old) and old not in all_ids and target in all_ids,
                f"invalid redirect {old} to {target}")
    return platforms, catalog, index["redirects"], uses


def review_queue(platforms):
    """Report follow-ups even when overdue. Never change editorial dates."""
    followups = []
    for key, platform in platforms.items():
        for control in platform["controls"]:
            card = control["current"]
            if "recheck" in card:
                followups.append((card["recheck"], key, control["name"], card["id"]))
    yield "Scheduled evidence checks"
    for month, key, name, ref in sorted(followups):
        yield f"{month} · {key} · {name} · {ref}"
    yield "Last platform reviews, oldest first"
    for key, platform in sorted(platforms.items(), key=lambda item: (item[1]["reviewed"], item[0])):
        yield f"{platform['reviewed']} · {key} · {platform['name']}"


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    actions = cli.add_mutually_exclusive_group()
    actions.add_argument("--check", action="store_true", help="validate and render in memory")
    actions.add_argument("--verify", action="store_true", help="compare a fresh build with dist/ and reference/")
    actions.add_argument("--reviews", action="store_true", help="list follow-ups and oldest reviews first")
    actions.add_argument("--sources", metavar="KEY", help="show source IDs, URLs and usage for a platform")
    args = cli.parse_args()
    platforms, catalog, redirects, uses = load()
    if args.reviews:
        for line in review_queue(platforms):
            print(line)
        return
    if args.sources:
        require(args.sources in platforms, "Choose one of " + ", ".join(platforms))
        for ref, affected in uses[args.sources].items():
            print(ref, "·", catalog[ref]["title"], "·", ", ".join(affected))
            print(" ", catalog[ref]["url"])
        return
    outputs = {OUTPUT: render.page(platforms, catalog, redirects).encode("utf-8")}
    for key, platform in platforms.items():
        outputs[ROOT / "reference" / f"{key}.md"] = render.reference(key, platform, catalog).encode("utf-8")
    controls = [c for p in platforms.values() for c in p["controls"]]
    total = sum(len(c["history"]) + 1 for c in controls)
    print(f"{len(platforms)} platforms, {len(controls)} controls, {total} cards, {len(catalog)} sources")
    unused = catalog.keys() - set().union(*uses.values())
    if unused:
        print("Unused sources — " + ", ".join(sorted(unused)), file=sys.stderr)
    if args.verify:
        for path, content in outputs.items():
            require(path.exists() and path.read_bytes() == content,
                    f"Run python3 build.py to refresh {path.relative_to(ROOT)}")
        print("The saved HTML and Markdown references match the sources.")
    elif not args.check:
        for path, content in outputs.items():
            path.parent.mkdir(exist_ok=True)
            temporary = path.with_suffix(".tmp")
            temporary.write_bytes(content)
            temporary.replace(path)
        print(f"Wrote {OUTPUT} and {len(platforms)} platform references")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        sys.exit(f"Build failed — {exc}")
