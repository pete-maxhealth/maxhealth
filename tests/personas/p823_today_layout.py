"""Persona 823 (v3.10.1937): Today has one card style and one heading style, in light and dark, with real data and in the demo; the demo Premium card scrolls with the page; Macro Ratio's controls do not wrap."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
CHECK = """(()=>{const probs=[];
 const cs=e=>getComputedStyle(e), vis=e=>e&&e.getBoundingClientRect().height>0;
 const cards=['dashSection-daymode','dashSection-ketosis','dashSection-macros','dashSection-mealplan','macroRatioCard'].map(i=>document.getElementById(i)).filter(vis);
 const ref=cs(document.getElementById('dashSection-mealplan'));
 for(const c of cards){const s=cs(c); if(s.backgroundColor!==ref.backgroundColor||s.borderTopWidth!=='1px'||s.paddingLeft!=='16px') probs.push('card differs: '+c.id)}
 const hs=[...document.querySelectorAll('#dashScroll .water-title, #dashScroll .mh-h, #dashScroll .log-title')].filter(vis);
 const keys=new Set(hs.map(h=>{const s=cs(h);return [s.fontFamily,s.fontSize,s.fontWeight,s.color,s.textTransform].join('|')}));
 if(keys.size!==1) probs.push('heading styles: '+[...keys].join(' // '));
 if(hs.length<5) probs.push('only '+hs.length+' headings seen');
 const m=document.getElementById('macroRatioCard'); if(vis(m)) for(const e of m.querySelectorAll('.mh-mv, #macroratioBodyIcon')) if(e.getBoundingClientRect().height>40) probs.push('macro ratio control wraps');
 return probs})()"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch()
    for theme in ('light', 'dark'):
        page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); watch(page, f); ev = page.evaluate
        page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
        ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'"); ev(f"applyTheme('{theme}')"); ev("switchTabById('dash')"); page.wait_for_timeout(800)
        for p in ev(CHECK): f.add('BUG', f'{theme} own data: {p}')
        if ev("!!document.getElementById('demoPremiumCard')"): f.add('BUG', 'Premium card outside the demo')
        ev("startDemoMode('doris')"); page.wait_for_timeout(2000); ev(f"applyTheme('{theme}'); switchTabById('dash')"); page.wait_for_timeout(800)
        for p in ev(CHECK): f.add('BUG', f'{theme} demo: {p}')
        if not ev("!!document.querySelector('#dashScroll > #demoPremiumCard')"): f.add('BUG', 'demo Premium card is not inside the scrolling page')
print('findings', len(f)); sys.exit(1 if any(v[0] in ('BUG', 'JS-exception') for v in f) else 0)
