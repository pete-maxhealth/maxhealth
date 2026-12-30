"""Persona 833 (v3.10.1947): the six buttons under the message box share one shape and size in every visual style."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; switchTab('log'); switchSubTab('log','log'); 0"); page.wait_for_timeout(1200)
    for vt in ('none', 'vital', 'pulse', 'forge'):
        ev(f"setVisualTheme('{vt}')"); page.wait_for_timeout(400)
        sh = ev("['photoBtn','galleryBtn','searchBtn','pasteMealBtn','voiceBtn','barcodeBtn'].map(i=>{const e=document.getElementById(i);return getComputedStyle(e).borderRadius+' '+e.offsetWidth+'x'+e.offsetHeight})")
        if len(set(sh)) != 1: f.add('BUG', f'{vt}: {sh}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
