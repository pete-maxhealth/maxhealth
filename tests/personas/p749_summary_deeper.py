"""p749 (Pete 15 Dec, C6): the Summary tile on Reports points at the tiles that go deeper (Insights, Monthly Summary, This week at a glance) and only shows the ones that exist; each opens / scrolls to its tile; Patterns & routine and Fasting & when you eat point at each other."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    ev("switchTab('insights');switchSubTab('insights','reports')"); pg.wait_for_timeout(1200)
    CH = "[...document.querySelectorAll('#rptDeeper [data-t]')].filter(c=>getComputedStyle(c).display!=='none').map(c=>c.getAttribute('data-t'))"
    ch = ev(CH); chk('title-rpt-insights-box' in ch and 'week' in ch, f'1: Go deeper chips missing {ch}')
    # Insights chip: fold the tile, click the chip, it opens and scrolls
    ev("document.getElementById('title-rpt-insights-box').click()"); pg.wait_for_timeout(300)
    chk(ev("document.getElementById('rpt-insights-wrap').style.display")=='none', '2: setup: tile did not fold')
    ev("document.querySelector('#rptDeeper [data-t=title-rpt-insights-box]').click()"); pg.wait_for_timeout(1000)
    chk(ev("document.getElementById('rpt-insights-wrap').style.display")!='none', '3: Insights chip left the tile folded')
    chk(-5 < ev("document.getElementById('title-rpt-insights-box').getBoundingClientRect().top") < 400, '4: Insights chip did not scroll to it')
    # a hidden tile loses its chip
    ev("document.getElementById('rpt-gbm-title').style.display='none'"); ev("mhRptDeeperApply()")
    chk('rpt-gbm-title' not in ev(CH), '5: chip shown for a tile that is not there')
    # week chip goes to Trends
    ev("document.querySelector('#rptDeeper [data-t=week]').click()"); pg.wait_for_timeout(900)
    chk(ev("getComputedStyle(document.getElementById('view-trends')).display")!='none', '6: This week chip did not open Trends')
    # routine cross-links
    chk(ev("!!document.querySelector('#trends-patterns-wrap [onclick*=title-rpt-fasting]')"), '7: Patterns has no link to Fasting')
    chk(ev("!!document.querySelector('#rpt-fasting-wrap [onclick*=title-trends-patterns]')"), '8: Fasting has no link to Patterns')
    ev("document.querySelector('#trends-patterns-wrap [onclick*=title-rpt-fasting]').click()"); pg.wait_for_timeout(1200)
    chk(ev("getComputedStyle(document.getElementById('view-reports')).display")!='none', '9: Patterns link did not open Reports')
    # switching the digest off removes the week chip
    chk(not errs, f'10: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
