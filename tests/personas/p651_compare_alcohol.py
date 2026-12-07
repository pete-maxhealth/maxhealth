"""Persona 651 (v3.10.1645): Compare Two Periods gets an "Alcohol units / week" row (and a line in the AI text). Only when either period has alcohol; a period with none shows 0.0 when the other has some; absent when neither."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
def day(n, pint):
    lg = [{'id': n*10+1, 'time': '12:00', 'description': 'Zzqx Meal', 'name': 'Zzqx Meal', 'kcal': 1500, 'protein': 50, 'carbs': 20, 'fat': 30}]
    if pint: lg.append({'id': n*10+2, 'time': '19:00', 'description': 'Pint Of Lager', 'name': 'Pint Of Lager', 'kcal': 200, 'protein': 2, 'carbs': 12, 'fat': 0, 'amount': '568ml', 'items': [{'name': 'Pint Of Lager', 'amount': '568ml'}]})
    return {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'weight': 0, 'steps': 0, 'log': lg, 'totals': {'kcal': sum(e['kcal'] for e in lg), 'protein': 50, 'carbs': 32, 'fat': 30}}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("saveLibrary([{name:'Pint Of Lager',kcal:200,protein:2,carbs:12,fat:0,portion:'568ml',abv:4.2,categories:['alcohol','drinks: beer']}])")
    def run(h):
        ev("state.history = " + json.dumps(h) + "; saveState()"); ev("switchTab('insights'); try{switchSubTab('insights','trends')}catch(e){}"); pg.wait_for_timeout(600); ev("mhPcmpPreset(7)"); ev("renderPeriodCompareCard()")
        return ev("document.getElementById('trends-periodcmp-wrap').innerText"), ev("mhPcmpText()")
    # recent week: 7 pints (one a day) = 7 x 2.386 = 16.8 units (app rounds each pint to 2.4); baseline week none
    t, tx = run([day(n, True) for n in range(1, 8)] + [day(n, False) for n in range(8, 15)])
    chk('Alcohol units / week' in t, 'row present: ' + t[:300])
    row = ev("[...document.querySelectorAll('#trends-periodcmp-wrap > div')].find(d=>d.innerText.startsWith('Alcohol units'))?.innerText || ''")
    chk('16.8' in row and '0.0' in row, 'recent 16.8, baseline 0.0 (not a dash): ' + row)
    chk('Alcohol units a week' in tx and 'recent 16.8' in tx and 'baseline 0.0' in tx and 'Lager' not in tx, 'AI text: ' + tx[-300:])
    t, tx = run([day(n, False) for n in range(1, 15)])
    chk('Alcohol units' not in t and 'Alcohol units' not in tx, 'no row when neither period has alcohol')
    chk(not errs, 'page errors ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
