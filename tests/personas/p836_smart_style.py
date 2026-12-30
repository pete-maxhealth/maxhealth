"""Persona 836 (v3.10.1950): the Smart style warms every screen (greeting, coloured cards, one round icon per title), stays readable light and dark, and other styles look as before."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
SCREENS = [('today', 'dash', 'dashScroll'), ('today', 'move', 'moveScroll'), ('today', 'supplements', 'supplementsScroll'), ('log', 'hist', 'histScroll'), ('log', 'library', 'libraryScroll'), ('log', 'shop', 'shopScroll'),
           ('insights', 'trends', 'trendsScroll'), ('insights', 'stats', 'statsScroll'), ('insights', 'reports', 'reportsScroll'), ('settings', 'manage', 'manageScroll'), ('settings', 'customise', 'customiseScroll')]
LOW = r"""(id)=>{
 const rgb=c=>{const m=c.match(/[\d.]+/g);if(!m)return null;let v=m.map(Number);if(c.startsWith('color('))v=[v[0]*255,v[1]*255,v[2]*255,v.length>3?v[3]:1];return v};
 const L=c=>{const a=c.slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]};
 const out=[];
 document.getElementById(id).querySelectorAll('.mh-head, .mh-hello b, .mh-hello span').forEach(e=>{ if(!e.offsetHeight) return;
   let bg=null,p=e; while(p){const c=rgb(getComputedStyle(p).backgroundColor); if(c&&(c.length<4||c[3]>0.9)){bg=c;break} p=p.parentElement} bg=bg||rgb(getComputedStyle(document.body).backgroundColor);
   const fg=rgb(getComputedStyle(e).color), a=L(fg), b=L(bg), r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05); if(r<4.5) out.push(e.textContent.trim().slice(0,30)+' '+r.toFixed(2)) });
 return out}"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState()"); ev("startDemoMode('doris'); 0"); page.wait_for_timeout(2500)
    def go(a, c): ev(f"const o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'; switchTab('{a}'); switchSubTab('{a}','{c}'); 0"); page.wait_for_timeout(900)
    for theme in ('light', 'midnight'):
        ev(f"setVisualTheme('smart'); applyTheme('{theme}'); 0")
        for a, c, sid in SCREENS:
            go(a, c)
            if not ev(f"(()=>{{const h=document.querySelector('#{sid} > .mh-hello'); return !!(h&&h.offsetHeight)}})()"): f.add('BUG', f'{c}: no greeting ({theme})')
            if ev(f"[...document.querySelectorAll('#{sid} .mh-head')].some(h=>h.querySelectorAll('.mh-ci').length>1)"): f.add('BUG', f'{c}: doubled title icon')
            if ev(f"document.getElementById('{sid}').scrollWidth > document.getElementById('{sid}').clientWidth+2"): f.add('BUG', f'{c}: runs off the side')
            low = ev(LOW, sid)
            if low: f.add('BUG', f'{c} {theme}: hard to read {low[:3]}')
            page.screenshot(path=f'/tmp/lay/s_{theme}_{c}.png')
    ev("setVisualTheme('none'); 0"); go('today', 'dash')
    if ev("[...document.querySelectorAll('.mh-hello, .mh-ci')].some(e=>e.offsetHeight)"): f.add('BUG', 'Smart parts still shown in Classic')
    if 'mh-warm' in ev("document.getElementById('dashSection-water').className") and ev("getComputedStyle(document.getElementById('dashSection-water')).borderTopLeftRadius") == '20px': f.add('BUG', 'Classic cards restyled')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
