"""Replay a small, reviewed data change. No paths, patches or commands from a model."""
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

import build
from build import require

REGISTRY = build.read(Path(__file__).with_name("platforms.json"))
MAX_PER_PLATFORM = 2


def vendor(key, url):
    parts = urlsplit(url)
    path = unquote(parts.path).lower()
    return (parts.scheme == "https" and parts.netloc in REGISTRY[key]["vendor"]
            and not re.search(r'[\s\\<>"\x00-\x1f]', url)
            and not re.search(r'/(answers|forums?|community|thread|discussions?|users?)(/|$)', path)
            and (parts.netloc != "techcommunity.microsoft.com" or path.startswith("/blog/")))


def plain(value, limit):
    require(isinstance(value, str) and 0 < len(value.strip()) <= limit
            and not re.search(r'[\x00-\x1f\x7f\u202a-\u202e\u2066-\u2069<>]|https?://|\{\{', value),
            "Expected short plain text")


def cite(key, source, catalog):
    build.fields(source, "title url", "vendor citation")
    url = source["url"]
    require(vendor(key, url) and len(url) <= 800, "Unapproved citation URL")
    plain(source["title"], 145)
    for ref, entry in catalog.items():
        if entry["url"] == url:
            return ref
    slug = re.sub("[^a-z0-9]+", "-", source["title"].lower())[:56].strip("-")
    require(slug, "Missing source name")
    base = ref = f"{key}-{slug}"
    n = 1
    while ref in catalog:
        n += 1
        ref = f"{base}-{n}"
    catalog[ref] = source
    return ref


def update(event, patch, refs, allowed):
    require(isinstance(patch, dict) and patch.keys() <= set(allowed.split()), "Invalid card edit")
    for field, value in patch.items():
        if field == "recheck" and value is None:
            event.pop(field, None)
        elif field == "plans":
            build.fields(value, "personal team enterprise", "plan comparison")
            for answer in value.values():
                plain(answer, 350)
            event[field] = value
        elif field == "api":
            require(value is True, "Invalid API flag")
            event[field] = True
        else:
            plain(value, {"kind": 24, "note": 42, "scope": 320, "id": 80}.get(field, 560))
            event[field] = value
    citations = event.setdefault("sources", [])
    used = {build.citation_id(item) for item in citations}
    citations.extend(ref for ref in refs if ref not in used)


def apply(platforms, catalog, redirects, change, today):
    """Apply one proposal to disposable copies, retaining IDs, old sources and milestones."""
    require(isinstance(change, dict) and set(change) >= {"platform", "control", "current", "sources", "summary"}
            and change.keys() <= {"platform", "control", "current", "sources", "summary", "new", "milestone", "period"},
            "Invalid proposal fields")
    key, ref = change["platform"], change["control"]
    p = platforms[key]
    plain(ref, 80)
    plain(change["summary"], 130)
    sources = change["sources"]
    require(isinstance(sources, list) and 1 <= len(sources) <= 3, "Missing vendor evidence")
    refs = [cite(key, s, catalog) for s in sources]
    require(len(set(refs)) == len(refs), "Duplicate evidence")
    controls = {c["current"]["id"]: c for c in p["controls"]}
    if "new" in change:
        require(ref not in controls, "New control would overwrite existing control")
        new = change["new"]
        build.fields(new, "name subtitle", "new control")
        for value in new.values():
            plain(value, 38)
        control = dict(new, history=[], current={"id": ref})
        p["controls"].append(control)
    else:
        control = controls[ref]

    current = control["current"]
    require(today >= max(p["reviewed"], current.get("checked", "")), "Review date regression")
    patch = change["current"]
    require(isinstance(patch, dict), "Invalid Current patch")
    require(any(current.get(k) != v for k, v in patch.items()) or "milestone" in change, "No factual edit")
    fields = "kind note effect what scope verify"
    update(current, patch, refs, fields + " change revoke recheck plans api")
    current["checked"] = today
    if "recheck" in patch and patch["recheck"] is not None:
        require(patch["recheck"] >= today[:7], "Past reminder")

    if "milestone" in change:
        milestone = change["milestone"]
        stamp = milestone["when"]
        require(stamp != "before" and build.period_start(stamp) <= date.fromisoformat(today),
                "Undated or future milestone")
        if "period" in change:
            period = change["period"]
            build.fields(period, "release context", "new period", "label")
            for value in period.values():
                plain(value, 32)
            require(stamp not in p["periods"] or p["periods"][stamp] == period, "Period collision")
            p["periods"][stamp] = period
        history = control["history"]
        existing = next((e for e in history if e["id"] == milestone["id"]), None)
        if existing is None:
            existing = {}
            history.append(existing)
        else:
            require(existing["when"] == stamp, "Cannot silently move a milestone")
            require(any(existing.get(k) != v for k, v in milestone.items()) or patch, "Unchanged milestone")
        update(existing, milestone, refs, fields + " id when until")
        history.sort(key=lambda e: (build.period_start(e["when"]), len(e["when"])))
        p["periods"] = dict(sorted(p["periods"].items(), key=lambda it: (build.period_start(it[0]), len(it[0]))))
    else:
        require("period" not in change, "Period without a milestone")
    ids, _ = build.validate_platform(key, p, catalog, {})
    require(not ids.intersection(redirects), "Cannot reuse a retired ID")
    return control


def save(changes, today, folder=build.DATA):
    """Revalidate the complete batch before writing any file."""
    platforms, catalog, redirects, _ = build.load(folder)
    seen = set()
    for change in changes:
        apply(platforms, catalog, redirects, change, today)
        key, ref = change["platform"], change["control"]
        require((key, ref) not in seen, "Repeated control")
        seen.add((key, ref))
        require(sum(k == key for k, _ in seen) <= MAX_PER_PLATFORM, "Too many edits")
    if not seen:
        return
    files = {folder / "platforms" / f"{k}.json": platforms[k] for k, _ in seen}
    files[folder / "sources.json"] = dict(sorted(catalog.items()))
    for path, obj in files.items():
        path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    build.load(folder)
