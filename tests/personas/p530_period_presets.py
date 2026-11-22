"""Persona 530: Compare Two Periods (Trends) gets one-tap windows (last 7 vs the 7 before, last 30 vs the 30 before), exercise and symptom rows, and an AI read of the comparison.
Replaces the separate 'week at a glance' card (v3.10.1474, retired: it overlapped this one). Covers: presets set the right dates and highlight, editing a date clears the highlight, Standard resets,
unknown is shown as a dash not zero, the AI text carries both periods and 'no data', choices survive a reload, the retired card is gone everywhere. NOT covered: the phone, a real AI reply."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
iso = lambda n: (date.today() - timedelta(days=n)).isoformat()
def day(n, kcal, steps=0, wt=0, ex=0, sym=None):
    d = {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'weight': wt, 'steps': steps, 'log': [{'id': n*10+1, 'time': '12:00', 'description': 'Zzqx Meal', 'kcal': kcal, 'protein': 50, 'carbs': 20, 'fat': 30}], 'totals': {'kcal': kcal, 'protein': 50, 'carbs': 20, 'fat': 30}}
    if ex: d['exercises'] = [{'name': 'Walk', 'type': 'Walk', 'duration': ex, 'kcal': 100}]
    if sym is not None: d['symptoms'] = {'fatigue': sym}
    return d
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    # recent week (days 1-7): 1500 kcal, exercise on 3 days, no symptoms; week before (days 8-14): 2000 kcal, symptoms on 4 days
    h = [day(n, 1500, 8000, 80.0 if n in (1, 7) else 0, 30 if n in (1, 2, 3) else 0) for n in range(1, 8)] + [day(n, 2000, 5000, 0, 0, 4 if n in (8, 9, 10, 11) else None) for n in range(8, 15)]
    ev("state.history = " + json.dumps(h) + "; saveState()")
    ev("switchTab('insights'); try{switchSubTab('insights','trends')}catch(e){}"); pg.wait_for_timeout(800); ev("renderPeriodCompareCard()")
    chk(ev("!!document.querySelector('#pcmpPresets [data-preset=\"7\"]') && !!document.querySelector('#pcmpPresets [data-preset=\"30\"]') && !!document.querySelector('#pcmpPresets [data-preset=\"0\"]')"), 'preset chips present')
    ev("mhPcmpPreset(7)"); cfg = ev("JSON.parse(localStorage.getItem('mh_pcmp'))")
    chk(cfg['a'] == [iso(7), iso(1)] and cfg['b'] == [iso(14), iso(8)], f'7-day preset dates {cfg}')
    chk(ev("document.querySelector('#pcmpPresets [data-preset=\"7\"]').classList.contains('active')"), 'preset highlighted')
    t = ev("document.getElementById('trends-periodcmp-wrap').innerText")
    chk('1,500' in t and '2,000' in t, 'kcal 1500 vs 2000: ' + t[:300])
    chk('Exercise min / day' in t, 'exercise row'); chk('Symptom load' in t, 'symptom row (baseline has 4 days)')
    ex = ev("[...document.querySelectorAll('#trends-periodcmp-wrap > div')].find(d=>d.innerText.startsWith('Exercise min')).innerText"); chk('30' in ex and '—' in ex, 'exercise: 30 recent, dash (not zero) for baseline: ' + ex)
    sy = ev("[...document.querySelectorAll('#trends-periodcmp-wrap > div')].find(d=>d.innerText.startsWith('Symptom')).innerText"); chk('—' in sy and '4.0' in sy, 'symptoms: dash recent, 4.0 baseline: ' + sy)
    # AI text
    tx = ev("mhPcmpText()"); chk('recent 1,500' in tx and 'baseline 2,000' in tx and 'no data' in tx and 'Zzqx' not in tx, 'AI block: ' + tx[:400])
    chk(ev("!!document.getElementById('pcmpAiBtn')"), 'AI button')
    # manual edit clears the highlight; Standard resets
    ev("mhPcmpSet('a', 0, '" + iso(6) + "')"); chk(not ev("document.querySelector('#pcmpPresets .active')"), 'editing a date clears the preset highlight')
    ev("mhPcmpPreset(30)"); cfg = ev("JSON.parse(localStorage.getItem('mh_pcmp'))"); chk(cfg['a'] == [iso(30), iso(1)] and cfg['b'] == [iso(60), iso(31)], f'30-day dates {cfg}')
    pg.reload(); pg.wait_for_timeout(1500); ev("switchTab('insights'); try{switchSubTab('insights','trends')}catch(e){}"); pg.wait_for_timeout(600); ev("renderPeriodCompareCard()")
    chk(ev("document.querySelector('#pcmpPresets [data-preset=\"30\"]').classList.contains('active')"), 'choice survives a reload')
    ev("document.getElementById('trends-periodcmp-wrap').scrollIntoView()"); pg.screenshot(path='/tmp/p530_presets.png')
    ev("document.querySelector('#pcmpPresets [data-preset=\"0\"]').click()"); chk(ev("localStorage.getItem('mh_pcmp')") is None, 'Standard clears the saved choice')
    # the retired card is gone
    chk(ev("!document.getElementById('rpt-weekcard') && !GENERIC_DEFAULT_ORDER.reports.includes('rpt-week') && typeof renderWeekGlance==='undefined'"), 'week card fully removed')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
