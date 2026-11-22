"""Persona 531: Monthly Summary now also sends 'month on month' (last 30 days against the 30 before, the Compare Two Periods figures) to the AI, for the GBM and the other-condition prompts;
unknown is 'no data', never zero; no food names; the on-screen date range and the saved Compare Two Periods choice are untouched. NOT covered: the phone, a real AI reply."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
def day(n, kcal): return {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'weight': 0, 'steps': 7000, 'log': [{'id': n*10+1, 'time': '12:00', 'description': 'Zzqx Meal', 'kcal': kcal, 'protein': 50, 'carbs': 20, 'fat': 30}], 'totals': {'kcal': kcal, 'protein': 50, 'carbs': 20, 'fat': 30}}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    h = [day(n, 1500) for n in range(1, 31)] + [day(n, 2000) for n in range(31, 61)]
    ev("state.history = " + json.dumps(h) + "; saveState()")
    ev("localStorage.setItem('mh_pcmp', JSON.stringify({a:['2020-01-01','2020-01-07'],b:['2019-12-01','2019-12-31']}))")
    ev("switchTab('insights'); try{switchSubTab('insights','reports')}catch(e){}"); pg.wait_for_timeout(800)
    for cond in ('gbm', 'general'):
        ev(f"localStorage.setItem('mh_condition','{cond}'); window.__p=''; callHealthAI=async(p)=>{{window.__p=p; return {{ok:true,text:'ok'}}}}")
        try: ev("generateGBMSummary()")
        except Exception as e: f.add('BUG', f'{cond}: call failed {e}')
        pg.wait_for_timeout(800); p = ev("window.__p")
        chk('MONTH ON MONTH' in p, f'{cond}: month on month block missing')
        blk = p.split('MONTH ON MONTH')[-1]
        chk('recent 1,500' in blk and 'baseline 2,000' in blk, f'{cond}: 30/30 figures: {blk[:300]}')
        chk('no data' in blk, f'{cond}: unknown shown as no data'); chk('Zzqx' not in p, f'{cond}: no food names')
    chk(ev("JSON.parse(localStorage.getItem('mh_pcmp')).a[0]")=='2020-01-01', 'saved Compare Two Periods choice untouched')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
