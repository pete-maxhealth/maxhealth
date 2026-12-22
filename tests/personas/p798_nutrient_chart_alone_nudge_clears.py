"""Persona 798 (v3.10.1893): a nutrient "chart" shows that nutrient alone (saved Compare Metrics choice kept), and the "nothing yet today" reminder goes once something is logged."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    ctx = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block')
    page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    ev("openMultiMetricOverlay(); _mmSelectedMetrics=['carbs','steps']; saveMMSelectedMetrics(); closeMultiMetricOverlay()")
    ev("mhNcChart('iron')"); page.wait_for_timeout(900)
    got = ev("_mmSelectedMetrics.slice()")
    if got != ['iron']: f.add('BUG', f'iron chart shows iron alone, got {got!r}')
    for k in ['fibre','iron','potassium','magnesium','vitd','omega3']:
        ev(f"closeMultiMetricOverlay(); mhNcChart('{k}')"); page.wait_for_timeout(700)
        drawn = ev("_mmChart ? _mmChart.data.datasets.map(d=>d.data.filter(v=>v!=null).length) : []")
        if len(drawn) != 1 or drawn[0] < 2: f.add('BUG', f'{k} chart draws one line with points, got {drawn!r}')
    ev("closeMultiMetricOverlay(); mhNcChart('iron')"); page.wait_for_timeout(500)
    ev("toggleMMMetric('potassium')"); page.wait_for_timeout(500)
    ev("closeMultiMetricOverlay(); openMultiMetricOverlay()"); page.wait_for_timeout(700)
    got = ev("_mmSelectedMetrics.slice()")
    if got != ['carbs', 'steps']: f.add('BUG', f'the saved Compare Metrics choice comes back, got {got!r}')
    ev("closeMultiMetricOverlay()")
    shown = lambda: ev("getComputedStyle(document.getElementById('firstLogNudgeBanner')).display") != 'none'
    ev("state.todayLog=[]; document.getElementById('firstLogNudgeBanner').style.display='block'; checkFirstLogNudge()")
    ev("state.todayLog=[JSON.parse(JSON.stringify(state.history.find(d=>d.log&&d.log.length).log[0]))]; updateDashboard()"); page.wait_for_timeout(500)
    if shown(): f.add('BUG', 'the "nothing yet today" reminder goes once something is logged')
    if errs: f.add('BUG', f'page errors: {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
