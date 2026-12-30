"""Persona 841 (v3.10.1954, Pete: "All screens need the same care and attention"): in the Smart style, pop-ups and full-screen sheets are tinted, section headings carry a drawing, supplements are coloured by time of day, Voice add is one of the Add tiles; all of it in light and dark, readable, and Classic has none of it."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
CONTRAST = """(sel)=>{const lum=c=>{const [r,g,b]=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*r+.7152*g+.0722*b};
  const rgb=s=>{const m=s.match(/[\\d.]+/g).map(Number); return s.startsWith('color(') ? m.slice(0,3).map(v=>v*255) : m.slice(0,3)};
  return [...document.querySelectorAll(sel)].filter(e=>e.offsetHeight).map(e=>{const fg=rgb(getComputedStyle(e).color), bg=rgb(getComputedStyle(document.body).backgroundColor); const a=lum(fg), b=lum(bg); return (Math.max(a,b)+.05)/(Math.min(a,b)+.05)}).reduce((m,v)=>Math.min(m,v),99)}"""
SHEETS = [('amounts', """openFoodSearch(); document.getElementById('foodResults').innerHTML='<div class="food-result-item" data-name="Oats" data-brand="" data-kcal="380" data-prot="11" data-carb="60" data-fat="7" data-fibre="9" data-sugars="1" data-satfat="1" data-salt="0.01" data-polyols="0" data-ing="oats"></div>'; selectFoodResult(0)""", '#foodSearchPanel'), ('add a drink', "openAddDrink()", '#addFoodModal .save-modal'), ('recipe', "openRecipeBuilder()", '#recipeBuilderModal .mh-sheet'), ('paste meal', "openPasteMealModal()", '#pasteMealModal .mh-sheet'), ('calendar', "openHistoryCalendar()", '#historyCalendarModal .mh-sheet'), ('compare', "openMultiMetricOverlay()", '#multiMetricOverlay'), ('weight chart', "openMetricDrill('weight')", '#metricDrillOverlay')]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch()
    for theme in ('light', 'dark'):
        ctx = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block'); page = ctx.new_page(); ev = page.evaluate; errs = []
        page.on('pageerror', lambda e: errs.append(str(e)[:200]))
        page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2200)
        ev(f"applyTheme('{theme}'); setVisualTheme('smart'); 0")
        ev("switchTab('today'); switchSubTab('today','supplements'); 0"); page.wait_for_timeout(1000)
        sup = ev("[...document.querySelectorAll('.supp-item')].filter(e=>e.offsetHeight).map(e=>getComputedStyle(e).borderLeftWidth+' '+getComputedStyle(e).backgroundImage.slice(0,15))")
        if not sup or not all(x.startswith('4px linear') for x in sup): f.add('BUG', f'{theme}: supplements not coloured {sup[:2]}')
        r = ev(CONTRAST, '.supp-head')
        if r < 4.5: f.add('BUG', f'{theme}: supplement heading contrast {r:.2f}')
        ev("switchTab('insights'); switchSubTab('insights','reports'); 0"); page.wait_for_timeout(1200)
        if not ev("[...document.querySelectorAll('#reportsScroll .section-title')].filter(e=>e.offsetHeight).every(e=>e.querySelector('.mh-ci'))"): f.add('BUG', f'{theme}: a heading has no drawing')
        if ev("[...document.querySelectorAll('.section-title, .water-title')].some(e=>e.querySelectorAll(':scope > .mh-ci').length>1)"): f.add('BUG', f'{theme}: doubled drawing')
        ev("switchTab('log'); switchSubTab('log','library'); 0"); page.wait_for_timeout(1000)
        if 'How recipes work' not in ev("document.getElementById('lib-recipes-wrap').innerText"): f.add('BUG', f'{theme}: recipe help card is blank')
        for name, js, sel in SHEETS:
            try: ev(js + '; 0')
            except Exception as e: f.add('BUG', f'{theme}: {name} did not open {str(e)[:80]}'); continue
            page.wait_for_timeout(1100)
            got = ev(f"(()=>{{const e=document.querySelector('{sel}'); return e&&e.offsetHeight ? e.className+' '+getComputedStyle(e).backgroundImage.slice(0,15) : null}})()")
            if not got or 'mh-sheet' not in got or 'radial' not in got: f.add('BUG', f'{theme}: {name} not tinted ({got})')
            if name == 'add a drink':
                t = ev("(()=>{const v=document.getElementById('addFoodVoiceBtn'); return [v.parentElement.id, v.parentElement.classList.contains('mh-acts'), v.innerText]})()")
                if t[0] != 'addFoodRoutes' or not t[1] or 'Say it' not in t[2]: f.add('BUG', f'{theme}: voice add is not one of the tiles {t}')
            ev("[...document.querySelectorAll('body > div, .app-wrapper > div')].forEach(o=>{if(getComputedStyle(o).position==='fixed' && o.offsetHeight>600){o.style.display='none'; o.classList.remove('open','show')}}); 0"); page.wait_for_timeout(300)
        ev("setVisualTheme('none'); switchTab('today'); switchSubTab('today','supplements'); 0"); page.wait_for_timeout(900)
        if ev("[...document.querySelectorAll('.supp-item')].some(e=>getComputedStyle(e).backgroundImage!=='none')"): f.add('BUG', f'{theme}: Classic supplements changed')
        if errs: f.add('BUG', f'{theme}: page errors {errs[:2]}')
        ctx.close()
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
