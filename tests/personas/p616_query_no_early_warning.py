"""Persona 616 (v3.10.1588): opening Reports (or changing the range) must not show the red 'Enter a value to filter' warning by itself; pressing Run Query with nothing entered still does."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad=[]
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ')+n+(f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br=pw.chromium.launch(); ctx=br.new_context(viewport={'width':430,'height':900},service_workers='block'); page=ctx.new_page()
    errs=[]; page.on('pageerror',lambda e:errs.append(str(e)[:200])); page.on('dialog',lambda d:d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'),lambda r:r.abort())
    for persona in ('alex','sam'):
        page.goto(f'http://localhost:5757/?demo={persona}'); page.wait_for_timeout(3000); ev=page.evaluate
        ev("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
        page.click('#maintab-insights'); page.wait_for_timeout(500); page.click('#insightstab-reports'); page.wait_for_timeout(1200)
        ev("document.getElementById('rptClassicQuery').open=true"); page.wait_for_timeout(200)   # the original controls sit in a fold since v3.10.1803
        t=ev("document.getElementById('rpt-query-result').innerText.trim()")
        check(f'{persona}: opening Reports shows no filter warning', not t.startswith('Enter'), t)
        ev("document.getElementById('rptQueryVal').value=''"); ev("renderReportSummary(); runReportQuery()"); page.wait_for_timeout(300)
        check(f'{persona}: an automatic re-run with nothing typed stays quiet', not ev("document.getElementById('rpt-query-result').innerText.trim()").startswith('Enter'))
        ev("var m=document.getElementById('rptQueryMetric'); if(m){m.value='kcal'; m.dispatchEvent(new Event('change'));}"); page.wait_for_timeout(300)
        ev("document.getElementById('rptQueryVal').value=''")
        page.click('button.run-btn:has-text("Run Query")'); page.wait_for_timeout(400)
        t2=ev("document.getElementById('rpt-query-result').innerText.trim()")
        check(f'{persona}: pressing Run Query with nothing entered still warns', t2.startswith('Enter'), t2)
        check(f'{persona}: the warning is the boxed, noticeable kind', 'mh-warnbox' in (ev("document.getElementById('rpt-query-result').className") or ''))
        ev("document.getElementById('rptQueryVal').value='1500'"); page.click('button.run-btn:has-text("Run Query")'); page.wait_for_timeout(400)
        check(f'{persona}: a real value gives a real answer', not ev("document.getElementById('rpt-query-result').innerText.trim()").startswith('Enter'))
    check('no JS errors', not errs, str(errs[:2]))
print('p616:', 'ALL PASS' if not bad else f'{len(bad)} FAIL: {bad}'); sys.exit(1 if bad else 0)
