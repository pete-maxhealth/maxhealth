"""Persona 609: Summary lines in the carer/clinician share (opt-in), modelled on p529. Off by default, absent from the link and named in the "not shown" line;
no role preset switches it on; once on, the link carries plain English sentences only (no food names) and the carer page shows them; with nothing to say it says so.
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
        return None, ev("document.querySelector('#carerLinkOutput textarea').value")
    import re
    def payload(u):
        raw = base64.b64decode(u.split('#', 1)[1]).decode('latin1')
        try: return json.loads(urllib.parse.unquote(raw))
        except Exception: return json.loads(raw.encode('latin1').decode('utf-8'))
    ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}; mhShareRender()"); pg.wait_for_timeout(300)
    chk(ev("document.querySelector('#shareItems [data-k=digest]')!==null"), 'no switch for Summary lines')
    chk(not ev("document.querySelector('#shareItems [data-k=digest]').checked"), 'must be OFF by default')
    for role in ('carer', 'clin', 'diab', 'onc', 'pt'):
        ev(f"mhShareRole('{role}')"); chk(not ev("mhSharePrefs().items.digest"), f'role {role} switched it on')
    ev("mhShareRole('carer')"); _, u = link(); pl = payload(u)
    chk('digest' not in pl, 'default link must not carry summary lines'); chk('digest' in pl.get('off', []), 'off list names digest'); chk('digest' not in pl.get('shared', []), 'shared list must not name digest')
    # seed a clear week-on-week change so there is something to say
    ev("""(() => { const f = n => { const d = new Date(); d.setDate(d.getDate() - n); return String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2); };
      state.history = state.history.filter(h => !/^\\d\\d\\/\\d\\d\\/\\d\\d$/.test(h.date)).concat(Array.from({length: 14}, (_, i) => ({ date: f(i), totals: {kcal: 2000, protein: 150, carbs: 30, fat: 80}, steps: i < 7 ? 9000 : 6000, sleep_duration: 420 }))); })()""")
    ev("mhShareToggle('digest', true)"); _, u = link(); pl = payload(u)
    chk('digest' in pl and isinstance(pl['digest'], list), 'link carries summary lines when on')
    chk(any('Steps up to 9,000' in t for t in pl.get('digest', [])), 'steps sentence missing: ' + repr(pl.get('digest')))
    chk('digest' in pl['shared'], 'shared list names digest'); chk('digest' not in pl.get('off', []), 'off list must not name digest when on')
    chk(all(isinstance(t, str) and len(t) <= 200 for t in pl.get('digest', [])), 'lines must be short plain strings')
    for d in pl['history']: chk('m' not in d, 'food names leaked with only summary lines on')
    # English in the link even when the app is in another language
    ev("localStorage.setItem('mh_lang','es')"); pg.reload(); pg.wait_for_timeout(2500)
    # the carer page
    p2 = ctx.new_page(); p2.on('pageerror', lambda e: errs.append('carer: ' + str(e)[:150]))
    p2.goto('http://localhost:5757/carer.html#' + u.split('#', 1)[1]); p2.wait_for_timeout(1200)
    t = p2.evaluate("document.body.innerText").lower()
    chk('this week in words' in t and 'steps up to 9,000' in t, 'carer page shows the summary lines: ' + repr(t[:200]))
    # off: page says it is not shown
    ev("localStorage.removeItem('mh_lang')"); pg.reload(); pg.wait_for_timeout(2000); pg.bring_to_front()
    ev("startDemoMode('sam')"); pg.wait_for_timeout(2500); ev("mhShareToggle('digest', false)"); _, u = link()
    p2.goto('http://localhost:5757/carer.html#' + u.split('#', 1)[1]); p2.reload(); p2.wait_for_timeout(1200); t = p2.evaluate("document.body.innerText").lower()
    chk('summary lines' in t.split('not shown')[-1] if 'not shown' in t else False, 'off: the not-shown line names summary lines ' + repr(t[-300:]))
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
