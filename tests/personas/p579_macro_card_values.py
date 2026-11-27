"""Persona 579 (v3.10.1537/38): the big figures on Today (calories, protein, carbs, fat, plus fibre and water amounts and the target/weight/metric/drill/wellness number classes) use a clear digit font and are not clipped: no Syne, line tall enough for the g, nothing cut at the right."""
import sys, json, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w in (320, 360, 412):
        p = b.new_context(viewport={'width': w, 'height': 800}, service_workers='block').new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:200]))
        p.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
        p.goto('http://localhost:5757/'); p.wait_for_timeout(1200); ev = p.evaluate
        ev("state.onboarded=true; saveState(); window._mhLibQuiet=true; document.getElementById('onboardingOverlay')?.remove()")
        ev("saveLibrary([{id:'a',name:'Sausage',kcal:179,protein:18,carbs:1,fat:11,portion:'1 serving'}])"); p.reload(); p.wait_for_timeout(1500)
        ev("switchTab('log'); switchSubTab('log','log')"); p.wait_for_timeout(400)
        ev("quickLogFromLibrary(0)"); p.wait_for_timeout(500); ev("logLibraryWithPortion(0)")
        ev("switchTab('today')"); p.wait_for_timeout(600)
        r = ev("""['calCurrent','protCurrent','carbCurrent','fatCurrent'].map(i=>{const e=document.getElementById(i);const c=getComputedStyle(e);return [i,c.fontFamily,e.scrollHeight>e.clientHeight,e.scrollWidth>e.clientWidth,parseFloat(c.lineHeight)/parseFloat(c.fontSize),e.textContent]})""")
        if not any('179' in x[5] or '18' in x[5] for x in r): f.add('BUG', f'{w}: logged values not shown {[x[5] for x in r]}')
        for cls in ('water-amount','target-value','weight-kg','metric-value','wellness-num','drill-stat-val'):
            fam = ev("(()=>{const e=document.querySelector('.%s');return e?getComputedStyle(e).fontFamily:'none'})()" % cls)
            if 'Syne' in fam: f.add('BUG', f'{w}: .{cls} still Syne')
        for i, fam, vclip, hclip, lh, t in r:
            if 'Syne' in fam: f.add('BUG', f'{w}: {i} still Syne')
            if vclip: f.add('BUG', f'{w}: {i} clipped vertically ({t})')
            if hclip: f.add('BUG', f'{w}: {i} clipped at the right ({t})')
            if lh < 1.2: f.add('BUG', f'{w}: {i} line height {lh:.2f} too tight for descenders')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
