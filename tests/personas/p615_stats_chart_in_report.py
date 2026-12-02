"""Persona 615 (v3.10.1586): a shared statistic drawn as bars, donut or line also appears as that chart in the clinician view and the weekly summary; list/table stay text; nothing shared by default."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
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
    page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(3500)
    ev=page.evaluate
    ev("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
    ev("mhStatSeedDefaults()")
    n0=ev("mhStatLoad().length")
    check('statistics start in the demo', n0>=1, str(n0))
    # nothing shared by default: no chart, no section
    check('nothing shared by default: no saved-statistics block', 'SAVED STATISTICS' not in ev("mhStatShareHtml('light')"))
    # one statistic per display type, all shared
    ev("""(()=>{const base=mhStatLoad().find(d=>d.subject==='foods'&&d.output==='bars'); const mk=(o,name)=>Object.assign({},base,{id:mhStatId(),name,output:o,share:true,hidden:false,pinned:false,color:'#a78bfa',measure:'protein',agg:'avg',top:5});
      mhStatSave([mk('bars','BARS ONE'),mk('donut','DONUT ONE'),mk('list','LIST ONE'),mk('table','TABLE ONE')]);})()""")
    html=ev("mhStatShareHtml('light')")
    blocks={k:html.split(k)[1].split('<div style="margin-bottom:8px;">')[0] if k in html else '' for k in ['BARS ONE','DONUT ONE','LIST ONE','TABLE ONE']}
    check('bars statistic draws an svg chart in the report', '<svg' in blocks['BARS ONE'] and 'mh-stat-report-chart' in blocks['BARS ONE'])
    check('donut statistic draws an svg chart in the report', '<svg' in blocks['DONUT ONE'])
    check('list statistic stays text only', '<svg' not in blocks['LIST ONE'] and 'mh-stat-report-chart' not in blocks['LIST ONE'])
    check('table statistic stays text only', 'mh-stat-report-chart' not in blocks['TABLE ONE'])
    check('ranked rows still under the chart', '1. ' in blocks['BARS ONE'])
    check('light (printable) page has no theme variables left in the charts', 'var(--' not in ''.join(re.findall(r'<div class="mh-stat-report-chart".*?</svg></div>', html, re.S)))
    check('chosen colour is used', '#a78bfa' in blocks['BARS ONE'])
    bars=re.findall(r'<text[^>]*>(.*?)</text>', blocks['BARS ONE'])
    check('bar labels are whole words (never cut mid-word)', not re.search(r'>(Chicken s|Fish & ne|Jacket po)<', blocks['BARS ONE']) and any(('stir-fry' in b or 'Chicken' in b) for b in bars), str(bars[:6]))
    check('bar values carry the unit', any(b.endswith('g') and b[:-1].replace('.','').isdigit() for b in bars), str(bars[:6]))
    dark=ev("mhStatShareHtml('dark')")
    check('dark (on-screen) version keeps theme variables', 'mh-stat-report-chart' in dark and 'var(--text' in dark)
    # copy text is unchanged: text only
    check('copy/share text has no markup', '<svg' not in ev("mhStatShareText()"))
    # hidden never shared
    ev("(()=>{const a=mhStatLoad();a[0].hidden=true;mhStatSave(a)})()")
    check('hidden statistic is not drawn', 'BARS ONE' not in ev("mhStatShareHtml('light')"))
    ev("(()=>{const a=mhStatLoad();a[0].hidden=false;mhStatSave(a)})()")
    # the real reports
    ev("switchTabById('reports')"); page.wait_for_timeout(400)
    ev("_exportMode='clinical'; generateOncologyView()"); page.wait_for_timeout(600)
    onc=ev("document.getElementById('exportOutput').innerHTML")
    check('clinician view carries the chart', 'mh-stat-report-chart' in onc and 'BARS ONE' in onc)
    check('clinician view has no unresolved theme variables in the chart', 'var(--' not in ''.join(re.findall(r'<div class="mh-stat-report-chart".*?</svg></div>', onc, re.S)))
    ev("_exportMode='personal'; generateWeeklySummary()"); page.wait_for_timeout(600)
    wk=ev("document.getElementById('exportOutput').innerHTML")
    check('weekly summary carries the chart', 'mh-stat-report-chart' in wk, wk[:120])
    # a statistic with nothing logged draws no chart
    ev("""(()=>{const a=mhStatLoad();a.unshift(Object.assign({},a[0],{id:mhStatId(),name:'EMPTY ONE',output:'bars',subject:'foods',measure:'kcal',period:-1,from:'2001-01-01',to:'2001-01-02',share:true,hidden:false}));mhStatSave(a)})()""")
    e=ev("mhStatShareHtml('light')"); eb=e.split('EMPTY ONE')[1].split('<div style="margin-bottom:8px;">')[0] if 'EMPTY ONE' in e else ''
    check('nothing-logged statistic says so and draws no chart', 'mh-stat-report-chart' not in eb)
    check('no JS errors', not errs, str(errs[:2]))
print('p615:', 'ALL PASS' if not bad else f'{len(bad)} FAIL: {bad}'); sys.exit(1 if bad else 0)
