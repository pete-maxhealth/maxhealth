"""Persona 832 (v3.10.1946): Reports headings share one style with Today and Trends, none cut off, folding still works."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2500)
    ev("switchTab('insights'); switchSubTab('insights','reports'); 0"); page.wait_for_timeout(2000)
    st = ev("[...document.querySelectorAll('#reportsScroll .section-title, #reportsScroll .mh-rpt-part-label')].filter(e=>e.offsetHeight).map(e=>{const c=getComputedStyle(e); return c.fontSize+c.textTransform+c.color})")
    if len(st) < 3 or len(set(st)) != 1: f.add('BUG', f'headings differ: {set(st)}')
    if ev("[...document.querySelectorAll('#reportsScroll [id^=\"title-\"] span')].some(e=>e.offsetHeight&&getComputedStyle(e).textOverflow==='ellipsis'&&e.scrollWidth>e.clientWidth+1)"): f.add('BUG', 'a heading is cut off')
    before = ev("document.getElementById('title-rpt-summary').className")
    page.click('#title-rpt-summary'); page.wait_for_timeout(500)
    if ev("document.getElementById('title-rpt-summary').textContent").find('show') < 0: f.add('BUG', 'Summary does not fold')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
