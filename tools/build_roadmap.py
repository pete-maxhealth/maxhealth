#!/usr/bin/env python3
"""Builds the public 'Coming soon' page and JSON from roadmap.json + CHANGELOG.md. Idempotent, safe to run any time (release routine and nightly).
Rules: an item whose id appears as [roadmap:<id>] in a CHANGELOG entry becomes 'Just shipped' (version + date taken from that entry) and is dropped 90 days after shipping.
A lint refuses to build if public text has personal terms or a link to the Premium page."""
import json, re, sys, html, datetime, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
BLOCK = re.compile(r'\b(Pete|Jill|GBM|glioblastoma|tumou?r)\b|premium\.html|/premium', re.I)
STATUS = {'building': ('Building now', 1), 'planned': ('Planned', 2), 'exploring': ('Exploring', 3)}
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}

def shipped_markers(text):
    out = {}
    for m in re.finditer(r'^## (v[\d.]+)(?: \((\d+) (\w{3}) (\d{4})\))?\s*$(.*?)(?=^## |\Z)', text, re.S | re.M):
        ver, d, mon, y, body = m.groups()
        when = datetime.date(int(y), MON[mon], int(d)) if d else None
        for rid in re.findall(r'\[roadmap:([a-z0-9-]+)\]', body):
            out.setdefault(rid, (ver, when))
    return out

def build(today=None, root=ROOT, write=True):
    today = today or datetime.date.today()
    items = json.loads((root / 'roadmap.json').read_text())['items']
    marks = shipped_markers((root / 'CHANGELOG.md').read_text())
    coming, shipped = [], []
    for it in items:
        txt = ' '.join(str(it.get(k, '')) for k in ('title', 'blurb', 'link', 'link_text'))
        if BLOCK.search(txt): raise SystemExit('roadmap lint: blocked term in item %s' % it['id'])
        if it['id'] in marks:
            ver, when = marks[it['id']]
            when = when or today
            if (today - when).days <= 90: shipped.append(dict(it, version=ver, shipped=when.isoformat()))
        else:
            coming.append(it)
    coming.sort(key=lambda i: (STATUS[i['status']][1], i['added']))
    shipped.sort(key=lambda i: i['shipped'], reverse=True)
    data = {'updated': today.isoformat(), 'coming': coming, 'shipped': shipped}
    if write:
        (root / 'docs').mkdir(exist_ok=True)
        (root / 'docs' / 'coming-soon.json').write_text(json.dumps(data, indent=1) + '\n')
        (root / 'docs' / 'coming-soon.html').write_text(render(data))
    return data

def card(it, tag, tagcls):
    e = html.escape
    link = '<a class="cta" href="%s" rel="noopener">%s</a>' % (e(it['link']), e(it.get('link_text', 'Find out more'))) if it.get('link') else ''
    prem = ' <span class="tag premium">Premium</span>' if it.get('premium') else ''
    return '<div class="item"><div class="tag %s">%s</div>%s<h3>%s</h3><p>%s</p>%s</div>' % (tagcls, e(tag), prem, e(it['title']), e(it['blurb']), link)

def render(d):
    c = ''.join(card(i, STATUS[i['status']][0], i['status']) for i in d['coming']) or '<p class="none">Nothing announced right now. Check back soon.</p>'
    s = ''.join(card(i, 'Shipped in ' + i['version'], 'shipped') for i in d['shipped'])
    s = '<h2>Just shipped</h2>' + s if s else ''
    return '''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MaxedHealth: Coming soon</title>
<meta name="description" content="What is being built next in MaxedHealth, the free health tracking app.">
<style>
:root{--bg:#f6f8f7;--card:#fff;--fg:#14201b;--mute:#5a6a62;--line:#dfe6e2;--acc:#0b8a5f}
@media (prefers-color-scheme:dark){:root{--bg:#0b1410;--card:#121c17;--fg:#eef4f0;--mute:#9fb0a6;--line:#1f2d26;--acc:#2deb8f}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,sans-serif;padding:24px max(16px,env(safe-area-inset-left)) 60px;max-width:640px;margin-inline:auto}
.logo{font-weight:800;letter-spacing:.08em;text-transform:uppercase;font-size:13px;color:var(--acc)}h1{font-size:30px;line-height:1.2;margin:8px 0 6px}.lead{color:var(--mute);margin:0 0 24px}
h2{font-size:18px;margin:32px 0 12px}.item{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin-bottom:12px}.item h3{margin:6px 0 4px;font-size:17px}.item p{margin:0;color:var(--mute)}
.tag{display:inline-block;font:700 11px/1 ui-monospace,monospace;letter-spacing:.06em;text-transform:uppercase;padding:5px 8px;border-radius:999px;border:1px solid var(--line);color:var(--mute)}
.tag.building{color:var(--acc);border-color:var(--acc)}.tag.premium{background:#f5c542;color:#2a2000;border-color:#f5c542}.tag.shipped{background:var(--acc);color:#fff;border-color:var(--acc)}
.cta{display:inline-block;margin-top:10px;font-weight:700;color:var(--acc)}.foot{margin-top:32px;color:var(--mute);font-size:13px}
</style></head><body>
<div class="logo">MaxedHealth</div><h1>Coming soon</h1>
<p class="lead">What we are building next. The app itself stays free; items marked Premium are part of the paid version, coming soon. This page updates itself as things ship.</p>
%s
%s
<p class="foot">Updated %s. Plans can change. Not medical advice.</p>
</body></html>
''' % (c, s, d['updated'])

if __name__ == '__main__':
    d = build()
    print('coming', len(d['coming']), 'shipped', len(d['shipped']))
