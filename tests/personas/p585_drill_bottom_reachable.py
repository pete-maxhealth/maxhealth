"""Persona 585 (v3.10.1544): the metric drill (Calories etc.) and Compare screens must size to the visible area, not 100vh (Chrome custom tab with the address bar showed the bottom cut off, Steve 27 Nov). Checks the scroll box fits its overlay, the last card can be scrolled fully into view at a short phone height, and that no inline sheet height uses vh without a dvh partner. Demo persona."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
html = open('/home/claude/maxhealth/maxhealth.html').read()
if 'height:100vh;overflow-y:scroll' in html: f.add('BUG', 'a scroll box still uses height:100vh')
bad = [m.group(0) for m in re.finditer(r'max-height:\d+vh;(?!max-height)', html)]
if bad: f.add('BUG', f'{len(bad)} max-height vh without dvh, e.g. {bad[:2]}')
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 360, 'height': 560}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(1800)
    ev("openMetricDrill('calories')"); page.wait_for_timeout(1200)
    r = ev("""(()=>{const o=document.getElementById('metricDrillOverlay'),s=document.getElementById('metricDrillScroll');const ob=o.getBoundingClientRect(),sb=s.getBoundingClientRect();
      s.scrollTop=s.scrollHeight; const kids=[...s.querySelectorAll('*')].filter(e=>e.offsetHeight>0); let low=0; kids.forEach(e=>{low=Math.max(low,e.getBoundingClientRect().bottom)});
      return {ob:ob.bottom,sb:sb.bottom,ih:innerHeight,low:low,sh:s.scrollHeight,ch:s.clientHeight}})()""")
    page.wait_for_timeout(300)
    if abs(r['sb'] - r['ob']) > 1: f.add('BUG', f'scroll box does not fit overlay {r}')
    if r['low'] > r['ih'] + 1: f.add('BUG', f'content bottom is off screen after scrolling to the end {r}')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
