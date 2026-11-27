"""Persona 587 (v3.10.1545): Screen check lives with the other diagnostics (Pete 27 Nov: "it's a diagnostic tool, so should be with the rest"), no longer in About; result shows even when that card is shut, saved open/shut state untouched; search finds it there. Demo persona."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(1800)
    ev("switchTab('settings', document.getElementById('maintab-settings'))"); page.wait_for_timeout(600)
    if not ev("!!document.querySelector('#set-healthcheck-wrap #mhScreenCheckBtn') && !!document.querySelector('#set-healthcheck-wrap #mhScreenCheckOut')"): f.add('BUG', 'Screen check not inside the Diagnostics card')
    if ev("!!document.querySelector('#set-about-wrap #mhScreenCheckBtn')"): f.add('BUG', 'Screen check still in About')
    if ev("(SITE_SEARCH_SETTINGS.find(x=>x.label==='Screen check')||{}).key") != 'set-healthcheck': f.add('BUG', 'search entry does not point at Diagnostics')
    ev("localStorage.setItem('mh_collapse_set-healthcheck','closed'); applySectionState('set-healthcheck','set-healthcheck-wrap','set-healthcheck-icon',false)")
    ev("localStorage.setItem('mh_collapse_set-healthcheck','open'); if(document.getElementById('advanced-tools-wrap').style.display!=='none') toggleAdvancedTools()"); page.wait_for_timeout(200)
    ev("siteSearchOpenSettings('set-healthcheck','manage','settings','')"); page.wait_for_timeout(1500)
    if not ev("(()=>{const b=document.getElementById('mhScreenCheckBtn');return b.offsetParent!==null})()"): f.add('BUG', 'search for Screen check does not open Advanced and show the button')
    ev("localStorage.setItem('mh_collapse_set-healthcheck','closed'); applySectionState('set-healthcheck','set-healthcheck-wrap','set-healthcheck-icon',false)")
    ev("mhScreenCheck()"); page.wait_for_function("document.getElementById('mhScreenCheckOut').textContent.includes('Looked at')", timeout=60000)
    if not ev("(()=>{const o=document.getElementById('mhScreenCheckOut');return o.offsetParent!==null&&o.getBoundingClientRect().height>20})()"): f.add('BUG', 'result not visible with the card shut')
    if ev("localStorage.getItem('mh_collapse_set-healthcheck')") != 'closed': f.add('BUG', 'saved open/shut state changed')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
