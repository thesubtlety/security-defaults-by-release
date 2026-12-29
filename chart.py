"""Draw the six SVG panes. Coordinates and sizing stay independent of the host OS."""
import json
import re
from html import escape as E
from pathlib import Path

WIDTHS = json.loads((Path(__file__).parent / "ui" / "widths.json").read_text(encoding="utf-8"))


def metrics(label, size=14, bold=True):
    """Estimate label width from advances and kerning in 1/2048 em."""
    widths, kerning = WIDTHS["bold" if bold else "regular"]
    scale = round(size * 10) * 64 / 2048
    advances = sum(int(widths.get(char, 1536) * scale + .5) for char in label)
    pairs = sum(round(kerning.get(a + b, 0) * scale) for a, b in zip(label, label[1:]))
    return (advances + pairs) / 640


def fit(label, space, size, bold=True):
    return round(min(size, size * space / max(1, metrics(label, size, bold))), 1)


def mono_size(label, space, size):
    # Allow for local fixed-width faces up to 0.62 em per character.
    return round(min(size, space / (0.62 * max(1, len(label)))), 1)


PALETTE = {
    'check': ['#eeeaf4', '#583f79', 'Depends on setup'],
    'gain': ['#e4eee5', '#245638', 'Hardening'],
    'info': ['#e5edf6', '#234f7a', 'Availability & rollout'],
    'legacy': ['#eee9e5', '#715953', 'Legacy period'],
    'risk': ['#f9e9da', '#873b12', 'Risky default'],
}

# Static indicators reflect the security effect, including protective removals
# and defaults that turn a risky feature off.
MARKS = {
    'gain': 'M-4 0 L-1 3 L4 -3',
    'risk': 'M0 -4 V1 M0 4 h.01',
    'check': 'M-2.5 -2.5 a2.5 2.5 0 1 1 4 2 L0 1 M0 4 h.01',
    'info': 'M0 -4 h.01 M0 -1 V4',
    'legacy': 'M0 -4 V0 L3 2',
}


def text(x, y, v, size=14, color='#15283d', bold=False, align='middle', extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="Arial, Liberation Sans, sans-serif" font-weight="{(700 if bold else 400)}" font-size="{size}" fill="{color}" {extra}>{E(v)}</text>'

def box(x, y, w, h, color, r=0, more=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}" {more}/>'

def line(x1, y1, x2, y2, col='#dce1e6', w=1, add=''):
    return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{col}" stroke-width="{w}" {add}/>'

def svg(w, h, body, role=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {role}>' + body + '</svg>'

def addmark(x, y, effect, ink):
    return (f'<g transform="translate({x} {y})" aria-hidden="true">'
            f'<circle r="8" fill="{ink}"/>'
            f'<path d="{MARKS[effect]}" fill="none" stroke="white" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round"/></g>')


def legend():
    items = []
    for effect in ('gain', 'risk', 'check', 'legacy', 'info'):
        _, ink, label = PALETTE[effect]
        icon = svg(16, 16, addmark(8, 8, effect, ink), 'aria-hidden="true"')
        items.append(f'<span>{icon}{E(label)}</span>')
    return ''.join(items)


def makegrid(key, name, ya, axis, w, yw, head, h, cw, n):
    """Split the plot into sticky headers, row names, history and current values.
    Keep each interactive link in exactly one pane for keyboard navigation.
    """
    col = w - cw

    def bodycut(xml, isright):

        def replace(m):
            is_current = f'data-col="{n - 1}"' in m.group(0)
            return m.group(0) if is_current == isright else ''
        return re.sub('<a .*?</a>', replace, xml, flags=re.S)

    def tile(cls, xx, yy, ww, hh, src, description=''):
        attr = f'role="group" aria-label="{description}"' if description else 'aria-hidden="true"'
        return '<div class="pane ' + cls + '">' + svg(ww, hh, src, attr).replace(f'viewBox="0 0 {ww} {hh}"', f'viewBox="{xx} {yy} {ww} {hh}"', 1) + '</div>'

    def tophalf(xml):
        t = xml.split('<a ')[0]
        items = re.findall('<(?:rect|path|circle) [^>]+?/>|<text .*?</text>', t)

        def inside(item):
            m = re.search('(?: y="|d="M[^,]+,)(-?[\\d.]+)', item)
            return m and float(m[1]) < head
        return ''.join((s for s in items if inside(s)))

    def lower(xml):
        return re.sub('<text [^>]*?y="([\\d.]+)"[^>]*?>.*?</text>', lambda m: '' if float(m[1]) < head else m[0], xml)
    t = tophalf(axis)
    out = tile('tl edge top', 0, 0, yw, head, tophalf(ya)) + tile('dates top', 0, 0, col, head, t) + tile('tr now top', col, 0, cw, head, t)
    out += tile('pin edge', 0, head, yw, h - head, lower(ya)) + tile('history', 0, head, col, h - head, lower(bodycut(axis, False)), 'Milestones by release') + tile('present now', col, head, cw, h - head, lower(bodycut(axis, True)), 'Current documented behavior')
    return f'<div class="chart" id="full-{key}" tabindex="0" role="region" aria-label="Full history for {E(name)}. Scroll for more dates and controls.">\n <div class="matrix" style="--min:{(w + yw) * 0.9:.0f}px;--axis:{100 * yw / (w + yw):.7f}%;--end:{100 * cw / (w + yw):.7f}%">{out}</div></div>'

def chart(p):
    """Draw the row headers, date columns, historical bands and clickable cells."""
    key = p['key']
    cols = p['cols']
    rows = p['rows']
    n = len(cols)
    cw = max(132, round(1043 / n))
    lh = 63
    head = 79
    yw = 186
    endw = 208
    w = cw * (n - 1) + endw
    h = head + len(rows) * lh
    assert cols[-1][1] == 'Current'
    ya = box(0, 0, yw, h, '#f8f9fa') + box(0, 0, yw, head, '#102034')
    ya += text(16, 28, 'PLATFORM', 11, '#c4d2e0', True, 'start', 'class="mono" letter-spacing="1.5"')
    ya += text(16, 56, p['name'], fit(p['name'], yw - 26, 21.5), 'white', True, 'start')
    axis = box(0, 0, w, h, 'white') + box(0, 0, w, head, '#192e47')
    for ri, (name, sub, evs) in enumerate(rows):
        cy = head + (ri + 0.5) * lh
        if ri % 2 == 1:
            axis += box(0, cy - lh / 2, w, lh, '#fafbfc')
        identifier = '_' in name
        measure = mono_size if identifier else fit
        ya += text(16, cy - 3, name, measure(name, yw - 26, 16.2), '#15283d', True,
                   'start', 'class="mono"' if identifier else '')
        ya += text(16, cy + 17, sub, fit(sub, yw - 26, 13.6, False), '#49596b', False, 'start')
        ya += line(0, cy + lh / 2 - 0.5, yw, cy + lh / 2 - 0.5)
        axis += line(0, cy + lh / 2 - 0.5, w, cy + lh / 2 - 0.5)
    for i, col in enumerate(cols):
        x = i * cw
        size = endw if i == n - 1 else cw
        mid = x + size / 2
        if i == n - 1:
            axis += box(x, 0, size, head, '#293f59') + box(x, head, size, h - head, '#f2f4f6', more='opacity=".47"')
            axis += line(x, head, x, h, '#abb6c1', 2)
        if i:
            axis += line(x, 11, x, head - 11, '#43556a') + line(x, head, x, h, '#e1e5e9')
        date, release, context = col
        version = any(c.isdigit() for c in release)
        measure = mono_size if version else fit
        axis += text(mid, 22, date, mono_size(date, size - 13, 13.2), '#c9d6e5', extra='class="mono"')
        axis += text(mid, 46, release, measure(release, size - 13, 18), 'white', True,
                     extra='class="mono"' if version else '')
        axis += text(mid, 66, context, fit(context, size - 12, 12.8, False), '#dee5ee')
    ya += line(yw - 0.5, head, yw - 0.5, h, '#bac3cf')

    def center(index):
        return cw * index + (endw if index == n - 1 else cw) / 2
    for ri, (name, sub, evs) in enumerate(rows):
        cy = head + lh * ri + lh / 2
        assert sorted(set((ev['c'] for ev in evs))) == [ev['c'] for ev in evs]
        for e in evs:
            if e.get('band') is not None:
                left = e['c'] * cw + 3
                right = e['band'] * cw - 2
                color, edge = ('#f5f2ef', '#c2b0a7') if e['effect'] == 'legacy' else ('#faf0e7', '#d5af8d') if e['effect'] == 'risk' else ('#f1f5f9', '#b3c4d8')
                assert right > left
                axis += box(left, cy - 28, right - left, 56, color, 2, 'class="period"')
                axis += line(left + 6, cy + 27, right - 6, cy + 27, edge, 1.5)
        for ei, ev in enumerate(evs):
            assert ev['sources']
            x = center(ev['c'])
            if ei:
                prev = center(evs[ei - 1]['c'])
                if evs[ei - 1]['effect'] == 'legacy':
                    axis += line(prev, cy, x, cy, '#b49d95', 1.5, 'stroke-dasharray="4 4"')
                else:
                    axis += line(prev, cy, x, cy, '#9eaebe', 1.65, 'stroke-dasharray="4 4"')
        for ei, ev in enumerate(evs):
            col = cols[ev['c']]
            x = center(ev['c'])
            tag = ev['kind']
            note = ev['note']
            eff = ev['effect']
            bg, fg, impact = PALETTE[eff]
            current = ev['c'] == n - 1
            assert tag != 'Removed' or eff == 'gain'
            bw = (endw if current else cw) - 12
            bh = 50
            ref = ev['id']
            selected = ref == p['initial']
            mark = ' selected' if selected else ''
            ongoing = current and eff in ('risk', 'check')
            label = impact
            title = ' · '.join([name, col[1], col[0], tag, note, label])
            if ev.get('scope'):
                title += ' · ' + ('Default set by ' if ev['c'] == n - 1 and p['current_label'] == 'Default set by' else '') + ev['scope']
            axis += f'''<a class="event{mark}" href="#{ref}" xlink:href="#{ref}" tabindex="0" aria-label="{E(title)}" aria-controls="{ref}" data-ref="{ref}" data-row="{ri}" data-col="{ev['c']}" data-gap="{int(ongoing)}" data-effect="{eff}"><title>{E(title)}</title>'''
            axis += box(x - bw / 2, cy - bh / 2, bw, bh, bg, 2, 'class="block"')
            if current:
                # A shared left edge keeps the two lines easy to scan down the column.
                label_x = x - bw / 2 + 32
                axis += addmark(label_x - 15, cy - 9, eff, fg)
                axis += text(label_x, cy - 4, tag, fit(tag, bw - 40, 15.4), fg, True, 'start')
                axis += text(label_x, cy + 15, note, fit(note, bw - 40, 13.6, False),
                             '#344252', False, 'start')
            else:
                fz = fit(tag, bw - 33, 14.4)
                axis += addmark(x - metrics(tag, fz) / 2 - 3, cy - 8, eff, fg)
                axis += text(x + 10, cy - 3, tag, fz, fg, True)
                axis += text(x, cy + 15, note, fit(note, bw - 9, 13.2, False), '#344252')
            axis += '</a>'
    return makegrid(key, p['name'], ya, axis, w, yw, head, h, endw, n)
