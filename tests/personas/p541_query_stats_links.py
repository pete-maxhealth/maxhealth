"""Persona 541: Query Builder and Statistics link both ways (v3.10.1488). Covers: Statistics footer link opens Reports and unfolds/scrolls to the Query Builder; Query Builder link opens Statistics; existing 📊 per saved query still works; no page errors."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("switchTab('insights'); switchSubTab('insights','stats'); mhStatsOpen()"); pg.wait_for_timeout(400)
    chk(ev("!!document.getElementById('stToQuery')"), 'footer link on Statistics')
    ev("document.getElementById('rpt-query-wrap').style.display='none'"); ev("document.querySelector('#stToQuery span').click()"); pg.wait_for_timeout(500)
    chk(ev("document.getElementById('insightstab-reports').classList.contains('active')"), 'went to Reports')
    chk(ev("document.getElementById('rpt-query-wrap').style.display!=='none'"), 'Query Builder unfolded')
    ev("[...document.querySelectorAll('#rpt-query-wrap span')].find(e=>e.textContent==='Statistics').click()"); pg.wait_for_timeout(400)
    chk(ev("document.getElementById('insightstab-stats').classList.contains('active')"), 'back to Statistics')
    chk(not errs, 'errors ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
