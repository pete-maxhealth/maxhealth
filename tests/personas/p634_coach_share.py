"""Persona 634: Coach note in the carer/clinician share (opt-in), modelled on p609. Not offered with no real Coach note; once there is one, a switch OFF by default,
no role preset switches it on, absent from the link and named in "not shown"; on, the link carries the four parts and the carer page shows them; a demo sample note is never shared.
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
    ev("state.coachNotes = []; switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}; mhShareRender()"); pg.wait_for_timeout(300)
    chk(ev("document.querySelector('#shareItems [data-k=coach]')===null"), 'switch must not be offered with no Coach note')
    u = link(); pl = payload(u); chk('coach' not in pl.get('off', []), 'off list must not name coach when none is offered')
    ev("state.coachNotes = [{ t: Date.now(), sample: true, parts: ['a','b','c','d'] }]; mhShareRender()")
    chk(ev("document.querySelector('#shareItems [data-k=coach]')===null"), 'a demo sample note must not make the switch appear')
    ev("state.coachNotes = [{ t: 1765000000000, cov: { n: 7, meals: 6, sleep: 6, steps: 7 }, parts: ['Protein was steady.', 'Sleep is missing one day.', 'Late dinners match short sleep.', 'Finish dinner by 7pm.'] }]; mhShareRender()"); pg.wait_for_timeout(200)
    chk(ev("document.querySelector('#shareItems [data-k=coach]')!==null"), 'switch should appear with a real Coach note')
    chk(not ev("document.querySelector('#shareItems [data-k=coach]').checked"), 'must be OFF by default')
    for role in ('carer', 'clin', 'diab', 'onc', 'pt'):
        ev(f"mhShareRole('{role}')"); chk(not ev("mhSharePrefs().items.coach"), f'role {role} switched it on')
    ev("mhShareRole('carer')"); u = link(); pl = payload(u)
    chk('coach' not in pl, 'default link must not carry the Coach note'); chk('coach' in pl.get('off', []), 'off list names coach'); chk('coach' not in pl.get('shared', []), 'shared must not name coach')
    ev("mhShareToggle('coach', true)"); u = link(); pl = payload(u)
    chk('coach' in pl and len(pl['coach']['p']) == 4 and pl['coach']['n'] == 7, 'link carries the four parts when on: ' + repr(pl.get('coach')))
    chk('coach' in pl['shared'] and 'coach' not in pl.get('off', []), 'shared/off lists correct when on')
    p2 = ctx.new_page(); p2.on('pageerror', lambda e: errs.append('carer: ' + str(e)[:150]))
    p2.goto('http://localhost:5757/carer.html#' + u.split('#', 1)[1]); p2.wait_for_timeout(1200); t = p2.evaluate("document.body.innerText").lower()
    chk('coach note' in t and 'late dinners match short sleep' in t and 'not medical advice' in t, 'carer page shows the note: ' + repr(t[:200]))
    pg.bring_to_front(); ev("mhShareToggle('coach', false)"); u = link()
    p2.goto('http://localhost:5757/carer.html#' + u.split('#', 1)[1]); p2.reload(); p2.wait_for_timeout(1200); t = p2.evaluate("document.body.innerText").lower()
    chk('late dinners' not in t and 'coach note' in t.split('not shown')[-1] if 'not shown' in t else False, 'off: not shown line names coach note ' + repr(t[-200:]))
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
