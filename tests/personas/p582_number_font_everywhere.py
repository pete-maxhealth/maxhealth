"""Persona 582 (v3.10.1541): after walking every main screen of a demo persona, no element (visible or inside a help panel or collapsed section) showing only digits and units is still drawn in the heavy Syne face (the 1 looks half missing, the g loses its tail); words and headings keep Syne."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    p = b.new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:200]))
    p.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    p.goto('http://localhost:5757/'); p.wait_for_timeout(1500); ev = p.evaluate
    ev("startDemoMode('alex')"); p.wait_for_timeout(3000)
    JS = """(()=>{const out=[];document.querySelectorAll('body *').forEach(e=>{if(e.childElementCount)return;const t=(e.textContent||'').trim();if(!t||t.length>26||!/\\d/.test(t))return;
      if(!/^[\\s\\d.,:\\/()+\\-–→↑↓·x]*$/i.test(t.replace(/kcal|kg|mg|µg|bpm|mmhg|mins?|steps|of|km|ml|cm|[ghml%]/gi,'')))return;
      if(/Syne/.test(getComputedStyle(e).fontFamily))out.push((e.id||e.className)+':'+t.slice(0,12))});return out})()"""
    heads = ev("(()=>{const e=document.querySelector('.section-title');return e?getComputedStyle(e).fontFamily:''})()")
    seen = 0
    for tab in ('today', 'log', 'insights', 'settings'):
        ev(f"switchTab('{tab}')"); p.wait_for_timeout(1000)
        for sub in ev("[...document.querySelectorAll('.sub-tab-row .sub-tab')].filter(e=>e.offsetParent).map(e=>e.id)") or [None]:
            if sub: ev(f"document.getElementById('{sub}').click()")
            p.wait_for_timeout(900); seen += 1
            bad = ev(JS)
            if bad: f.add('BUG', f'{tab}/{sub}: still Syne: {bad[:6]}')
    ev("switchTab('settings')"); p.wait_for_timeout(800)
    ev("mhScreenCheck()"); p.wait_for_timeout(14000)
    sc = ev("(document.getElementById('mhScreenCheckOut')||{}).textContent||''")
    if 'Fonts: Syne' not in sc: f.add('BUG', 'Screen check has no Fonts line')
    if 'Numbers still in the heavy font: none' not in sc: f.add('BUG', 'Screen check reports heavy numbers: ' + sc[-200:])
    if seen < 8: f.add('BUG', f'only walked {seen} screens')
    if 'Syne' not in ev("(()=>{const e=document.querySelector('.section-title, .sub-tab');return e?getComputedStyle(e).fontFamily:'Syne'})()"): f.add('BUG', 'headings lost Syne')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
