"""Persona 847 (v3.10.1959, Pete: the floating mic sat on the History search ✕): it slides to the edge when a control is under it, the control can be tapped, it comes back when clear, and it still works when tucked."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2000)
    ev("switchTab('log'); switchSubTab('log','hist')"); page.wait_for_timeout(800)
    # put the ✕ of the search box right under the mic
    ev("(()=>{const s=document.getElementById('histScroll'), x=document.querySelector('#histSearchWrap .mh-x'), m=document.getElementById('mhMaxFab'); s.style.paddingTop=(16 + m.offsetTop - x.getBoundingClientRect().top + 4)+'px'; })()"); page.wait_for_timeout(1300)
    tucked = ev("document.getElementById('mhMaxFab').classList.contains('mh-tuck')")
    top = ev("(()=>{const x=document.querySelector('#histSearchWrap .mh-x'), r=x.getBoundingClientRect(); return document.elementFromPoint(r.x+r.width/2, r.y+r.height/2)===x})()")
    if not tucked or not top: f.add('BUG', f'mic over the ✕: tucked={tucked} tappable={top}')
    r = ev("(()=>{const r=document.getElementById('mhMaxFab').getBoundingClientRect(); return [r.right, r.width, r.height]})()")
    if r[0] < 24 or r[2] < 24: f.add('BUG', f'tucked mic too small to tap {r}')
    ev("window.__tapped=0; window.mhMaxFabTap=()=>{window.__tapped++}; 0"); page.mouse.click(10, ev("(()=>{const r=document.getElementById('mhMaxFab').getBoundingClientRect(); return r.y+r.height/2})()"))
    if ev("window.__tapped") != 1: f.add('BUG', 'tucked mic does not respond')
    ev("switchTab('settings'); switchSubTab('settings','customise'); document.querySelectorAll('#view-settings button, #view-settings [onclick], #view-settings input, #view-settings select, #view-settings a, #view-settings label').forEach(e=>e.style.visibility='hidden'); 0"); page.wait_for_timeout(1300)
    if ev("document.getElementById('mhMaxFab').classList.contains('mh-tuck')"): f.add('BUG', 'stays tucked with nothing under it')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
