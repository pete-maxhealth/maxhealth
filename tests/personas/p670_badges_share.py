"""Persona 670 (v3.10.1673+): Streak badges in the carer/clinician share (opt-in), modelled on p609. Not offered while badges are off; off by default once on; no role
preset switches it on; once on, the link carries runs and earned levels only (no food names) and the carer page shows them; off, the page names it under not shown.
NOT covered: the phone."""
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
    def link():
        ev("generateCarerLink()"); pg.wait_for_timeout(400)
        return ev("document.querySelector('#carerLinkOutput textarea').value")
    def payload(u):
        raw = base64.b64decode(u.split('#', 1)[1]).decode('latin1')
        try: return json.loads(urllib.parse.unquote(raw))
        except Exception: return json.loads(raw.encode('latin1').decode('utf-8'))
    ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}; window._mhBadgesDemo.on = false; mhShareRender()"); pg.wait_for_timeout(300)
    chk(not ev("document.querySelector('#shareItems [data-k=badges]')!==null"), '1: no badges switch while badges are off')
    ev("window._mhBadgesDemo.on = true; mhShareRender()")
    chk(ev("document.querySelector('#shareItems [data-k=badges]')!==null"), '2: switch appears once badges are on')
    chk(not ev("document.querySelector('#shareItems [data-k=badges]').checked"), '3: OFF by default')
    for role in ('carer', 'clin', 'diab', 'onc', 'pt'):
        ev(f"mhShareRole('{role}')"); chk(not ev("mhSharePrefs().items.badges"), f'4: role {role} switched it on')
    ev("mhShareRole('carer')"); pl = payload(link())
    chk('badges' not in pl, '5: default link must not carry badges'); chk('badges' not in pl['shared'], '6: shared list must not name badges')
    ev("mhBadgesEvaluate(mhBadgesLoad())"); ev("mhShareToggle('badges', true)"); u = link(); pl = payload(u)
    chk(isinstance(pl.get('badges'), list) and pl['badges'], f'7: link carries badges when on: {pl.get("badges")}')
    chk(all(isinstance(r[0], str) and isinstance(r[1], int) and isinstance(r[2], int) and isinstance(r[3], list) for r in pl.get('badges', [])), '8: rows are [title, now, best, levels]')
    chk('badges' in pl['shared'], '9: shared list names badges')
    for d in pl['history']: chk('m' not in d, '10: food names leaked with only badges on')
    p2 = ctx.new_page(); p2.on('pageerror', lambda e: errs.append('carer: ' + str(e)[:150]))
    p2.goto('http://localhost:5757/carer.html#' + u.split('#', 1)[1]); p2.wait_for_timeout(1200)
    t = p2.evaluate("document.body.innerText").lower()
    chk('streak badges' in t and 'logging streak' in t, '11: carer page shows the badges: ' + repr(t[:200]))
    pg.bring_to_front(); ev("mhShareToggle('badges', false)"); u = link()
    p2.goto('http://localhost:5757/carer.html#' + u.split('#', 1)[1]); p2.reload(); p2.wait_for_timeout(1200); t = p2.evaluate("document.body.innerText").lower()
    chk('streak badges' in t.split('not shown')[-1] if 'not shown' in t else False, '12: off: the not-shown line names streak badges ' + repr(t[-300:]))
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
