"""Persona 563 (Compare Metrics, v3.10.1513): the full-screen overlay keeps a compact header (title and range buttons leave most of the screen for the chart) and the scroll arrows sit above it and work."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 360, 'height': 760}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/?demo=doris'); page.wait_for_timeout(2500); ev = page.evaluate
    ev("openMultiMetricOverlay()"); page.wait_for_timeout(1200)
    h = ev("document.querySelector('#multiMetricScroll > div').getBoundingClientRect().height")
    check('header <= 130px at 360px wide', h <= 130, h)
    check('all five range buttons visible in one row', ev("(()=>{const b=[...document.querySelectorAll('#mmPeriodBtns .trends-filter-btn')];return b.length===5 && new Set(b.map(x=>Math.round(x.getBoundingClientRect().top))).size===1})()"))
    ev("document.getElementById('multiMetricScroll').scrollTop=600"); page.wait_for_timeout(500)
    check('top arrow shows and is on top', ev("(()=>{const t=document.getElementById('globalScrollTopBtn');const r=t.getBoundingClientRect();return getComputedStyle(t).display!=='none' && document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)===t})()"))
    check('down arrow shows and is on top', ev("(()=>{const t=document.getElementById('globalScrollBottomBtn');const r=t.getBoundingClientRect();return getComputedStyle(t).display!=='none' && document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)===t})()"))
    ev("document.getElementById('globalScrollTopBtn').click()"); page.wait_for_timeout(900)
    check('top arrow scrolls back to top', ev("document.getElementById('multiMetricScroll').scrollTop") < 50)
    ev("closeMultiMetricOverlay()"); page.wait_for_timeout(400)
    ev("document.getElementById('globalScrollTopBtn').style.zIndex")
    check('no JS errors', not errs, errs[:2])
    br.close()
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
