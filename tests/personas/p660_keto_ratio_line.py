"""Persona 660 (v3.10.1661): the fat/protein/carbs share of calories line sits under the Ketosis badge on Today, keto users only, once more than 200 kcal is logged; green and ticked at 65%+ fat, otherwise says what to aim for; hidden for non-keto and for a near-empty day."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    txt = lambda: ev("(()=>{const e=document.getElementById('ketosisRatioLine');return e?[getComputedStyle(e).display,e.textContent]:null})()")
    def setup(cond, fat, prot, carb):
        ev(f"localStorage.setItem('mh_condition','{cond}'); state.todayLog=[]; logFoods([{{name:'X',amount:'1',kcal:{fat*9+prot*4+carb*4},protein:{prot},fat:{fat},carbs:{carb},fibre:0}}],'X'); updateDashboard()"); page.wait_for_timeout(300)
    if ev("!document.getElementById('ketosisRatioLine')"): f.add('BUG', '1: line missing from Today')
    setup('gbm', 100, 40, 10)
    d, t = txt()
    if d == 'none' or 'Fat 82%' not in t: f.add('BUG', f'2: keto line should show fat share: {d} {t}')
    if '✓' not in t: f.add('BUG', f'3: 65%+ fat should be ticked: {t}')
    setup('gbm', 40, 80, 20)
    d, t = txt()
    if d == 'none' or 'aim for 65%+' not in t: f.add('BUG', f'4: low-fat day should say what to aim for: {t}')
    setup('gbm', 2, 5, 3)
    if txt()[0] != 'none': f.add('BUG', '5: near-empty day should hide the line')
    setup('t2_diabetes', 100, 40, 10)
    if txt()[0] != 'none': f.add('BUG', '6: non-keto must not show a ketosis ratio')
    setup('general', 100, 40, 10)
    if txt()[0] != 'none': f.add('BUG', '7: general condition must not show it')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
