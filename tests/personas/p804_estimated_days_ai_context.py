"""Persona 804 (v3.10.1905): the AI context names estimated days (Missed day); with the Estimated days switch off their food is left out. A history with none adds no line."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("""window._H=(function(){const H=[];for(let n=2;n<=6;n++)H.push({date:('0'+n).slice(-2)+'/12/26',log:[],totals:{kcal:n==4?3000:2000,protein:100,carbs:20,fat:100},steps:6000});return H})()""")
    block = lambda: ev("patientContextBlock(buildPatientContext(JSON.parse(JSON.stringify(_H))))")
    days = lambda: ev("buildPatientContext(JSON.parse(JSON.stringify(_H))).n")
    ev("localStorage.removeItem('mh_est_in_avgs')")
    chk('ESTIMATED DAYS' not in block(), '1: line added with no estimated day')
    n0 = days(); ev("_H[2].estimated=true")
    t = block(); chk('ESTIMATED DAYS: 1 of these days (04/12/26)' in t, '2: estimated day not named'); chk(days() == n0, '3: ON should still count it')
    ev("mhEstSet(false)"); t = block()
    chk('left out of the food figures' in t, '4: OFF not stated'); chk(days() == n0 - 1, f'5: OFF should leave it out: {days()} vs {n0}')
    chk(not errs, f'6: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
