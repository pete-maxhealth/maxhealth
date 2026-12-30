"""Persona 824 (v3.10.1938): Trends headings share one style (matching Today) in light and dark, open and closed; the fold toggle stays lower case; the demo Premium Trends card scrolls with the page."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
CHECK = """(()=>{const probs=[]; const vis=e=>e.getBoundingClientRect().height>0;
 const key=e=>{const s=getComputedStyle(e);return [s.fontFamily,s.fontSize,s.fontWeight,s.textTransform,s.color].join('|')};
 const today=document.querySelector('#dashSection-water .water-title')||document.querySelector('#dashScroll .mh-h'); const ref=getComputedStyle(today);
 const hs=[...document.querySelectorAll('#trendsScroll .section-title, #trendsScroll [id^="title-dv-"]')].filter(vis);
 if(hs.length<4) probs.push('only '+hs.length+' headings seen');
 const keys=new Set(hs.map(key)); if(keys.size!==1) probs.push('heading styles: '+[...keys].join(' // '));
 for(const h of hs){const s=getComputedStyle(h); if(s.fontSize!==ref.fontSize||s.fontFamily!==ref.fontFamily) probs.push('not as Today: '+h.id)}
 for(const t of document.querySelectorAll('#trendsScroll .section-title [id$="-icon"]')) if(vis(t)&&getComputedStyle(t).textTransform!=='none') probs.push('fold toggle upper-cased: '+t.id);
 return probs})()"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch()
    for theme in ('light', 'dark'):
        page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); watch(page, f); ev = page.evaluate
        page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
        ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2000)
        ev(f"applyTheme('{theme}'); switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(1500)
        for p in ev(CHECK): f.add('BUG', f'{theme}: {p}')
        ev("toggleSection('trends-patterns','patternsContent','trends-patterns-icon')"); page.wait_for_timeout(400)
        for p in ev(CHECK): f.add('BUG', f'{theme} after folding: {p}')
        if not ev("!!document.querySelector('#trendsScroll > #demoPremiumTrends')"): f.add('BUG', 'demo Premium Trends card is not inside the scrolling page')
print('findings', len(f)); sys.exit(1 if any(v[0] in ('BUG', 'JS-exception') for v in f) else 0)
