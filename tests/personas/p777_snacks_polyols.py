"""Persona 777 (v3.10.1867): the My snacks list follows the carb method and shows polyols (Pete's Sula sugar-free sweets: 91 g carbs of which 88 g polyols; the row said 111 g over the carb ceiling).
Net on: carbs shown are carbs minus polyols and the room is measured the same way; Total on: unchanged. Negative protein/fat shows as 0. NOT covered: a real phone."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 640}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    LIB = "saveLibrary([{name:'Sugar Free Sweets (Sula)',kcal:268,protein:0,carbs:91,polyols:88,fat:4.5,portion:'42g',categories:['sweet']},{name:'Odd Bears',kcal:149,protein:-0.1,carbs:13,polyols:10,fat:-0.1,portion:'30g',categories:['sweet']}]); state.todayLog=[]; window._mhSnackRows=[]; startTreatFlow()"
    rows = lambda: ev("(()=>{const a=[...document.querySelectorAll('.mh-treat-row')].map(e=>e.innerText).filter(t=>t.includes('Sula')); return a.slice(-1)})()")
    ev("localStorage.setItem('mh_condition','keto'); localStorage.setItem('mh_carb_method','net')"); ev(LIB); page.wait_for_timeout(400)
    r = ' | '.join(rows()); sw = [x for x in rows() if 'Sula' in x]
    chk(sw and '3 g carbs' in sw[0].replace('\n', ' ') and '88 g polyols' in sw[0].replace('\n', ' '), f'1: net mode should show 3 g carbs and 88 g polyols: {sw}')
    chk(sw and 'over your carb ceiling' not in sw[0], f'2: net mode: 3 g should not be over the ceiling: {sw}')
    chk(ev("mhSnackFoodBase({name:'x',carbs:91,polyols:88}).carbs") == 3, '3: base carbs net')
    ev("localStorage.setItem('mh_carb_method','gross')"); ev(LIB); page.wait_for_timeout(400)
    sw = [x for x in rows() if 'Sula' in x]
    chk(sw and '91 g carbs' in sw[0].replace('\n', ' ') and '88 g polyols' in sw[0], f'4: total mode shows 91 g carbs and still the polyols: {sw}')
    chk(ev("mhSnackFoodBase({name:'x',protein:-0.1,fat:-0.1,carbs:5}).protein") == 0 and ev("mhSnackFoodBase({name:'x',protein:-0.1,fat:-0.1,carbs:5}).fat") == 0, '5: negative protein/fat not clamped')
    ev("localStorage.setItem('mh_carb_method','net'); state.todayLog=[]; logFoods([{name:'Sweets',amount:'1',kcal:100,protein:0,carbs:30,polyols:30,fat:0,fibre:0}],'Sweets')")
    chk(ev("mhTreatRoom().carbs") == ev("Math.round(getTargets()[state.dayMode||'standard'].carbs || getTargets().standard.carbs)"), '6: room should not count polyols already eaten in net mode')
    chk(not errs, f'7: errors {errs}'); b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
