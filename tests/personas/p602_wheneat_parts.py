"""Persona 602 (v3.10.1562): Reports > Fasting & when you eat. Inside When you eat the three parts (data, speculative advice, timing suggestions) each move, hide and come back; the speculative advice sits above the timing suggestions by default; the two reports in the card (Fasting, When you eat) move and hide too. Survives a re-render and reload. Demo persona."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("startDemoMode('doris')"); page.wait_for_timeout(2500); ev("switchTabById('reports')"); page.wait_for_timeout(800)
    ev("localStorage.setItem('mh_tc_on','1')"); ev("renderReports()"); page.wait_for_timeout(700)
    parts = lambda: ev("[...document.querySelectorAll('#wheneat-report-content .mh-we-part')].map(e=>e.dataset.part)")
    check('When you eat shows the data part and the speculative advice', parts()[:2] == ['stats', 'spec'], parts())
    check('speculative advice carries its label', 'PECULATIVE' in ev("document.querySelector('.mh-we-part[data-part=spec]').textContent.toUpperCase()"))
    check('timing suggestions, when there are any, come after the speculative advice', 'tips' not in parts() or parts().index('spec') < parts().index('tips'))
    ev("mhWeMove('spec','up')"); page.wait_for_timeout(200)
    check('moving speculative advice up puts it first', parts()[0] == 'spec', parts())
    ev("mhWeToggle('stats')"); page.wait_for_timeout(200)
    check('hiding the data part removes it and offers a restore chip', 'stats' not in parts() and ev("!!document.querySelector('#wheneat-restore')"))
    page.reload(); page.wait_for_timeout(1500); ev("startDemoMode('doris')") if False else None
    check('order and hidden state survive a reload', ev("JSON.stringify(mhWeOrder())")[:8] == '["spec",' and 'stats' in ev("mhWeHidden()"))
    ev("mhWeToggle('stats')"); ev("localStorage.removeItem('mh_wheneat_order')")
    # whole-card parts
    ev("switchTabById('reports')"); page.wait_for_timeout(500); ev("renderReports()"); page.wait_for_timeout(600)
    check('both reports carry move and hide controls', ev("document.querySelectorAll('#rpt-fasting-wrap .mh-rpt-part-label .mh-mv').length") == 6)
    first = lambda: ev("[...document.querySelectorAll('#rpt-fasting-wrap > .mh-rpt-part')].map(e=>e.id)[0]")
    check('default order: Fasting first', first() == 'fasting-report-section')
    ev("mhFcMove('wheneat-report-section','up')"); check('When you eat moves above Fasting', first() == 'wheneat-report-section')
    ev("mhFcToggle('fasting-report-section')")
    check('Fasting can be hidden without touching its data-driven show/hide', ev("getComputedStyle(document.getElementById('fasting-report-section')).display") == 'none' and ev("document.getElementById('fastcard-restore').textContent").startswith('Hidden'))
    ev("renderReports()"); page.wait_for_timeout(500)
    check('still hidden after a re-render', ev("getComputedStyle(document.getElementById('fasting-report-section')).display") == 'none')
    ev("mhFcToggle('fasting-report-section')"); check('and it comes back', ev("getComputedStyle(document.getElementById('fasting-report-section')).display") != 'none')
    check('no page errors', not errs, errs)
print('ALL PASS' if not bad else 'FAILED: ' + ', '.join(bad))
