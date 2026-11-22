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
    allitems = json.loads((root / 'roadmap.json').read_text())['items']
    items = [i for i in allitems if i.get('public', True)]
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
    PUB = ('id', 'title', 'blurb', 'status', 'added', 'premium', 'link', 'link_text', 'version', 'shipped')
    coming = [{k: v for k, v in i.items() if k in PUB} for i in coming]
    shipped = [{k: v for k, v in i.items() if k in PUB} for i in shipped]
    data = {'updated': today.isoformat(), 'coming': coming, 'shipped': shipped}
    if write:
        (root / 'docs').mkdir(exist_ok=True)
        (root / 'docs' / 'coming-soon.json').write_text(json.dumps(data, indent=1) + '\n')
        (root / 'docs' / 'coming-soon.html').write_text(render(data))
        (root / 'ROADMAP_WORK.md').write_text(work_report(allitems, marks, root, today))
    return data

# The development template (CLAUDE.md "Every new feature ships with all of these"): every item that is being built or has shipped carries these steps, so none is forgotten.
CHECKS = [
 ('showhide', 'Show/hide control'), ('reorder', 'Reorder controls'), ('filter', 'Filter pill entry'), ('help', '"?" for text longer than a couple of lines'),
 ('daterange', 'Standard date range (if it has a period)'), ('settings', 'Settings tile or entry'), ('uniform', 'Uniform look checked side by side, light and dark'),
 ('search', 'Findable in the search list'), ('ai', 'AI context'), ('reports', 'Reports / clinician report'), ('history', 'History'), ('backup', 'Backup / export'),
 ('share', 'Carer/clinician share (opt-in only)'), ('lang', 'Language strings in all packs'), ('demo', 'Demo personas carry sample data'), ('guide', 'User guide'),
 ('video', 'Video: clip, tour floor, playlist'), ('test', 'Persona test walks it end to end'), ('changelog', 'CHANGELOG entry marked [roadmap:id]'),
]

# The design questions we ask of every new function, tile or card (Pete, 22 Nov 2026). Answer each in the item's "design" object: a short answer, or "TODO: ..." for a follow-up. Unanswered or TODO shows in the worklist.
DESIGN_QS = [
 ('graph', 'Would it benefit from a graphical output, or a link to one (Trends, Compare Metrics, a chart)?'),
 ('overlap', 'Does it overlap an existing card or feature (merge, link, or say why it stands alone)?'),
 ('help', 'Does any text need a "?" (anything longer than a couple of lines)?'),
 ('range', 'Does it have a period, and does it follow the standard date range?'),
 ('retro', 'What does it mean for past days and older data?'),
 ('places', 'Does the same thing appear elsewhere (Today, History, edit forms, calendar, copy/duplicate paths)?'),
 ('reuse', 'Which existing control does the same job, and is this one identical to it?'),
 ('share', 'Is it in the carer/clinician share, opt-in only, nothing shared by default?'),
 ('ai', 'Could AI cover a manual step or make it smarter, faster or safer?'),
 ('tier', 'Free or Premium (tracking and insight stay free; cost or effort saved can be Premium)?'),
]

def check_state(it, marks, root, html, guide, langs):
    """Returns {check: True/False/None}; None = not applicable. Auto-detected where the repo can tell, otherwise ticked by hand in roadmap.json ('done') or waived ('na')."""
    st = {}
    done, na = set(it.get('done', [])), set(it.get('na', []))
    key = it.get('key')
    for c, _ in CHECKS:
        st[c] = None if c in na else (c in done)
    if key:
        if ('\'%s\': [' % key) in html and 'showhide' not in na: st['showhide'] = st['reorder'] = st['filter'] = True
        if ("key: '%s'" % key) in html and 'search' not in na: st['search'] = True
    if 'guide' not in na and it.get('guide'): st['guide'] = it['guide'].lower() in guide
    if 'video' not in na and it.get('clip'): st['video'] = (root / 'tools' / 'video' / it['clip']).exists()
    if 'test' not in na and it.get('test'): st['test'] = any((root / 'tests' / 'personas').glob(it['test'] + '*.py'))
    if 'changelog' not in na: st['changelog'] = it['id'] in marks
    if 'lang' not in na and it.get('strings'): st['lang'] = all(sx in ks for ks in langs.values() for sx in it['strings']) if langs else False
    return st

def work_report(items, marks, root, today):
    """Internal worklist from the same list: what each item still needs (video, guide, translations) and where we stand against rivals. Found automatically."""
    guide = (root / 'docs' / 'user-guide.html').read_text().lower() if (root / 'docs' / 'user-guide.html').exists() else ''
    langs = {}
    for f in sorted((root / 'lang').glob('*.json')) if (root / 'lang').exists() else []:
        try: langs[f.stem] = set(json.loads(f.read_text()).keys())
        except Exception: pass
    html = (root / 'maxhealth.html').read_text() if (root / 'maxhealth.html').exists() else ''
    vid, doc, tr, gaps, comp, tmpl, dq, pete = [], [], [], [], [], [], [], []
    for it in items:
        live = it['id'] in marks or not it.get('public', True)      # shipped, or an already-released feature we track for clips/docs/lang
        name = it['title']
        if live:
            c = it.get('clip')
            if not c or not (root / 'tools' / 'video' / c).exists(): vid.append('- %s (playlist: %s; tour floor: %s)' % (name, it.get('playlist', '?'), it.get('tour', '?')))
            g = it.get('guide')
            if g and g.lower() not in guide: doc.append('- %s: user guide has no "%s"' % (name, g))
            if not g: doc.append('- %s: no guide keyword set' % name)
            for sx in it.get('strings', []):
                miss = [l for l, ks in langs.items() if sx not in ks]
                if miss: tr.append('- "%s" (%s) missing in: %s' % (sx[:60], name, ', '.join(miss)))
        if it.get('status') == 'building' or (live and it.get('public', True)):
            stt = check_state(it, marks, root, html, guide, langs)
            lines = ['  - [%s] %s' % ('x' if stt[c] else ('-' if stt[c] is None else ' '), lab) for c, lab in CHECKS]
            if any(stt[c] is False for c, _ in CHECKS): tmpl.append('- **%s** (%s)\n%s' % (name, 'building' if it.get('status') == 'building' and not live else 'shipped', '\n'.join(lines)))
        if it.get('status') in ('building', 'planned') or (live and it.get('public', True)):
            dz = it.get('design', {})
            openq = ['  - %s%s' % (lab, (' (' + dz[q] + ')') if q in dz else '') for q, lab in DESIGN_QS if q not in dz or str(dz[q]).startswith('TODO')]
            if openq: dq.append('- **%s**\n%s' % (name, '\n'.join(openq)))
        for n in it.get('needs_pete', []): pete.append('- %s: %s' % (name, n))
        if it.get('gap'): gaps.append('- %s: %s' % (name, '; '.join('%s %s' % (c[0], c[2]) for c in it.get('compete', [])) or 'gap flagged'))
        for c in it.get('compete', []): comp.append('| %s | %s | %s | %s |' % (c[0], name, c[1], c[2]))
    sec = lambda t, l: '## %s\n%s\n' % (t, '\n'.join(l) if l else 'Nothing open.')
    return ('# Roadmap worklist\nGenerated by tools/build_roadmap.py from roadmap.json on %s. Do not edit; change roadmap.json. Internal only.\n\n' % today.isoformat()
        + sec('Needs Pete (collated, done together at the laptop)', pete) + '\n' + '## Design questions still open (asked of every new function, tile or card)\n' + ('\n'.join(dq) if dq else 'Nothing open.') + '\n\n' + '## Development template: open steps (x done, - not applicable, blank open)\nEvery item being built or shipped carries the same steps. Items not started yet get them when they start.\n' + ('\n'.join(tmpl) if tmpl else 'Nothing open.') + '\n\n' + sec('Videos still to make (shipped or released features without a clip)', vid) + '\n' + sec('User guide still to update', doc) + '\n' + sec('Translations still to add (lang packs)', tr)
        + '\n' + sec('Gaps against competitors', gaps) + '\n## Competitor map\n| Rival | Our item | Position | Note |\n|---|---|---|---|\n' + ('\n'.join(comp) or '| | | | |') + '\n')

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
    if '--check' in sys.argv:      # drift check for the nightly run: exit 1 if the committed outputs are not what the list would build now
        import subprocess
        files = ['docs/coming-soon.html', 'docs/coming-soon.json', 'ROADMAP_WORK.md']
        before = {f: (ROOT / f).read_text() if (ROOT / f).exists() else '' for f in files}
        build()
        drift = [f for f in files if (ROOT / f).read_text() != before[f]]
        print('drift: ' + (', '.join(drift) if drift else 'none'))
        # advisory: new look-alike tiles since the last judged list (tools/tile_audit.py). Needs port 5757 free, so it is skipped if --no-tiles is given.
        if '--no-tiles' not in sys.argv:
            try:
                r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'tile_audit.py'), '--check'], capture_output=True, text=True, timeout=200)
                print('tiles: ' + (r.stdout.strip().splitlines() or ['no output'])[-1] + ('' if r.returncode == 0 else '  <- judge these (BACKLOG: Tile audit), then run tools/tile_audit.py --accept'))
                for l in r.stdout.splitlines()[:-1]: print('  ' + l)
            except Exception as e: print('tiles: could not run (%s)' % str(e)[:80])
        sys.exit(1 if drift else 0)
    d = build()
    print('coming', len(d['coming']), 'shipped', len(d['shipped']))
