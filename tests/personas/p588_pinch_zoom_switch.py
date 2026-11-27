"""Persona 588 (v3.10.1546): Settings > Advanced "Allow pinch zoom". On by default (viewport allows zoom); off pins the viewport (replaced element, user-scalable=no) and hides the zoom chip; survives reload; Screen check reports it; findable by search; the zoom chip's Fit still works when on; Spanish. Demo persona."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(1800)
    vp = lambda: ev("document.querySelector('meta[name=viewport]').content")
    if 'user-scalable=no' in vp() or 'maximum-scale' in vp(): f.add('BUG', 'zoom not allowed by default: ' + vp())
    ev("siteSearchOpenSettings('set-pinchzoom','manage','settings','')"); page.wait_for_timeout(1500)
    if not ev("(()=>{const c=document.getElementById('settingPinchZoom');return !!c&&c.offsetParent!==null&&c.checked})()"): f.add('BUG', 'switch not found by search, visible and on by default')
    if not ev("!!document.querySelector('#set-pinchzoom-wrap .help-slot, #set-pinchzoom-wrap [id^=help-]')"): f.add('BUG', 'no "?" on the switch')
    page.click('#settingPinchZoom'); page.wait_for_timeout(300)
    if 'user-scalable=no' not in vp() or 'maximum-scale=1.0' not in vp(): f.add('BUG', 'off did not pin the viewport: ' + vp())
    if ev("document.querySelectorAll('meta[name=viewport]').length") != 1: f.add('BUG', 'more than one viewport element')
    ev("mhZoomCheck(1.5)"); page.wait_for_timeout(200)
    if ev("!!document.getElementById('mhZoomChip')"): f.add('BUG', 'zoom chip shown while zoom is off')
    page.reload(); page.wait_for_timeout(1800)
    if 'user-scalable=no' not in vp(): f.add('BUG', 'off did not survive a reload')
    ev("mhScreenCheck()"); page.wait_for_function("document.getElementById('mhScreenCheckOut').textContent.includes('Looked at')", timeout=60000)
    if 'Pinch zoom switched off' not in ev("document.getElementById('mhScreenCheckOut').textContent"): f.add('BUG', 'Screen check does not report pinch zoom off')
    ev("mhPinchSet(true)"); page.wait_for_timeout(300)
    if 'user-scalable' in vp(): f.add('BUG', 'on did not restore zoom: ' + vp())
    ev("mhZoomCheck(1.5)"); page.wait_for_timeout(200)
    if not ev("!!document.getElementById('mhZoomChip')"): f.add('BUG', 'zoom chip missing when zoom is on and zoomed in')
    ev("mhLangSet('es')"); page.wait_for_timeout(2500)
    ev("siteSearchOpenSettings('set-pinchzoom','manage','settings','')"); page.wait_for_timeout(1500)
    if 'Permitir zoom' not in ev("document.getElementById('set-pinchzoom-wrap').textContent"): f.add('BUG', 'not translated')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
