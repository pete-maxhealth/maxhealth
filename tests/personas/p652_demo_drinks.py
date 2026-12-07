"""Persona 652 (v3.10.1646): Alex and Karen demo weeks carry sample drinks, so the Drinks card, water from drinks and the weekly alcohol chart show working in the demo; Doris etc. unchanged (no drinks)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); page = ctx.new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()")
    for pid, wantAlc in [('alex', True), ('karen', True), ('doris', False)]:
        ev(f"startDemoMode('{pid}')"); page.wait_for_timeout(2500)
        r = ev("(()=>{const lk=mhAlcLookup(); let drinks=0,units=0,water=0,names=new Set(); state.history.forEach(d=>(d.log||[]).forEach(e=>{ if(e.items&&e.items[0]&&e.waterMl!==undefined) water+=e.waterMl; })); state.history.forEach(d=>{const a=mhAlcoholLog(d.log||[],lk); drinks+=a.drinks; units+=a.units}); return {days:state.history.length,drinks,units:Math.round(units*10)/10,water, ctx: mhDrinksContext(state.history)}})()")
        if wantAlc and (r['drinks'] < 4 or r['units'] <= 0): f.add('BUG', f'{pid}: alcohol in the demo weeks: {r}')
        if wantAlc and r['water'] <= 0: f.add('BUG', f'{pid}: water from drinks: {r}')
        if wantAlc and 'drink day' not in r['ctx']: f.add('BUG', f'{pid}: DRINKS context line: {r}')
        if not wantAlc and r['drinks']: f.add('BUG', f'{pid}: unexpected drinks {r}')
        ev("switchTabById('today')"); page.wait_for_timeout(500); ev("mhDrinksRender()")
        t = ev("(document.getElementById('drinksRows')||{innerText:''}).innerText")
        if t.strip() == '' or 'No drinks in your Library' in t: f.add('BUG', f'{pid}: Drinks card rows show: {t[:80]}')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
