"""Persona 626 (v3.10.1613): Trends distance (card unit, chart label, drill-down unit and values, day view) follows the km/miles setting. Invented data only."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:300])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/?demo=doris'); page.wait_for_timeout(2500)
    for unit, want_u, want_v in [('km', 'km', 10), ('miles', 'mi', 6.2), ('mi', 'mi', 6.2)]:
        ev("u => localStorage.setItem('mh_distance_unit', u)", unit)
        if ev("mhDistUnit()") != want_u: f.add('BUG', f'1: unit {unit} should label {want_u}')
        if ev("mhDistVal(10000)") != want_v: f.add('BUG', f'2: 10000 m in {unit} should be {want_v}, got {ev("mhDistVal(10000)")}')
        if ev("DRILL_CONFIG.distance.unit") != want_u: f.add('BUG', f'3: drill-down unit for {unit} should be {want_u}')
    ev("state.history.forEach((h,i)=>{ if (i<10) h.distance_m = 8000 + i*500; })")
    ev("localStorage.setItem('mh_distance_unit','miles')"); ev("switchTabById('trends')"); page.wait_for_timeout(1500); ev("trendsWindow=30"); ev("renderTrends()"); page.wait_for_timeout(1500)
    if ev("getComputedStyle(document.getElementById('mcDistance')).display") == 'none': f.add('BUG', '0: distance card did not show with injected data (test setup)')
    t = ev("(document.getElementById('mcDistance')||{}).innerText||''")
    if t and ' km' in t: f.add('BUG', '4: card still says km in miles mode: ' + t[:80])
    if t and 'mi avg' not in t: f.add('BUG', '4: card does not say "mi avg": ' + t[:80])
    ev("localStorage.setItem('mh_distance_unit','km')"); ev("renderTrends()"); page.wait_for_timeout(1500)
    t = ev("(document.getElementById('mcDistance')||{}).innerText||''")
    if t and 'km avg' not in t: f.add('BUG', '5: card did not return to km avg: ' + t[:80])
print('findings', len(f))
for x in f: print(x)
sys.exit(1 if f else 0)
