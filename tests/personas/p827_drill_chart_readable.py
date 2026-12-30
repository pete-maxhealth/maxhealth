"""Persona 827 (v3.10.1941): detail charts are readable in every theme (key, scales, gridlines, lines), open fitted with the left scale on screen, and zoom still works."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2000)
    for theme in ('light', 'midnight', 'aurora', 'carbon', 'slate'):
        ev(f"applyTheme('{theme}')")
        for metric in ('calories', 'weight', 'sleep', 'protein'):
            ev(f"switchTabById('dash'); openMetricDrill('{metric}')"); page.wait_for_timeout(900)
            r = ev("""(()=>{const c=_drillChart, css=getComputedStyle(document.documentElement), surf=css.getPropertyValue('--surface').trim();
              const hex=x=>/^#[0-9a-f]{6}$/i.test(x)?x:null, cr=x=>hex(x)?mhContrastHex(x,surf):99;
              const w=document.getElementById('drillChartScrollWrap');
              return {legend:cr(c.options.plugins.legend.labels.color), ticks:cr(c.options.scales.y.ticks.color), grid:c.options.scales.y.grid.color, border:css.getPropertyValue('--border').trim(),
                line:cr(c.data.datasets[0].borderColor), stat:cr(document.querySelector('.drill-stat-val').style.color.startsWith('rgb')?'#'+document.querySelector('.drill-stat-val').style.color.match(/\\d+/g).slice(0,3).map(n=>(+n).toString(16).padStart(2,'0')).join(''):document.querySelector('.drill-stat-val').style.color),
                over:w.scrollWidth-w.clientWidth, tools:!!document.querySelector('#drillResultText + .mh-outtools')}})()""")
            for k, need in (('legend', 4.5), ('ticks', 4.5), ('line', 3), ('stat', 3)):
                if r[k] < need: f.add('BUG', f'{theme} {metric}: {k} contrast {r[k]:.2f} under {need}')
            if r['grid'] != r['border']: f.add('BUG', f'{theme} {metric}: gridlines {r["grid"]} not the theme line colour')
            if r['over'] > 1: f.add('BUG', f'{theme} {metric}: chart opens scrolled ({r["over"]}px), left scale off screen')
            if r['tools']: f.add('BUG', f'{theme} {metric}: Select all/Copy still inside the average pill')
            ev("closeMetricDrill()")
    ev("switchTabById('dash'); openMetricDrill('calories')"); page.wait_for_timeout(900)
    ev("mhChartZoom('drill',1)"); page.wait_for_timeout(700)
    if ev("(()=>{const w=document.getElementById('drillChartScrollWrap'); return w.scrollWidth-w.clientWidth})()") <= 1: f.add('BUG', 'one tap of + does not zoom in')
    ev("mhChartZoom('drill',-1)"); page.wait_for_timeout(700)
    if ev("(()=>{const w=document.getElementById('drillChartScrollWrap'); return w.scrollWidth-w.clientWidth})()") > 1: f.add('BUG', 'one tap of - does not return to fit')
    ev("closeMetricDrill(); applyTheme('light'); switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(1500)
    page.screenshot(path='/tmp/lay/p827_trends.png')
    ev("openChartLightbox('weight')"); page.wait_for_timeout(900); page.screenshot(path='/tmp/lay/p827_box.png'); ev("closeChartLightbox(); openMultiMetricOverlay()"); page.wait_for_timeout(1500); page.screenshot(path='/tmp/lay/p827_mm.png')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
