"""Tile audit (22/11/2026, Pete): lists every tile the app has (its own search registry plus the section titles actually on screen), and ranks pairs that
look alike (shared words in label + keywords), so overlaps can be judged: merge, show in the same tile, or link. Writes TILE_AUDIT.md. Run: python3 tools/tile_audit.py
Judgement stays human: this only finds candidates. Rerun when a tile is added (the nightly task runs it with --check and reports NEW high-overlap pairs)."""
import sys, os, re, json, itertools
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); sys.path.insert(0, os.path.join(ROOT, 'tests', 'personas'))
from harness import fresh_server
from playwright.sync_api import sync_playwright
STOP = set('the a an and or of to in on for with your you my is are be by at from as it this that all any new add see how what when where per day days week month about into more less than'.split())
def toks(t): return {w for w in re.findall(r'[a-z0-9]+', t.lower()) if w not in STOP and len(w) > 2}
def collect():
    with fresh_server() as root, sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
        pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
        ev("startDemoMode('sam')"); pg.wait_for_timeout(2500)
        reg = ev("SITE_SEARCH_SETTINGS.map(s=>({label: String(s.label), key: s.key, tab: s.tab||'', subtab: s.subtab||'', kw: String(s.keywords||'')}))")
        dom = []
        for tab, subs in (('today', ['dash', 'move', 'supplements']), ('log', ['log', 'library', 'shop', 'hist']), ('insights', ['trends', 'stats', 'reports']), ('settings', ['customise', 'manage', 'import'])):
            for sub in subs:
                try:
                    ev(f"switchTab('{tab}'); try{{switchSubTab('{tab}','{sub}')}}catch(e){{}}"); pg.wait_for_timeout(500)
                    t = ev("[...document.querySelectorAll('.section-title,.card-title,h3,.settings-card-title,.mh-card-title,[id^=title-],[id$=-title],[onclick*=toggleSection],[onclick*=toggleDash],[onclick*=toggleCard]')].filter(e=>e.offsetParent!==null).map(e=>(e.innerText||'').replace(/\\s+/g,' ').replace(/[▾▸▴▲▼]|hide|show|\\d+\\/\\d+/gi,'').trim()).filter(x=>x.length>2 && x.length<60)")
                    dom.append({'tab': tab, 'sub': sub, 'titles': list(dict.fromkeys(t))})
                except Exception as e: dom.append({'tab': tab, 'sub': sub, 'titles': [], 'err': str(e)[:80]})
        return reg, dom
def pairs(reg):
    out = []
    for a, b in itertools.combinations(reg, 2):
        if a['key'] == b['key']: continue
        ta, tb = toks(a['label']) | set(list(toks(a['kw']))[:0]), toks(b['label'])
        ka, kb = toks(a['label'] + ' ' + a['kw']), toks(b['label'] + ' ' + b['kw'])
        if not ka or not kb: continue
        j = len(ka & kb) / len(ka | kb); lab = len(ta & tb)
        if j >= 0.18 or lab >= 2: out.append((round(j, 2), lab, a, b, sorted(ka & kb)[:8]))
    return sorted(out, key=lambda x: (-x[1], -x[0]))
KNOWN = os.path.join(ROOT, 'tools', 'tile_pairs_known.json')
def pair_keys(P): return sorted({'|'.join(sorted([a['key'], b['key']])) for j, lab, a, b, sh in P if lab >= 2 or j >= 0.3})
def main():
    reg, dom = collect(); P = pairs(reg)
    if '--check' in sys.argv:   # nightly: NEW look-alike pairs since the last judged list (judge them, then run with --accept)
        known = set(json.load(open(KNOWN))) if os.path.exists(KNOWN) else set(); new = [k for k in pair_keys(P) if k not in known]
        for k in new: print('NEW look-alike tiles:', k.replace('|', ' <-> '))
        print('tile audit: %d tiles, %d new look-alike pair(s)' % (len(reg), len(new))); sys.exit(1 if new else 0)
    if '--accept' in sys.argv: json.dump(pair_keys(P), open(KNOWN, 'w'), indent=0); print('accepted', len(pair_keys(P)), 'pairs'); return
    L = ['# Tile audit', '', f'{len(reg)} tiles in the search registry. Candidates are ranked by shared label words, then shared keywords. A candidate is a question, not a verdict: merge, show in the same tile, link, or leave (say why).', '']
    L += ['## Tiles by place', '']
    for tab in ('today', 'log', 'insights', 'settings'):
        L.append(f'### {tab}')
        for r in sorted([r for r in reg if r['tab'] == tab], key=lambda r: (r['subtab'], r['label'])): L.append(f"- {r['subtab']}: {r['label']} (`{r['key']}`)")
        L.append('')
    L += ['## Candidate overlaps (same tab first)', '']
    for j, lab, a, b, sh in P[:80]:
        same = 'same tab' if a['tab'] == b['tab'] else 'ACROSS tabs'
        L.append(f"- **{a['label']}** ({a['tab']}/{a['subtab']}) ↔ **{b['label']}** ({b['tab']}/{b['subtab']}): {same}, label words {lab}, similarity {j}; shared: {', '.join(sh)}")
    L += ['', '## On screen but not findable in search', '']
    regl = [toks(r['label']) for r in reg]
    for d in dom:
        miss = [t for t in d['titles'] if toks(t) and not any(toks(t) <= x or len(toks(t) & x) >= max(1, len(toks(t)) - 0) for x in regl)]
        L.append(f"- {d['tab']}/{d['sub']}: {len(d['titles'])} titles" + (f"; not matched: {'; '.join(miss)}" if miss else '') + (f" (error {d['err']})" if d.get('err') else ''))
    open(os.path.join(ROOT, 'TILE_AUDIT.md'), 'w').write('\n'.join(L) + '\n'); print('tiles', len(reg), 'candidates', len(P))
if __name__ == '__main__': main()
