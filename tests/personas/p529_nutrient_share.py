"""Persona 529: Nutrient cover in the carer/clinician share (opt-in). Off by default and absent from the link; role presets do not switch it on; once on, the link holds
averages only (no food names), the carer page shows it with the minimums wording, and the 'not shown' line names it when off. NOT covered: the phone."""
import sys, json, base64, urllib.parse; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("startDemoMode('sam')"); pg.wait_for_timeout(2500)
    ev("localStorage.setItem('mh_sex','female'); localStorage.setItem('mh_age','26')")
    def link():
        ev("generateCarerLink()"); pg.wait_for_timeout(400)
        u = ev("document.querySelector('#carerLinkOutput textarea').value")
        raw = base64.b64decode(u.split('#', 1)[1]).decode('latin1'); return json.loads(urllib.parse.unquote(raw)) if raw.startswith('%7B') or raw.startswith('%') else json.loads(base64.b64decode(u.split('#', 1)[1]).decode('utf8')), u
    ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}; mhShareRender()"); pg.wait_for_timeout(300)
    chk(ev("document.querySelector('#shareItems [data-k=nutrients]')!==null"), 'no switch for Nutrient cover')
    chk(not ev("document.querySelector('#shareItems [data-k=nutrients]').checked"), 'must be OFF by default')
    for role in ('carer', 'clin', 'diab', 'onc', 'pt'):
        ev(f"mhShareRole('{role}')"); chk(not ev("mhSharePrefs().items.nutrients"), f'role {role} switched it on')
    ev("mhShareRole('carer')"); pl, url = link()
    chk('nutrients' not in pl, 'default link must not carry nutrients'); chk('nutrients' in pl.get('off', []), 'off list names nutrients')
    ev("mhShareToggle('nutrients', true)"); pl, url = link()
    chk('nutrients' in pl and pl['nutrients']['rows'], 'link carries nutrient rows when on')
    chk(all(len(r) == 6 for r in pl['nutrients']['rows']), 'row shape'); chk(any(r[0].lower().startswith('fibre') for r in pl['nutrients']['rows']), 'fibre row')
    chk('nutrients' in pl['shared'], 'shared list names nutrients')
    for d in pl['history']:
        chk('m' not in d, 'food names leaked with only nutrients on')
    # the carer page
    p2 = ctx.new_page(); p2.on('pageerror', lambda e: errs.append('carer: ' + str(e)[:150]))
    p2.goto('http://localhost:5757/carer.html#' + url.split('#', 1)[1]); p2.wait_for_timeout(1200)
    t = p2.evaluate("document.body.innerText").lower()
    chk('nutrient cover' in t and 'minimums' in t and 'fibre' in t, 'carer page shows nutrient cover with minimums wording')
    # off: page says it is not shown
    pg.bring_to_front(); ev("mhShareToggle('nutrients', false)"); pl, url = link()
    p2.goto('http://localhost:5757/carer.html#' + url.split('#', 1)[1]); p2.reload(); p2.wait_for_timeout(1200); t = p2.evaluate("document.body.innerText").lower()
    chk('nutrient cover' in t.split('not shown')[-1] if 'not shown' in t else False, 'off: the not-shown line names nutrient cover ' + repr(t[-300:]))
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
