"""Persona 580 (v3.10.1539): the Phone to phone screen has a "?" explaining send by code and the locked file (encrypted on the phone, key half never sent, 10 minutes, once, anyone can receive, locked file with no internet) and it opens."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    p = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:200]))
    p.goto('http://localhost:5757/'); p.wait_for_timeout(1200); ev = p.evaluate
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove(); localStorage.setItem('mh_xfer_code','1')"); p.reload(); p.wait_for_timeout(1200)
    ev("document.getElementById('onboardingOverlay')?.remove(); mhxOpen()"); p.wait_for_timeout(700)
    if not ev("!!document.getElementById('help-xfercode')"): f.add('BUG', '1: no "?" help for send by code')
    else:
        ev("document.querySelector('[onclick*=\"help-xfercode\"]').click()"); p.wait_for_timeout(200)
        t = ev("document.getElementById('help-xfercode').textContent")
        if ev("getComputedStyle(document.getElementById('help-xfercode')).display") == 'none': f.add('BUG', '2: help does not open')
        for w in ('second half', '10 minutes', 'once', 'Anyone can receive', 'locked file', 'undo'):
            if w not in t: f.add('BUG', f'3: help missing "{w}"')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
