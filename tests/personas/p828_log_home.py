"""Persona 828 (v3.10.1942): the empty Log screen shows a greeting, today against your targets and a button per way of logging; hide is remembered; chat replaces it."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    def open_log():
        ev("state.onboarded=true; saveState(); const o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'; switchTab('log'); switchSubTab('log','log'); 0"); page.wait_for_timeout(1500)
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); open_log()
    vis = lambda sel: ev(f"(()=>{{const e=document.querySelector('{sel}'); return !!(e&&e.offsetHeight)}})()")
    if not vis('#mhLogHome') or ev("document.querySelectorAll('.mh-lh-tile').length") != 6: f.add('BUG', 'start panel or its six buttons missing')
    ev("state.todayLog=[{id:1,description:'test food',kcal:200,protein:20,carbs:5,fat:8}]; saveState(); mhLogHomeRender()")
    t = ev("document.getElementById('mhLhToday').textContent")
    want = ev("TARGETS[state.dayMode].protein")
    if '20g' not in t or '200 kcal' not in t or f'/ {want}g' not in t: f.add('BUG', f'today so far wrong: {t}')
    for k in ('search',):
        page.click('#mhLh-' + k); page.wait_for_timeout(700)
        if not vis('#foodSearchPanel'): f.add('BUG', 'My foods does not open the search')
        page.reload(); page.wait_for_timeout(1500); open_log()
    page.click('#mhLh-type')
    if ev("document.activeElement.id") != 'chatInput': f.add('BUG', 'Type it does not focus the box')
    page.click('#mhLh-recipes'); page.wait_for_timeout(1200)
    if not vis('#lib-recipes-wrap') and not vis('#view-library'): f.add('BUG', 'Recipes does not open the recipes')
    open_log(); page.click('.mh-lh-eye'); page.reload(); page.wait_for_timeout(1500); open_log()
    if vis('.mh-lh-grid') or not vis('.mh-lh-eye'): f.add('BUG', 'hide not remembered, or no way back')
    page.click('.mh-lh-eye')
    if not vis('.mh-lh-grid'): f.add('BUG', 'show does not bring it back')
    ev("addBubble('hello','user'); 0")
    if vis('#mhLogHome'): f.add('BUG', 'panel stays once chatting')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
