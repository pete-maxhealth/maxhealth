"""Persona 535: Compare Metrics and Compare Two Periods link to each other (v3.10.1480), and the Compare Two Periods date boxes show the full year on a 360px phone.
Covers: link under the Compare Metrics button opens/scrolls to the periods card (opens it if folded); 'Chart these over time' opens the metrics overlay; date inputs not clipped; no page errors."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 360, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("switchTab('insights'); try{switchSubTab('insights','trends')}catch(e){}; renderPeriodCompareCard()"); pg.wait_for_timeout(600)
    chk(ev("!!document.getElementById('metricsToPeriods')"), 'link under Compare Metrics missing')
    ev("document.getElementById('trends-periodcmp-wrap').style.display='none'"); ev("document.getElementById('metricsToPeriods').click()"); pg.wait_for_timeout(500)
    chk(ev("document.getElementById('trends-periodcmp-wrap').style.display!=='none'"), 'link did not open the folded periods card')
    chk(ev("[...document.querySelectorAll('input[type=date][onchange*=mhPcmpSet]')].every(i=>i.scrollWidth<=i.clientWidth+1 && i.clientWidth>=115)"), 'date inputs clipped')
    ev("document.getElementById('pcmpToMetrics').click()"); pg.wait_for_timeout(500)
    chk(ev("(()=>{const o=document.getElementById('multiMetricOverlay')||document.querySelector('[id*=ultiMetric]');return !!o && getComputedStyle(o).display!=='none'})()"), 'metrics overlay did not open')
    chk(not errs, 'errors ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
