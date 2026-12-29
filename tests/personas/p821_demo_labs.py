"""Persona 821 : the demo shows its own sample blood results, never the real ones, and the real ones come back (exit and reload)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); errs = []
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:160])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200)
    ev("state.onboarded=true; saveState(); logLabPanel('02/03/26', {total_chol: 7.7}, [], 'Mine', {})")
    for pid in ('alex', None):
        ev(f"startDemoMode({repr(pid) if pid else 'DEMO_PERSONAS[1].id'})"); page.wait_for_timeout(2500)
        got = ev("loadLabResults().map(e => e.labName)")
        if not got or 'Mine' in got: f.add('BUG', f'demo lab results: {got}')
    ev("switchTabById('manage'); renderLabResultsSettings()"); page.wait_for_timeout(500)
    if '7.7' in ev("document.getElementById('labResultsContent').textContent"): f.add('BUG', 'real result shown in demo')
    for theme in ('light', 'dark'):
        ev(f"document.documentElement.setAttribute('data-theme','{theme}'); document.getElementById('title-set-labresults').scrollIntoView()"); page.wait_for_timeout(400)
        page.screenshot(path=f'/tmp/labs_card_{theme}.png')
        ev("openLabPanelModal(loadLabResults()[0].id)"); page.wait_for_timeout(300)
        ev("document.querySelector('#labPanelModal .lab-flag').scrollIntoView()"); page.wait_for_timeout(200)
        page.screenshot(path=f'/tmp/labs_form_{theme}.png'); ev("closeLabPanelModal()")
    ev("exitDemoMode()"); page.wait_for_timeout(3000)
    if ev("loadLabResults().map(e => e.labName)") != ['Mine']: f.add('BUG', f'real results not back after exit: {ev("loadLabResults()")}')
    ev("startDemoMode('alex')"); page.wait_for_timeout(2500); page.reload(); page.wait_for_timeout(2500)
    if ev("localStorage.getItem('mh_demo_active')") != '1': 
        if ev("loadLabResults().map(e => e.labName)") != ['Mine']: f.add('BUG', 'real results lost after a reload ended the demo')
    else:
        ev("exitDemoMode()"); page.wait_for_timeout(3000)
        if ev("loadLabResults().map(e => e.labName)") != ['Mine']: f.add('BUG', 'real results lost after reload then exit')
    if errs: f.add('BUG', f'page errors: {errs[:3]}')
    b.close()
print('findings', len(f)); sys.exit(1 if f else 0)
