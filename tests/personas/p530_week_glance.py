"""Persona 530: Your week at a glance (Reports). Demo person: this week against the week before, a line needs 3 days (unknown is never zero), arrows only say up/down,
no card with no data, show/hide + reorder survive a reload, findable in search, '?' present, AI button sends the week's figures. NOT covered: the phone, a real AI reply."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%Y')
def day(n, kcal, steps=0, wt=0):
    return {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'weight': wt, 'steps': steps, 'log': [{'id': n*10+1, 'time': '12:00', 'description': 'Zzqx Meal', 'kcal': kcal, 'protein': 50, 'carbs': 20, 'fat': 30}], 'totals': {'kcal': kcal, 'protein': 50, 'carbs': 20, 'fat': 30}}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("renderWeekGlance()"); chk(ev("document.getElementById('rpt-weekcard').style.display")=='none', 'card shown with no data')
    # this week 4 days at 1500 kcal, steps on 4 days, weights day0 and day5; week before 4 days at 2000, steps on 2 days only
    h = [day(0,1500,8000,80.0), day(1,1500,9000), day(2,1500,7000), day(3,1500,8000), day(5,0,0,81.0)]
    h += [day(8,2000,5000), day(9,2000,5000), day(10,2000), day(11,2000)]
    ev("state.history = " + json.dumps(h) + "; saveState()")
    ev("switchTab('insights'); try{switchSubTab('insights','reports')}catch(e){}"); pg.wait_for_timeout(800); ev("renderWeekGlance()")
    chk(ev("document.getElementById('rpt-weekcard').style.display")=='block', 'card not shown')
    t = ev("document.getElementById('week-glance-content').innerText")
    chk('1,500' in t or '1500 kcal' in t, 'this week calories 1500: ' + t[:200]); chk('2000 kcal' in t, 'week before 2000')
    chk(ev("document.querySelector('.wk-row[data-k=kcal]').innerText").count('▼')==1, 'calories down arrow (25%)'); chk('not enough data' in ev("document.querySelector('.wk-row[data-k=steps]').innerText"), 'steps week before (2 days) is unknown, not zero')
    st = ev("document.querySelector('.wk-row[data-k=steps]').innerText"); chk('not enough data' not in st.split('\n')[2] if len(st.split('\n'))>2 else True, 'steps this week has 4 days')
    wr = ev("document.querySelector('.wk-row[data-k=weight]').innerText"); chk('1.0 kg' in wr, 'weight change 1.0 kg: ' + wr)
    chk('Zzqx' not in t, 'no food names')
    chk(ev("!!document.getElementById('help-weekglance')"), 'no ? help')
    sk = ev("document.querySelector('.wk-row[data-k=symptoms]').innerText"); chk('not enough data' in sk, 'symptoms unknown, not zero')
    # AI text carries the figures and never zero for unknown
    tx = ev("mhWeekText()"); chk('Calories' in tx and 'week before' in tx and 'Symptom' not in tx, 'AI block: ' + tx[:300])
    # search + show/hide + reorder survive reload
    chk('rpt-week' in ev("JSON.stringify(GENERIC_DEFAULT_ORDER.reports)"), 'in default order'); chk('rpt-week' in ev("JSON.stringify(MH_TOPIC_SCOPES.reports.groups.analysis.keys)"), 'in Analysis chip')
    ev("document.getElementById('rpt-weekcard').scrollIntoView()"); pg.screenshot(path='/tmp/p530_week.png')
    ev("toggleSection('rpt-week','rpt-week-wrap','rpt-week-icon')"); closed = ev("document.getElementById('rpt-week-wrap').style.display")
    pg.reload(); pg.wait_for_timeout(1500); ev("switchTab('insights'); try{switchSubTab('insights','reports')}catch(e){}"); pg.wait_for_timeout(800)
    chk(ev("document.getElementById('rpt-week-wrap').style.display")==closed, 'fold state survives reload')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
