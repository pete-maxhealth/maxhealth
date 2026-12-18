"""p783 (18 Dec 2026): average carbs in the Weekly summary, the clinician (oncology) view and the treatment-vs-standard stats follow the carb method, like the days-on-target count beside them (Net = total minus polyols). Invented data."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings()
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
def day(n):
    return {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'totals': {'kcal': 1600, 'protein': 100, 'carbs': 40, 'polyols': 30, 'fat': 60}, 'log': [
        {'id': n * 10 + 1, 'time': '08:00', 'description': 'Zzqx a', 'kcal': 1600, 'protein': 100, 'carbs': 40, 'polyols': 30, 'fat': 60}]}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(3000); ev = page.evaluate
    ev("(()=>{let e=document.getElementById('oncologyPeriod'); if(!e){e=document.createElement('select');e.id='oncologyPeriod';document.body.appendChild(e)} e.innerHTML='<option value=30>30</option>'; e.value='30'})()")
    ev("state.history=" + json.dumps([day(i) for i in range(1, 8)]) + "; state.todayLog=[]; saveState()")
    for method, want, unwant in (('net', '10g carbs', '40g carbs'), ('gross', '40g carbs', '10g carbs')):
        ev(f"localStorage.setItem('mh_carb_method','{method}');0")
        # the weekly summary covers the calendar week, so look at whichever week holds yesterday
        ev("generateOncologyView()"); page.wait_for_timeout(400)
        on = ev("window._oncologyText||''")
        wl = ('10g C' if method == 'net' else '40g C')
        if 'Avg: 1600kcal' not in on or wl not in on.split('Avg:')[1].split('\n')[0]: f.add('BUG', f'{method}: clinician view average line: {on.split("Avg:")[1].split(chr(10))[0] if "Avg:" in on else on[:100]}')
        ev("generateWeeklySummary()"); page.wait_for_timeout(400)
        wk = ev("window._weeklySummaryText||''")
        if 'Averages:' not in wk:
            if date.today().weekday() != 6: f.add('BUG', f'{method}: weekly summary produced no averages line')   # Sunday: yesterday is last week
        elif (('10g carbs' if method == 'net' else '40g carbs') not in wk.split('Averages:')[1].split('\n')[0]): f.add('BUG', f'{method}: weekly summary average: {wk.split("Averages:")[1].split(chr(10))[0]}')
    # treatment-vs-standard stats: same helper, checked on the source because it needs a treatment set up
    src = open(__file__.rsplit('/tests/', 1)[0] + '/maxhealth.html').read()
    if src.count("key === 'carbs' ? getEffectiveCarbsForDay(d)") < 3: f.add('BUG', 'treatment stats / cycle analysis average not routed through the carb method')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
