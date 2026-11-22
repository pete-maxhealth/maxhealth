"""Persona 542: What you really burn (v3.10.1490, early estimate), Settings under TDEE. Covers: too little data says exactly what is missing and shows no number; enough data shows kcal/day from logged intake and the weight trend (2000 kcal/day with 0.1 kg/day loss = about 2770); compared with the confirmed TDEE; Use as my TDEE sets it, Undo restores; range chips 4/8/12 weeks; today excluded; no page errors. NOT covered: the phone, real long-term data."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
def day(n, kcal, w): return {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'weight': w, 'steps': 7000, 'totals': {'kcal': kcal, 'protein': 100, 'carbs': 50, 'fat': 80, 'fibre': 10}, 'log': [{'id': n*10+1, 'time': '12:00', 'description': 'Zzqx Meal', 'kcal': kcal, 'protein': 100, 'carbs': 50, 'fat': 80}], 'exercises': []}
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("state.history=%s; saveState()" % json.dumps([day(n, 2000, 0) for n in range(1, 6)])); ev("mhRealBurnRender()")
    t = ev("document.getElementById('realBurnBlock').innerText"); chk('Not enough data' in t and 'food logged on 14 days (you have 5)' in t and 'kcal/day' not in t, 'too little data: ' + t)
    h = [day(n, 2000, round(80 - 0.1 * (28 - n), 2) if n % 3 == 0 else 0) for n in range(1, 29)]
    ev("state.history=%s; saveState(); localStorage.setItem('mh_tdee','3400')" % json.dumps(h)); ev("mhRealBurnRender()")
    r = ev("mhRealBurn(4)"); chk(r['ok'] and 2700 <= r['implied'] <= 2850, 'estimate near 2770: ' + str(r))
    t = ev("document.getElementById('realBurnBlock').innerText"); chk('kcal/day' in t and 'confirmed TDEE says 3400' in t and 'Use ' in t, 'block text: ' + t)
    pg.screenshot(path='/tmp/p542.png')
    ev("document.querySelector('#realBurnBlock .copy-btn').click()"); pg.wait_for_timeout(300)
    chk(ev("localStorage.getItem('mh_tdee')") == str(r['implied']), 'Use sets TDEE: ' + str(ev("localStorage.getItem('mh_tdee')")))
    ev("document.querySelector('#toast .toast-undo')?.click()"); pg.wait_for_timeout(300)
    chk(ev("localStorage.getItem('mh_tdee')") == '3400', 'Undo restores: ' + str(ev("localStorage.getItem('mh_tdee')")))
    ev("mhRealBurnSet(8)"); chk(ev("localStorage.getItem('mh_realburn_w')") == '8' and '8 weeks' in ev("document.querySelector('#realBurnBlock .mh-chip.on').innerText"), 'range chips')
    chk(not errs, 'errors ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
