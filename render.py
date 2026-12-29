"""Render the offline timeline and the GitHub reference from plain-text data."""
import base64
import json
import re
from datetime import date
from html import escape
from pathlib import Path

from chart import chart, legend, PALETTE

UI = Path(__file__).resolve().parent / "ui"
MONTHS = ("", "January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December")
QUESTIONS = (
    ("what", "What happens by default?"),
    ("change", "What carries over after a change?"),
    ("revoke", "What remains when access ends?"),
    ("verify", "What should I verify?"),
)


def template(filename, **values):
    text = (UI / filename).read_text(encoding="utf-8")
    return re.sub(r"\{\{([a-z_]+)\}\}", lambda m: values[m[1]], text)


def short_date(stamp):
    if stamp == "before":
        return "Earlier"
    parts = stamp.split("-")
    if len(parts) == 1:
        return stamp
    day = str(int(parts[2])) + " " if len(parts) == 3 else ""
    return f"{day}{MONTHS[int(parts[1])][:3]} {parts[0]}"


def source_links(entries, catalog):
    links = []
    for entry in entries:
        if isinstance(entry, str):
            entry = {"id": entry}
        source = catalog[entry["id"]]
        title = escape(entry.get("title", source["title"]))
        links.append(f'<a href="{escape(source["url"])}" target="_blank" rel="noreferrer noopener">'
                     f'{title} <span aria-hidden="true">↗</span></a>')
    return '<div class="refs">' + "".join(links) + "</div>"


def prose(value):
    """Mark underscore-separated identifiers in otherwise plain text."""
    return re.sub(r'\b[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)+\b', r'<code>\g<0></code>', escape(value))


def plan_labels(key):
    return {"personal": "Personal", "team": "Business" if key == "openai" else "Team",
            "enterprise": "Enterprise"}


def markdown(value):
    """Keep editorial text literal inside paragraphs and link titles."""
    return re.sub(r"([\\`*\[\]~])", r"\\\1", escape(" ".join(value.splitlines()), quote=False))


def reference(key, platform, catalog):
    """One small, navigable Current reference per platform, with the original card IDs."""
    lines = [f'# {markdown(platform["name"])} security defaults', '',
             f'[All platforms](../README.md#platforms) · [Release history and data](../data/platforms/{key}.json)',
             '', markdown(platform["scope"]), '',
             'Generated from the platform data. Search the offline timeline by card ID for release history.', '']
    for row in platform["controls"]:
        card = row["current"]
        checked = max(platform["reviewed"], card.get("checked", ""))
        lines += [f'<a name="{card["id"]}"></a>', '', f'## {markdown(row["name"])}', '',
                  f'**{markdown(card["kind"])}** · {markdown(card["note"])} · Checked {checked} · `{card["id"]}`', '',
                  f'**{markdown(platform["current_label"])}** {markdown(card["scope"])}', '']
        if card.get("api"):
            lines += ['Developer API · Separate from chat plans', '']
        if "plans" in card:
            for tier, label in plan_labels(key).items():
                lines.append(f'- **{label}** {markdown(card["plans"][tier])}')
            lines.append('')
        for field, question in QUESTIONS:
            lines += [f'**{question}** {markdown(card[field])}', '']
        lines += ['<details><summary>Sources</summary>', '']
        for entry in card["sources"]:
            item = {"id": entry} if isinstance(entry, str) else entry
            source = catalog[item["id"]]
            title = markdown(item.get("title", source["title"]))
            url = source["url"].replace("<", "%3C").replace(">", "%3E")
            lines.append(f'- [{title}](<{url}>)')
        lines += ['', '</details>', '']
    return "\n".join(lines)


def card(key, control, event, selected, dateline, scope_label):
    ref = event["id"]
    current = control["current"]["id"]
    name = escape(control["name"])
    bg, fg, effect = PALETTE[event["effect"]]
    risk = f'<b class="risk" style="color:{fg}">{effect}</b>'
    topic = control["subtitle"]
    if key in ("openai", "anthropic"):
        product = " ChatGPT OpenAI" if key == "openai" else " Claude Anthropic"
        topic += " developer platform API" if event.get("api") else product
        if "plans" in event:
            topic += " personal consumer individual "
            topic += "Free Go Plus Pro Business Enterprise" if key == "openai" else "Free Pro Max Ultra Team Enterprise"
    start = f'<article id="{ref}" class="card{selected}" data-topic="{escape(topic)}"'
    identifier = ' class="identifier"' if '_' in name else ""
    title = f'<h2{identifier}>{name} <span style="color:{fg};background:{bg}">{escape(event["kind"])}</span></h2>'
    scope = ""
    if event.get("scope"):
        scope = f'<div class="scope"><strong>{escape(scope_label)}</strong> {escape(event["scope"])}</div>'
    if ref != current:
        return f'''{start}>
   <div class="summary"><div class="eyebrow">{dateline}</div>{title}{scope}
   <p>{prose(event["what"])}</p></div>
   <div class="verify"><div class="eyebrow">What to verify {risk}</div>
    <p>{prose(event["verify"])}</p>
    <a class="tocurrent" href="#{current}" data-now="{current}" aria-label="See the current state for {name}">See current state →</a>
   </div></article>'''
    prefix = ""
    plans = ""
    if event.get("api"):
        prefix = '<span class="api">Developer API · Separate from chat plans</span>'
    if "plans" in event:
        items = "".join(f'<div><dt>{label}</dt> <dd>{escape(event["plans"][tier])}</dd></div>'
                        for tier, label in plan_labels(key).items())
        plans = f'<dl class="plancompare" aria-label="Plan comparison">{items}</dl>'
    state = "".join(f'<div data-question="{field}"><dt>{prompt}</dt> <dd>{prose(event[field])}</dd></div>'
                    for field, prompt in QUESTIONS)
    return f'''{start} data-current="true">
  <div class="heading"><div class="eyebrow">{dateline} {risk} {prefix}</div>
   {title}{scope}</div>
  {plans}
  <dl class="questions">{state}</dl>
 </article>'''


def latest_check(platform):
    return max([platform["reviewed"]] + [c["current"].get("checked", "") for c in platform["controls"]])


def panel(k, platform, catalog):
    name = escape(platform["name"])
    reviewed = date.fromisoformat(platform["reviewed"])
    month = MONTHS[reviewed.month]
    periods = platform["periods"]
    columns = [(p.get("label", short_date(when)), p["release"], p["context"])
               for when, p in periods.items()]
    positions = {stamp: i for i, stamp in enumerate([*periods, "current"])}
    latest = date.fromisoformat(latest_check(platform))
    columns.append((f"{MONTHS[latest.month][:3]} {latest.year}", "Current", "Scope & defaults"))
    rows, details, readings = [], [], []
    ngap = 0
    for control in platform["controls"]:
        events = []
        ngap += control["current"]["effect"] in ("risk", "check")
        for event in [*control["history"], control["current"]]:
            ref = event["id"]
            col = positions[event.get("when", "current")]
            events.append(dict(event, c=col, band=positions.get(event.get("until"))))
            selected = " selected" if platform["initial"] == ref else ""
            if "when" in event:
                dateline = escape(" · ".join(columns[col]))
                scope_label = "Applies to"
            else:
                checked = max(reviewed, date.fromisoformat(event.get("checked", platform["reviewed"])))
                dateline = f"Current · {MONTHS[checked.month]} {checked.year}"
                scope_label = platform["current_label"]
            details.append(card(k, control, event, selected, dateline, scope_label))
            readings.append(f'<div class="cite{selected}" id="cite-{ref}"><h3>{escape(control["name"])} · '
                            f'{escape(event["kind"])}</h3><div class="dateline">{dateline}</div>'
                            f'{source_links(event["sources"], catalog)}</div>')
        rows.append((control["name"], control["subtitle"], events))

    grid = chart(dict(platform, key=k, rows=rows, cols=columns))
    context = ""
    if platform["context"]:
        context = "<h3>Incidents and guidance</h3>" + "".join(
            f'<p>{escape(note["text"])}</p>' + source_links(note["sources"], catalog)
            for note in platform["context"])
    general = source_links(platform["further_reading"], catalog)
    stamp = f"{month} {reviewed.day}, {reviewed.year}"
    review_note = f"Current summarizes documented behavior reviewed on {stamp}."
    if latest > reviewed:
        review_note = (f"The last platform review was on {stamp}. The Current column shows the latest "
                       "individual check. Each Current card shows its own review month.")
    return template("panel.html", key=k, name=name, initial=platform["initial"],
                    legend=legend(), gaps=str(ngap), grid=grid, cards="".join(details),
                    readings="".join(readings), context=context, scope=escape(platform["scope"]),
                    review_note=review_note, general=general)


def page(platforms, catalog, redirects):
    buttons, labels, selectors, panels = [], [], [], []
    for i, (k, platform) in enumerate(platforms.items()):
        svg = (UI / "icons" / f"{k}.svg").read_bytes()
        uri = "data:image/svg+xml;base64," + base64.b64encode(svg).decode("ascii")
        if i == 0:
            first_icon = uri
        checked = " checked" if i == 0 else ""
        buttons.append(f'<input class="pick" type="radio" name="platform" value="{k}" id="pick-{k}" '
                       f'aria-controls="p-{k}"{checked}>')
        labels.append(f'<label id="tab-{k}" for="pick-{k}">{escape(platform["name"])}'
                      f'<img class="brand" alt="" width="18" height="18" src="{uri}"></label>')
        selectors.append(f'#pick-{k}:checked ~ #p-{k}{{display:block}}'
                         f'#pick-{k}:checked ~ .platforms #tab-{k}{{color:var(--ink);border-color:currentColor;background:var(--active)}}'
                         f'#pick-{k}:focus-visible ~ .platforms #tab-{k}{{outline:3px solid var(--focus);outline-offset:-3px}}')
        panels.append(panel(k, platform, catalog))
    css = (UI / "style.css").read_text(encoding="utf-8")
    css = css.replace("/* TAB_SELECTORS */", "\n".join(selectors))
    script = (UI / "app.js").read_text(encoding="utf-8")
    script = script.replace("/* REDIRECTS */{}", json.dumps(redirects))
    updated = max(latest_check(p) for p in platforms.values())
    caption = "Latest check" if updated > max(p["reviewed"] for p in platforms.values()) else "Latest review"
    return template("page.html", css=css, favicon=first_icon, updated=caption + " " + short_date(updated), script=script,
                    radios="".join(buttons), tabs="".join(labels), panels="".join(panels))
