"""Persona 540: log-line carb figure follows the carb method (v3.10.1487). Covers: Total mode shows the total with 'if polyols were subtracted'; Net mode shows the net figure counted with the total beside it; no polyols leaves the line plain; the Today total agrees with the method; no page errors. NOT covered: the phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()")
    t = lambda: ev("mhCarbsWithPolyols(7.5, 5.7)")
    ev("localStorage.setItem('mh_carb_method','gross')"); a = t(); chk(a.startswith('7.5g C') and '1.8g if polyols were subtracted' in a and 'was' not in a, 'total mode: ' + a)
    ev("localStorage.setItem('mh_carb_method','net')"); b = t(); chk(b.startswith('1.8g C') and '7.5g total' in b and '5.7g polyols' in b, 'net mode: ' + b)
    chk(ev("mhCarbsWithPolyols(7.5, 0)") == '7.5g C', 'plain without polyols')
    ev("setCarbMethod('net', true)")
    ev("state.todayLog=[{id:1,time:'13:36',description:'Jam',amount:'30g',kcal:10,protein:0,fat:0,carbs:7.5,polyols:5.7,fibre:0.5}]; saveState(); updateDashboard(); if(typeof renderLog==='function')renderLog()"); pg.wait_for_timeout(400)
    txt = ev("document.getElementById('log-entry-1') ? document.getElementById('log-entry-1').innerText : 'none'"); chk('1.8g C' in txt, 'today line in net mode: ' + txt)
    chk(not errs, 'errors ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
