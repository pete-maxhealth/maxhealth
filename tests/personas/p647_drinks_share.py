"""Persona 647 (v3.10.1641): Drinks in the carer/clinician share, opt-in. Off by default, no role preset turns it on, link carries counts only (no drink names), carer page shows it, off = named in "not shown"."""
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
        ev("generateCarerLink()"); pg.wait_for_timeout(400); return ev("document.querySelector('#carerLinkOutput textarea').value")
    def payload(u):
        raw = base64.b64decode(u.split('#', 1)[1]).decode('latin1')
        try: return json.loads(urllib.parse.unquote(raw))
        except Exception: return json.loads(raw.encode('latin1').decode('utf-8'))
    ev("switchTab('settings'); try{switchSubTab('settings','manage')}catch(e){}; mhShareRender()"); pg.wait_for_timeout(300)
    chk(ev("document.querySelector('#shareItems [data-k=drinks]')!==null"), 'no switch for Drinks')
    chk(not ev("document.querySelector('#shareItems [data-k=drinks]').checked"), 'must be OFF by default')
    for role in ('carer', 'clin', 'diab', 'onc', 'pt'):
        ev(f"mhShareRole('{role}')"); chk(not ev("mhSharePrefs().items.drinks"), f'role {role} switched it on')
    ev("mhShareRole('carer')"); pl = payload(link())
    chk('drinks' not in pl and 'drinks' in pl.get('off', []), 'default link must not carry drinks and must list it as off')
    ev("saveLibrary([{name:'Pint Of Lager',kcal:200,protein:2,carbs:12,fat:0,portion:'568ml',abv:4.2,categories:['alcohol','drinks: beer']}])")
    ev("""(() => { const f = n => { const d = new Date(); d.setDate(d.getDate() - n); return String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2); };
      state.history = state.history.filter(h => !/^\\d\\d\\/\\d\\d\\/\\d\\d$/.test(h.date)).concat(Array.from({length: 10}, (_, i) => ({ date: f(i), totals: {kcal: 2000, protein: 100, carbs: 40, fat: 80}, log: i < 3 ? [{name:'Pint Of Lager', description:'Pint Of Lager', kcal:200, carbs:12, protein:2, fat:0, amount:'568ml', items:[{name:'Pint Of Lager', amount:'568ml'}]}] : [{name:'Eggs', description:'Eggs', kcal:150, carbs:1, protein:12, fat:10}] }))); saveState(); })()""")
    ev("mhShareToggle('drinks', true)"); u = link(); pl = payload(u)
    d = pl.get('drinks'); chk(isinstance(d, dict), 'link carries drinks when on: ' + repr(d))
    if isinstance(d, dict):
        chk(d['drinkDays'] == 3 and d['alcDays'] == 3, f'3 drink days expected: {d}')
        chk(abs(d['units'] - 7.2) < 0.15, f'3 pints of 4.2% = about 7.2 units: {d}')
    chk('Lager' not in json.dumps(pl), 'drink names leaked into the link')
    chk('drinks' in pl['shared'] and 'drinks' not in pl.get('off', []), 'shared/off lists')
    p2 = ctx.new_page(); p2.on('pageerror', lambda e: errs.append('carer: ' + str(e)[:150]))
    p2.goto('http://localhost:5757/carer.html#' + u.split('#', 1)[1]); p2.wait_for_timeout(1200)
    t = p2.evaluate("document.body.innerText").lower()
    chk('days with a drink' in t and '3 of' in t and 'alcohol units' in t, 'carer page shows Drinks: ' + t[:200])
    pg.bring_to_front(); ev("mhShareToggle('drinks', false)"); u = link()
    p2.goto('http://localhost:5757/carer.html#' + u.split('#', 1)[1]); p2.reload(); p2.wait_for_timeout(1200); t = p2.evaluate("document.body.innerText").lower()
    chk('days with a drink' not in t, 'off: drinks must not show'); chk('drinks' in t.split('not shown')[-1] if 'not shown' in t else False, 'off: not-shown line names drinks')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
