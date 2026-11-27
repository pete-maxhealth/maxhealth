"""Persona 574 (v3.10.1531): when the page is zoomed in, a "Zoomed in. Tap to fit the screen" chip appears; tap fits (viewport meta briefly capped then restored); the x dismisses for the session; no chip at normal zoom."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    chip = lambda: ev("!!document.getElementById('mhZoomChip')")
    ev("mhZoomCheck(1)")
    if chip(): f.add('BUG', '1: no chip at normal zoom')
    ev("mhZoomCheck(1.4)")
    if not chip(): f.add('BUG', '2: chip when zoomed')
    if 'Zoomed in' not in ev("document.getElementById('mhZoomChip').textContent"): f.add('BUG', '3: chip text')
    orig = ev("document.querySelector('meta[name=viewport]').content")
    ev("mhZoomFit()"); page.wait_for_timeout(100)
    if 'maximum-scale=1.0' not in ev("document.querySelector('meta[name=viewport]').content"): f.add('BUG', '4: fit caps the viewport')
    page.wait_for_timeout(1100)
    if ev("document.querySelector('meta[name=viewport]').content") != orig: f.add('BUG', '5: viewport restored so pinch zoom still works')
    ev("mhZoomCheck(1)")
    if chip(): f.add('BUG', '6: chip goes at normal zoom')
    ev("mhZoomCheck(1.4)"); ev("document.querySelector('#mhZoomChip .mh-x').click()")
    if chip(): f.add('BUG', '7: x dismisses')
    ev("mhZoomCheck(1.4)")
    if chip(): f.add('BUG', '8: stays dismissed this session')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
