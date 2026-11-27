"""Persona 573 (v3.10.1527): a steps (or weight) figure typed in History > Edit day totals is kept when the device CSV is imported again.
Reported 27 Nov 2026: 11k would not become 13103 because the re-import put the device figure back."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings()
D = date.today() - timedelta(days=1); dmy = D.strftime('%d/%m/%y'); iso = D.isoformat()
def csv(steps, weight): return 'date,steps,weight\n%s,%s,%s\n' % (iso, steps, weight)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.on('dialog', lambda d: d.accept()); page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    day = {'date': dmy, 'mode': 'standard', 'notes': '11000 steps', 'log': [{'id': 1, 'time': '12:00', 'description': 'x', 'kcal': 1500, 'protein': 100, 'fat': 60, 'carbs': 20}], 'totals': {'kcal': 1500, 'protein': 100, 'fat': 60, 'carbs': 20}, 'steps': 11000, 'weight': 92.9}
    ev("state.history=[%s]; saveState()" % json.dumps(day))
    get = lambda k: ev("state.history.find(h=>h.date==%s)[%s]" % (json.dumps(dmy), json.dumps(k)))
    imp = lambda s, w: (ev("importCombinedCSVText(%s, true)" % json.dumps(csv(s, w))), page.wait_for_timeout(700))
    ev("switchTab('history')"); page.wait_for_timeout(400)
    def openEdit():
        ev("histFilter='all'; renderHistory()"); page.wait_for_timeout(300)
        ev("editHistDayTotalsByDate(%s)" % json.dumps(dmy)); page.wait_for_timeout(300)
    imp(11000, 92.9)
    if get('steps') != 11000: f.add('BUG', '1: baseline device import')
    # type 13103 in the edit form
    openEdit()
    ev("document.getElementById('hday-steps-0').value='13103'; saveHistDayTotals(0)"); page.wait_for_timeout(400)
    if get('steps') != 13103: f.add('BUG', f"2: typed steps saved ({get('steps')})")
    imp(11000, 92.9)
    if get('steps') != 13103: f.add('BUG', f"3: typed steps survive the next sync ({get('steps')})")
    # untouched weight still follows the device
    imp(11000, 93.4)
    if get('weight') != 93.4: f.add('BUG', f"4: untyped weight follows device ({get('weight')})")
    # typed weight survives
    openEdit()
    ev("document.getElementById('hday-weight-0').value='91.5'; saveHistDayTotals(0)"); page.wait_for_timeout(400)
    imp(11000, 94.0)
    if abs((get('weight') or 0) - 91.5) > 0.06: f.add('BUG', f"5: typed weight survives ({get('weight')})")
    if get('steps') != 13103: f.add('BUG', '5b: steps still kept')
    # clearing the steps lets the device back in
    openEdit()
    ev("document.getElementById('hday-steps-0').value=''; saveHistDayTotals(0)"); page.wait_for_timeout(400)
    imp(12000, 94.0)
    if get('steps') != 12000: f.add('BUG', f"6: cleared steps let device back in ({get('steps')})")
    # notes tags: steps tag follows the saved figure and an "Exercise: 86min Walking" tag is not doubled by a save
    ev("state.history[0].notes='Exercise: 11k steps, Exercise: 86min Walking'; state.history[0].exercises=[{type:'walking',name:'Walking',duration:'86',effort:'Moderate',kcal:300}]; saveState()")
    openEdit(); ev("document.getElementById('hday-steps-0').value='13103'; saveHistDayTotals(0)"); page.wait_for_timeout(400)
    nt = get('notes')
    if nt.count('86min Walking') != 1: f.add('BUG', f'8: walk tag doubled: {nt}')
    if '13.1k steps' not in nt or '11k steps' in nt: f.add('BUG', f'9: steps tag follows the figure: {nt}')
    # the form says so
    openEdit()
    if 'kept when your devices sync' not in ev("document.getElementById('hday-steps-0').closest('div[style]').parentElement.parentElement.textContent"): f.add('BUG', '7: form note')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
