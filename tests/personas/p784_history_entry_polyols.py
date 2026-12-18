"""p784 (18 Dec 2026): History entry rows show carbs the same way as Today's log lines (carb method, polyols beside it). Invented data."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings()
d = (date.today() - timedelta(days=1)).strftime('%d/%m/%y')
day = {'date': d, 'mode': 'standard', 'notes': 'standard', 'totals': {'kcal': 500, 'protein': 20, 'carbs': 40, 'polyols': 30, 'fat': 10}, 'log': [
    {'id': 991, 'time': '08:00', 'description': 'Zzqx sweets', 'kcal': 500, 'protein': 20, 'carbs': 40, 'polyols': 30, 'fat': 10},
    {'id': 992, 'time': '09:00', 'description': 'Zzqx plain', 'kcal': 100, 'protein': 5, 'carbs': 7, 'fat': 1}]}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(3000); ev = page.evaluate
    ev("state.history=" + json.dumps([day]) + "; saveState()")
    def rows():
        ev("renderHistory()"); page.wait_for_timeout(400)
        return ev("[...document.querySelectorAll('.hist-entry-macros')].map(e=>e.innerText)")
    ev("localStorage.setItem('mh_carb_method','net');0"); r = rows()
    if not any('10g C' in x and '40g total' in x and '30g polyols' in x for x in r): f.add('BUG', f'net: sweets row {r}')
    if not any('7g C' in x and 'polyols' not in x for x in r): f.add('BUG', f'net: plain row changed {r}')
    ev("localStorage.setItem('mh_carb_method','gross');0"); r = rows()
    if not any('40g C' in x and '10g if polyols' in x for x in r): f.add('BUG', f'total: sweets row {r}')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
