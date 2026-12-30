"""Persona 830 (v3.10.1944): Sleep and Steps cards on Today: figures, four designs, tap a day, hide, move, fold, saved order kept, demo data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    # an arranged Today from before these cards keeps its order and gains them
    ev("""state.onboarded=true; saveState(); localStorage.setItem('mh_dashboard_order', JSON.stringify(['water','weight','daymode','ketosis','macros','mealplan','macroratio','fibre','goalcheck','symptoms','treatment','fasting','drinks','badges','log','guides']))""")
    o = ev("getDashboardOrder()")
    if o[0] != 'water' or o.index('dsleep') != o.index('macroratio') + 1 or 'dsteps' not in o: f.add('BUG', f'saved order not kept: {o}')
    ev("document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2500)
    ev("switchTabById('dash'); 0"); page.wait_for_timeout(1500)
    txt = lambda k: ev(f"document.getElementById('mhDesign-{k}').innerText")
    if 'h ' not in txt('dsleep'): f.add('BUG', f'no sleep figure: {txt("dsleep")}')
    if 'Target' not in txt('dsteps'): f.add('BUG', f'no steps figure: {txt("dsteps")}')
    for d in ('rings', 'bars', 'big', 'classic'):
        ev(f"mhCardDesignSet('dsleep','{d}', true)"); page.wait_for_timeout(900)
        if ev("['dsleep','dsteps'].some(k=>{const e=document.getElementById('mhDesign-'+k); return !e.offsetHeight || e.scrollWidth>e.clientWidth+1})"): f.add('BUG', f'{d}: card empty or off the side')
    ev("document.querySelector('#mhDesign-dsleep rect[onclick]').dispatchEvent(new MouseEvent('click',{bubbles:true}))")
    if ':' not in ev("document.getElementById('mhDay-sleep').textContent"): f.add('BUG', 'tapping a bar shows no day')
    ev("mhCardBody('dsleep')"); page.wait_for_timeout(300)
    if ev("document.getElementById('mhDesign-dsleep').offsetHeight"): f.add('BUG', 'fold does not fold')
    ev("mhCardBody('dsleep'); toggleDashboardSectionHidden('dsteps')"); page.wait_for_timeout(500)
    if ev("document.getElementById('dashSection-dsteps').offsetHeight"): f.add('BUG', 'hide does not hide')
    ev("toggleDashboardSectionHidden('dsteps')"); page.wait_for_timeout(500)
    if not ev("document.getElementById('dashSection-dsteps').offsetHeight"): f.add('BUG', 'show does not bring it back')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
