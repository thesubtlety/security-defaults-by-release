"""Monthly discovery and quarterly deep review, with a second pass for publication."""
import argparse
import copy
import html
import json
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit

import build
from build import require
from .api import Research
from .changes import MAX_PER_PLATFORM, REGISTRY, apply, plain, vendor
from .prompts import DISCOVER, DRAFT, REVIEW


def evidence(key, citations, docs):
    require(isinstance(citations, list) and 1 <= len(citations) <= 3, "Missing citations")
    sources = []
    for item in citations:
        index = item["doc"]
        require(type(index) is int and 0 <= index < len(docs), "Missing vendor document")
        doc = docs[index]
        require(vendor(key, doc["url"]), "Not a vendor source")
        quote = " ".join(item["quote"].split())
        require(25 <= len(quote) <= 180 and quote in " ".join(doc["text"].split()),
                "Supporting words missing from the document")
        sources.append({"url": doc["url"], "title": item["title"]})
    return sources


def sources(key, control, catalog):
    if not control:
        return []
    urls = [catalog[build.citation_id(s)]["url"] for s in control["current"]["sources"]]
    return [u for u in urls if vendor(key, u)]


def short(value):
    return html.escape(re.sub(r"[^\w .,:/()’−–-]", " ", str(value))[:195])


def link(url):
    if not url or re.search(r'[\s<>"\\\[\]\x60]', url) or not url.startswith("https://"):
        return ""
    return f" [source](<{url}>)"


def overview(p, deep):
    return [{"name": c["name"], "topic": c["subtitle"],
             "current": {k: v for k, v in c["current"].items()
                         if deep or k in ("id", "scope", "what", "recheck")}}
            for c in p["controls"]]


def leads(api, key, p, catalog, today, deep, notes):
    config = REGISTRY[key]
    since = (today - timedelta(days=105 if deep else 62)).isoformat()
    query = config["query"]
    pages = api.search(query + " new security controls default changes rollout enforcement retirement",
                       config["vendor"], since)
    pages += api.search(p["name"] + " security research unexpected defaults limitations retained access",
                        since=since)
    watch = config.get("watch", [])
    if watch:
        domains = sorted({urlsplit(url).hostname for url in watch})
        pages += api.search(p["name"] + " security privacy defaults updates", domains, since)
    if deep:
        pages += api.search(query + " historical gaps overlooked delegation offboarding security limitations")
    # Sample an existing citation even if there is no announcement.
    index = (today.year * 12 + today.month) % len(p["controls"])
    sample = sources(key, p["controls"][index], catalog)[:1]
    direct = api.read(watch + sample)
    missing = set(watch + sample) - {d["url"] for d in direct}
    for url in sorted(missing):
        notes.append(f"- {key} · Could not read monitored page{link(url)}")
    pages = {d["url"]: d for d in pages + direct}
    due = []
    for c in p["controls"]:
        current = c["current"]
        if current.get("recheck", "9999-12") <= today.isoformat()[:7]:
            due.append({"control": current["id"], "topic": c["name"] + " enforcement deadline exceptions",
                        "url": ""})
    found = []
    if pages:
        result = api.ask(DISCOVER, {"platform": p["name"], "date": today.isoformat(), "deep": deep,
                                    "controls": overview(p, deep), "pages": list(pages.values())}, deep)
        require(isinstance(result.get("leads"), list), "Expected a list of research leads")
        for item in result["leads"][:MAX_PER_PLATFORM]:
            try:
                plain(item["control"], 80)
                plain(item["topic"], 200)
                require(item["url"] in pages, "Unknown discovery page")
            except (ValueError, KeyError, TypeError):
                notes.append(f"- {key} · Skipped an invalid discovery lead")
                continue
            found.append(item)
    else:
        notes.append(f"- {key} · No discovery pages available")
    selected = {}
    for lead in due + found:
        ref = lead["topic"] if lead["control"] == "new" else lead["control"]
        if ref in selected:
            if not selected[ref]["report"]:
                selected[ref]["report"] = pages.get(lead["url"])
            continue
        if len(selected) == MAX_PER_PLATFORM:
            notes.append(f"- {key} · Deferred · {short(lead['topic'])}{link(lead['url'])}")
            continue
        selected[ref] = {**lead, "report": pages.get(lead["url"])}
    return selected.values()


def check_lead(api, key, state, lead, day, deep):
    platforms, catalog, redirects = state
    p, config = platforms[key], REGISTRY[key]
    controls = {c["current"]["id"]: c for c in p["controls"]}
    ref = lead["control"]
    prior = None if ref == "new" else controls[ref]
    hits = api.search(p["name"] + " " + lead["topic"] + " default scope rollout exceptions", config["vendor"])
    urls = [lead["url"]] + [d["url"] for d in hits[:2]] + sources(key, prior, catalog)[:2]
    urls += [d["url"] for d in hits[2:]]
    docs = api.read(list(dict.fromkeys(u for u in urls if vendor(key, u)))[:5], live=True)
    docs = [d for d in docs if vendor(key, d["url"])]
    if not docs:
        return None, "No fresh vendor evidence"
    context = {"platform": p["name"], "key": key, "date": day, "lead": lead, "existing": prior,
               "rows": [c["name"] for c in p["controls"]], "periods": p["periods"], "evidence": docs}
    draft = api.ask(DRAFT, context, deep)
    if "hold" in draft:
        return None, draft["hold"]
    require((ref == "new" and "new" in draft) or
            (ref != "new" and draft["control"] == ref and "new" not in draft), "Wrong control")
    change = {**draft, "platform": key, "sources": evidence(key, draft["sources"], docs)}
    # Review the exact proposed card. Held changes never mutate the baseline.
    trial = ({key: copy.deepcopy(p)}, catalog.copy(), redirects)
    proposed = apply(*trial, change, day)
    decision = api.ask(REVIEW, {**context, "proposal": change, "result": proposed,
                                "excerpts": draft["sources"]}, deep=True)
    reason = decision["reason"]
    plain(reason, 400)
    if set(decision) != {"decision", "reason"} or decision["decision"] != "high":
        return None, reason
    platforms[key] = trial[0][key]
    catalog.update(trial[1])
    return change, reason


def run(api, today, deep, keys, notes):
    platforms, catalog, redirects, _ = build.load()
    require(REGISTRY.keys() == platforms.keys(), "Discovery registry does not match platforms")
    accepted = []
    for key in keys:
        candidates = leads(api, key, platforms[key], catalog, today, deep, notes)
        if not candidates:
            notes.append(f"- {key} · No material lead selected")
        for lead in candidates:
            try:
                change, reason = check_lead(api, key, (platforms, catalog, redirects), lead, today.isoformat(), deep)
            except (ValueError, KeyError, TypeError, AttributeError) as exc:
                change, reason = None, f"Insufficient evidence or invalid proposal ({type(exc).__name__})"
            if change:
                accepted.append(change)
                urls = "".join(link(s["url"]) for s in change["sources"])
                notes.append(f"- {key} · Accepted · {short(change['summary'])} — {short(reason)}{urls}")
            else:
                notes.append(f"- {key} · Held · {short(lead['topic'])} — {short(reason)}{link(lead['url'])}")
    return accepted


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--mode", choices=["scheduled", "monthly", "deep"], default="scheduled")
    cli.add_argument("--platform", choices=REGISTRY)
    args = cli.parse_args()
    today = datetime.now(timezone.utc).date()
    deep = args.mode == "deep" or (args.mode == "scheduled" and today.month in (1, 4, 7, 10))
    keys = [args.platform] if args.platform else list(REGISTRY)
    api = Research()
    notes = [f"### {'Quarterly' if deep else 'Monthly'} evidence review · {today}",
             f"OpenRouter model · {short(api.model)}", ""]
    try:
        accepted = run(api, today, deep, keys, notes)
        notes.append(f"\n{len(accepted)} accepted across {len(keys)} platforms searched.")
        if accepted and os.getenv("GITHUB_OUTPUT"):
            batch = json.dumps({"day": today.isoformat(), "changes": accepted}, separators=(",", ":"))
            require(len(batch) <= 100000, "Batch too large. Rerun by platform.")
            with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as out:
                print("batch=" + batch, file=out)
    finally:
        notes.append(f"\n{api.calls} API requests · {api.tokens} model tokens · "
                     f"Reported costs · Exa USD {api.exa_cost:.3f} · OpenRouter USD {api.router_cost:.4f}")
        if api.missing_costs:
            notes.append(f"OpenRouter omitted costs for {api.missing_costs} calls.")
        report = "\n".join(notes)
        if os.getenv("GITHUB_STEP_SUMMARY"):
            Path(os.environ["GITHUB_STEP_SUMMARY"]).write_text(report + "\n", encoding="utf-8")
        else:
            print(report)


if __name__ == "__main__":
    main()
