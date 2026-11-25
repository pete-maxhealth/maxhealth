"""Persona 557: Workout sessions in the carer/clinician share (opt-in). Off by default, role presets do not switch it on, absent from the link until on;
once on the link holds kind/date/minutes/distance only (no heart rate, no route), the carer page lists them, and the 'not shown' line names it when off."""
import sys, json, base64, urllib.parse; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("startDemoMode('alex')"); pg.wait_for_timeout(3500)
    def link():
        ev("generateCarerLink()"); pg.wait_for_timeout(400)
        u = ev("document.querySelector('#carerLinkOutput textarea').value")
        return json.loads(base64.b64decode(u.split('#', 1)[1]).decode('utf8')), u
    ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}; mhShareRender()"); pg.wait_for_timeout(300)
    chk(ev("document.querySelector('#shareItems [data-k=workouts]')!==null"), 'no switch for Workout sessions')
    chk(not ev("document.querySelector('#shareItems [data-k=workouts]').checked"), 'must be OFF by default')
    for role in ('carer', 'clin', 'diab', 'onc', 'pt'):
        ev(f"mhShareRole('{role}')"); chk(not ev("mhSharePrefs().items.workouts"), f'role {role} switched it on')
    ev("mhShareRole('carer')"); pl, url = link()
    chk('wo' not in pl, 'default link must not carry workouts'); chk('workouts' in pl.get('off', []), 'off list names workouts')
    ev("mhShareToggle('workouts', true)"); pl, url = link()
    chk(pl.get('wo') and all(len(r) == 4 for r in pl['wo']), 'link carries sessions when on: ' + str(pl.get('wo'))[:120])
    chk('workouts' in pl['shared'], 'shared list names workouts')
    chk('hr' not in json.dumps(pl.get('wo')).lower() and 'route' not in json.dumps(pl).lower(), 'no heart rate or route in the link')
    p2 = ctx.new_page(); p2.on('pageerror', lambda e: errs.append('carer: ' + str(e)[:150]))
    p2.goto('http://localhost:5757/carer.html#' + url.split('#', 1)[1]); p2.wait_for_timeout(1200)
    t = p2.evaluate("document.body.innerText")
    chk('workout sessions' in t.lower() and ' min' in t, 'carer page lists the sessions')
    pg.bring_to_front(); ev("mhShareToggle('workouts', false)"); pl, url = link()
    p2.goto('http://localhost:5757/carer.html#' + url.split('#', 1)[1]); p2.reload(); p2.wait_for_timeout(1200); t = p2.evaluate("document.body.innerText").lower()
    chk('workout sessions' in t.split('not shown')[-1] if 'not shown' in t else False, 'off: the not-shown line names workout sessions')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
