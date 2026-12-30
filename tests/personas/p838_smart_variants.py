"""Persona 838 (v3.10.1951): Smart Soft and Smart Square apply everywhere the Smart drawings do, stay visible (3:1) light and dark, survive a reload and the Smart style keeps the chosen one."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
CON = r"""()=>{const rgb=c=>{const m=c.match(/[\d.]+/g);let v=m.map(Number);if(c.startsWith('color('))v=[v[0]*255,v[1]*255,v[2]*255];return v};
 const L=c=>{const a=c.slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]};
 const bg=L(rgb(getComputedStyle(document.body).backgroundColor)); const out=[];
 document.querySelectorAll('#mainTabRow .mh-smart svg, #pasteMealBtn svg, #photoBtn svg').forEach(s=>{const a=L(rgb(getComputedStyle(s).stroke)); const r=(Math.max(a,bg)+.05)/(Math.min(a,bg)+.05); if(r<3) out.push(r.toFixed(2))}); return out}"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState()")
    def go(js='0'): ev("const o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'; " + js + "; 0"); page.wait_for_timeout(1000)
    for pack in ('smartsoft', 'smartsquare'):
        for th in ('light', 'midnight'):
            go(f"setIconPack('{pack}'); applyTheme('{th}'); switchTab('log'); switchSubTab('log','log')")
            if ev("!document.querySelector('#mainTabRow .mh-smart') || !document.querySelector('#barcodeBtn .mh-smart')"): f.add('BUG', f'{pack}: drawings missing')
            low = ev(CON)
            if low: f.add('BUG', f'{pack} {th}: icons too faint {low[:3]}')
        go("setVisualTheme('smart')")
        if ev("localStorage.getItem('mh_icon_pack')") != pack: f.add('BUG', f'Smart style replaced {pack}')
        page.reload(); page.wait_for_timeout(2000); go()
        if ev("document.documentElement.getAttribute('data-icon-pack')") != pack or ev("!document.querySelector('#mainTabRow .mh-smart')"): f.add('BUG', f'{pack} lost on reload')
        go("setVisualTheme('none')")
    go("setIconPack('classic')")
    if ev("!!document.querySelector('#mainTabRow .mh-smart, .mh-sb')"): f.add('BUG', 'drawings left in Classic')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
