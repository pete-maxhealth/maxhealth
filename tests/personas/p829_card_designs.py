"""Persona 829 (v3.10.1943): Weight and Calories & macros each take a design (Classic, rings, bars, big numbers); same figures, remembered, all-cards, readable."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2000)
    ev("switchTabById('dash'); state.todayLog=[{id:1,description:'sample',kcal:980,protein:72,carbs:38,fat:54,time:'12:00'}]; updateDashboard(); 0"); page.wait_for_timeout(1200)
    vis = lambda sel: ev(f"(()=>{{const e=document.querySelector('{sel}'); return !!(e&&e.offsetHeight)}})()")
    if not vis('#dashSection-macros .progress-grid') or vis('#mhDesign-macros'): f.add('BUG', 'Classic is not the default')
    page.click('#dashSection-macros [title="Card design"]'); page.wait_for_timeout(300)
    if ev("document.querySelectorAll('#mhDesign-macros .hist-filter-btn').length") != 5: f.add('BUG', 'design buttons missing')
    for theme in ('light', 'midnight'):
        ev(f"applyTheme('{theme}')")
        for d in ('rings', 'bars', 'big'):
            ev(f"mhCardDesignSet('macros','{d}'); mhCardDesignSet('weight','{d}')"); page.wait_for_timeout(900)
            m = ev("document.getElementById('mhDesign-macros').innerText"); w = ev("document.getElementById('mhDesign-weight').innerText")
            for x in ('72g', '38g', '54g', '980'):
                if x not in m: f.add('BUG', f'{d}: food figure {x} missing: {m}')
            if ev("document.getElementById('displayWeight').textContent").replace('kg', '').strip() not in w: f.add('BUG', f'{d}: weight missing')
            if vis('#dashSection-macros .progress-grid') or vis('#dashSection-weight .weight-target'): f.add('BUG', f'{d}: classic still showing under it')
            if ev("[...document.querySelectorAll('.mh-design')].some(e=>e.scrollWidth>e.clientWidth+1)"): f.add('BUG', f'{d}: runs off the side')
    ev("mhCardDesignSet('weight','classic')"); page.wait_for_timeout(400)
    if not vis('#dashSection-weight .weight-target') or not vis('#mhDesign-macros'): f.add('BUG', 'cards are not independent')
    ev("mhCardDesignSet('macros','rings', true)"); page.wait_for_timeout(400)
    if ev("mhCardDesign('weight')") != 'rings': f.add('BUG', 'use on all cards did nothing')
    ev("document.querySelector('#dashSection-weight .mh-q').click()"); page.wait_for_timeout(300)
    if errs: f.add('BUG', f'page errors {errs[:2]}')
    ev("exitDemoMode && 0"); page.reload(); page.wait_for_timeout(2000)
    ev("mhCardDesignSet('weight','big')"); page.reload(); page.wait_for_timeout(2000)
    if ev("mhCardDesign('weight')") != 'big': f.add('BUG', 'choice not remembered')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
